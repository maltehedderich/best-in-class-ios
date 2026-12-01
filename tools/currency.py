#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""The currency pass (Phase 7): does the book's advice still hold on the current iOS release?

    uv run tools/currency.py apple PATH [--refs RE] [--full]   # an Apple documentation page as text: availability, deprecation, body
    uv run tools/currency.py find FRAMEWORK RE       # search a framework's symbols and articles: `find swiftui navigationTitle`
    uv run tools/currency.py prep [CLUSTER ...]      # write each cluster's claims and questions for a checker
    uv run tools/currency.py check [CLUSTER ...]     # validate the reports against the pages; --complete: every page checked
    uv run tools/currency.py links [SLUG ...]        # fetch every Apple link in `## Since the book`; exit 1 on a dead one
    uv run tools/currency.py deprecations [SLUG ...] # deprecated Apple symbols in the wiki's code that no bullet names
    uv run tools/currency.py rollup                  # the currency each playbook and checklist should take
    uv run tools/currency.py status                  # pages by currency, per cluster, and which reports exist
    uv run tools/currency.py merge                   # write meta/verify/currency.md and the backlog's unverified block

`apple` takes a documentation path or URL (`swiftui/view/accessibilitylabel(_:)`,
`https://developer.apple.com/design/human-interface-guidelines/tab-bars`) and prints what Apple's documentation
JSON says: the symbol's platforms with `introducedAt` and deprecation, the deprecation note, the abstract and the
body. `--refs RE` lists the page's references (child symbols, related articles) whose title or path matches, which
is how to find a modifier's path from its type's page. Responses are cached in `meta/work/currency/cache/`.

A **claim** is one of the digests' `version_sensitive` items (`<chapter-id>:V<n>`, 1-based) whose pages overlap
one of the page's `sources`. A **question** is a bullet of the backlog's "Open questions" that names the page's
slug in backticks (`Q-<hash>` of its text). A checker (rubric `meta/templates/currency.md`) gives each a verdict
and writes `meta/verify/currency/<cluster>.yaml`:

    cluster: design-navigation
    checked: 2026-12-01
    pages:
      - slug: tab-bars
        currency: updated            # current | updated | superseded, equal to the page's frontmatter
        claims:
          - id: design-bars:V1
            verdict: changed         # holds | changed | outdated | not-on-page | unverified
            note: "What Apple's documentation says now, in a sentence"
            source: https://developer.apple.com/design/human-interface-guidelines/tab-bars
        questions:
          - id: Q-1a2b3c
            verdict: answered        # answered | undocumented | not-currency
            note: "…"
            source: https://developer.apple.com/…
        extra: 2                     # optional: `## Since the book` bullets that answer no listed claim or question

Playbooks and checklists own no book content: `rollup` derives their currency from the topic, api and tool pages
their body links, outside `## Related` (the worst of them: superseded > updated > current; unchecked while any is unchecked).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf  # noqa: E402
import wiki as wk  # noqa: E402

ROOT = mf.ROOT
WORK = ROOT / "meta/work/currency"
CACHE = WORK / "cache"
REPORTS = ROOT / "meta/verify/currency"
FACTS = REPORTS / "facts.md"
MERGED = ROOT / "meta/verify/currency.md"
BACKLOG = ROOT / "backlog.md"
RUBRIC = "meta/templates/currency.md"

CLAIM_VERDICTS = ("holds", "changed", "outdated", "not-on-page", "unverified")
QUESTION_VERDICTS = ("answered", "undocumented", "not-currency")
CURRENCIES = ("current", "updated", "superseded")
RANK = {"current": 0, "updated": 1, "superseded": 2}
NEEDS_SOURCE = {"holds", "changed", "outdated", "answered"}
CONTENT_TYPES = ("topic", "api", "tool")
APPLE_HOSTS = ("developer.apple.com", "support.apple.com", "www.apple.com", "apple.com", "help.apple.com")
SINCE_LINK = re.compile(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)")   # URLs may hold balanced parens: `accessibility(label:)`
CHECKED = re.compile(r"checked (\d{4}-\d{2}-\d{2})")
UA = "Mozilla/5.0 (compatible; wiki-currency-check)"


def use_root(root: Path) -> None:
    """Point this tool (and tools/wiki.py, tools/manifest.py) at another repository root: the tests use a fixture."""
    global ROOT, WORK, CACHE, REPORTS, FACTS, MERGED, BACKLOG
    wk.use_root(root)
    ROOT, WORK, REPORTS = root, root / "meta/work/currency", root / "meta/verify/currency"
    CACHE, FACTS, MERGED, BACKLOG = WORK / "cache", REPORTS / "facts.md", root / "meta/verify/currency.md", root / "backlog.md"


# ---------------------------------------------------------------- Apple documentation

def doc_path(arg: str) -> str:
    """`https://developer.apple.com/documentation/swiftui/view` or `swiftui/view` -> `documentation/swiftui/view`."""
    p = urllib.parse.urlparse(arg)
    path = (p.path if p.scheme else arg).strip("/")
    if path.endswith(".json"):
        path = path[:-5]
    if path.startswith("tutorials/data/"):
        path = path[len("tutorials/data/"):]
    if not path.startswith(("documentation/", "design/")):
        path = "documentation/" + path
    return path


def fetch(url: str, binary_ok: bool = False) -> tuple[int, bytes]:
    CACHE.mkdir(parents=True, exist_ok=True)
    key = CACHE / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".cache")
    if key.exists():
        code, _, body = key.read_bytes().partition(b"\n")
        return int(code), body
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                code, body = r.status, r.read()
                final = urllib.parse.urlparse(r.geturl()).path.rstrip("/")
                if final != urllib.parse.urlparse(url).path.rstrip("/"):
                    code = 302          # a moved or unknown page redirects (WWDC: to the video index)
            break
        except urllib.error.HTTPError as e:
            code, body = e.code, b""
            break
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == 2:
                return 0, str(e).encode()
            time.sleep(2)
    if code in (200, 302, 404):
        key.write_bytes(f"{code}\n".encode() + body)
    return code, body


def doc_json(path: str) -> tuple[int, dict | None]:
    code, body = fetch(f"https://developer.apple.com/tutorials/data/{path}.json")
    if code != 200:
        return code, None
    try:
        return code, json.loads(body)
    except json.JSONDecodeError:
        return 0, None


class Render:
    """Apple's documentation JSON (DocC render nodes) as plain text."""

    def __init__(self, d: dict) -> None:
        self.refs = d.get("references", {})

    def inline(self, items: list) -> str:
        out = []
        for it in items or []:
            t = it.get("type")
            if t == "text":
                out.append(it.get("text", ""))
            elif t == "codeVoice":
                out.append(f"`{it.get('code', '')}`")
            elif t in ("emphasis", "strong", "newTerm", "inlineHead", "subscript", "superscript", "strikethrough"):
                out.append(self.inline(it.get("inlineContent", [])))
            elif t == "reference":
                r = self.refs.get(it.get("identifier"), {})
                out.append(f"`{r.get('title', it.get('identifier', ''))}`" if r.get("kind") == "symbol"
                           else r.get("title", ""))
            elif t == "link":
                out.append(f"{it.get('title', '')} <{it.get('destination', '')}>")
            elif t == "image":
                pass
        return "".join(out)

    def blocks(self, items: list, indent: str = "") -> list[str]:
        out: list[str] = []
        for b in items or []:
            t = b.get("type")
            if t == "heading":
                out += ["", f"{indent}{'#' * (b.get('level', 2) + 1)} {b.get('text', '')}"]
            elif t == "paragraph":
                out.append(indent + self.inline(b.get("inlineContent", [])))
            elif t in ("unorderedList", "orderedList"):
                for i, item in enumerate(b.get("items", []), 1):
                    lines = self.blocks(item.get("content", []), indent + "  ")
                    mark = "-" if t == "unorderedList" else f"{i}."
                    if lines:
                        lines[0] = f"{indent}{mark} {lines[0].lstrip()}"
                    out += lines
            elif t == "aside":
                body = " ".join(x.strip() for x in self.blocks(b.get("content", [])))
                out.append(f"{indent}> {b.get('name') or b.get('style', 'Note')}: {body}")
            elif t == "codeListing":
                out += [f"{indent}```"] + [indent + ln for ln in b.get("code", [])] + [f"{indent}```"]
            elif t == "table":
                for row in b.get("rows", []):
                    out.append(indent + " | ".join(" ".join(self.blocks(c)).strip() for c in row))
            elif t == "row":
                for col in b.get("columns", []):
                    out += self.blocks(col.get("content", []), indent)
            elif t == "tabNavigator":
                for tab in b.get("tabs", []):
                    out.append(f"{indent}[{tab.get('title', '')}]")
                    out += self.blocks(tab.get("content", []), indent)
            elif t == "termList":
                for it in b.get("items", []):
                    term = self.inline(it.get("term", {}).get("inlineContent", []))
                    out.append(f"{indent}- {term}: " + " ".join(x.strip() for x in self.blocks(it.get("definition", {}).get("content", []))))
            elif t == "links":
                for ident in b.get("items", []):
                    out.append(f"{indent}- {self.refs.get(ident, {}).get('title', ident)}")
            elif t == "small":
                out.append(indent + self.inline(b.get("inlineContent", [])))
        return out


def cmd_video(url: str) -> int:
    code, body = fetch(url)
    html = body.decode("utf-8", "replace")
    if code != 200:
        print(f"{url}: HTTP {code} (an unknown session redirects to the video index)")
        return 1
    title = re.search(r"<title>([^<]*)", html)
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    print(f"# {title.group(1).strip() if title else '?'}\n{url}\n")
    print(desc.group(1) if desc else "")
    return 0


def cmd_find(a: argparse.Namespace) -> int:
    """Search a framework's navigator index (every symbol and article Apple documents) by title or path."""
    code, body = fetch(f"https://developer.apple.com/tutorials/data/index/{a.framework.lower()}")
    if code != 200:
        print(f"no index for `{a.framework}` (HTTP {code}); use the framework's documentation path: swiftui, uikit, appintents …")
        return 1
    rx = re.compile(a.regex, re.I)
    seen, n = set(), 0

    def walk(nodes):
        for c in nodes or []:
            yield c
            yield from walk(c.get("children"))
    for c in walk(json.loads(body)["interfaceLanguages"].get("swift", [])):
        path, title = c.get("path", ""), c.get("title", "")
        if path and path not in seen and (rx.search(title) or rx.search(path.rsplit("/", 1)[-1])):
            seen.add(path)
            n += 1
            if n <= a.limit:
                dep = "  (deprecated on some platform; check iOS with `apple`)" if c.get("deprecated") else ""
                print(f"{title}  [{c.get('type', '')}]{dep}\n    https://developer.apple.com{path}")
    if n > a.limit:
        print(f"… {n - a.limit} more; narrow the regex or raise --limit")
    return 0 if n else 1


def cmd_apple(a: argparse.Namespace) -> int:
    if "/videos/play/" in a.path:
        return cmd_video(a.path if a.path.startswith("http") else "https://developer.apple.com/" + a.path.lstrip("/"))
    path = doc_path(a.path)
    code, d = doc_json(path)
    url = f"https://developer.apple.com/{path}"
    if d is None:
        print(f"{url}: HTTP {code}. Search with `bx context \"site:developer.apple.com <term>\"`, or list a parent's "
              f"children with `apple <parent> --refs <term>`.")
        return 1
    r = Render(d)
    md = d.get("metadata", {})
    if a.refs:
        rx = re.compile(a.refs, re.I)
        for ref in d.get("references", {}).values():
            title, u = ref.get("title", ""), ref.get("url", "")
            if u and (rx.search(title) or rx.search(u)):
                dep = " (deprecated on some platform; check iOS with `apple`)" if ref.get("deprecated") else ""
                print(f"{title}{dep}\n    https://developer.apple.com{u}" if u.startswith("/") else f"{title}\n    {u}")
        return 0
    print(f"# {md.get('title', '')}  [{md.get('roleHeading') or md.get('role', '')}]")
    print(url)
    cm = md.get("customMetadata") or {}
    if cm.get("alert-date"):
        print(f"updated {cm['alert-date']}: {cm.get('alert-text', '')}")
    plats = [p for p in md.get("platforms", []) if p.get("name") in ("iOS", "iPadOS", "Mac Catalyst", "visionOS")]
    for p in plats:
        bits = [f"introduced {p.get('introducedAt', '?')}"]
        if p.get("deprecated") or p.get("deprecatedAt"):
            bits.append(f"DEPRECATED {p.get('deprecatedAt', '')}".strip())
        if p.get("beta"):
            bits.append("beta")
        if p.get("unavailable"):
            bits.append("unavailable")
        print(f"  {p['name']}: {', '.join(bits)}")
    if d.get("deprecationSummary"):
        print("Deprecation: " + " ".join(x.strip() for x in r.blocks(d["deprecationSummary"])))
    if d.get("abstract"):
        print("\n" + r.inline(d["abstract"]))
    body: list[str] = []
    for s in d.get("primaryContentSections", []):
        if s.get("kind") == "declarations":
            for dec in s.get("declarations", [])[:2]:
                body.append("decl: " + "".join(t.get("text", "") for t in dec.get("tokens", [])))
        elif s.get("kind") == "content":
            body += r.blocks(s.get("content", []))
        elif s.get("kind") == "properties":
            for it in s.get("items", []):
                body.append(f"- {it.get('name')}: " + " ".join(x.strip() for x in r.blocks(it.get("content", []))))
    text = "\n".join(body).strip()
    if not a.full and len(text) > 6000:
        text = text[:6000] + f"\n… ({len(text)} characters; --full for all)"
    if text:
        print("\n" + text)
    if a.topics or a.full:
        for sec in d.get("topicSections", []):
            print(f"\n## Topics: {sec.get('title', '')}")
            for ident in sec.get("identifiers", []):
                ref = d.get("references", {}).get(ident, {})
                dep = " (deprecated)" if ref.get("deprecated") else ""
                print(f"- {ref.get('title', ident)}{dep}  https://developer.apple.com{ref.get('url', '')}")
    return 0


# ---------------------------------------------------------------- claims and questions

def load_claims() -> dict[str, list[dict]]:
    out = {}
    for path in sorted(mf.DIGESTS.glob("*.json")):
        items = json.loads(path.read_text()).get("version_sensitive") or []
        out[path.stem] = [dict(c, id=f"{path.stem}:V{i}") for i, c in enumerate(items, 1)]
    return out


def page_claims(entry: dict, claims: dict[str, list[dict]]) -> list[dict]:
    """The digest claims on the page's cited pages. Playbooks and checklists get none: their pages carry them."""
    if entry.get("type") in mf.SYNTHESIS_TYPES:
        return []
    seen, out = set(), []
    for src in entry.get("sources", []):
        parsed = mf.parse_source(src)
        if not parsed:
            continue
        ch, s, e = parsed
        for c in claims.get(ch, []):
            if c["pages"][0] <= e and c["pages"][-1] >= s and c["id"] not in seen:
                seen.add(c["id"])
                out.append(c)
    order = {"high": 0, "medium": 1, "low": 2}
    return sorted(out, key=lambda c: (order.get(c["risk"], 3), c["id"]))


def open_questions() -> list[tuple[str, str]]:
    """The bullets of the backlog's "Open questions" section, with a stable id each."""
    text = BACKLOG.read_text()
    m = re.search(r"^## Open questions\n(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        return []
    out, cur = [], []
    for ln in m.group(1).splitlines():
        if re.match(r"^\s*- ", ln):
            if cur:
                out.append(" ".join(cur))
            cur = [ln.strip()[2:]]
        elif ln.strip() and cur and not ln.startswith("#"):
            cur.append(ln.strip())
        else:
            if cur:
                out.append(" ".join(cur))
            cur = []
    if cur:
        out.append(" ".join(cur))
    return [("Q-" + hashlib.sha1(q.encode()).hexdigest()[:6], q) for q in out]


def page_questions(slug: str, questions: list[tuple[str, str]]) -> list[tuple[str, str]]:
    rx = re.compile(r"`" + re.escape(slug) + r"`")
    return [(qid, q) for qid, q in questions if rx.search(q)]


def entries() -> dict[str, dict]:
    return {p["slug"]: p for p in mf.pages_of(mf.load_manifest())}


def cluster_ids() -> list[str]:
    return [cl["id"] for cl in mf.load_manifest().get("clusters", [])]


def cmd_prep(a: argparse.Namespace) -> int:
    ents = entries()
    claims = load_claims()
    questions = open_questions()
    todo = a.clusters or cluster_ids()
    handoffs: dict[str, list[tuple[str, dict]]] = defaultdict(list)
    for src in cluster_ids():
        rep, _ = load_report(src)
        for h in (rep or {}).get("handoff") or []:
            if isinstance(h, dict) and h.get("slug"):
                handoffs[h["slug"]].append((src, h))
    for cl in todo:
        pages = [e for e in ents.values() if e["cluster"] == cl]
        if not pages:
            print(f"unknown cluster {cl}", file=sys.stderr)
            return 2
        out = [f"# Currency check: {cl}", "",
               f"Rubric: `{RUBRIC}`. Shared findings: `meta/verify/currency/facts.md`. "
               f"Report: `meta/verify/currency/{cl}.yaml`.", ""]
        n_claims = n_q = 0
        for e in pages:
            slug = e["slug"]
            out += [f"## {slug} ({e['type']})", "", f"- title: {e['title']}", f"- summary: {e.get('summary', '')}",
                    f"- frameworks: {e.get('frameworks') or []}, platforms: {e.get('platforms')}",
                    f"- sources: {', '.join(e.get('sources', []))}", f"- links: {', '.join(e.get('links', []))}", ""]
            if e["type"] in mf.SYNTHESIS_TYPES:
                out += ["Playbook or checklist: no claims of its own. Its currency is the worst of the pages it links "
                        "(`uv run tools/currency.py rollup`).", ""]
            cs = page_claims(e, claims)
            n_claims += len(cs)
            if e["type"] not in mf.SYNTHESIS_TYPES:
                out += [f"### Claims ({len(cs)})", ""] if cs else ["### Claims", "", "_None in the digests._", ""]
            for c in cs:
                ios = f" ({c['ios']})" if c.get("ios") else ""
                pp = wk.span_text(c["pages"][0], c["pages"][-1]) if hasattr(wk, "span_text") else str(c["pages"])
                out.append(f"- `{c['id']}` **{c['risk']}**{ios} [{c['id'].split(':')[0]} {pp}]: {c['claim']} "
                           f"_Why: {c.get('why', '')}_")
            hs = handoffs.get(slug, [])
            if hs:
                out += ["", f"### Handoffs from other clusters ({len(hs)})", "",
                        "Changes another checker found for this page. Verify each against its source before you use it.", ""]
                out += [f"- from `{src}`: {h.get('note', '')} ({h.get('source', 'no source')})" for src, h in hs]
            qs = page_questions(slug, questions)
            n_q += len(qs)
            if qs:
                out += ["", f"### Open questions naming `{slug}` ({len(qs)})", ""]
                out += [f"- `{qid}`: {q}" for qid, q in qs]
            out.append("")
        d = WORK / cl
        d.mkdir(parents=True, exist_ok=True)
        (d / "pages.md").write_text("\n".join(out))
        print(f"{cl}: {len(pages)} pages, {n_claims} claims, {n_q} questions -> {(d / 'pages.md').relative_to(ROOT)}")
    return 0


# ---------------------------------------------------------------- check

def since_items(d: wk.Doc) -> list[tuple[int, str]]:
    items, cur = [], None
    for ln in d.scan:
        if ln.sec != wk.SINCE or ln.kind != "prose":
            continue
        if ln.text.startswith("- "):
            if cur:
                items.append(cur)
            cur = (ln.no, ln.text)
        elif ln.text.strip() and cur:
            cur = (cur[0], cur[1] + " " + ln.text.strip())
    if cur:
        items.append(cur)
    return items


def is_apple(url: str) -> bool:
    return urllib.parse.urlparse(url).hostname in APPLE_HOSTS


def load_report(cl: str) -> tuple[dict | None, str | None]:
    path = REPORTS / f"{cl}.yaml"
    if not path.exists():
        return None, None
    try:
        return yaml.safe_load(path.read_text()) or {}, None
    except yaml.YAMLError as e:
        return None, f"{path.relative_to(ROOT)}: not valid YAML: {e}"


def body_links(repo: wk.Repo, d: wk.Doc) -> set[str]:
    """Wiki slugs a page links outside `## Related` and `## Since the book`: the pages its steps or items rest on."""
    out = set()
    for ln in d.scan:
        if ln.kind == "prose" and ln.sec not in ("Related", wk.SINCE):
            for target in wk.LINK.findall(ln.text):
                if (s := repo.wiki_slug(d, target)) in repo.entries:
                    out.add(s)
    return out


def rollup_values(repo: wk.Repo) -> dict[str, tuple[str, list[str]]]:
    out = {}
    for slug, e in repo.entries.items():
        if e["type"] not in mf.SYNTHESIS_TYPES or slug not in repo.docs:
            continue
        linked = sorted(t for t in body_links(repo, repo.docs[slug]) if repo.entries.get(t, {}).get("type") in CONTENT_TYPES)
        vals = [str(repo.meta(t, "currency", "unchecked")) for t in linked]
        if not vals or "unchecked" in vals:
            out[slug] = ("unchecked", [t for t, v in zip(linked, vals) if v == "unchecked"])
        else:
            worst = max(vals, key=lambda v: RANK.get(v, 0))
            out[slug] = (worst, [t for t, v in zip(linked, vals) if v == worst and worst != "current"])
    return out


def cmd_check(a: argparse.Namespace) -> int:
    repo = wk.Repo(ROOT)
    claims = load_claims()
    questions = open_questions()
    today = dt.date.today()
    errs: list[str] = []
    warns: list[str] = []
    todo = a.clusters or cluster_ids()
    roll = rollup_values(repo)
    reported: dict[str, dict] = {}
    for cl in todo:
        rep, err = load_report(cl)
        if err:
            errs.append(err)
            continue
        pages = [e for e in repo.entries.values() if e["cluster"] == cl]
        if rep is None:
            if a.complete:
                errs.append(f"{cl}: no report at meta/verify/currency/{cl}.yaml")
            continue
        where = f"meta/verify/currency/{cl}.yaml"
        if rep.get("cluster") != cl:
            errs.append(f"{where}: `cluster` is {rep.get('cluster')!r}, expected {cl!r}")
        try:
            dt.date.fromisoformat(str(rep.get("checked")))
        except ValueError:
            errs.append(f"{where}: `checked` must be a date")
        got = {p.get("slug"): p for p in rep.get("pages") or [] if isinstance(p, dict)}
        for slug in got:
            if slug not in {e["slug"] for e in pages}:
                errs.append(f"{where}: page `{slug}` is not in the cluster")
        for e in pages:
            slug = e["slug"]
            p = got.get(slug)
            if p is None:
                if a.complete or e["type"] not in mf.SYNTHESIS_TYPES:
                    errs.append(f"{where}: page `{slug}` is missing")
                continue
            reported[slug] = p
            cur = p.get("currency")
            if cur not in CURRENCIES:
                errs.append(f"{where}: {slug}: `currency` is {cur!r}; use one of {', '.join(CURRENCIES)}")
            elif repo.meta(slug, "currency") != cur:
                errs.append(f"{where}: {slug}: report says `{cur}`, the page says `{repo.meta(slug, 'currency')}`")
            want = {c["id"] for c in page_claims(e, claims)}
            have = {}
            for c in p.get("claims") or []:
                cid = c.get("id")
                have[cid] = c
                if cid not in want:
                    errs.append(f"{where}: {slug}: claim `{cid}` is not one of the page's claims")
                v = c.get("verdict")
                if v not in CLAIM_VERDICTS:
                    errs.append(f"{where}: {slug}: `{cid}` verdict {v!r}; use one of {', '.join(CLAIM_VERDICTS)}")
                if v in NEEDS_SOURCE and not (isinstance(c.get("source"), str) and is_apple(c["source"])):
                    errs.append(f"{where}: {slug}: `{cid}` ({v}) needs an Apple `source` URL")
                if v != "not-on-page" and not str(c.get("note") or "").strip():
                    errs.append(f"{where}: {slug}: `{cid}` needs a `note`")
            for cid in sorted(want - set(have)):
                errs.append(f"{where}: {slug}: claim `{cid}` has no verdict")
            qwant = {qid for qid, _ in page_questions(slug, questions)}
            for q in p.get("questions") or []:
                qid, v = q.get("id"), q.get("verdict")
                if qid not in qwant:
                    warns.append(f"{where}: {slug}: question `{qid}` no longer names the page in backlog.md")
                if v not in QUESTION_VERDICTS:
                    errs.append(f"{where}: {slug}: `{qid}` verdict {v!r}; use one of {', '.join(QUESTION_VERDICTS)}")
                if v == "answered" and not (isinstance(q.get("source"), str) and is_apple(q["source"])):
                    errs.append(f"{where}: {slug}: `{qid}` (answered) needs an Apple `source` URL")
            for qid in sorted(qwant - {q.get("id") for q in p.get("questions") or []}):
                errs.append(f"{where}: {slug}: question `{qid}` has no verdict")
            d = repo.docs.get(slug)
            items = since_items(d) if d else []
            if cur == "updated" and items and all(t.startswith("- " + wk.GAP_LABEL) for _, t in items):
                errs.append(f"{where}: {slug}: `updated` with only `{wk.GAP_LABEL}` bullets; a page whose advice "
                            f"did not change is `current`")
            verdicts = Counter(c.get("verdict") for c in have.values())
            if cur == "current" and (verdicts["changed"] or verdicts["outdated"]):
                errs.append(f"{where}: {slug}: `current` with a `changed` or `outdated` claim; set `updated` or `superseded`")
            if e["type"] in mf.SYNTHESIS_TYPES and slug in roll and roll[slug][0] != "unchecked" \
                    and cur in CURRENCIES and roll[slug][0] != cur:
                errs.append(f"{where}: {slug}: a {e['type']} takes the worst currency of its linked pages: "
                            f"`{roll[slug][0]}` ({', '.join(roll[slug][1])})")
        for h in rep.get("handoff") or []:
            if not isinstance(h, dict) or not str(h.get("note") or "").strip():
                errs.append(f"{where}: a `handoff` entry needs `slug` and `note`")
            elif h.get("slug") != "facts" and h.get("slug") not in repo.entries:
                errs.append(f"{where}: handoff `slug` {h.get('slug')!r} is neither a wiki page nor `facts`")
            elif h.get("source") is not None and not (isinstance(h["source"], str) and is_apple(h["source"])):
                errs.append(f"{where}: handoff for `{h.get('slug')}`: `source` must be an Apple URL")
    # every page: frontmatter and `## Since the book`
    for slug, d in repo.docs.items():
        e = repo.entries.get(slug)
        if not e or e["cluster"] not in todo:
            continue
        cur = d.meta.get("currency")
        if a.complete and cur == "unchecked":
            errs.append(f"wiki/{slug}.md: `currency` is still `unchecked`")
        if cur in CURRENCIES and slug not in reported and (REPORTS / f"{e['cluster']}.yaml").exists():
            errs.append(f"wiki/{slug}.md: `currency: {cur}` but the cluster report has no entry")
        chk = d.meta.get("currency_checked")
        if chk is not None:
            try:
                if dt.date.fromisoformat(str(chk)) > today:
                    errs.append(f"wiki/{slug}.md: `currency_checked` {chk} lies in the future")
            except ValueError:
                errs.append(f"wiki/{slug}.md: `currency_checked` is not a date")
        for no, text in since_items(d):
            urls = SINCE_LINK.findall(text)
            if not urls or not any(is_apple(u) for u in urls):
                errs.append(f"wiki/{slug}.md:{no}: `## Since the book` bullet without an Apple link")
            for m in CHECKED.finditer(text):
                try:
                    if dt.date.fromisoformat(m.group(1)) > today:
                        errs.append(f"wiki/{slug}.md:{no}: `checked {m.group(1)}` lies in the future")
                except ValueError:
                    errs.append(f"wiki/{slug}.md:{no}: `checked {m.group(1)}` is not a date")
            if not re.match(r"- \*\*[^*]+:\*\* ", text):
                errs.append(f"wiki/{slug}.md:{no}: a `## Since the book` bullet starts with `- **<release or date>:** `")
            if re.search(r"\[@[a-z0-9-]+ p", text):
                warns.append(f"wiki/{slug}.md:{no}: a book citation inside `## Since the book`; the book's claim "
                             f"belongs in the body, the bullet says what changed")
    for m in warns:
        print(f"warning: {m}")
    for m in errs:
        print(f"error: {m}")
    n = len(reported)
    print(f"{len(errs)} errors, {len(warns)} warnings; {n} pages reported in {len(todo)} clusters")
    return 1 if errs else 0


# ---------------------------------------------------------------- links

def check_url(url: str) -> int:
    p = urllib.parse.urlparse(url)
    if p.hostname == "developer.apple.com" and p.path.startswith(("/documentation/", "/design/human-interface-guidelines/")):
        code, d = doc_json(doc_path(p.path))
        return code if d is not None or code != 200 else 0
    code, _ = fetch(url)
    return code


def unknown_slugs(repo, slugs) -> bool:
    """Report slugs that are not wiki pages (a shell variable holding several slugs arrives as one argument)."""
    bad = [s for s in slugs or [] if s not in repo.docs]
    for s in bad:
        print(f"error: `{s}` is not a wiki page; pass each slug as its own argument")
    return bool(bad)


def cmd_links(a: argparse.Namespace) -> int:
    repo = wk.Repo(ROOT)
    if unknown_slugs(repo, a.slugs):
        return 1
    bad = total = 0
    seen: dict[str, int] = {}
    for slug, d in sorted(repo.docs.items()):
        if a.slugs and slug not in a.slugs:
            continue
        for no, text in since_items(d):
            for url in SINCE_LINK.findall(text):
                total += 1
                if url not in seen:
                    seen[url] = check_url(url.split("#")[0])
                if seen[url] != 200:
                    bad += 1
                    print(f"wiki/{slug}.md:{no}: HTTP {seen[url]} {url}")
    for cl in cluster_ids():
        rep, _ = load_report(cl)
        for p in (rep or {}).get("pages") or []:
            if a.slugs and p.get("slug") not in a.slugs:
                continue
            for c in (p.get("claims") or []) + (p.get("questions") or []):
                url = c.get("source")
                if isinstance(url, str) and url.startswith("http"):
                    total += 1
                    if url not in seen:
                        seen[url] = check_url(url.split("#")[0])
                    if seen[url] != 200:
                        bad += 1
                        print(f"meta/verify/currency/{cl}.yaml: {p.get('slug')} {c.get('id')}: HTTP {seen[url]} {url}")
    print(f"{total} links ({len(seen)} distinct), {bad} not resolving")
    return 1 if bad else 0


# ---------------------------------------------------------------- rollup, status, merge

def cmd_rollup(_: argparse.Namespace) -> int:
    repo = wk.Repo(ROOT)
    for slug, (val, why) in sorted(rollup_values(repo).items()):
        now = repo.meta(slug, "currency")
        mark = "" if now == val else f"   (page says {now})"
        print(f"{slug:<44} {val:<11} {', '.join(why[:6])}{' …' if len(why) > 6 else ''}{mark}")
    return 0


def cmd_status(_: argparse.Namespace) -> int:
    repo = wk.Repo(ROOT)
    total = Counter()
    print(f"{'cluster':<28} report  unchecked current updated superseded")
    for cl in cluster_ids():
        c = Counter(str(repo.meta(e["slug"], "currency", "missing")) for e in repo.entries.values() if e["cluster"] == cl)
        total.update(c)
        has = "yes" if (REPORTS / f"{cl}.yaml").exists() else "-"
        print(f"{cl:<28} {has:<7} {c['unchecked']:>9} {c['current']:>7} {c['updated']:>7} {c['superseded']:>10}")
    print(f"{'total':<28} {'':<7} {total['unchecked']:>9} {total['current']:>7} {total['updated']:>7} {total['superseded']:>10}")
    return 0


def title_of(question: str) -> str:
    """The bold lead of a backlog question, or its first words."""
    m = re.match(r"\*\*(.+?)\*\*", question)
    return m.group(1).rstrip(".") if m else " ".join(question.split()[:8])


def cmd_merge(_: argparse.Namespace) -> int:
    repo = wk.Repo(ROOT)
    claims = {c["id"]: c for cs in load_claims().values() for c in cs}
    qtext = dict(open_questions())
    cv, qv, cur = Counter(), Counter(), Counter()
    by_risk = defaultdict(Counter)
    unverified, undocumented, superseded, extra = [], [], [], 0
    answered: dict[str, list[str]] = defaultdict(list)
    for cl in cluster_ids():
        rep, _ = load_report(cl)
        for p in (rep or {}).get("pages") or []:
            slug = p.get("slug")
            cur[p.get("currency")] += 1
            extra += int(p.get("extra") or 0)
            if p.get("currency") == "superseded":
                superseded.append(slug)
            for c in p.get("claims") or []:
                cv[c.get("verdict")] += 1
                by_risk[claims.get(c.get("id"), {}).get("risk", "?")][c.get("verdict")] += 1
                if c.get("verdict") == "unverified":
                    unverified.append((slug, c.get("id"), claims.get(c.get("id"), {}).get("claim", ""), c.get("note", "")))
            for q in p.get("questions") or []:
                qv[q.get("verdict")] += 1
                if q.get("verdict") == "undocumented":
                    undocumented.append((slug, q.get("id"), q.get("note", "")))
                if q.get("verdict") == "answered":
                    answered[q.get("id")].append(slug)
    out = ["# Currency pass (Phase 7)", "",
           "Generated by `uv run tools/currency.py merge` from `meta/verify/currency/*.yaml`. Do not edit by hand.", "",
           "## Pages", "", "| currency | pages |", "|---|---|"]
    out += [f"| {k} | {cur[k]} |" for k in CURRENCIES]
    out += ["", "Superseded: " + (", ".join(f"[{s}](../../wiki/{s}.md)" for s in sorted(superseded)) or "none") + ".",
            "", "## Claims (digest `version_sensitive` items, per page)", "",
            "| risk | " + " | ".join(CLAIM_VERDICTS) + " |", "|---|" + "---|" * len(CLAIM_VERDICTS)]
    for risk in ("high", "medium", "low"):
        out.append(f"| {risk} | " + " | ".join(str(by_risk[risk][v]) for v in CLAIM_VERDICTS) + " |")
    out.append("| all | " + " | ".join(str(cv[v]) for v in CLAIM_VERDICTS) + " |")
    out += ["", "## Backlog questions", "", " · ".join(f"{v} {qv[v]}" for v in QUESTION_VERDICTS),
            "", f"`## Since the book` bullets beyond the listed claims and questions: {extra}.", "",
            "## Unverified claims", ""]
    out += [f"- `{cid}` on [{slug}](../../wiki/{slug}.md): {text} — {note}" for slug, cid, text, note in unverified] or ["_None._"]
    out += ["", "## Questions Apple's documentation does not answer", ""]
    out += [f"- `{qid}` on [{slug}](../../wiki/{slug}.md): {qtext.get(qid, '')[:160]} — {note}"
            for slug, qid, note in undocumented] or ["_None._"]
    out += ["", "## Backlog questions answered under `## Since the book`", "",
            "The backlog keeps these questions as written (their ids hash the text); the answer is on the pages named.", ""]
    out += [f"- `{qid}` {title_of(qtext.get(qid, ''))}: " + ", ".join(f"[{s}](../../wiki/{s}.md)" for s in sorted(set(slugs)))
            for qid, slugs in sorted(answered.items())] or ["_None._"]
    MERGED.write_text("\n".join(out) + "\n")
    # the backlog's block of unverified claims
    block = [f"- `{cid}` on [{slug}](wiki/{slug}.md): {text} {note}".rstrip() for slug, cid, text, note in unverified] \
        or ["_None: every claim got a verdict from Apple's documentation._"]
    text = BACKLOG.read_text()
    head = "## Unverified currency checks"
    if "<!-- generated:currency-unverified -->" not in text and head in text:
        a, _, b = text.partition(head + "\n")
        nxt = b.find("\n## ")
        intro, rest = (b, "") if nxt < 0 else (b[:nxt + 1], b[nxt + 1:])
        text = (a + head + "\n" + intro.rstrip("\n") + "\n\n<!-- generated:currency-unverified -->\n"
                "<!-- /generated:currency-unverified -->\n" + ("\n" + rest if rest else ""))
    new = wk.upsert_block(text, "currency-unverified", "\n".join(block), head)
    if new != text:
        BACKLOG.write_text(new)
    print(f"wrote {MERGED.relative_to(ROOT)}: {sum(cur.values())} pages, {sum(cv.values())} claim verdicts, "
          f"{sum(qv.values())} question verdicts; {len(unverified)} unverified")
    return 0


# ---------------------------------------------------------------- deprecations in the wiki's code

SWEEP_FRAMEWORKS = ("swiftui", "uikit", "foundation", "cloudkit", "widgetkit", "appintents", "storekit",
                    "usernotifications", "corespotlight", "linkpresentation", "quicklook", "safariservices",
                    "visionkit", "vision", "coreml", "pencilkit", "localauthentication", "uniformtypeidentifiers",
                    "avfoundation", "avkit", "photosui", "activitykit", "corehaptics", "accessibility", "combine",
                    "naturallanguage", "intents", "authenticationservices", "coredata", "mapkit")
TYPE_KINDS = {"struct", "class", "protocol", "enum", "typealias", "actor"}
CALL = re.compile(r"(?<![\w.])\.?([a-zA-Z_]\w*)\(\s*(?:([a-zA-Z_]\w*)\s*:)?")
SELECTOR = re.compile(r"`\.?([a-zA-Z_]\w*\((?:[a-zA-Z_]\w*:)+\))`")
MEMBER = re.compile(r"(?<![\w])\.([a-z][A-Za-z0-9]{3,})\b(?!\s*[(:])")
ASSIGN = re.compile(r"(?<=\w)\.([a-z][A-Za-z0-9]{3,})\s*[-+]?=(?!=)")   # `safariVC.preferredBarTintColor = …`
TYPE = re.compile(r"(?<![\w.])([A-Z][A-Za-z0-9]{2,})(?![\w(])")


def symbol_index() -> dict[str, list[tuple[str, bool, str]]]:
    """name -> [(selector, deprecated, url)] for every symbol of the sweep frameworks."""
    out: dict[str, list[tuple[str, bool, str]]] = defaultdict(list)

    def walk(nodes):
        for c in nodes or []:
            yield c
            yield from walk(c.get("children"))
    for fw in SWEEP_FRAMEWORKS:
        code, body = fetch(f"https://developer.apple.com/tutorials/data/index/{fw}")
        if code != 200:
            continue
        for c in walk(json.loads(body)["interfaceLanguages"].get("swift", [])):
            path = c.get("path", "")
            if not path or c.get("type") in ("groupMarker", "article", "collection", "sampleCode", "overview"):
                continue
            last = re.sub(r"-[0-9a-z]{3,6}$", "", re.sub(r"-swift\.\w+$", "", path.rsplit("/", 1)[-1]))
            name = last.split("(", 1)[0]
            kind = c.get("type", "")
            out[name].append((last if kind not in TYPE_KINDS else last.split("(")[0] + "#type",
                              bool(c.get("deprecated")), "https://developer.apple.com" + path))
    return out


def ios_deprecation(url: str) -> str | None:
    """The iOS release that deprecates the symbol at `url` ("" if no release is given), or None if iOS does not."""
    code, d = doc_json(doc_path(url))
    if not d:
        return None
    for p in d.get("metadata", {}).get("platforms", []):
        if p.get("name") == "iOS" and (p.get("deprecated") or p.get("deprecatedAt")):
            return str(p.get("deprecatedAt", ""))
    return None


def cmd_deprecations(a: argparse.Namespace) -> int:
    """Calls and types in the wiki's Swift code whose every matching Apple symbol is deprecated."""
    repo = wk.Repo(ROOT)
    if unknown_slugs(repo, a.slugs):
        return 1
    idx = symbol_index()
    hits = 0
    for slug, d in sorted(repo.docs.items()):
        if a.slugs and slug not in a.slugs:
            continue
        since = " ".join(t for _, t in since_items(d)).lower()
        found: dict[str, tuple[str, str]] = {}
        for lang, lines in wk.code_blocks(d):
            if lang not in ("swift", ""):
                continue
            for ln in lines:
                text = re.sub(r"//.*", "", ln.text)
                for m in CALL.finditer(text):
                    name, label = m.group(1).lower(), (m.group(2) or "_").lower()
                    cands = [c for c in idx.get(name, []) if "(" in c[0]]
                    if label != "_":
                        cands = [c for c in cands if c[0].startswith(f"{name}({label}:")] or \
                                [c for c in cands if f"({label}:" in c[0]]
                    if cands and all(dep for _, dep, _ in cands):
                        found.setdefault(m.group(1), (cands[0][0], cands[0][2]))
                for m in [*MEMBER.finditer(text), *ASSIGN.finditer(text)]:
                    cands = [c for c in idx.get(m.group(1).lower(), []) if "(" not in c[0] and not c[0].endswith("#type")]
                    if cands and all(dep for _, dep, _ in cands):
                        found.setdefault(m.group(1), (cands[0][0], cands[0][2]))
                for m in TYPE.finditer(text):
                    cands = [c for c in idx.get(m.group(1).lower(), []) if c[0].endswith("#type")]
                    if cands and all(dep for _, dep, _ in cands):
                        found.setdefault(m.group(1), (cands[0][0].removesuffix("#type"), cands[0][2]))
        for ln in d.scan:                       # full selectors in prose and tables: `loadItem(forTypeIdentifier:options:completionHandler:)`
            if ln.kind != "prose" or ln.sec == wk.SINCE:
                continue
            for m in SELECTOR.finditer(ln.text):
                sel = m.group(1).lower()
                cands = [c for c in idx.get(sel.split("(", 1)[0], []) if c[0] == sel]
                if cands and all(dep for _, dep, _ in cands):
                    found.setdefault(m.group(1).split("(", 1)[0], (cands[0][0], cands[0][2]))
        for name, (sel, url) in sorted(found.items()):
            rel = ios_deprecation(url)
            if rel is None:
                continue
            sel = f"{sel}, iOS {rel or '(no release given)'}"
            mark = "noted" if name.lower() in since else "NOT NOTED"
            if a.all or mark == "NOT NOTED":
                hits += 1
                print(f"wiki/{slug}.md  {name}  -> {sel}  [{mark}]  {url}")
    print(f"{hits} deprecated symbols{'' if a.all else ' that no `## Since the book` bullet names'}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("apple", help="an Apple documentation page as text")
    p.add_argument("path")
    p.add_argument("--refs", help="list references whose title or path matches this regex")
    p.add_argument("--topics", action="store_true", help="list the page's topic sections")
    p.add_argument("--full", action="store_true", help="the whole body, and the topics")
    p.set_defaults(fn=cmd_apple)
    p = sub.add_parser("find", help="search a framework's symbols and articles by title or path")
    p.add_argument("framework")
    p.add_argument("regex")
    p.add_argument("--limit", type=int, default=25)
    p.set_defaults(fn=cmd_find)
    p = sub.add_parser("prep", help="write each cluster's claims and questions")
    p.add_argument("clusters", nargs="*")
    p.set_defaults(fn=cmd_prep)
    p = sub.add_parser("check", help="validate the reports against the pages")
    p.add_argument("clusters", nargs="*")
    p.add_argument("--complete", action="store_true", help="an unchecked page or a missing report is an error")
    p.set_defaults(fn=cmd_check)
    p = sub.add_parser("links", help="fetch every Apple link in `## Since the book` and the reports")
    p.add_argument("slugs", nargs="*")
    p.set_defaults(fn=cmd_links)
    p = sub.add_parser("deprecations", help="deprecated Apple symbols in the wiki's code")
    p.add_argument("slugs", nargs="*")
    p.add_argument("--all", action="store_true", help="also those a `## Since the book` bullet names")
    p.set_defaults(fn=cmd_deprecations)
    sub.add_parser("rollup", help="the currency each playbook and checklist should take").set_defaults(fn=cmd_rollup)
    sub.add_parser("status", help="pages by currency, per cluster").set_defaults(fn=cmd_status)
    sub.add_parser("merge", help="write meta/verify/currency.md and the backlog block").set_defaults(fn=cmd_merge)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
