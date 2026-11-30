#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf", "pyyaml"]
# ///
"""Phase 1.3: verify raw/chapters against the PDF. Independent of tools/extract.py (reads the PDF itself).

    uv run tools/verify_extract.py check                 # automatic checks; exit 1 on errors
    uv run tools/verify_extract.py check --chapter a11y-voiceover -v
    uv run tools/verify_extract.py sample --out DIR      # pages + markdown for the visual comparison
    uv run tools/verify_extract.py sample --out DIR --exclude OLD/pages.json --seed 2

check
  structure  frontmatter == toc.yaml; one anchor per page of the chapter, ascending; fences balanced;
             no soft hyphens, ligatures, U+FFFD, control chars; images resolve; footnotes pair up;
             tables rectangular; no chapter empty
  headings   every toc.yaml chapter title and section is a heading of the right level, in order, on its page (+-1)
  coverage   per page, the PDF's text (alphanumerics, lowercase, no page number, no footnote markers) is
             compared with the markdown of that page by 8-gram membership: >=99% per chapter or error.
             Code (Courier 11) is compared with fenced code, whitespace removed, punctuation kept.
  smells     prose that looks wrongly joined or split (warnings, for the visual pass)
sample
  picks ~40 pages weighted to code, lists, tables, footnotes, headings, boundary pages, images; renders
  each as pNNNN.png and writes the markdown of that page as pNNNN.md, plus pages.json.
"""
from __future__ import annotations

import argparse
import collections
import difflib
import json
import random
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "raw/best-in-class-ios-58.pdf"
TOC = ROOT / "raw/toc.yaml"
CH_DIR = ROOT / "raw/chapters"
ASSETS = ROOT / "raw/assets"

SHY = "­"
LIGS = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st"}
K_PROSE = 8
K_CODE = 8
CHAPTER_MIN = 0.99     # coverage threshold per chapter (error)
PAGE_WARN = 0.97       # per page (warning)
COVERAGE_SKIP = {"intro-contents"}  # dot leaders and page numbers; checked separately

ANCHOR = re.compile(r'^<a id="p(\d+)"></a>$')
FENCE = re.compile(r"^```")
HEADING = re.compile(r"^(#{1,6}) (.*)$")
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]*)\)")
FNREF = re.compile(r"\[\^([\w-]+)\]")
FNDEF = re.compile(r"^\[\^([\w-]+)\]:")


# ------------------------------------------------------------------ helpers

def alnum(s: str) -> str:
    s = s.replace(SHY, "")
    for a, b in LIGS.items():
        s = s.replace(a, b)
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s.lower() if c.isalnum())


def nospace(s: str) -> str:
    s = s.replace(SHY, "")
    for a, b in LIGS.items():
        s = s.replace(a, b)
    return "".join(s.split())


def kgram_coverage(ref: str, hyp: str, k: int) -> tuple[int, int]:
    """(# of ref chars covered by some k-gram that also occurs in hyp, len(ref))"""
    if len(ref) < k:
        return (len(ref), len(ref)) if ref in hyp else (0, len(ref))
    grams = {hyp[i:i + k] for i in range(len(hyp) - k + 1)}
    covered = bytearray(len(ref))
    for i in range(len(ref) - k + 1):
        if ref[i:i + k] in grams:
            for j in range(i, i + k):
                covered[j] = 1
    return sum(covered), len(ref)


def uncovered(ref: str, hyp: str, k: int, width: int = 70, limit: int = 3) -> list[str]:
    """Runs of ref not covered by any k-gram of hyp, for -v output."""
    grams = {hyp[i:i + k] for i in range(len(hyp) - k + 1)}
    covered = bytearray(len(ref))
    for i in range(len(ref) - k + 1):
        if ref[i:i + k] in grams:
            covered[i:i + k] = b"\x01" * k
    out, i = [], 0
    while i < len(ref) and len(out) < limit:
        if not covered[i]:
            j = i
            while j < len(ref) and not covered[j]:
                j += 1
            out.append(ref[max(0, i - 8):min(len(ref), j + 8)][:width])
            i = j
        else:
            i += 1
    return out


@dataclass
class Page:
    n: int
    lines: list[tuple[int, str]] = field(default_factory=list)   # (line index in file, text)
    code: list[str] = field(default_factory=list)                # code lines in fences
    prose: list[str] = field(default_factory=list)               # everything outside fences


@dataclass
class Chapter:
    id: str
    text: str
    meta: dict
    body: list[str]
    pages: dict[int, Page]
    anchors: list[int]
    headings: list[tuple[int, int, str, int]]   # (line no, level, title, page)
    fence_ok: bool
    code_pages: set[int]


def transcription_lines(body: list[str]) -> set[int]:
    """Indices of the `> Transcription:` blockquotes that raw/image-alt.yaml adds below an image. They describe
    pictures and are not in the PDF's text layer, so the text oracles and smell checks leave them out."""
    skip: set[int] = set()
    inside = False
    for i, ln in enumerate(body):
        if ln == "> Transcription:":
            inside = True
        elif inside and not ln.startswith(">"):
            inside = False
        if inside:
            skip.add(i)
    return skip


def load_chapter(cid: str) -> Chapter:
    text = (CH_DIR / f"{cid}.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = yaml.safe_load(m.group(1)) if m else {}
    body = text[m.end():].split("\n") if m else text.split("\n")
    pages: dict[int, Page] = {}
    anchors: list[int] = []
    headings = []
    cur = None
    in_fence = False
    fence_ok = True
    code_pages = set()
    skip = transcription_lines(body)
    for i, ln in enumerate(body):
        if i in skip:
            continue
        if not in_fence and (a := ANCHOR.match(ln)):
            cur = int(a.group(1))
            anchors.append(cur)
            pages.setdefault(cur, Page(cur))
            continue
        if FENCE.match(ln):
            in_fence = not in_fence
            if in_fence and cur is not None:
                code_pages.add(cur)
            if cur is not None:
                pages[cur].lines.append((i, ln))
            continue
        if cur is None:
            continue
        pg = pages[cur]
        if (fd := FNDEF.match(ln)) and (fp := re.match(r"(\d+)-\d+$", fd.group(1))) and int(fp.group(1)) in pages and not in_fence:
            pg = pages[int(fp.group(1))]   # a footnote definition belongs to the page it was printed on
        pg.lines.append((i, ln))
        if in_fence:
            pg.code.append(ln)
        else:
            pg.prose.append(ln)
            if h := HEADING.match(ln):
                headings.append((i, len(h.group(1)), h.group(2).strip(), cur))
    if in_fence:
        fence_ok = False
    return Chapter(cid, text, meta, body, pages, anchors, headings, fence_ok, code_pages)


def strip_md(lines: list[str]) -> str:
    """prose markdown -> text whose alnum() is comparable to the PDF's"""
    out = []
    for ln in lines:
        ln = IMAGE.sub(" ", ln)
        ln = FNDEF.sub("", ln)
        ln = FNREF.sub("", ln)
        out.append(ln)
    return "\n".join(out)


# ------------------------------------------------------------------ PDF oracle

def pdf_page_text(page: pymupdf.Page, pn: int) -> tuple[str, str]:
    """(prose text, code text) of a PDF page. Dropped on purpose: the page number, footnote markers
    (superscript spans) and the book heading (Avenir Bold 32), which is not part of any chapter."""
    prose, code = [], []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for ln in b["lines"]:
            spans = [s for s in ln["spans"] if not (s["flags"] & 1) and s["size"] < 30]
            txt = "".join(s["text"] for s in spans)
            if not txt.strip() or (txt.strip() == str(pn) and ln["bbox"][1] > 700):
                continue
            if any(s["font"].startswith(("Courier", "Menlo")) and 10.5 <= s["size"] <= 11.5 and s["text"].strip() for s in spans):
                code.append(txt)
            else:
                prose.append(txt)
    return "\n".join(prose), "\n".join(code)


# ------------------------------------------------------------------ checks

class Report:
    def __init__(self, verbose: bool):
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.verbose = verbose

    def err(self, cid: str, msg: str):
        self.errors.append(f"{cid}: {msg}")

    def warn(self, cid: str, msg: str):
        self.warnings.append(f"{cid}: {msg}")


def chapters_of(toc: dict) -> list[dict]:
    return [c for b in toc["books"] for c in b["chapters"]]


def check_structure(ch: dict, c: Chapter, rep: Report) -> None:
    cid = ch["id"]
    lo, hi = ch["pages"]
    book = cid.split("-")[0]
    if c.meta.get("id") != cid or c.meta.get("title") != ch["title"] or c.meta.get("book") != book or list(c.meta.get("pages", [])) != [lo, hi]:
        rep.err(cid, f"frontmatter {c.meta} does not match toc ({cid}, {ch['title']!r}, {book}, [{lo}, {hi}])")
    if not c.fence_ok:
        rep.err(cid, "unbalanced code fence")
    # anchors: ascending, unique, covering the page range
    if c.anchors != sorted(set(c.anchors)):
        rep.err(cid, f"page anchors not strictly ascending/unique: {c.anchors[:12]}…")
    expected = set(range(lo, hi + 1))
    missing = sorted(expected - set(c.anchors))
    extra = sorted(set(c.anchors) - expected)
    if extra:
        rep.err(cid, f"anchors outside the chapter range: {extra}")
    if missing:
        rep.warn(cid, f"no anchor for pages {missing} (no text of this chapter there?)")
    if c.anchors and c.anchors[0] != lo:
        rep.err(cid, f"first anchor p{c.anchors[0]}, chapter starts p{lo}")
    # characters
    for name, pat in (("soft hyphen", SHY), ("U+FFFD", "�")):
        if pat in c.text:
            rep.err(cid, f"contains {name} x{c.text.count(pat)}")
    for lg in LIGS:
        if lg in c.text:
            rep.err(cid, f"contains ligature {lg!r} x{c.text.count(lg)}")
    ctrl = [ch2 for ch2 in c.text if unicodedata.category(ch2) in ("Cc", "Cf") and ch2 not in "\n\t"]
    if ctrl:
        rep.err(cid, f"control/format chars: {sorted({hex(ord(x)) for x in ctrl})}")
    # images
    for i, ln in enumerate(c.body):
        for m in IMAGE.finditer(ln):
            tgt = (CH_DIR / m.group(1)).resolve()
            if not tgt.exists():
                rep.err(cid, f"image link does not resolve: {m.group(1)}")
    # footnotes
    refs = set(FNREF.findall("\n".join(FNDEF.sub("", ln) for ln in strip_fences(c.body))))
    defs = {m.group(1) for ln in c.body if (m := FNDEF.match(ln))}
    if refs - defs:
        rep.err(cid, f"footnote refs without definition: {sorted(refs - defs)}")
    if defs - refs:
        rep.err(cid, f"footnote definitions never referenced: {sorted(defs - refs)}")
    # tables
    block: list[str] = []
    for _, ln in strip_fences(c.body, keep_idx=True):
        if ln.startswith("|"):
            block.append(ln)
        elif ANCHOR.match(ln):
            continue            # a table may cross a page break
        elif block:
            check_table(cid, block, rep)
            block = []
    if block:
        check_table(cid, block, rep)
    # empty chapter
    words = len(re.findall(r"\w+", "\n".join(strip_fences(c.body))))
    if words < 20:
        rep.err(cid, f"nearly empty: {words} words outside code")


def strip_fences(body: list[str], keep_idx: bool = False):
    out, inside = [], False
    for i, ln in enumerate(body):
        if FENCE.match(ln):
            inside = not inside
            continue
        if not inside:
            out.append((i, ln) if keep_idx else ln)
    return out


def check_table(cid: str, rows: list[str], rep: Report) -> None:
    def cells(r):
        return len(re.split(r"(?<!\\)\|", r.strip().strip("|")))
    counts = {cells(r) for r in rows}
    if len(counts) != 1 or len(rows) < 3:
        rep.err(cid, f"table not rectangular or too short: {rows[0][:60]!r} cols={sorted(counts)} rows={len(rows)}")


def check_headings(ch: dict, c: Chapter, rep: Report) -> None:
    cid = ch["id"]
    lo, _ = ch["pages"]
    h1 = [h for h in c.headings if h[1] == 1]
    if cid not in ("intro-contents",):
        if len(h1) != 1:
            rep.err(cid, f"{len(h1)} level-1 headings (want exactly 1): {[h[2] for h in h1][:3]}")
        elif alnum(h1[0][2]) != alnum(ch["title"]):
            rep.err(cid, f"chapter heading {h1[0][2]!r} != toc title {ch['title']!r}")
    pos = 0
    for s in ch.get("sections", []):
        want = alnum(s["title"])
        lvl = s["level"] + 1
        for j in range(pos, len(c.headings)):
            _, hl, ht, hp = c.headings[j]
            if hl == lvl and alnum(ht) == want and abs(hp - s["page"]) <= 1:
                pos = j + 1
                break
        else:
            found = [(hl, hp) for _, hl, ht, hp in c.headings if alnum(ht) == want]
            rep.err(cid, f"section {s['title']!r} (level {lvl}, p{s['page']}) not found in order; headings with that text: {found}")
    for _, hl, ht, _ in c.headings:
        if hl > 3:
            rep.warn(cid, f"unexpected heading level {hl}: {ht!r}")


def check_coverage(ch: dict, chapters: dict[str, Chapter], doc: pymupdf.Document, rep: Report, stats: dict, verbose: bool) -> None:
    cid = ch["id"]
    c = chapters[cid]
    lo, hi = ch["pages"]
    tot_cov = tot_len = ctot_cov = ctot_len = ex_cov = ex_len = 0
    order_bad = []
    for pn in range(lo, hi + 1):
        pg = c.pages.get(pn)
        if pg is None:
            continue
        ptxt, ctxt = pdf_page_text(doc[pn - 1], pn)
        # a shared boundary page is split between two chapters: compare against both halves
        others = [chapters[o["id"]] for o in stats["toc_chapters"] if o["id"] != cid and o["pages"][0] <= pn <= o["pages"][1] and pn in chapters[o["id"]].pages]
        mine_prose = alnum(strip_md(pg.prose))
        prev_tail = alnum(strip_md(c.pages[pn - 1].prose))[-40:] if pn - 1 in c.pages else ""   # split words stay before the anchor
        all_prose = mine_prose + prev_tail + "".join(alnum(strip_md(o.pages[pn].prose)) for o in others)
        ref = alnum(ptxt)
        # coverage of this chapter's half: PDF chars that appear in ANY half; split halves are credited
        # to the chapter owning the first half (the page's other owner credits the rest)
        cov, n = kgram_coverage(ref, all_prose, K_PROSE)
        # precision: this chapter's text must be supported by the PDF page
        ecov, en = kgram_coverage(mine_prose, ref, K_PROSE)
        tot_cov += cov
        tot_len += n
        ex_cov += ecov
        ex_len += en
        cref = nospace(ctxt)
        if cref:
            # a fence never spans a page break; a line the PDF wrapped across one stays in the fence it began in
            prev_code = nospace("\n".join(c.pages[pn - 1].code))[-200:] if pn - 1 in c.pages else ""
            chyp = nospace("\n".join(pg.code)) + prev_code + "".join(nospace("\n".join(o.pages[pn].code)) for o in others)
            ccov, cn = kgram_coverage(cref, chyp, K_CODE)
            ctot_cov += ccov
            ctot_len += cn
            if cn - ccov > 12 and ccov / cn < 0.97:
                rep.err(cid, f"p{pn}: code on this page is {ccov / cn:.1%} covered ({cn - ccov} of {cn} chars missing), e.g. {uncovered(cref, chyp, K_CODE)}")
        if n >= 200 and cov / n < PAGE_WARN:
            rep.warn(cid, f"p{pn}: text coverage {cov / n:.1%} ({n - cov} of {n} chars missing), e.g. {uncovered(ref, all_prose, K_PROSE)}")
        if en >= 200 and ecov / en < PAGE_WARN:
            rep.warn(cid, f"p{pn}: {en - ecov} of {en} output chars not found on the PDF page ({ecov / en:.1%} supported), e.g. {uncovered(mine_prose, ref, K_PROSE)}")
        if n >= 300 and not others:
            r = difflib.SequenceMatcher(None, ref, all_prose, autojunk=False).ratio()
            if r < 0.93:
                order_bad.append((pn, round(r, 3)))
    cov_ratio = tot_cov / tot_len if tot_len else 1.0
    stats["coverage"][cid] = (cov_ratio, tot_len, ex_cov / ex_len if ex_len else 1.0, ctot_cov / ctot_len if ctot_len else 1.0, ctot_len)
    if cov_ratio < CHAPTER_MIN:
        rep.err(cid, f"text coverage {cov_ratio:.2%} < {CHAPTER_MIN:.0%}")
    if ctot_len and ctot_cov / ctot_len < CHAPTER_MIN:
        rep.err(cid, f"code coverage {ctot_cov / ctot_len:.2%} < {CHAPTER_MIN:.0%} ({ctot_len - ctot_cov} of {ctot_len} chars)")
    if order_bad:
        rep.warn(cid, f"text order differs from the PDF on pages {order_bad[:8]} (page, similarity)")


CODE_CHAR = 6.6         # Courier 11 advance


def pdf_code_lines(page: pymupdf.Page) -> list[tuple[int, str]]:
    """(indent in columns, text) for every code line of a PDF page. A tab is its own whitespace-only PDF line on the baseline
    of the code after it, so lines are grouped by baseline. The indent is the distance of the first character that is not blank
    from the left edge of the code block (70.9 on the page, further right in a list item)."""
    rows: dict[int, list[tuple[float, str]]] = collections.defaultdict(list)
    for b in page.get_text("rawdict")["blocks"]:
        if b["type"] != 0:
            continue
        for ln in b["lines"]:
            if not any(s["font"].startswith(("Courier", "Menlo")) and 10.5 <= s["size"] <= 11.5 for s in ln["spans"]):
                continue
            for s in ln["spans"]:
                for ch in s.get("chars", []):
                    rows[round(ln["bbox"][1] / 4)].append((ch["bbox"][0], ch["c"]))
    out: list[tuple[int, str]] = []
    run: list[int] = []

    def flush() -> None:
        if not run:
            return
        origin = min(x for y in run for x, _ in rows[y])
        for y in run:
            chars = sorted(rows[y])
            first = next((x for x, c in chars if c.strip()), None)
            if first is not None:
                out.append((round((first - origin) / CODE_CHAR), "".join(c for _, c in chars).strip()))
        run.clear()

    for y in sorted(rows):
        if run and (y - run[-1]) * 4 > 24:      # more than a blank line apart: another block
            flush()
        run.append(y)
    flush()
    return out


def check_indent(ch: dict, c: Chapter, doc: pymupdf.Document, rep: Report) -> None:
    """Every code line that starts a line in the PDF keeps its indentation in the markdown."""
    cid = ch["id"]
    lo, hi = ch["pages"]
    bad = []
    n_checked = 0
    for pn in range(lo, hi + 1):
        pg = c.pages.get(pn)
        if pg is None or not pg.code:
            continue
        md = [(len(x) - len(x.lstrip(" ")), x.strip()) for x in pg.code]
        j = 0
        for ind, text in pdf_code_lines(doc[pn - 1]):
            key = nospace(text)         # the whole PDF line: a wrapped tail must not match a look-alike line
            if len(key) < 6:
                continue
            for k in range(j, min(j + 8, len(md))):
                if nospace(md[k][1]).startswith(key):
                    n_checked += 1
                    if md[k][0] != ind:
                        bad.append(f"p{pn}: {text[:40]!r} is indented {ind}, markdown has {md[k][0]}")
                    j = k + 1
                    break
    if bad:
        rep.err(cid, f"{len(bad)} code lines lose their indentation, e.g. {bad[:2]}")


SMELLS = [
    ("unjoined hyphenation", re.compile(r"\w-$")),
    ("space before punctuation", re.compile(r"\w [,.;:!?](?:\s|$)")),
    ("space inside bracket", re.compile(r"[(\[] \w|\w [)\]]")),
    ("double space", re.compile(r"\S  +\S")),
    ("glued sentence", re.compile(r"[a-z][.!?][A-Z][a-z]")),
    ("stray tab", re.compile(r"\t")),
    ("odd backticks", None),
    ("odd bold markers", None),
]


CODE_SMELLS = [("backslash-space in string literal", re.compile(r"\\ \("))]   # `\ (x)`: a wrapped string interpolation
INLINE_CODE = re.compile(r"`([^`\n]+)`")


def check_smells(ch: dict, c: Chapter, rep: Report, stats: dict, doc: pymupdf.Document) -> None:
    cid = ch["id"]
    counts = collections.Counter()
    ex = {}
    inside = False
    suspects: list[str] = []
    skip = transcription_lines(c.body)
    for i, ln in enumerate(c.body):
        if i in skip:
            continue
        if FENCE.match(ln):
            inside = not inside
            continue
        if inside:
            for name, pat in CODE_SMELLS:
                if pat.search(ln):
                    counts[name] += 1
                    ex.setdefault(name, ln.strip()[:100])
        else:
            for m in INLINE_CODE.finditer(ln):
                tok = m.group(1).strip()
                if tok.count("-") == 1 and re.search(r"[a-z]-[A-Z]", tok):     # camelCase broken by one hyphen
                    suspects.append(tok)
    if suspects:        # camelCase broken by a hyphen (`UIAccessibility-Action`), unless the PDF itself prints that hyphen
        lo, hi = ch["pages"]
        pdf = "".join(doc[pn - 1].get_text().replace(SHY, "") for pn in range(lo, hi + 1))
        for tok in suspects:
            if tok not in pdf:
                counts["hyphen inside inline identifier"] += 1
                ex.setdefault("hyphen inside inline identifier", tok)
    pdf_flat: list[str] = []      # the chapter's PDF text, whitespace collapsed; loaded when a smell needs checking

    def in_pdf(snippet: str) -> bool:
        if not pdf_flat:
            lo, hi = ch["pages"]
            pdf_flat.append(re.sub(r"\s+", " ", "".join(doc[pn - 1].get_text() + " " for pn in range(lo, hi + 1)).replace(SHY, "")))
        return re.sub(r"\s+", " ", snippet) in pdf_flat[0]

    for i, ln in strip_fences(c.body, keep_idx=True):
        if i in skip or ANCHOR.match(ln) or ln.startswith("|") or IMAGE.search(ln):
            continue
        plain = re.sub(r"`[^`]*`", "X", ln)
        for name, pat in SMELLS:
            if pat is not None:
                m = pat.search(ln if name == "stray tab" else plain)
                hit = bool(m)
                if hit and name in ("space before punctuation", "space inside bracket"):
                    # the book prints some of these itself ("Apollo , by"); only a space the PDF lacks is ours
                    bare = ln.replace("`", "").replace("*", "").replace("\\", "")
                    m2 = pat.search(bare)
                    if m2 and in_pdf(bare[max(0, m2.start() - 12):m2.end() + 4]):
                        hit = False
            elif name == "odd backticks":
                hit = ln.count("`") % 2 == 1 and "\\`" not in ln
            else:
                hit = plain.count("**") % 2 == 1
            if hit:
                counts[name] += 1
                ex.setdefault(name, ln.strip()[:100])
    for name, n in counts.items():
        stats["smells"][name] += n
        rep.warn(cid, f"smell '{name}' x{n}, e.g. {ex[name]!r}")


# ------------------------------------------------------------------ check command

def cmd_check(args) -> int:
    toc = yaml.safe_load(TOC.read_text())
    chs = chapters_of(toc)
    if args.chapter:
        chs_run = [c for c in chs if c["id"] in args.chapter]
    else:
        chs_run = chs
    rep = Report(args.verbose)
    files = {p.stem for p in CH_DIR.glob("*.md")}
    for c in chs:
        if c["id"] not in files:
            rep.err(c["id"], "no file in raw/chapters/")
    for f in sorted(files - {c["id"] for c in chs}):
        rep.err(f, "file not in toc.yaml")
    chapters = {c["id"]: load_chapter(c["id"]) for c in chs if c["id"] in files}
    doc = pymupdf.open(PDF)
    stats = {"coverage": {}, "smells": collections.Counter(), "toc_chapters": chs}
    for ch in chs_run:
        if ch["id"] not in chapters:
            continue
        c = chapters[ch["id"]]
        check_structure(ch, c, rep)
        check_headings(ch, c, rep)
        if ch["id"] not in COVERAGE_SKIP:
            check_coverage(ch, chapters, doc, rep, stats, args.verbose)
        check_smells(ch, c, rep, stats, doc)
        check_indent(ch, c, doc, rep)
    # intro-contents: every chapter title appears
    if "intro-contents" in chapters and (not args.chapter or "intro-contents" in args.chapter):
        t = alnum(chapters["intro-contents"].text)
        miss = [c["title"] for c in chs if c["id"] not in ("intro-contents", "journal-intro") and alnum(c["title"]) not in t]
        if miss:
            rep.err("intro-contents", f"{len(miss)} chapter titles missing: {miss[:5]}")
    # toc invariants relevant to the output
    n_words = sum(len(re.findall(r"\w+", c.text)) for c in chapters.values())

    # ---- report
    print(f"checked {len(chs_run)} chapters ({n_words:,} words)")
    if stats["coverage"]:
        cov = stats["coverage"]
        tl = sum(v[1] for v in cov.values())
        tc = sum(v[0] * v[1] for v in cov.values())
        cl = sum(v[4] for v in cov.values())
        cc = sum(v[3] * v[4] for v in cov.values())
        worst = sorted(cov.items(), key=lambda kv: kv[1][0])[:5]
        print(f"text coverage {tc / tl:.3%} of {tl:,} chars; code coverage {cc / cl:.3%} of {cl:,} chars")
        print("lowest text coverage: " + ", ".join(f"{k} {v[0]:.2%}" for k, v in worst))
        sup = sorted(cov.items(), key=lambda kv: kv[1][2])[:3]
        print("least supported output: " + ", ".join(f"{k} {v[2]:.2%}" for k, v in sup))
    if stats["smells"]:
        print("smells (warnings): " + ", ".join(f"{k} {v}" for k, v in stats["smells"].most_common()))
    limit = None if args.verbose else 25
    for label, items in (("ERRORS", rep.errors), ("WARNINGS", rep.warnings)):
        if items:
            print(f"\n{label} ({len(items)})")
            for m in items[:limit]:
                print("  " + m)
            if limit and len(items) > limit:
                print(f"  … {len(items) - limit} more (use -v)")
    print(f"\n{len(rep.errors)} errors, {len(rep.warnings)} warnings")
    return 1 if rep.errors else 0


# ------------------------------------------------------------------ sample command

def page_features(chapters: dict[str, Chapter], toc_chs: list[dict]) -> dict[int, dict]:
    owners = collections.defaultdict(list)
    for cid, c in chapters.items():
        for pn in c.pages:
            owners[pn].append(cid)
    feats = {}
    for pn, cids in owners.items():
        f = dict(code=0, bullets=0, numbered=0, table=0, fn=0, headings=0, images=0, words=0,
                 split_para=False, spans_code=False, boundary=len(cids) > 1, chapters=cids)
        for cid in cids:
            c = chapters[cid]
            pg = c.pages[pn]
            f["code"] += sum(1 for x in pg.code if x.strip())
            for _, ln in pg.lines:
                if re.match(r"^[-*] ", ln):
                    f["bullets"] += 1
                elif re.match(r"^\d+\. ", ln):
                    f["numbered"] += 1
                elif ln.startswith("|"):
                    f["table"] += 1
                elif FNDEF.match(ln):
                    f["fn"] += 1
                elif HEADING.match(ln):
                    f["headings"] += 1
                f["images"] += len(IMAGE.findall(ln))
            f["words"] += len(re.findall(r"\w+", " ".join(pg.prose)))
            # paragraph split by the anchor: last prose line before the anchor has no terminal punctuation
            if pn - 1 in c.pages and c.pages[pn - 1].prose:
                prev = [x for x in c.pages[pn - 1].prose if x.strip()]
                if prev and not re.search(r"[.!?:)\"”’`]$", prev[-1]) and not prev[-1].startswith(("#", "|", "!")):
                    f["split_para"] = True
        feats[pn] = f
    return feats


def cmd_sample(args) -> int:
    toc = yaml.safe_load(TOC.read_text())
    chs = chapters_of(toc)
    chapters = {c["id"]: load_chapter(c["id"]) for c in chs}
    feats = page_features(chapters, chs)
    rng = random.Random(args.seed)
    excluded = set()
    for ex in args.exclude or []:
        excluded |= {p["page"] for p in json.loads(Path(ex).read_text())}
    picked: dict[int, str] = {p: "recheck" for p in (int(x) for x in args.include.split(",") if x.strip())} if args.include else {}
    used_ch: dict[str, list[str]] = collections.defaultdict(list)

    def pick(cat: str, n: int, score, pool=None, top: int = 60, per_chapter: int = 1):
        if n <= 0:
            return
        pool = [p for p in (pool or feats) if p not in picked and p not in excluded and score(feats[p]) > 0
                and feats[p]["words"] + feats[p]["code"] > 10]
        pool.sort(key=lambda p: (-score(feats[p]), p))
        cands = pool[:top]
        rng.shuffle(cands)
        got = 0
        for p in cands:
            ch = feats[p]["chapters"][0]
            if p in picked or sum(1 for c in used_ch[cat] if c == ch) >= per_chapter:
                continue
            picked[p] = cat
            used_ch[cat].append(ch)
            got += 1
            if got == n:
                break

    pick("code-heavy", 8, lambda f: f["code"])
    pick("code+prose", 4, lambda f: min(f["code"], 12) * min(f["words"], 150))
    pick("numbered-list", 3, lambda f: f["numbered"])
    pick("bullet-list", 3, lambda f: f["bullets"])
    pick("table", 14, lambda f: f["table"], per_chapter=3)     # every table in the book is a candidate
    pick("footnote", 3, lambda f: f["fn"] * 100 + f["words"])
    pick("headings", 4, lambda f: f["headings"])
    pick("boundary", 4, lambda f: f["boundary"] * 1000 + f["words"])
    pick("images", 3, lambda f: f["images"] * 100 + f["words"])
    pick("split-paragraph", 2, lambda f: f["split_para"] * 1000 + f["words"])
    prose = [p for p in feats if feats[p]["code"] == 0 and feats[p]["table"] == 0 and feats[p]["words"] > 150]
    pick("prose", max(0, args.n - len(picked)), lambda f: rng.random(), pool=prose, top=len(prose))

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF)
    manifest = []
    for pn in sorted(picked):
        pix = doc[pn - 1].get_pixmap(dpi=args.dpi)
        pix.save(out / f"p{pn:04d}.png")
        parts = []
        for cid in feats[pn]["chapters"]:
            c = chapters[cid]
            pg = c.pages[pn]
            parts.append(f"<!-- chapter {cid}, page {pn} -->\n" + "\n".join(ln for _, ln in pg.lines) + "\n")
        (out / f"p{pn:04d}.md").write_text("\n".join(parts), encoding="utf-8")
        manifest.append({"page": pn, "category": picked[pn], "chapters": feats[pn]["chapters"]})
    (out / "pages.json").write_text(json.dumps(manifest, indent=1))
    print(f"{len(manifest)} pages in {out}")
    print(collections.Counter(m["category"] for m in manifest))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--chapter", action="append")
    c.add_argument("-v", "--verbose", action="store_true")
    s = sub.add_parser("sample")
    s.add_argument("--out", required=True)
    s.add_argument("--n", type=int, default=56)
    s.add_argument("--include", help="comma-separated pages to take in any case (pages that had a defect)")
    s.add_argument("--seed", type=int, default=1)
    s.add_argument("--dpi", type=int, default=110)
    s.add_argument("--exclude", action="append", help="pages.json of an earlier round")
    args = ap.parse_args()
    return cmd_check(args) if args.cmd == "check" else cmd_sample(args)


if __name__ == "__main__":
    sys.exit(main())
