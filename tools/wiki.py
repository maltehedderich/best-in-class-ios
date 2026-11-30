#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Build and lint the wiki (Phase 4).

    uv run tools/wiki.py build                 # regenerate index.md, the source cards' derived pages, the backlog gaps
    uv run tools/wiki.py lint                  # structure, citation and link rules; exit 1 on errors
    uv run tools/wiki.py lint NAME ...         # report only these pages (a slug or a cluster id)
    uv run tools/wiki.py lint --complete       # also require every manifest page to exist (Phase 5.3)
    uv run tools/wiki.py --root DIR lint       # another repository root; used by the tests

`build` writes only between `<!-- generated:NAME -->` markers: the `index` block of index.md, the
`derived` block of every source card and the `backlog` block of backlog.md. It never touches a wiki page.

`lint` checks the pages in wiki/ against the manifest and the schema in AGENTS.md ("Lint: health
check"), and runs `tools/manifest.py check` too. Wiki pages are not required to exist yet: a manifest
page that is not written is one warning, and a link to it is fine. `--complete` makes every missing page
an error. Rules and severities: AGENTS.md. Everything that reads the book (copy detection, anchors in
raw/chapters/) is skipped where raw/ has not been built.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf
import yaml

ROOT = Path(__file__).resolve().parent.parent

STATUSES = ("stub", "draft", "reviewed")
CURRENCIES = ("unchecked", "current", "updated", "superseded")
REQUIRED_KEYS = ("type", "title", "summary", "aliases", "domains", "frameworks", "platforms", "sources",
                 "currency", "status", "last_reviewed")
OPTIONAL_KEYS = ("currency_checked",)
LIST_KEYS = ("aliases", "domains", "frameworks", "platforms", "sources")
MAX_LINES = 150
SINCE = "Since the book"

# Sections of each page type, in order, with whether the page must have them. A page may leave out an
# optional section and may add `## Since the book` right before `## Related`; nothing else is allowed.
SECTIONS: dict[str, list[tuple[str, bool]]] = {
    "hub": [("Start here", True), ("Pages", True), ("Principles", True), ("Related", True)],
    "topic": [("Rules", True), ("How it works", False), ("Examples", False), ("Implementation", False),
              ("Pitfalls", False), ("How to test", False), ("Related", True)],
    "api": [("When to use", True), ("Setup", False), ("Symbols", True), ("Example", True),
            ("Gotchas", False), ("Related", True)],
    "playbook": [("Before you start", False), ("Steps", True), ("Done when", True), ("Related", True)],
    "checklist": [("How to use", True), ("Checks", True), ("Related", True)],
    "tool": [("When to use", True), ("Setup", False), ("Usage", True), ("Reading the result", False),
             ("Tips", False), ("Related", True)],
}
CLAIM_SECTIONS = {"Rules", "Pitfalls", "Gotchas", "Tips", "Principles", "When to use", "Checks", "Steps"}
NAVIGATION_FILES = ("index.md", "overview.md", "backlog.md")    # their links must resolve too
TABLE_SECTIONS = {"Symbols", "Usage"}       # table rows here need a citation too

COPY_N = 8              # n-gram size of the verbatim check
COPY_WARN = 12          # words in a row that match a cited chapter, outside quotation marks
COPY_ERR = 25

TYPE_HEADINGS = {"hub": "Hubs", "topic": "Topics", "api": "API pages", "playbook": "Playbooks",
                 "checklist": "Checklists", "tool": "Tools"}
DOMAIN_HEADINGS = {"accessibility": "Accessibility", "design": "Design", "ux": "User experience",
                   "technologies": "Technologies and frameworks", "tooling": "Tooling", "general": "General"}

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---[ \t]*(?:\n|\Z)", re.DOTALL)
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
COMMENT = re.compile(r"<!--.*?-->")
CODE_SPAN = re.compile(r"(`+)(.+?)\1")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CITE_LIKE = re.compile(r"\[@[^\]\n]*\]")
CITE_PART = re.compile(r"@([a-z0-9-]+) (?:p\.(\d+)|pp\.(\d+)-(\d+))")
SCOPE = re.compile(r"^\s*>\s*Source:")
SINCE_ITEM_DATE = re.compile(r"checked \d{4}-\d{2}-\d{2}")
QUOTED = re.compile(r'"[^"\n]{12,}"|“[^”\n]{12,}”')
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def use_root(root: Path) -> None:
    """Point tools/manifest.py at another repository root."""
    mf.ROOT = root
    mf.TOC = root / "raw/toc.yaml"
    mf.CHAPTERS = root / "raw/chapters"
    mf.DIGESTS = root / "meta/digests"
    mf.MANIFEST = root / "meta/manifest.yaml"


# ---------------------------------------------------------------- reading markdown

@dataclass
class Line:
    no: int                 # 1-based line number in the file
    text: str
    kind: str               # prose | code | fence | comment
    sec: str | None         # the `##` section the line is in


@dataclass
class Doc:
    path: Path
    rel: str
    lines: list[str]
    meta: dict
    has_frontmatter: bool
    scan: list[Line]
    open_fence: int | None
    headings: list[tuple[int, int, str]]         # (line, level, text)
    anchors: set[str]
    linked: set[str] = field(default_factory=set)    # wiki slugs this page links to, written or not

    @property
    def slug(self) -> str:
        return self.path.stem

    @property
    def h2(self) -> list[tuple[int, str]]:
        return [(no, t) for no, level, t in self.headings if level == 2]

    def prose(self):
        """Prose lines with comments and inline code removed."""
        for ln in self.scan:
            if ln.kind == "prose":
                yield ln, CODE_SPAN.sub("", COMMENT.sub("", ln.text))


def gh_anchor(heading: str) -> str:
    """The anchor GitHub gives a heading: `Since the book` -> `since-the-book`."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    t = re.sub(r"[`*]", "", t).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def scan_lines(lines: list[str], start: int) -> tuple[list[Line], int | None, list[tuple[int, int, str]]]:
    out: list[Line] = []
    fence: tuple[str, int] | None = None
    fence_line = 0
    in_comment = False
    sec: str | None = None
    headings: list[tuple[int, int, str]] = []
    for i in range(start, len(lines)):
        text, no = lines[i], i + 1
        m = FENCE.match(text)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] and not m.group(2).strip():
                fence, kind = None, "fence"
            else:
                kind = "code"
        elif in_comment:
            kind = "comment"
            in_comment = "-->" not in text
        elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            fence, fence_line, kind = (m.group(1)[0], len(m.group(1))), no, "fence"
        elif "<!--" in text:
            kind = "comment" if text.lstrip().startswith("<!--") else "prose"
            in_comment = "-->" not in text[text.index("<!--"):]
        else:
            kind = "prose"
        if kind == "prose":
            h = HEADING.match(COMMENT.sub("", text))
            if h:
                level, title = len(h.group(1)), h.group(2).strip()
                headings.append((no, level, title))
                if level <= 2:
                    sec = title if level == 2 else None
        out.append(Line(no, text, kind, sec))
    return out, (fence_line if fence else None), headings


def read_doc(path: Path, root: Path, findings: Findings, frontmatter: bool) -> Doc:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(root).as_posix()
    lines = text.split("\n")
    meta: dict = {}
    start = 0
    has_fm = False
    m = FRONTMATTER.match(text) if frontmatter else None
    if frontmatter and not m:
        findings.err(rel, 1, "missing YAML frontmatter")
    elif m:
        has_fm = True
        start = text[:m.end()].count("\n")
        try:
            meta = yaml.safe_load(m.group(1)) or {}
            if not isinstance(meta, dict):
                raise yaml.YAMLError("frontmatter is not a mapping")
        except yaml.YAMLError as exc:
            findings.err(rel, 1, f"invalid frontmatter: {str(exc).splitlines()[0]}")
            meta = {}
    scan, open_fence, headings = scan_lines(lines, start)
    anchors: set[str] = set()
    seen: Counter = Counter()
    for _, _, title in headings:
        a = gh_anchor(title)
        anchors.add(a if seen[a] == 0 else f"{a}-{seen[a]}")
        seen[a] += 1
    return Doc(path, rel, lines, meta, has_fm, scan, open_fence, headings, anchors)


class Findings:
    def __init__(self) -> None:
        self.items: list[tuple[str, str, int, str]] = []        # (level, file, line, message)

    def err(self, rel: str, line: int, msg: str) -> None:
        self.items.append(("error", rel, line, msg))

    def warn(self, rel: str, line: int, msg: str) -> None:
        self.items.append(("warning", rel, line, msg))


# ---------------------------------------------------------------- citations

def parse_cite(token: str) -> list[tuple[str, int, int, bool]] | None:
    """`[@a p.1; @b pp.2-3]` -> [(a, 1, 1, True), (b, 2, 3, False)]; None when malformed."""
    out = []
    for part in token[1:-1].split("; "):
        m = CITE_PART.fullmatch(part)
        if not m:
            return None
        single = m.group(2) is not None
        a = int(m.group(2) or m.group(3))
        b = a if single else int(m.group(4))
        out.append((m.group(1), a, b, single))
    return out


def pages_by_chapter(sources: list) -> dict[str, set[int]]:
    out: dict[str, set[int]] = defaultdict(set)
    for s in sources:
        parsed = mf.parse_source(s)
        if parsed:
            out[parsed[0]].update(range(parsed[1], parsed[2] + 1))
    return out


def span_text(a: int, b: int) -> str:
    return f"p.{a}" if a == b else f"pp.{a}-{b}"


def squash(pages: list[int]) -> str:
    """[5, 6, 7, 9] -> `pp.5-7, p.9`."""
    runs, run = [], [pages[0]]
    for n in pages[1:]:
        if n == run[-1] + 1:
            run.append(n)
        else:
            runs.append(run)
            run = [n]
    runs.append(run)
    return ", ".join(span_text(r[0], r[-1]) for r in runs)


def words(text: str) -> list[str]:
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.findall(r"[a-z0-9']+", text.lower())


class RawText:
    """Hashes of every run of COPY_N words in a raw chapter, loaded when a page cites the chapter."""

    def __init__(self) -> None:
        self.cache: dict[str, set[int] | None] = {}

    def grams(self, chapter: str) -> set[int] | None:
        if chapter not in self.cache:
            path = mf.CHAPTERS / f"{chapter}.md"
            if not path.exists():
                self.cache[chapter] = None
            else:
                w = words(re.sub(r"^<a id=.*$", "", path.read_text(encoding="utf-8"), flags=re.MULTILINE))
                self.cache[chapter] = {hash(" ".join(w[i:i + COPY_N])) for i in range(len(w) - COPY_N + 1)}
        return self.cache[chapter]


# ---------------------------------------------------------------- the repository

class Repo:
    def __init__(self, root: Path) -> None:
        self.root = root
        use_root(root)
        self.toc = mf.load_toc()
        self.toc_raw = yaml.safe_load(mf.TOC.read_text())
        self.manifest = mf.load_manifest()
        self.entries: dict[str, dict] = {p["slug"]: p for p in mf.pages_of(self.manifest)}
        self.f = Findings()
        self.wiki_dir = root / "wiki"
        self.docs: dict[str, Doc] = {}
        self.extra_files: list[Path] = []
        for path in sorted(self.wiki_dir.glob("*")) if self.wiki_dir.exists() else []:
            if path.name.startswith(".") or path.is_dir():
                continue
            if path.suffix == ".md":
                self.docs[path.stem] = read_doc(path, root, self.f, frontmatter=True)
            else:
                self.extra_files.append(path)
        self.raw_anchors: dict[str, set[int] | None] = {}
        self.raw_text = RawText()

    # ------------------------------------------------------------ small lookups

    def meta(self, slug: str, key: str, default=None):
        return self.docs[slug].meta.get(key, default) if slug in self.docs else default

    def strings(self, slug: str, key: str) -> list[str]:
        """A frontmatter list of strings; [] when the field is missing or malformed."""
        v = self.meta(slug, key)
        return [x for x in v if isinstance(x, str)] if isinstance(v, list) else []

    def written(self) -> list[str]:
        return [s for s in self.docs if s in self.entries]

    def card_path(self, chapter: str) -> Path:
        return self.root / "sources" / f"{chapter}.md"

    def chapter_anchors(self, chapter: str) -> set[int] | None:
        if chapter not in self.raw_anchors:
            path = mf.CHAPTERS / f"{chapter}.md"
            self.raw_anchors[chapter] = (
                {int(n) for n in mf.ANCHOR.findall(path.read_text(encoding="utf-8"))} if path.exists() else None)
        return self.raw_anchors[chapter]

    # ------------------------------------------------------------ lint: one page

    def lint_page(self, d: Doc) -> None:
        rel, f = d.rel, self.f
        e = self.entries.get(d.slug)
        m = d.meta
        stub = m.get("status") == "stub"
        typ = m.get("type")

        if e is None:
            f.err(rel, 1, "not a page of meta/manifest.yaml; add it to the manifest first, or delete the file")
        if not mf.SLUG.match(d.slug):
            f.err(rel, 1, "file name must be a lowercase kebab-case slug")
        self.check_meta(d, e)

        n = len(d.lines) - (1 if d.lines[-1] == "" else 0)
        if n > MAX_LINES:
            f.err(rel, MAX_LINES + 1, f"{n} lines, limit {MAX_LINES}: move depth to an api page or propose a split in backlog.md")
        if d.open_fence:
            f.err(rel, d.open_fence, "code fence is never closed")
        comments = [ln.no for ln in d.scan if ln.kind in ("comment", "prose") and "<!--" in ln.text]
        if comments:
            more = f" (and {len(comments) - 1} more)" if len(comments) > 1 else ""
            f.err(rel, comments[0], f"template comment left in{more}; delete the `<!-- -->` guidance")

        self.check_structure(d, typ, stub)
        used = self.check_citations(d, e)
        self.check_claims(d, stub)
        self.check_since(d)
        self.check_copy(d, used)
        self.check_links(d, e, stub)

    def check_meta(self, d: Doc, e: dict | None) -> None:
        rel, f, m = d.rel, self.f, d.meta
        if not d.has_frontmatter:
            return
        for k in REQUIRED_KEYS:
            if k not in m:
                f.err(rel, 1, f"missing frontmatter field `{k}`")
        for k in m:
            if k not in REQUIRED_KEYS + OPTIONAL_KEYS:
                hint = ": links live in the body, under ## Related" if k == "related" else ""
                f.err(rel, 1, f"unknown frontmatter field `{k}`{hint}")

        def check_list(key: str, allowed: tuple | list | None = None) -> list | None:
            v = m.get(key)
            if key not in m:
                return None
            if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
                f.err(rel, 1, f"`{key}` must be a list of strings")
                return None
            if len(set(v)) != len(v):
                f.err(rel, 1, f"`{key}` repeats a value")
            for x in v:
                if allowed is not None and x not in allowed:
                    f.err(rel, 1, f"`{key}` has unknown value `{x}` (allowed: {', '.join(allowed)})")
            return v

        lists = {"aliases": check_list("aliases"), "domains": check_list("domains", mf.DOMAINS),
                 "frameworks": check_list("frameworks", mf.FRAMEWORKS),
                 "platforms": check_list("platforms", mf.PLATFORMS), "sources": check_list("sources")}
        if lists["domains"] == []:
            f.err(rel, 1, "`domains` is empty")
        if lists["platforms"] == []:
            f.err(rel, 1, "`platforms` is empty")
        for s in lists["sources"] or []:
            if not mf.parse_source(s):
                f.err(rel, 1, f"source `{s}` is not `<chapter-id> p.N` or `<chapter-id> pp.N-M`")

        typ = m.get("type")
        if "type" in m and typ not in mf.TYPES:
            f.err(rel, 1, f"`type` is `{typ}`; use one of {', '.join(mf.TYPES)}")
        title = m.get("title")
        if "title" in m and not (isinstance(title, str) and title.strip()):
            f.err(rel, 1, "`title` must be a non-empty string")
        summary = m.get("summary")
        if "summary" in m:
            if not (isinstance(summary, str) and summary.strip()):
                f.err(rel, 1, "`summary` must be a non-empty string")
            elif len(summary) > mf.SUMMARY_MAX:
                f.err(rel, 1, f"`summary` has {len(summary)} characters, limit {mf.SUMMARY_MAX}")
            elif re.match(r"(?i)(this|the) (page|note|article)\b", summary):
                f.warn(rel, 1, "`summary` describes the page; state the rule or the answer instead")
        if m.get("status") not in STATUSES and "status" in m:
            f.err(rel, 1, f"`status` is `{m.get('status')}`; use one of {', '.join(STATUSES)}")
        today = dt.date.today()
        for key in ("last_reviewed", "currency_checked"):
            if key in m:
                v = m[key]
                if not isinstance(v, dt.date) or isinstance(v, dt.datetime):
                    f.err(rel, 1, f"`{key}` must be a date (YYYY-MM-DD)")
                elif v > today:
                    f.warn(rel, 1, f"`{key}` is in the future")
        cur = m.get("currency")
        if "currency" in m and cur not in CURRENCIES:
            f.err(rel, 1, f"`currency` is `{cur}`; use one of {', '.join(CURRENCIES)}")
        elif cur in CURRENCIES:
            has_since = SINCE in [t for _, t in d.h2]
            if cur != "unchecked" and "currency_checked" not in m:
                f.err(rel, 1, f"`currency: {cur}` needs `currency_checked: YYYY-MM-DD`")
            if cur == "unchecked" and "currency_checked" in m:
                f.warn(rel, 1, "`currency_checked` is set but `currency` is still `unchecked`")
            if cur in ("updated", "superseded") and not has_since:
                f.err(rel, 1, f"`currency: {cur}` needs a `## {SINCE}` section")
            if cur in ("unchecked", "current") and has_since:
                f.warn(rel, 1, f"`## {SINCE}` on a page whose currency is `{cur}`; set `updated` or `superseded` after a check")
            if cur == "superseded":
                first_h2 = d.h2[0][0] if d.h2 else 10 ** 9
                if not any(ln.text.lstrip().startswith("> **Superseded.**") for ln, _ in d.prose() if ln.no < first_h2):
                    f.err(rel, 1, "`currency: superseded` needs the callout `> **Superseded.** … See [Since the book](#since-the-book).` under the title")

        if e is None:
            return
        for key in ("type", "title"):
            if key in m and m[key] != e[key]:
                f.err(rel, 1, f"`{key}` is `{m[key]}`, the manifest says `{e[key]}`")
        for key, vals in lists.items():
            if vals is None:
                continue
            want = [str(x) for x in e[key]]
            if set(vals) != set(want):
                missing, extra = sorted(set(want) - set(vals)), sorted(set(vals) - set(want))
                detail = "; ".join(x for x in (f"missing {', '.join(missing)}" if missing else "",
                                               f"extra {', '.join(extra)}" if extra else "") if x)
                f.err(rel, 1, f"`{key}` differs from the manifest ({detail}); change the manifest first")

    def check_structure(self, d: Doc, typ: str | None, stub: bool) -> None:
        rel, f = d.rel, self.f
        title = d.meta.get("title")
        h1 = [(no, t) for no, level, t in d.headings if level == 1]
        if len(h1) != 1:
            f.err(rel, h1[1][0] if len(h1) > 1 else 1, f"a page has exactly one `# Title` heading, found {len(h1)}")
        elif isinstance(title, str) and h1[0][1].replace("`", "") != title.replace("`", ""):
            f.err(rel, h1[0][0], f"`# {h1[0][1]}` must repeat the title `{title}`")
        elif d.headings and d.headings[0][1] != 1:
            f.err(rel, d.headings[0][0], "the `# Title` heading must come first")
        if not isinstance(typ, str) or typ not in SECTIONS:
            return
        spec = SECTIONS[typ]
        order = [name for name, _ in spec]
        names = [t for _, t in d.h2]
        seen: set[str] = set()
        last = -1.0
        for no, name in d.h2:
            if name != SINCE and name not in order:
                f.err(rel, no, f"`## {name}` is not a section of a {typ} page (use {', '.join(order)}, "
                               f"and `## {SINCE}` before `## Related`)")
            elif name in seen:
                f.err(rel, no, f"`## {name}` appears twice")
            else:
                seen.add(name)
                idx = order.index("Related") - 0.5 if name == SINCE else float(order.index(name))
                if idx < last:
                    f.err(rel, no, f"`## {name}` is out of order; a {typ} page runs {' → '.join(order)}")
                last = max(last, idx)
        if "Related" in names and names[-1] != "Related":
            f.err(rel, d.h2[-1][0], "`## Related` must be the last section")
        if not stub:
            for name, required in spec:
                if required and name not in names:
                    f.err(rel, 1, f"missing section `## {name}`")
        for i, (no, name) in enumerate(d.h2):
            end = d.h2[i + 1][0] if i + 1 < len(d.h2) else 10 ** 9
            body = [ln for ln in d.scan if no < ln.no < end and ln.kind != "comment"
                    and ln.text.strip() and not (ln.kind == "prose" and HEADING.match(ln.text))]
            if not body and not stub:
                f.warn(rel, no, f"`## {name}` is empty; delete the section")

    # ------------------------------------------------------------ citations

    def check_citations(self, d: Doc, e: dict | None) -> set[tuple[str, int, int]]:
        """Returns the cited (chapter, first page, last page) triples."""
        rel, f = d.rel, self.f
        declared = d.meta.get("sources")
        allowed = pages_by_chapter(declared) if isinstance(declared, list) else None
        cited: set[tuple[str, int, int]] = set()
        total = 0
        for ln in d.scan:
            if ln.kind == "prose":
                text = CODE_SPAN.sub("", COMMENT.sub("", ln.text))
            elif ln.kind == "code":
                text = ln.text
            else:
                continue
            for token in CITE_LIKE.findall(text):
                total += 1
                parsed = parse_cite(token)
                if parsed is None:
                    f.err(rel, ln.no, f"malformed citation `{token}`; write `[@chapter-id p.N]` or `[@chapter-id pp.N-M]`")
                    continue
                for ch, a, b, single in parsed:
                    where = f"`{token}`"
                    if ch not in self.toc:
                        f.err(rel, ln.no, f"{where}: unknown chapter id `{ch}`")
                        continue
                    lo, hi = self.toc[ch]["pages"]
                    if a > b:
                        f.err(rel, ln.no, f"{where}: range runs backwards")
                    elif not single and a == b:
                        f.err(rel, ln.no, f"{where}: write a single page as `p.{a}`")
                    elif a < lo or b > hi:
                        f.err(rel, ln.no, f"{where}: pages leave the chapter (`{ch}` is pp.{lo}-{hi})")
                    else:
                        cited.add((ch, a, b))
                        if allowed is not None:
                            outside = [p for p in range(a, b + 1) if p not in allowed.get(ch, set())]
                            if outside:
                                f.err(rel, ln.no, f"{where}: {squash(outside)} is not in the page's `sources`; "
                                                  f"widen the range in the manifest and the page, or drop the claim")
        if not total and d.meta.get("status") != "stub" and d.has_frontmatter:
            f.err(rel, 1, "the page cites nothing; every claim needs a `[@chapter-id p.N]` citation")
        if allowed is not None and total and d.meta.get("status") != "stub":
            for s in declared:
                parsed = mf.parse_source(s)
                if parsed and not any(ch == parsed[0] and a <= parsed[2] and b >= parsed[1] for ch, a, b in cited):
                    f.warn(rel, 1, f"source `{s}` is cited nowhere on the page; cite it or narrow `sources` in the manifest")
        return cited

    def check_claims(self, d: Doc, stub: bool) -> None:
        """Items of the claim sections and rows of the Symbols and Usage tables need a citation, or a
        `> Source:` scope line under their heading."""
        if stub or not d.has_frontmatter:
            return
        items = claim_items(d)
        bad = [it for it in items if not it["scoped"] and not CITE_LIKE.search(it["text"])
               and ((it["kind"] == "item" and it["sec"] in CLAIM_SECTIONS)
                    or (it["kind"] == "row" and it["sec"] in TABLE_SECTIONS))]
        if bad:
            lines = ", ".join(str(b["no"]) for b in bad[:5]) + (f" (+{len(bad) - 5} more)" if len(bad) > 5 else "")
            snippet = re.sub(r"\s+", " ", bad[0]["text"]).strip()[:60]
            self.f.warn(d.rel, bad[0]["no"], f"{len(bad)} item(s) without a citation, at line {lines}; first: \"{snippet}\"")

    def check_since(self, d: Doc) -> None:
        for it in claim_items(d, sections={SINCE}):
            if it["kind"] == "item" and not (SINCE_ITEM_DATE.search(it["text"]) and "](http" in it["text"]):
                self.f.err(d.rel, it["no"], f"`## {SINCE}` bullets need an Apple source link and `checked YYYY-MM-DD`: "
                                            f"`- **iOS 26:** … ([Apple: page](https://…), checked 2026-01-31)`")

    def check_copy(self, d: Doc, cited: set[tuple[str, int, int]]) -> None:
        """Rule 4: paraphrase. Flags long runs of words that also stand in a cited chapter."""
        declared = d.meta.get("sources")
        chapters = {c for c, _, _ in cited}
        chapters |= {parsed[0] for s in (declared if isinstance(declared, list) else []) if (parsed := mf.parse_source(s))}
        grams = [g for c in sorted(chapters) if (g := self.raw_text.grams(c)) is not None]
        if not grams:
            return
        toks: list[str] = []
        at: list[int] = []
        for ln, text in d.prose():
            text = QUOTED.sub(" ", CITE_LIKE.sub(" ", text))
            for w in words(text):
                toks.append(w)
                at.append(ln.no)
        covered = [False] * len(toks)
        for i in range(len(toks) - COPY_N + 1):
            h = hash(" ".join(toks[i:i + COPY_N]))
            if any(h in g for g in grams):
                for j in range(i, i + COPY_N):
                    covered[j] = True
        i = 0
        while i < len(toks):
            if not covered[i]:
                i += 1
                continue
            j = i
            while j < len(toks) and covered[j]:
                j += 1
            n = j - i
            if n >= COPY_WARN:
                msg = (f"{n} words in a row are copied from the cited chapters; paraphrase, "
                       f"or quote one sentence in quotation marks")
                (self.f.err if n >= COPY_ERR else self.f.warn)(d.rel, at[i], msg)
            i = j

    # ------------------------------------------------------------ links

    def check_links(self, d: Doc, e: dict | None, stub: bool, page: bool = True) -> None:
        """Links of a wiki page; with `page=False` (index.md, overview.md, backlog.md) only the targets are checked."""
        rel, f = d.rel, self.f
        unwritten: dict[str, int] = {}
        related_links = 0
        for ln, text in d.prose():
            for target in LINK.findall(text):
                if SCHEME.match(target):
                    if page and ln.sec != SINCE and target.startswith("http"):
                        f.warn(rel, ln.no, f"external link `{target}` outside `## {SINCE}`; sources outside the book belong there, dated")
                    continue
                if ln.sec == "Related":
                    related_links += 1
                self.check_target(d, ln.no, target, unwritten)
        if unwritten:
            names = ", ".join(sorted(unwritten))
            f.warn(rel, min(unwritten.values()), f"links to {len(unwritten)} planned page(s) not written yet: {names}")
        if page and "Related" in [t for _, t in d.h2] and not related_links and not stub:
            f.warn(rel, 1, "`## Related` has no links")
        if e is not None and not stub:
            for slug in e["links"]:
                if slug not in d.linked:
                    f.err(rel, 1, f"the manifest plans a link to `{slug}`; add `[…]({slug}.md)`, usually under ## Related")

    def check_target(self, d: Doc, no: int, target: str, unwritten: dict[str, int]) -> None:
        f = self.f
        path_part, _, anchor = target.partition("#")
        if not path_part:
            if anchor and anchor not in d.anchors:
                f.err(d.rel, no, f"broken anchor `#{anchor}`: no such heading on this page")
            return
        dest = (d.path.parent / unquote(path_part)).resolve()
        try:
            rel = dest.relative_to(self.root)
        except ValueError:
            f.err(d.rel, no, f"link `{target}` leaves the repository")
            return
        parts = rel.parts
        if len(parts) == 2 and parts[0] == "wiki" and dest.suffix == ".md":
            slug = dest.stem
            if slug in self.docs:
                d.linked.add(slug)
                if anchor and anchor not in self.docs[slug].anchors:
                    f.err(d.rel, no, f"broken anchor `#{anchor}`: `{slug}` has no such heading")
            elif slug in self.entries:
                d.linked.add(slug)
                unwritten.setdefault(slug, no)
            else:
                f.err(d.rel, no, f"broken link `{target}`: `{slug}` is not a page in the manifest")
        elif len(parts) == 3 and parts[:2] == ("raw", "chapters") and dest.suffix == ".md":
            ch = dest.stem
            if ch not in self.toc:
                f.err(d.rel, no, f"broken link `{target}`: unknown chapter `{ch}`")
            elif anchor:
                m = re.fullmatch(r"p(\d+)", anchor)
                lo, hi = self.toc[ch]["pages"]
                if not m or not lo <= int(m.group(1)) <= hi:
                    f.err(d.rel, no, f"broken anchor `#{anchor}`: `{ch}` is pp.{lo}-{hi}")
                else:
                    pages = self.chapter_anchors(ch)
                    if pages is not None and int(m.group(1)) not in pages:
                        f.err(d.rel, no, f"broken anchor `#{anchor}`: no such page anchor in raw/chapters/{ch}.md")
        elif not dest.exists():
            f.err(d.rel, no, f"broken link `{target}`: file does not exist")

    # ------------------------------------------------------------ lint: the whole wiki

    def required_hub_pages(self, slug: str) -> set[str]:
        """The pages a hub must list: its domain's, or for a platform hub the pages for that platform only."""
        e = self.entries[slug]
        if e["platforms"] == ["ipad"]:
            pool = [p for p in self.entries.values() if p["platforms"] == ["ipad"]]
        elif len(e["domains"]) == 1:
            pool = [p for p in self.entries.values() if e["domains"][0] in p["domains"]]
        else:
            return set()
        return {p["slug"] for p in pool if p["type"] != "hub"}

    def lint(self, complete: bool, only: set[str] | None) -> int:
        f = self.f
        rep = mf.check(self.manifest, self.toc)
        for msg in rep.errors:
            f.err("meta/manifest.yaml", 0, msg)
        for msg in rep.warnings:
            f.warn("meta/manifest.yaml", 0, msg)

        for path in self.extra_files:
            f.warn(path.relative_to(self.root).as_posix(), 0, "not a markdown page; wiki/ holds pages only")
        for slug, d in self.docs.items():
            self.lint_page(d)
        for name in NAVIGATION_FILES:
            if (self.root / name).exists():
                nav = read_doc(self.root / name, self.root, f, frontmatter=False)
                self.check_links(nav, None, True, page=False)

        # hubs list every page of their domain
        for slug, d in self.docs.items():
            if d.meta.get("type") == "hub" and slug in self.entries and d.meta.get("status") != "stub":
                missing = sorted(self.required_hub_pages(slug) - d.linked)
                if missing:
                    shown = ", ".join(missing[:12]) + (f" (+{len(missing) - 12} more)" if len(missing) > 12 else "")
                    f.err(d.rel, 1, f"the hub misses {len(missing)} page(s) of its domain: {shown}")

        # orphans: pages that no other written page links to (hubs are entry points: SKILL.md routes to them)
        inbound: dict[str, set[str]] = defaultdict(set)
        for slug, d in self.docs.items():
            for target in d.linked:
                if target != slug:
                    inbound[target].add(slug)
        for slug in self.written():
            if not inbound[slug] and self.entries[slug]["type"] != "hub":
                f.warn(self.docs[slug].rel, 0, "orphan: no other page links here")

        # manifest pages that do not exist yet
        missing = [s for s in self.entries if s not in self.docs]
        if complete:
            for s in missing:
                f.err(f"wiki/{s}.md", 0, "manifest page is not written")
        elif missing:
            f.warn("meta/manifest.yaml", 0, f"{len(missing)} of {len(self.entries)} manifest pages are not written yet "
                                            f"(`lint --complete` makes each one an error)")

        # generated content out of date
        stale = self.build(write=False)
        if stale:
            f.warn("", 0, f"generated content is out of date in {len(stale)} file(s): run `uv run tools/wiki.py build`")

        return self.report(only)

    def report(self, only: set[str] | None) -> int:
        items = self.f.items
        if only is not None:
            files = {f"wiki/{s}.md" for s in only}
            items = [it for it in items if it[1] in files]
        key = lambda it: (it[1], it[2])
        errors = sorted((it for it in items if it[0] == "error"), key=key)
        warnings = sorted((it for it in items if it[0] == "warning"), key=key)
        for level, rel, line, msg in warnings + errors:
            where = rel + (f":{line}" if rel and line else "")
            print(f"{level}: {where + ': ' if where else ''}{msg}")
        print(f"{len(errors)} errors, {len(warnings)} warnings")
        return 1 if errors else 0

    # ------------------------------------------------------------ build

    def build(self, write: bool = True) -> list[str]:
        """Regenerate every generated block. Returns the files that changed (or would change)."""
        changed: list[str] = []

        def put(path: Path, text: str) -> None:
            old = path.read_text(encoding="utf-8") if path.exists() else None
            if old != text:
                changed.append(path.relative_to(self.root).as_posix())
                if write:
                    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
                    tmp.write_text(text, encoding="utf-8")
                    os.replace(tmp, path)

        def block(path: Path, name: str, content: str, heading: str, default: str = "") -> None:
            text = path.read_text(encoding="utf-8") if path.exists() else default
            put(path, upsert_block(text, name, content, heading))

        for book in self.toc_raw["books"]:
            for ch in book["chapters"]:
                path = self.card_path(ch["id"])
                if path.exists():
                    block(path, "derived", self.render_derived(ch["id"]), "## Derived pages")
        block(self.root / "index.md", "index", self.render_index(), "## Catalog", default="# Index\n")
        block(self.root / "backlog.md", "backlog", self.render_backlog(), "## Gaps", default="# Backlog\n")
        return changed

    def page_line(self, slug: str, base: str, summary: bool = True) -> str:
        d = self.docs[slug]
        title = str(d.meta.get("title") or slug).replace("[", "\\[").replace("]", "\\]")
        flags = []
        if d.meta.get("status") == "stub":
            flags.append("stub")
        if d.meta.get("currency") in ("updated", "superseded"):
            flags.append(str(d.meta["currency"]))
        tail = f" ({', '.join(flags)})" if flags else ""
        text = " ".join(str(d.meta.get("summary") or "").split())
        return f"- [{title}]({base}{slug}.md){tail}" + (f": {text}" if summary and text else "")

    def type_rank(self, slug: str) -> int:
        t = self.meta(slug, "type")
        return mf.TYPES.index(t) if t in mf.TYPES else len(mf.TYPES)

    def sort_key(self, slug: str) -> tuple:
        return self.type_rank(slug), str(self.meta(slug, "title") or slug).lower()

    def render_index(self) -> str:
        slugs = list(self.docs)
        out = [f"{len(slugs)} of {len(self.entries)} planned pages are written.", "", "## Pages by domain", ""]
        if not slugs:
            out += ["_No pages yet._", ""]
        for dom in [*mf.DOMAINS, None]:
            known = {s: [x for x in self.strings(s, "domains") if x in mf.DOMAINS] for s in slugs}
            members = [s for s in slugs if (dom in known[s] if dom else not known[s])]
            if not members:
                continue
            out += [f"### {DOMAIN_HEADINGS[dom] if dom else 'Without a domain'}", ""]
            for rank in range(len(mf.TYPES) + 1):
                group = sorted((s for s in members if self.type_rank(s) == rank), key=self.sort_key)
                if group:
                    out += [f"#### {TYPE_HEADINGS[mf.TYPES[rank]] if rank < len(mf.TYPES) else 'Other'}", ""]
                    out += [self.page_line(s, "wiki/") for s in group] + [""]
        out += ["## Source cards", "", "One card per chapter, with its summary, takeaways and section map.", ""]
        for book in self.toc_raw["books"]:
            cards = [c for c in book["chapters"] if self.card_path(c["id"]).exists()]
            if not cards:
                continue
            lo, hi = book["pages"]
            out += [f"### {book['title']} · {span_text(lo, hi)}", ""]
            out += [f"- [{c['id']}](sources/{c['id']}.md): {c['title']} · {span_text(*c['pages'])}" for c in cards] + [""]
        return "\n".join(out).rstrip("\n")

    def render_derived(self, chapter: str) -> str:
        rows = []
        for slug in self.docs:
            declared = self.meta(slug, "sources")
            ranges = sorted({(p[1], p[2]) for s in (declared if isinstance(declared, list) else [])
                             if (p := mf.parse_source(s)) and p[0] == chapter})
            if ranges:
                rows.append((self.sort_key(slug), slug, ranges))
        if not rows:
            return "_No wiki page cites this chapter yet._"
        lines = []
        for _, slug, ranges in sorted(rows):
            line = self.page_line(slug, "../wiki/", summary=False)
            lines.append(f"{line} · {self.meta(slug, 'type')} · {', '.join(span_text(a, b) for a, b in ranges)}")
        return "\n".join(lines)

    def render_backlog(self) -> str:
        written = self.written()
        status = Counter(str(self.meta(s, "status")) for s in written)
        currency = Counter(str(self.meta(s, "currency")) for s in written)
        summary = (f"_{len(written)} of {len(self.entries)} planned pages written: "
                   f"{status['draft']} draft, {status['stub']} stub, {status['reviewed']} reviewed._")
        out = [summary, ""]

        out += ["### Pages not written yet", ""]
        rows = []
        for cl in self.manifest["clusters"]:
            slugs = [p["slug"] for p in cl["pages"]]
            n = sum(1 for s in slugs if s in self.docs)
            if n < len(slugs):
                rows.append(f"| `{cl['id']}` | {n} | {len(slugs)} |")
        out += ["| Cluster | Written | Planned |", "|---|---|---|", *rows] if rows else ["_Every planned page exists._"]

        out += ["", "### Stub pages", ""]
        stubs = sorted(s for s in written if self.meta(s, "status") == "stub")
        out += [self.page_line(s, "wiki/", summary=False) for s in stubs] or ["_None._"]

        out += ["", "### Currency", ""]
        out += [" · ".join(f"{c} {currency[c]}" for c in CURRENCIES) if written else "_No pages yet._"]
        return "\n".join(out)


def claim_items(d: Doc, sections: set[str] | None = None) -> list[dict]:
    """Top-level list items (and Symbols/Usage table rows) with their text, whether a `> Source:` scope
    line covers them, and their section. `sections` limits the result to those sections."""
    out: list[dict] = []
    scopes: set[int] = set()
    level = 1
    cur: dict | None = None
    table = 0

    def flush() -> None:
        nonlocal cur
        if cur is not None:
            out.append(cur)
            cur = None

    for ln in d.scan:
        if ln.kind == "comment":
            continue
        if ln.kind in ("code", "fence"):
            if cur is not None:
                cur["text"] += "\n" + ln.text
            continue
        s = ln.text
        h = HEADING.match(s)
        if h:
            flush()
            table = 0
            level = len(h.group(1))
            scopes = {x for x in scopes if x < level}
            continue
        if SCOPE.match(s):
            flush()
            if CITE_LIKE.search(s):
                scopes.add(level)
            continue
        if ln.sec in TABLE_SECTIONS and s.lstrip().startswith("|"):
            flush()
            table += 1
            if table > 2:
                out.append({"kind": "row", "sec": ln.sec, "no": ln.no, "text": s, "scoped": bool(scopes)})
            continue
        table = 0
        expanded = s.expandtabs(4)
        indent = len(expanded) - len(expanded.lstrip())
        is_item = bool(ITEM.match(s))
        if is_item and indent < 2:
            flush()
            cur = {"kind": "item", "sec": ln.sec, "no": ln.no, "text": s, "scoped": bool(scopes)}
        elif cur is not None and (not s.strip() or s[:1].isspace() or is_item):
            cur["text"] += "\n" + s
        else:
            flush()
    flush()
    return [it for it in out if sections is None or it["sec"] in sections]


def upsert_block(text: str, name: str, content: str, heading: str) -> str:
    start, end = f"<!-- generated:{name} -->", f"<!-- /generated:{name} -->"
    block = f"{start}\n{content}\n{end}"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if pattern.search(text):
        return pattern.sub(lambda _: block, text, count=1)
    return f"{text.rstrip()}\n\n{heading}\n\n{block}\n"


# ---------------------------------------------------------------- command line

def cmd_build(repo: Repo, _: argparse.Namespace) -> int:
    changed = repo.build()
    if not changed:
        print("build: everything up to date")
    elif len(changed) <= 6:
        print("\n".join(f"updated {p}" for p in changed))
    else:
        cards = [p for p in changed if p.startswith("sources/")]
        rest = [p for p in changed if not p.startswith("sources/")]
        print("\n".join(f"updated {p}" for p in rest) + (f"\nupdated {len(cards)} source cards" if cards else ""))
    return 0


def cmd_lint(repo: Repo, a: argparse.Namespace) -> int:
    only: set[str] | None = None
    if a.names:
        only = set()
        clusters = {cl["id"]: [p["slug"] for p in cl["pages"]] for cl in repo.manifest["clusters"]}
        for name in a.names:
            name = re.sub(r"\.md$", "", name.removeprefix("wiki/"))
            if name in clusters:
                only.update(clusters[name])
            elif name in repo.entries or name in repo.docs:
                only.add(name)
            else:
                sys.exit(f"`{name}` is neither a page nor a cluster")
    return repo.lint(a.complete, only)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=ROOT, help="repository root (default: this repository)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build", help="regenerate index.md, the cards' derived pages and the backlog gaps").set_defaults(fn=cmd_build)
    p = sub.add_parser("lint", help="check the pages against the schema, the manifest and the book")
    p.add_argument("names", nargs="*", help="report only these pages (slug or cluster id)")
    p.add_argument("--complete", action="store_true", help="every manifest page must exist")
    p.set_defaults(fn=cmd_lint)
    a = ap.parse_args()
    return a.fn(Repo(a.root.resolve()), a)


if __name__ == "__main__":
    sys.exit(main())
