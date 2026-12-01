#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""The coverage check (Phase 6.4): does every takeaway and every Tips section of the book reach a wiki page?

    uv run tools/coverage.py units [CHAPTER ...]     # the units of each chapter and how many wiki items cite them
    uv run tools/coverage.py batches                 # the checker batches
    uv run tools/coverage.py prep [BATCH ...]        # write each batch's units, candidate wiki lines and hints for a checker
    uv run tools/coverage.py check [BATCH ...]       # validate the checkers' reports; verify every quoted line
    uv run tools/coverage.py check --resolved        # also an error: a gap without a resolution (the 6.4 gate)
    uv run tools/coverage.py merge                   # write meta/verify/coverage.md from all reports

A **unit** is what the check asks about:

- `T<n>`: the chapter's n-th "Three Key Takeaway" (kind `takeaway`), or, for a chapter without that section,
  the n-th main point of its source card (kind `point`).
- `S<n>`: the n-th Tips subsection (kind `tip`). A chapter without a Tips section gets its content sections
  instead (kind `section`: every level-1 section but the takeaways, the chapter's introduction when it is long
  enough, or the whole chapter when it has no sections). "How it Works" is a unit only in chapters without Tips.

A unit id is `<chapter-id>:T1`, `<chapter-id>:S3`. The script deals with the part that needs no judgment: it cuts the
units out of `raw/chapters/`, finds the wiki items (a bullet, paragraph or table row) whose citations touch a unit's
pages, and lists the API-like names a unit prints that no wiki page mentions. A checker (a fresh Sonnet agent, rubric
`meta/templates/coverage.md`) then gives every unit a verdict and writes `meta/verify/coverage/<batch>.yaml`:

    batch: a11y-01
    units:
      - id: a11y-voiceover:S2
        verdict: partial              # covered | partial | missing | no-rule
        evidence:                     # covered, partial: a line of a wiki page that carries (part of) the unit
          - {page: screen-change-notifications, quote: "verbatim text of the page"}
        gaps:                         # partial, missing: what the wiki lacks
          - what: "One rule in a sentence that an agent would miss"
            importance: rule          # rule | detail
            cite: "[@a11y-voiceover p.38]"
            action: add               # add | backlog
            page: screen-change-notifications    # add: the page where it belongs
            resolution:               # written afterwards (6.4 fix step), never by the checker
              kind: fixed             # fixed | backlog | rejected
              page: screen-change-notifications  # fixed: where, with a quote that is on the page now
              quote: "text added to the page"
              note: "why"
        reason: "..."                 # no-rule: why the unit holds nothing an agent could use
    notes: "judgment calls"

`check` does what it can without judgment: every unit of the batch has exactly one verdict, every quote is on the
page it names (so a `covered` cannot be invented), and a quoted line's citation touches the unit's pages (a
warning when it does not). `--resolved` is the gate for the fix step.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf
import wiki as wk

ROOT = mf.ROOT
SOURCES = ROOT / "sources"
WIKI = ROOT / "wiki"
WORK = ROOT / "meta/work/coverage"
REPORTS = ROOT / "meta/verify/coverage"
MERGED = ROOT / "meta/verify/coverage.md"
TEMPLATE = "meta/templates/coverage.md"

TAKEAWAYS = "Three Key Takeaways"
TLDR = "The TL;DR"
VERDICTS = ("covered", "partial", "missing", "no-rule")
IMPORTANCE = ("rule", "detail")
ACTIONS = ("add", "backlog")
RESOLUTIONS = ("fixed", "backlog", "rejected")
BATCH_CHARS = 60_000           # unit text per batch, about 15k tokens
BATCH_CHAPTERS = 8
LEAD_MIN = 600                 # characters of prose before a chapter's first section that make it a unit
CANDIDATES = 12                # wiki items listed per unit, narrowest citation first

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*$")
ANCHOR = mf.ANCHOR
LIST = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
NUMBERED = re.compile(r"^\s*(\d+)\.\s+(.*)$")
IMAGE = re.compile(r"^!\[")
CITE_LIKE = wk.CITE_LIKE
# API-like names: a member or type spelled in camel case (`accessibilityHint`, `UIAccessibility.post`), or a dotted call
API_NAME = re.compile(r"\b(?:[A-Za-z]+\.)?[a-z]+[A-Z][A-Za-z0-9]*\b|\b[A-Z][a-z0-9]+[A-Z][A-Za-z0-9]*\b|\b[A-Z]{2,}[a-z][A-Za-z0-9]*\b")


def norm(s: str) -> str:
    return re.sub(r"\W+", " ", s.lower()).strip()


def squash_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------- units

@dataclass
class Unit:
    id: str
    chapter: str
    kind: str                   # takeaway | point | tip | section
    title: str
    pages: tuple[int, int]
    text: str
    hint: str = ""              # for a point: the range its card cites
    extra: bool = False         # a Tips heading the outline leaves out; it does not count toward a batch's size

    @property
    def local(self) -> str:
        return self.id.split(":", 1)[1]


@dataclass
class RawChapter:
    lines: list[str]
    page_of: list[int | None]
    heads: list[tuple[int, int, str, int | None]]      # (line index, level, title, page)


def parse_raw(text: str) -> RawChapter:
    lines = text.splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        try:
            start = lines.index("---", 1) + 1
        except ValueError:
            start = 0
    page: int | None = None
    page_of: list[int | None] = [None] * len(lines)
    heads = []
    infence = False
    for i in range(start, len(lines)):
        line = lines[i]
        m = ANCHOR.search(line)
        if m:
            page = int(m.group(1))
        page_of[i] = page
        if FENCE.match(line):
            infence = not infence
            continue
        if infence:
            continue
        h = HEADING.match(line)
        if h:
            heads.append((i, len(h.group(1)), h.group(2).strip(), page))
    return RawChapter(lines, page_of, heads)


def slice_end(raw: RawChapter, k: int) -> int:
    """Line index where heading k's section ends: the next heading of the same or a higher level."""
    level = raw.heads[k][1]
    for j in range(k + 1, len(raw.heads)):
        if raw.heads[j][1] <= level:
            return raw.heads[j][0]
    return len(raw.lines)


def trim_end(raw: RawChapter, a: int, b: int) -> int:
    """Move the end of a slice up past blank lines and the anchor of the page the next heading opens."""
    while b > a + 1 and (not raw.lines[b - 1].strip() or ANCHOR.fullmatch(raw.lines[b - 1].strip())):
        b -= 1
    return b


def span_of(raw: RawChapter, a: int, b: int, fallback: int) -> tuple[int, int]:
    b = trim_end(raw, a, b)
    ps = [p for p in raw.page_of[a:b] if p is not None]
    return (min(ps), max(ps)) if ps else (fallback, fallback)


def find_heading(raw: RawChapter, title: str, level: int, after: int) -> int | None:
    """Index into raw.heads of the first heading at or after `after` that has this title, preferring `level`."""
    want = norm(title)
    best = None
    for k in range(after, len(raw.heads)):
        _, lv, t, _ = raw.heads[k]
        if norm(t) == want:
            if lv == level:
                return k
            best = best if best is not None else k
    return best


def prose_len(lines: list[str]) -> int:
    n, infence = 0, False
    for line in lines:
        if FENCE.match(line):
            infence = not infence
            continue
        if infence or ANCHOR.search(line) or IMAGE.match(line) or line.startswith(">") or not line.strip():
            continue
        n += len(line)
    return n


def card_points(cid: str) -> list[tuple[str, tuple[int, int] | None]]:
    path = SOURCES / f"{cid}.md"
    if not path.exists():
        return []
    m = re.search(rf"^## {TAKEAWAYS}\s*\n(.*?)(?=^## |\Z)", path.read_text(), re.S | re.M)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        if not LIST.match(line):
            continue
        body = LIST.sub("", line, count=1).strip()
        rng = None
        cm = CITE_LIKE.search(body)
        if cm:
            parsed = wk.parse_cite(cm.group(0))
            if parsed:
                rng = (min(p[1] for p in parsed), max(p[2] for p in parsed))
            body = (body[:cm.start()] + body[cm.end():]).strip()
        out.append((body, rng))
    return out


def chapter_units(cid: str, ch: dict, text: str) -> list[Unit]:
    raw = parse_raw(text)
    sections = ch.get("sections") or []
    units: list[Unit] = []
    first = ch["pages"][0]

    # takeaways, or the card's main points
    tk = find_heading(raw, TAKEAWAYS, 2, 0)
    if tk is not None:
        a, b = raw.heads[tk][0], slice_end(raw, tk)
        items: list[str] = []
        for line in raw.lines[a + 1:b]:
            m = NUMBERED.match(line)
            if m:
                items.append(m.group(2).strip())
            elif items and line.strip() and not ANCHOR.search(line):
                items[-1] += " " + line.strip()
        pages = span_of(raw, a, b, raw.heads[tk][3] or first)
        for n, body in enumerate(items, 1):
            units.append(Unit(f"{cid}:T{n}", cid, "takeaway", f"Takeaway {n}", pages, body))
    else:
        for n, (body, rng) in enumerate(card_points(cid), 1):
            hint = f"the card cites pp.{rng[0]}-{rng[1]}" if rng else ""
            units.append(Unit(f"{cid}:T{n}", cid, "point", f"Main point {n}", rng or tuple(ch["pages"]), body, hint))

    # sections
    def add(title: str, k: int | None, a: int, b: int, kind: str, extra: bool = False) -> None:
        n = sum(1 for u in units if u.local.startswith("S")) + 1
        page = raw.heads[k][3] if k is not None and raw.heads[k][3] else first
        units.append(Unit(f"{cid}:S{n}", cid, kind, title, span_of(raw, a, b, page),
                          "\n".join(raw.lines[a:trim_end(raw, a, b)]).strip(), extra=extra))

    chapter_head = next((k for k, h in enumerate(raw.heads) if h[1] == 1), None)
    l1 = [s for s in sections if s["level"] == 1 and s["title"] != TAKEAWAYS]
    if any(s["title"] == "Tips" for s in sections):
        in_tips, cursor, taken = False, 0, set()
        for s in sections:
            if s["level"] == 1:
                in_tips = s["title"] == "Tips"
            elif in_tips and s["level"] == 2:
                k = find_heading(raw, s["title"], 3, cursor)
                if k is None:
                    raise ValueError(f"{cid}: no heading for the Tips section {s['title']!r}")
                cursor = k + 1
                taken.add(k)
                add(s["title"], k, raw.heads[k][0], slice_end(raw, k), "tip")
        # The outline lists not every `###` heading of the Tips section. Each one it leaves out is a unit too,
        # numbered after the listed ones so that the ids of a report written earlier stay valid.
        tips = find_heading(raw, "Tips", 2, 0)
        if tips is not None:
            stop = slice_end(raw, tips)
            for k in range(tips + 1, len(raw.heads)):
                if raw.heads[k][0] >= stop:
                    break
                if raw.heads[k][1] == 3 and k not in taken and norm(raw.heads[k][2]) != norm(TLDR):
                    add(raw.heads[k][2], k, raw.heads[k][0], slice_end(raw, k), "tip", extra=True)
    elif l1:
        k1 = find_heading(raw, l1[0]["title"], 2, 0)
        head_end = raw.heads[k1][0] if k1 is not None else len(raw.lines)
        if chapter_head is not None and prose_len(raw.lines[raw.heads[chapter_head][0]:head_end]) >= LEAD_MIN:
            add("Introduction", chapter_head, raw.heads[chapter_head][0], head_end, "section")
        cursor = 0
        for s in l1:
            k = find_heading(raw, s["title"], 2, cursor)
            if k is None:
                raise ValueError(f"{cid}: no heading for the section {s['title']!r}")
            cursor = k + 1
            add(s["title"], k, raw.heads[k][0], slice_end(raw, k), "section")
    else:
        a = raw.heads[chapter_head][0] if chapter_head is not None else 0
        b = raw.heads[tk][0] if tk is not None else len(raw.lines)
        add(ch["title"] + " (the whole chapter)", chapter_head, a, b, "section")
    return units


def full_toc() -> dict[str, dict]:
    """Chapter id -> the chapter's entry of raw/toc.yaml (with sections) plus its book key."""
    out = {}
    for book in yaml.safe_load(mf.TOC.read_text())["books"]:
        for ch in book["chapters"]:
            out[ch["id"]] = {**ch, "book": book["key"]}
    return out


def load_units() -> dict[str, list[Unit]]:
    out: dict[str, list[Unit]] = {}
    for cid, ch in full_toc().items():
        if cid in mf.SKIP_CHAPTERS:
            continue
        path = mf.CHAPTERS / f"{cid}.md"
        if not path.exists():
            sys.exit(f"raw/chapters/{cid}.md is not built: run `uv run tools/extract.py`")
        out[cid] = chapter_units(cid, ch, path.read_text())
    return out


def batches(units: dict[str, list[Unit]]) -> dict[str, list[str]]:
    """Chapters in book order, grouped by book and by size: {batch id: [chapter id]}."""
    toc = mf.load_toc()
    out: dict[str, list[str]] = {}
    cur: list[str] = []
    chars, book, n = 0, None, 0
    for cid in units:
        b = toc[cid]["book"]
        size = sum(len(u.text) for u in units[cid] if not u.extra)
        if cur and (b != book or chars + size > BATCH_CHARS or len(cur) >= BATCH_CHAPTERS):
            out[f"{book}-{n:02d}"] = cur
            cur, chars = [], 0
            n = 0 if b != book else n
        if b != book:
            n = 0
        if not cur:
            n += 1
        cur.append(cid)
        chars += size
        book = b
    if cur:
        out[f"{book}-{n:02d}"] = cur
    return out


# ---------------------------------------------------------------- wiki items

@dataclass
class Item:
    slug: str
    line: int
    section: str | None
    kind: str                                   # bullet | para | row
    text: str
    cites: list[tuple[str, int, int]] = field(default_factory=list)
    inherited: bool = False                     # the citations come from a `> Source:` line or the sentence above a table


def cites_of(text: str) -> list[tuple[str, int, int]]:
    out = []
    for m in CITE_LIKE.finditer(text):
        parsed = wk.parse_cite(m.group(0))
        if parsed:
            out.extend((c, a, b) for c, a, b, _ in parsed)
    return out


def parse_items(slug: str, text: str) -> list[Item]:
    lines = text.splitlines()
    i = 0
    if lines and lines[0].strip() == "---":
        try:
            i = lines.index("---", 1) + 1
        except ValueError:
            i = 0
    items: list[Item] = []
    sec: str | None = None
    scope: list[tuple[str, int, int]] = []
    para: list[tuple[str, int, int]] = []       # citations of the paragraph right above a table
    cur: Item | None = None
    infence = False

    def flush() -> None:
        nonlocal cur, para
        if cur is not None:
            if not cur.cites and scope:
                cur.cites, cur.inherited = list(scope), True
            para = cur.cites if cur.kind == "para" else []
            items.append(cur)
            cur = None

    for no in range(i, len(lines)):
        line = lines[no]
        if FENCE.match(line):
            flush()
            infence = not infence
            continue
        if infence:
            continue
        h = HEADING.match(line)
        if h:
            flush()
            para = []
            if len(h.group(1)) <= 3:
                scope = []
            if len(h.group(1)) == 2:
                sec = h.group(2)
            continue
        if not line.strip():
            flush()
            continue
        if line.lstrip().startswith("> Source:"):
            flush()
            scope = cites_of(line)
            continue
        if line.lstrip().startswith("|"):
            flush()
            row = Item(slug, no + 1, sec, "row", line.strip(), cites_of(line))
            if not row.cites:
                row.cites, row.inherited = (list(para) or list(scope)), True
            items.append(row)
            continue
        if LIST.match(line):
            flush()
            para = []
            cur = Item(slug, no + 1, sec, "bullet", line.strip(), cites_of(line))
            continue
        if cur is not None:
            cur.text += " " + line.strip()
            cur.cites = cites_of(cur.text)
            continue
        para = []
        cur = Item(slug, no + 1, sec, "para", line.strip(), cites_of(line))
    flush()
    return items


def body_corpus(texts: dict[str, str]) -> str:
    """All wiki text without frontmatter, lowercased: an alias is not a mention."""
    out = []
    for t in texts.values():
        lines = t.splitlines()
        if lines and lines[0].strip() == "---" and "---" in lines[1:]:
            lines = lines[lines.index("---", 1) + 1:]
        out.append("\n".join(lines))
    return "\n".join(out).lower()


def load_wiki() -> tuple[dict[str, list[Item]], dict[str, str]]:
    items: dict[str, list[Item]] = {}
    texts: dict[str, str] = {}
    for path in sorted(WIKI.glob("*.md")):
        text = path.read_text()
        items[path.stem] = parse_items(path.stem, text)
        texts[path.stem] = text
    return items, texts


def touches(item: Item, chapter: str, pages: tuple[int, int]) -> int | None:
    """Width of the narrowest citation of `chapter` that overlaps `pages`, or None."""
    best = None
    for c, a, b in item.cites:
        if c == chapter and a <= pages[1] and b >= pages[0]:
            w = b - a
            best = w if best is None or w < best else best
    return best


def api_names(text: str) -> set[str]:
    names = set()
    for m in API_NAME.finditer(text):
        n = m.group(0)
        if len(n) >= 6:
            names.add(n)
    return names


# ---------------------------------------------------------------- units, batches, prep

def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def pp(pages: tuple[int, int]) -> str:
    return f"p.{pages[0]}" if pages[0] == pages[1] else f"pp.{pages[0]}-{pages[1]}"


def short(s: str, n: int = 300) -> str:
    s = squash_ws(s)
    return s if len(s) <= n else s[: n - 1] + "…"


def cmd_units(a: argparse.Namespace) -> int:
    units = load_units()
    items, texts = load_wiki()
    corpus = body_corpus(texts)
    ids = a.chapters or list(units)
    unknown = [c for c in ids if c not in units]
    if unknown:
        sys.exit("unknown chapter: " + ", ".join(unknown))
    tot: Counter = Counter()
    for cid in ids:
        for u in units[cid]:
            tot[u.kind] += 1
            if u.kind in {"takeaway", "point"}:
                if a.verbose:
                    print(f"{u.id:34} {u.kind:8} {u.pages[0]:>4}-{u.pages[1]:<4}  {short(u.text, 90)}")
                continue
            n = sum(1 for its in items.values() for it in its if touches(it, cid, u.pages) is not None)
            miss = sorted(n_ for n_ in api_names(u.text) if n_.lower() not in corpus)
            tot["cited"] += n > 0
            tot["uncited"] += n == 0
            tot["with unmentioned names"] += bool(miss)
            if a.verbose or n == 0:
                flag = "UNCITED" if n == 0 else f"{n:3} items"
                extra = f"  names not in the wiki: {', '.join(miss[:6])}" if miss else ""
                print(f"{u.id:34} {u.kind:8} {u.pages[0]:>4}-{u.pages[1]:<4} {flag:>9}  {short(u.title, 36)}{extra}")
    print(f"\n{sum(len(units[c]) for c in ids)} units in {len(ids)} chapters: " + ", ".join(f"{k} {v}" for k, v in sorted(tot.items())))
    return 0


def cmd_batches(_: argparse.Namespace) -> int:
    units = load_units()
    for b, cs in batches(units).items():
        n = sum(len(units[c]) for c in cs)
        chars = sum(len(u.text) for c in cs for u in units[c])
        print(f"{b:12} {len(cs):2} chapters {n:3} units ~{chars // 4:6} tokens  {', '.join(cs)}")
    return 0


def prep_batch(bid: str, chapters: list[str], units: dict[str, list[Unit]], items: dict[str, list[Item]],
               corpus: str, meta: dict[str, dict]) -> int:
    d = WORK / bid
    d.mkdir(parents=True, exist_ok=True)
    toc = mf.load_toc()
    out = [f"# Batch {bid}: {len(chapters)} chapters\n",
           f"Rubric: `{TEMPLATE}`. Write your report to `meta/verify/coverage/{bid}.yaml`. "
           f"Wiki pages are `wiki/<slug>.md`; `index.md` lists them all.\n"]
    n = 0
    for cid in chapters:
        ch = toc[cid]
        out.append(f"\n---\n\n## {cid}: {ch['title']} (pp.{ch['pages'][0]}-{ch['pages'][1]})\n")
        out.append(f"Source card: `sources/{cid}.md` · Raw chapter: `raw/chapters/{cid}.md`\n")
        citing = sorted({slug for slug, its in items.items() for it in its if any(c == cid for c, _, _ in it.cites)})
        out.append(f"Wiki pages that cite this chapter ({len(citing)}):\n")
        for slug in citing:
            m = meta.get(slug, {})
            pages = sorted({(a, b) for it in items[slug] for c, a, b in it.cites if c == cid})
            rng = ", ".join(f"p.{a}" if a == b else f"pp.{a}-{b}" for a, b in pages[:6]) + (" …" if len(pages) > 6 else "")
            out.append(f"- `{slug}` ({m.get('type', '?')}): {m.get('summary', '')}  [{rng}]")
        out.append("")
        for u in units[cid]:
            n += 1
            head = f"### {u.id} · {u.kind} · {u.title} · {pp(u.pages)}"
            out.append(head + "\n")
            if u.kind in {"takeaway", "point"}:
                label = "Takeaway (the book's text)" if u.kind == "takeaway" else "Main point (the source card's paraphrase of the closing TL;DR or summary)"
                out.append(f"{label}{' (' + u.hint + ')' if u.hint else ''}:\n\n> {u.text}\n")
                out.append("The idea is usually carried by a page of the list above; search it (`rg -i '<term>' wiki/`) and quote "
                           "the line.\n")
                continue
            cand = [(touches(it, cid, u.pages), it) for its in items.values() for it in its]
            cand = sorted(((w, it) for w, it in cand if w is not None), key=lambda x: (x[0], x[1].slug, x[1].line))
            miss = sorted(x for x in api_names(u.text) if x.lower() not in corpus)
            out.append(f"Raw text ({len(u.text.split())} words):\n")
            out.append("<unit>\n" + u.text + "\n</unit>\n")
            out.append(f"Wiki items whose citations touch {pp(u.pages)}: {len(cand)}"
                       + (f" (the {CANDIDATES} with the narrowest citation)" if len(cand) > CANDIDATES else "")
                       + (". **None: search the wiki before you call it missing.**" if not cand else "") + "\n")
            for w, it in cand[:CANDIDATES]:
                out.append(f"- `{it.slug}:{it.line}` [{it.section or 'top'}] {short(it.text)}")
            if cand:
                out.append("")
            out.append("API-like names this unit prints that no wiki page mentions: "
                       + (", ".join(f"`{x}`" for x in miss[:14]) + (" …" if len(miss) > 14 else "") if miss else "none")
                       + "\n")
    (d / "units.md").write_text("\n".join(out))
    return n


def cmd_prep(a: argparse.Namespace) -> int:
    units = load_units()
    allb = batches(units)
    ids = a.batches or list(allb)
    unknown = [b for b in ids if b not in allb]
    if unknown:
        sys.exit("unknown batch: " + ", ".join(unknown))
    items, texts = load_wiki()
    corpus = body_corpus(texts)
    meta = {p["slug"]: p for p in mf.pages_of(mf.load_manifest())}
    total = 0
    for b in ids:
        n = prep_batch(b, allb[b], units, items, corpus, meta)
        total += n
        size = (WORK / b / "units.md").stat().st_size
        print(f"{b:12} {len(allb[b]):2} chapters {n:3} units  {size // 4:6} tokens  → {rel(WORK / b)}/units.md")
    print(f"{total} units in {len(ids)} batches")
    return 0


# ---------------------------------------------------------------- reports

def find_quote(slug: str, quote: str, items: dict[str, list[Item]], texts: dict[str, str]) -> tuple[bool, Item | None]:
    """(the quote is on the page, the item that holds it or None)."""
    q = squash_ws(quote)
    if not q or slug not in texts:
        return False, None
    for it in items[slug]:
        if q in squash_ws(it.text):
            return True, it
    return q in squash_ws(texts[slug]), None


def check_evidence(unit: Unit, ev: object, slugs: set[str], items, texts, errs: list[str], warns: list[str]) -> None:
    where = unit.id
    if not isinstance(ev, dict) or not isinstance(ev.get("page"), str) or not isinstance(ev.get("quote"), str):
        errs.append(f"{where}: an evidence entry needs page and quote")
        return
    slug, quote = ev["page"], ev["quote"]
    if slug not in slugs:
        errs.append(f"{where}: evidence page {slug!r} is not a wiki page")
        return
    if len(quote.split()) < 4:
        errs.append(f"{where}: evidence quote from {slug} is too short to show anything (4 words at least)")
        return
    found, it = find_quote(slug, quote, items, texts)
    if not found:
        errs.append(f"{where}: the quote is not on wiki/{slug}.md: {short(quote, 70)!r}")
        return
    if it is None:
        warns.append(f"{where}: the quote on {slug} spans more than one item")
        return
    if unit.kind in {"takeaway", "point"}:
        if not any(c == unit.chapter for c, _, _ in it.cites):
            warns.append(f"{where}: the quoted item on {slug}:{it.line} does not cite {unit.chapter}")
    elif touches(it, unit.chapter, unit.pages) is None:
        warns.append(f"{where}: the quoted item on {slug}:{it.line} cites no page of {pp(unit.pages)}")


def check_gap(unit: Unit, g: object, i: int, slugs: set[str], items, texts, resolved: bool,
              errs: list[str], warns: list[str], toc: dict) -> None:
    where = f"{unit.id} gap {i}"
    if not isinstance(g, dict):
        errs.append(f"{where}: not a mapping")
        return
    if not isinstance(g.get("what"), str) or len(g["what"].strip()) < 20:
        errs.append(f"{where}: what is required (a sentence, 20 characters at least)")
    if g.get("importance") not in IMPORTANCE:
        errs.append(f"{where}: importance must be one of {IMPORTANCE}")
    cite = g.get("cite")
    parsed = wk.parse_cite(cite) if isinstance(cite, str) and CITE_LIKE.fullmatch(cite.strip()) else None
    if not parsed:
        errs.append(f"{where}: cite must be one citation like [@chapter-id p.N]")
    else:
        for c, a, b, _ in parsed:
            lo, hi = toc[c]["pages"] if c in toc else (0, 0)
            if c not in toc or a < lo or b > hi:
                errs.append(f"{where}: cite {cite} lies outside the chapter")
            elif c != unit.chapter or a > unit.pages[1] or b < unit.pages[0]:
                warns.append(f"{where}: cite {cite} is not in {pp(unit.pages)} of {unit.chapter}")
    if g.get("action") not in ACTIONS:
        errs.append(f"{where}: action must be one of {ACTIONS}")
    elif g["action"] == "add" and g.get("page") not in slugs:
        errs.append(f"{where}: action add needs page: the slug of the page it belongs on")
    elif g["action"] == "backlog" and not isinstance(g.get("reason"), str):
        errs.append(f"{where}: action backlog needs reason: why no page takes it")
    res = g.get("resolution")
    if res is None:
        if resolved:
            errs.append(f"{where}: no resolution")
        return
    if not isinstance(res, dict) or res.get("kind") not in RESOLUTIONS:
        errs.append(f"{where}: resolution.kind must be one of {RESOLUTIONS}")
        return
    if not isinstance(res.get("note"), str) or not res["note"].strip():
        errs.append(f"{where}: resolution.note is required")
    if res["kind"] == "fixed":
        slug, quote = res.get("page"), res.get("quote")
        if slug not in slugs or not isinstance(quote, str):
            errs.append(f"{where}: a fixed gap needs resolution.page and resolution.quote")
        else:
            found, it = find_quote(slug, quote, items, texts)
            if not found:
                errs.append(f"{where}: the fix quote is not on wiki/{slug}.md: {short(quote, 70)!r}")
            elif it is not None and not any(c == unit.chapter for c, _, _ in it.cites):
                errs.append(f"{where}: the fixed line on {slug}:{it.line} does not cite {unit.chapter}")


def check_report(bid: str, chapters: list[str], rep: object, units: dict[str, list[Unit]], slugs: set[str],
                 items, texts, resolved: bool) -> tuple[list[str], list[str]]:
    errs: list[str] = []
    warns: list[str] = []
    if not isinstance(rep, dict):
        return ["not a mapping"], warns
    if rep.get("batch") != bid:
        errs.append(f"batch is {rep.get('batch')!r}, expected {bid!r}")
    want = {u.id: u for c in chapters for u in units[c]}
    toc = mf.load_toc()
    seen: set[str] = set()
    for r in rep.get("units") or []:
        if not isinstance(r, dict) or r.get("id") not in want:
            errs.append(f"unknown unit {r.get('id') if isinstance(r, dict) else r!r}")
            continue
        uid = r["id"]
        if uid in seen:
            errs.append(f"{uid}: more than one record")
            continue
        seen.add(uid)
        u = want[uid]
        v = r.get("verdict")
        if v not in VERDICTS:
            errs.append(f"{uid}: verdict must be one of {VERDICTS}")
            continue
        evidence = r.get("evidence") or []
        gaps = r.get("gaps") or []
        if v in {"covered", "partial"} and not evidence:
            errs.append(f"{uid}: {v} needs evidence")
        if v in {"missing", "no-rule"} and evidence:
            errs.append(f"{uid}: {v} cannot have evidence")
        if v in {"partial", "missing"} and not gaps:
            errs.append(f"{uid}: {v} needs gaps")
        if v in {"covered", "no-rule"} and gaps:
            errs.append(f"{uid}: {v} cannot have gaps")
        if v == "no-rule" and (not isinstance(r.get("reason"), str) or len(r["reason"].strip()) < 15):
            errs.append(f"{uid}: no-rule needs a reason")
        for ev in evidence:
            check_evidence(u, ev, slugs, items, texts, errs, warns)
        for i, g in enumerate(gaps, 1):
            check_gap(u, g, i, slugs, items, texts, resolved, errs, warns, toc)
    for uid in want:
        if uid not in seen:
            errs.append(f"{uid}: no record")
    return errs, warns


def cmd_check(a: argparse.Namespace) -> int:
    units = load_units()
    allb = batches(units)
    ids = a.batches or list(allb)
    unknown = [b for b in ids if b not in allb]
    if unknown:
        sys.exit("unknown batch: " + ", ".join(unknown))
    items, texts = load_wiki()
    slugs = {p["slug"] for p in mf.pages_of(mf.load_manifest())}
    bad = nw = missing = 0
    verdicts: Counter = Counter()
    for b in ids:
        path = REPORTS / f"{b}.yaml"
        if not path.exists():
            missing += 1
            print(f"{b:12} no report")
            continue
        rep = yaml.safe_load(path.read_text())
        errs, warns = check_report(b, allb[b], rep, units, slugs, items, texts, a.resolved)
        for r in (rep or {}).get("units") or [] if isinstance(rep, dict) else []:
            if isinstance(r, dict):
                verdicts[r.get("verdict")] += 1
        status = "ok" if not errs else f"{len(errs)} error(s)"
        print(f"{b:12} {status}" + (f", {len(warns)} warning(s)" if warns else ""))
        for e in errs:
            print(f"  error: {e}")
        for w in warns[: None if a.verbose else 5]:
            print(f"  warning: {w}")
        if warns and not a.verbose and len(warns) > 5:
            print(f"  … {len(warns) - 5} more warnings (--verbose)")
        bad += bool(errs)
        nw += len(warns)
    print(f"\n{len(ids) - missing - bad} of {len(ids)} reports ok, {bad} with errors, {missing} missing, {nw} warnings; verdicts: "
          + ", ".join(f"{k} {v}" for k, v in sorted(verdicts.items(), key=lambda x: str(x[0]))))
    return 1 if bad or missing else 0


def cmd_merge(_: argparse.Namespace) -> int:
    units = load_units()
    allb = batches(units)
    toc = mf.load_toc()
    all_units = {u.id: u for us in units.values() for u in us}
    rows: list[tuple[str, dict, dict]] = []
    verdicts: Counter = Counter()
    by_book: dict[str, Counter] = defaultdict(Counter)
    kinds: Counter = Counter()
    for b in allb:
        path = REPORTS / f"{b}.yaml"
        if not path.exists():
            continue
        rep = yaml.safe_load(path.read_text()) or {}
        for r in rep.get("units") or []:
            u = all_units.get(r.get("id"))
            if not u:
                continue
            verdicts[r["verdict"]] += 1
            by_book[toc[u.chapter]["book"]][r["verdict"]] += 1
            kinds[(u.kind, r["verdict"])] += 1
            for g in r.get("gaps") or []:
                rows.append((b, r, g))
    out = ["# Coverage report (Phase 6.4)", "",
           "Generated by `uv run tools/coverage.py merge`. Do not edit. Method: `tools/coverage.py` (module docstring), "
           f"rubric `{TEMPLATE}`.", "",
           f"Units: {len(all_units)}. Judged: {sum(verdicts.values())}.", "",
           "## Verdicts", "", "| Book | " + " | ".join(VERDICTS) + " | units |", "|---|" + "---|" * (len(VERDICTS) + 1)]
    for book in sorted(by_book):
        c = by_book[book]
        out.append(f"| {book} | " + " | ".join(str(c[v]) for v in VERDICTS) + f" | {sum(c.values())} |")
    out.append("| all | " + " | ".join(str(verdicts[v]) for v in VERDICTS) + f" | {sum(verdicts.values())} |")
    out += ["", "| Unit kind | " + " | ".join(VERDICTS) + " |", "|---|" + "---|" * len(VERDICTS)]
    for k in ("takeaway", "point", "tip", "section"):
        out.append(f"| {k} | " + " | ".join(str(kinds[(k, v)]) for v in VERDICTS) + " |")
    res: Counter = Counter()
    imp: Counter = Counter()
    for _, _, g in rows:
        res[(g.get("resolution") or {}).get("kind", "open")] += 1
        imp[g.get("importance")] += 1
    out += ["", "## Gaps", "",
            f"{len(rows)} gaps: " + ", ".join(f"{k} {v}" for k, v in sorted(imp.items(), key=str)) + ". Resolutions: "
            + ", ".join(f"{k} {v}" for k, v in sorted(res.items())) + ".", ""]
    if rows:
        out += ["| Unit | Importance | Gap | Cite | Action | Resolution |", "|---|---|---|---|---|---|"]
        for b, r, g in rows:
            rs = g.get("resolution") or {}
            where = f"`{rs['page']}`" if rs.get("page") else (f"`{g['page']}`" if g.get("page") else "")
            kind = rs.get("kind", "open")
            out.append(f"| `{r['id']}` | {g.get('importance')} | {short(str(g.get('what', '')).replace('|', '/'), 150)} | "
                       f"{g.get('cite', '')} | {g.get('action')} {('→ ' + g['page']) if g.get('page') else ''} | "
                       f"{kind} {where} |")
    nr = []
    for b in allb:
        path = REPORTS / f"{b}.yaml"
        if path.exists():
            for r in (yaml.safe_load(path.read_text()) or {}).get("units") or []:
                if r.get("verdict") == "no-rule":
                    nr.append(r)
    out += ["", f"## No rule ({len(nr)})", "", "Units the checkers found to hold nothing an agent could use.", ""]
    for r in nr:
        out.append(f"- `{r['id']}` ({all_units[r['id']].title}): {short(str(r.get('reason', '')), 160)}")
    MERGED.write_text("\n".join(out) + "\n")
    print(f"wrote {rel(MERGED)}: {sum(verdicts.values())} units judged, {len(rows)} gaps")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wiki", type=Path, help="read the wiki pages from this directory (a canary copy)")
    ap.add_argument("--work", type=Path, help="write the checker inputs here instead of meta/work/coverage")
    ap.add_argument("--reports", type=Path, help="read the reports from this directory instead of meta/verify/coverage")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("units")
    p.add_argument("chapters", nargs="*")
    p.add_argument("-v", "--verbose", action="store_true")
    p.set_defaults(fn=cmd_units)
    p = sub.add_parser("batches")
    p.set_defaults(fn=cmd_batches)
    p = sub.add_parser("prep")
    p.add_argument("batches", nargs="*")
    p.set_defaults(fn=cmd_prep)
    p = sub.add_parser("check")
    p.add_argument("batches", nargs="*")
    p.add_argument("--resolved", action="store_true", help="every gap needs a resolution")
    p.add_argument("-v", "--verbose", action="store_true")
    p.set_defaults(fn=cmd_check)
    p = sub.add_parser("merge")
    p.set_defaults(fn=cmd_merge)
    a = ap.parse_args()
    global WIKI, WORK, REPORTS
    WIKI = a.wiki.resolve() if a.wiki else WIKI
    WORK = a.work.resolve() if a.work else WORK
    REPORTS = a.reports.resolve() if a.reports else REPORTS
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
