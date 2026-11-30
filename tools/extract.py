#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf", "pyyaml"]
# ///
"""PDF -> raw/chapters/<id>.md + raw/assets/pNNNN-k.png

Font-aware extraction of "A Best-in-Class iOS App". Format: AGENTS.md ("raw/chapters").

    uv run tools/extract.py                  # everything
    uv run tools/extract.py --chapter a11y-voiceover --no-images
    uv run tools/extract.py --out /tmp/x     # write somewhere else (chapters/ + assets/)

Optional input raw/image-alt.yaml (committed; written in Phase 1.4) maps an image id to
{class, alt, transcription}; it is injected into the image links so the rebuild keeps it.

How the PDF is read (see log.md, Phase 1.2):
  AvenirNext-Regular 12            body            Courier 11            code block line
  Courier 12 (and Bold/Italic)     inline code     Avenir Bold 32/24     book / chapter heading
  Avenir Bold 18 and 15            section heading Avenir Bold 12, whole line, listed in toc.yaml -> level 2
  Avenir 9 + superscript marker    footnote        U+00AD                soft hyphen (dropped)
"""
from __future__ import annotations

import argparse
import collections
import json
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
ALT = ROOT / "raw/image-alt.yaml"

SHY = "­"
LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st"}
BODY_X = 71.0  # left margin of body text
CODE_CHAR = 6.6   # Courier 11 advance
CODE_RIGHT = 528.0  # code lines never reach past x=526


# ---------------------------------------------------------------- parsing

@dataclass
class Span:
    text: str
    font: str
    size: float
    flags: int

    @property
    def code(self) -> bool:
        return self.font.startswith(("Courier", "Menlo"))

    @property
    def bold(self) -> bool:
        return "Bold" in self.font and not self.code

    @property
    def italic(self) -> bool:
        return ("Italic" in self.font or bool(self.flags & 2)) and not self.code

    @property
    def sup(self) -> bool:
        return bool(self.flags & 1) and self.size < 10


@dataclass
class Line:
    page: int
    x0: float
    y0: float
    y1: float
    spans: list[Span]
    kind: str = "para"      # para list code head fn image skip
    size: float = 12.0      # dominant size
    level: int = 0          # heading size class (32/24/18/15/12)
    k: int = 0              # image index on the page
    bbox: tuple = ()
    x1: float = 0.0
    cand: bool = False      # could be a level-2 heading (italic or code-font line); toc.yaml decides

    @property
    def text(self) -> str:
        return "".join(s.text for s in self.spans)


def clean(t: str) -> str:
    t = t.replace(SHY, "").replace(" ", " ").replace(" ", " ").replace(" ", " ")
    for k, v in LIGATURES.items():
        t = t.replace(k, v)
    return t


def key(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", clean(s)).lower())


def parse_page(page: pymupdf.Page, pn: int) -> list[Line]:
    out: list[Line] = []
    k = 0
    for b in page.get_text("dict")["blocks"]:
        if b["type"] == 1:
            k += 1
            out.append(Line(pn, b["bbox"][0], b["bbox"][1], b["bbox"][3], [], "image", k=k, bbox=tuple(b["bbox"])))
            continue
        for l in b["lines"]:
            spans = [Span(clean(s["text"]), s["font"], s["size"], s["flags"]) for s in l["spans"]]
            spans = [s for s in spans if s.text != ""]
            if not spans:
                continue
            ln = Line(pn, l["bbox"][0], l["bbox"][1], l["bbox"][3], spans, x1=l["bbox"][2])
            classify(ln)
            out.append(ln)
    out = fold_into_code(out)
    out = [l for l in out if not (l.kind == "image" and l.bbox[2] - l.bbox[0] < 24 and l.bbox[3] - l.bbox[1] < 24)]
    if pn > 5:
        out = find_tables(out)
    k = 0
    for l in out:
        if l.kind == "image":
            k += 1
            l.k = k
    return out


def fold_into_code(lines: list[Line]) -> list[Line]:
    """Emoji and CJK fragments inside a code line arrive as their own PDF lines on the same baseline."""
    keep: list[Line] = []
    for n in lines:
        host = None
        if n.kind in ("para", "skip") and n.spans and not any(s.font.startswith("AvenirNext") for s in n.spans):
            for c in lines:
                if c.kind == "code" and c.spans and abs(c.y0 - n.y0) < 5 and n.x0 >= c.x1 - 2 and c.x1 > 0:
                    host = c
        if host is None:
            keep.append(n)
            continue
        gap = round((n.x0 - host.x1) / CODE_CHAR)
        if gap > 0:
            host.spans.append(Span(" " * gap, "CourierNewPSMT", 11, 12))
        host.spans += n.spans
        host.x1 = n.x1
    return keep


def find_tables(lines: list[Line]) -> list[Line]:
    """Cells of a table are separate PDF lines that share a baseline. Replace them by one Line(kind='table')."""
    cand = [l for l in lines if l.kind in ("para", "head") and l.y0 < 700 and l.spans]
    rows: list[list[Line]] = []
    for l in sorted(cand, key=lambda l: (l.y0, l.x0)):
        if rows and abs(rows[-1][0].y0 - l.y0) < 6:
            rows[-1].append(l)
        else:
            rows.append([l])
    for r in rows:
        r.sort(key=lambda l: l.x0)
    tables: list[list[list[Line]]] = []
    cur: list[list[Line]] | None = None
    for r in rows:
        multi = len(r) >= 2 and all(b.x0 > a.x1 + 6 for a, b in zip(r, r[1:]))
        if multi:
            if cur is not None and r[0].y0 - cur[-1][-1].y1 < 40:
                cur.append(r)
            else:
                cur = [r]
                tables.append(cur)
        elif cur is not None and len(r) == 1:
            cols = [c.x0 for c in cur[0]]
            last_y = max(c.y0 for c in cur[-1])
            if any(abs(r[0].x0 - x) < 4 for x in cols) and r[0].y0 - last_y <= 20 and r[0].x1 < 541:
                cur[-1].append(r[0])        # wrapped cell
            else:
                cur = None
        else:
            cur = None
    tables = [t for t in tables if len(t) >= 2]
    if not tables:
        return lines
    member = {id(c): t for t in tables for r in t for c in r}
    out: list[Line] = []
    done: set[int] = set()
    for l in lines:
        t = member.get(id(l))
        if t is None:
            out.append(l)
            continue
        if id(t) in done:
            continue
        done.add(id(t))
        cells = [c for r in t for c in r]
        tl = Line(l.page, min(c.x0 for c in cells), min(c.y0 for c in cells), max(c.y1 for c in cells), [], "table")
        tl.rows = t  # type: ignore[attr-defined]
        out.append(tl)
    return out


def classify(ln: Line) -> None:
    text = ln.text
    real = [s for s in ln.spans if s.text.strip()]
    # running page number
    if ln.y0 > 700 and text.strip().isdigit() and int(text.strip()) == ln.page:
        ln.kind = "skip"
        return
    if not real:
        # whitespace-only Courier 11 is a blank line inside code; anything else is a spacer
        if ln.spans and all(s.code and abs(s.size - 11) < 0.6 for s in ln.spans):
            ln.kind = "code"
        else:
            ln.kind = "skip"
        return
    if any(s.code and abs(s.size - 11) < 0.6 for s in real) and not any(s.font.startswith("AvenirNext") for s in real):
        ln.kind = "code"
        return
    sizes = collections.Counter()
    for s in real:
        sizes[round(s.size)] += len(s.text)
    ln.size = sizes.most_common(1)[0][0]
    if (all(s.font.startswith("AvenirNext-Bold") or s.code for s in real) and ln.size >= 12
            and any(s.font.startswith("AvenirNext-Bold") for s in real)):
        ln.kind, ln.level = "head", int(ln.size)
        return
    if ln.size >= 12 and (all(s.code for s in real) or all(s.font.startswith("AvenirNext-Italic") for s in real)):
        ln.cand = True
    if all(s.font.startswith("AvenirNext-DemiBold") for s in real):
        ln.kind, ln.level = "head", 14
        return
    if ln.size <= 9 and all(s.font.startswith(("AvenirNext", "Helvetica")) or s.sup for s in real):
        ln.kind = "fn"
        return
    if re.match(r"^(\d+\.|[-•–])\t", text):
        ln.kind = "list"
        return
    ln.kind = "para"


def merge_headings(lines: list[Line]) -> list[Line]:
    """A heading that wraps onto two lines becomes one Line."""
    out: list[Line] = []
    for ln in lines:
        p = out[-1] if out else None
        if (p and ln.kind == "head" and p.kind == "head" and p.level == ln.level and p.page == ln.page
                and ln.y0 - p.y1 < 0.6 * ln.level):
            p.spans = p.spans + [Span(" ", p.spans[-1].font, p.spans[-1].size, 0)] + ln.spans
            p.y1 = ln.y1
            continue
        out.append(ln)
    return out


# ---------------------------------------------------------------- hyphenation

HYPHEN_WORD = re.compile(r"[A-Za-z][A-Za-z0-9’']*(?:-[A-Za-z0-9’']+)+")


def build_vocab(pages: list[list[Line]]) -> collections.Counter:
    """Hyphenated words that occur in mid-line, so line-end hyphens in them are kept."""
    v: collections.Counter = collections.Counter()
    for lines in pages:
        for ln in lines:
            if ln.kind not in ("para", "list", "fn", "head"):
                continue
            t = ln.text.rstrip()
            for m in HYPHEN_WORD.finditer(t):
                if m.end() == len(t) and t.endswith("-"):
                    continue
                v[m.group(0).lower()] += 1
    return v


def keep_hyphen(prev: str, nxt: str, vocab: collections.Counter) -> bool:
    """prev ends with '-', nxt is the start of the following line."""
    m = re.search(r"([A-Za-z][A-Za-z0-9’'\-]*)-$", prev)
    n = re.match(r"([A-Za-z0-9’']+)", nxt)
    if not m or not n:
        return True
    if not n.group(1)[0].islower():
        return True
    return vocab.get((m.group(1) + "-" + n.group(1)).lower(), 0) > 0


# ---------------------------------------------------------------- inline markdown

Run = tuple  # (style, text)  style: plain|code|bold|italic|bolditalic|raw|anchor


def runs_of(ln: Line) -> list[Run]:
    runs: list[Run] = []
    for s in ln.spans:
        if s.sup and re.fullmatch(r"\d+", s.text.strip() or "x"):
            runs.append(("raw", f"[^{ln.page}-{s.text.strip()}]"))
            continue
        if s.code:
            st = "code"
        elif s.bold and s.italic:
            st = "bolditalic"
        elif s.bold:
            st = "bold"
        elif s.italic:
            st = "italic"
        else:
            st = "plain"
        runs.append((st, s.text))
    # whitespace-only styled runs take the style of equal neighbours, else become plain
    for i, (st, t) in enumerate(runs):
        if st not in ("plain", "raw") and not t.strip():
            a = runs[i - 1][0] if i else None
            b = runs[i + 1][0] if i + 1 < len(runs) else None
            runs[i] = (st if a == b == st else "plain", t)
    return runs


def esc(t: str) -> str:
    t = t.replace("\\", "\\\\").replace("*", "\\*").replace("`", "\\`").replace("<", "\\<")
    return re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", t)


def render(runs: list[Run]) -> str:
    merged: list[list] = []
    for st, t in runs:
        if merged and merged[-1][0] == st and st not in ("raw", "anchor"):
            merged[-1][1] += t
        else:
            merged.append([st, t])
    out: list[str] = []
    for st, t in merged:
        if st == "anchor":
            s = "".join(out).rstrip(" ")
            out[:] = [s + f'\n<a id="p{t}"></a>\n']
            continue
        if st == "raw":
            out.append(t)
            continue
        if st != "code":
            t = re.sub(r"\s+", " ", t)
        core = t.strip()
        if not core:
            out.append(" " if t else "")
            continue
        lead, trail = t[: len(t) - len(t.lstrip())], t[len(t.rstrip()):]
        if st == "plain":
            body = esc(core)
        elif st == "code":
            fence = "``" if "`" in core else "`"
            body = f"{fence} {core} {fence}" if core.startswith("`") or core.endswith("`") else f"{fence}{core}{fence}"
        elif st == "bold":
            body = f"**{esc(core)}**"
        elif st == "italic":
            body = f"*{esc(core)}*"
        else:
            body = f"***{esc(core)}***"
        out.append(lead + body + trail)
    s = "".join(out)
    s = re.sub(r"(?<=\S) {2,}", " ", s)
    s = re.sub(r"\n +", "\n", s)
    s = re.sub(r" +\n", "\n", s)
    return s.strip()


def esc_start(s: str) -> str:
    if re.match(r"(#|>|[-+] |\d+[.)] )", s):
        return "\\" + s
    return s


def add_line(runs: list[Run], new: list[Run], vocab, anchor: int | None = None) -> None:
    """Append a line's runs to a paragraph's runs, joining hyphenation, optionally with a page anchor."""
    new = list(new)
    # last non-anchor text run
    li = next((i for i in range(len(runs) - 1, -1, -1) if runs[i][0] != "anchor"), None)
    if li is not None:
        st, t = runs[li]
        t = t.rstrip()
        first = next((r for r in new if r[1].strip()), None)
        if st != "raw" and t.endswith("-") and len(t) > 1 and t[-2].isalnum() and first and first[0] != "raw":
            full_prev = "".join(x[1] for x in runs if x[0] != "anchor")
            if not keep_hyphen(full_prev.rstrip(), first[1].lstrip(), vocab):
                t = t[:-1]
            runs[li] = (st, t)
            if anchor is not None:
                # keep the split word together: move its first word before the anchor
                fi = new.index(first)
                m = re.match(r"\s*(\S+)", first[1])
                head, rest = m.group(1), first[1][m.end():]
                runs.append((first[0], head))
                new[fi] = (first[0], rest)
                new = new[fi:]
                runs.append(("anchor", anchor))
            runs.extend(new)
            return
        runs[li] = (st, t + " ")
    if anchor is not None:
        runs.append(("anchor", anchor))
    runs.extend(new)


# ---------------------------------------------------------------- chapter rendering

@dataclass
class Block:
    kind: str                       # para list code
    runs: list = field(default_factory=list)
    items: list = field(default_factory=list)   # list: [(marker, runs, level) | ("anchor", pn)]
    code: list = field(default_factory=list)
    anchors: list = field(default_factory=list)
    last: Line | None = None
    after_image: bool = False


STMT_START = re.compile(
    r"(//|/\*|\*|@|<|[})\]]|(let|var|func|if|else|guard|for|while|switch|case|default|return|struct|class|enum|extension|"
    r"protocol|import|private|public|fileprivate|internal|override|static|final|init|deinit|typealias|try|await|defer|do|"
    r"catch|throw|where|some|any|break|continue|fallthrough|repeat|lazy|weak|unowned|mutating|nonisolated)\b)"
)
CALL_START = re.compile(r"([\w$.\[\]]+\(|[\w$.\[\]]+\s*[-+*/]?=[^=]|\.\w|#\w+\s*$)")


def trailing_open(prev: str) -> bool:
    """Does this code line end on an operator, comma or keyword that needs a right-hand side?"""
    t = prev.strip()
    if not t or t.startswith(("//", "/*", "*")) or re.match(r"(case |default\b|@unknown)", t):
        return False
    return t.endswith(("(", "[", ",", ":", "=", "+", "*", "/", "&&", "||", "->", "&", "|")) or bool(
        re.search(r"\b(try|await|as[?!]?|in|is|where)$", t))


def unbalanced(prev: str) -> bool:
    t = prev.strip()
    if not t or t.startswith(("//", "/*", "*")) or '"""' in t:
        return False
    t = re.sub(r'"(\\.|[^"\\])*"', '""', t)           # drop complete string literals
    return bool(t.count('"') % 2 or t.count("(") > t.count(")") or t.count("[") > t.count("]"))


def is_wrap_tail(prev: str, text: str, full: bool) -> bool:
    """text is a flush-left code line after `prev`. Tail of a wrapped line, or a new line?

    `full`: prev reaches the right edge so that text's first word would not have fitted.
    """
    t = text.strip()
    if re.fullmatch(r"[})\]]+[,;]?", t):
        return False
    if trailing_open(prev) or (full and unbalanced(prev)):
        return True
    return full and not (STMT_START.match(t) or CALL_START.match(t.split()[0]) or CALL_START.match(t))


def guess_lang(code: list[str]) -> str:
    first = next((l for l in code if l.strip()), "")
    body = "\n".join(code)
    if re.match(r"\s*(\$ |xcrun |xcodebuild |defaults |plutil |open |git |cd |brew |curl |sudo |swift |lldb)", first):
        return "bash"
    if first.lstrip().startswith("<?xml") or re.match(r"\s*<(key|dict|array|plist)\b", first):
        return "xml"
    if re.match(r"\s*(@interface|@implementation|#import)", first):
        return "objc"
    if re.match(r"\s*[\[{]\s*$", first) and '"' in body and "func " not in body and "let " not in body:
        return "json"
    return "swift"


class Chapter:
    def __init__(self, ch: dict, toc_secs: list[dict], vocab):
        self.ch = ch
        self.vocab = vocab
        self.sec = collections.defaultdict(list)    # key -> [(level, page)]
        for s in toc_secs:
            self.sec[key(s["title"])].append((s["level"], s["page"]))
        self.sec_seen: set[tuple] = set()
        self.out: list[str] = []
        self.cur: Block | None = None
        self.pending_anchor: int | None = None
        self.deferred: list[str] = []
        self.fn: dict | None = None
        self.warn: list[str] = []
        self.bold12: list[str] = []
        self.joins: list[str] = []
        self.nojoins: list[str] = []
        self.stats = collections.Counter()

    # -- block lifecycle
    def close(self) -> None:
        b, self.cur = self.cur, None
        if b is not None:
            if b.kind == "para":
                s = esc_start(render(b.runs))
                if s:
                    self.out.append(s)
            elif b.kind == "list":
                lines = []
                for it in b.items:
                    if it[0] == "anchor":
                        lines.append(f'<a id="p{it[1]}"></a>')
                    else:
                        marker, runs, lvl = it
                        lines.append("  " * lvl + f"{marker} " + render(runs))
                self.out.append("\n".join(lines))
            elif b.kind == "code":
                while b.code and not b.code[-1].strip():
                    b.code.pop()
                while b.code and not b.code[0].strip():
                    b.code.pop(0)
                for a in b.anchors:
                    self.out.append(f'<a id="p{a}"></a>')
                if b.code:
                    self.out.append(f"```{guess_lang(b.code)}\n" + "\n".join(b.code) + "\n```")
        self.flush_fn()
        if b is not None and self.deferred:
            self.out.extend(self.deferred)
            self.deferred = []

    def flush_fn(self) -> None:
        if self.fn:
            self.deferred.append(f"[^{self.fn['page']}-{self.fn['n']}]: " + render(self.fn["runs"]))
            self.fn = None

    def anchor_block(self) -> None:
        if self.pending_anchor is not None:
            self.out.append(f'<a id="p{self.pending_anchor}"></a>')
            self.pending_anchor = None

    def take_anchor(self) -> int | None:
        a, self.pending_anchor = self.pending_anchor, None
        return a

    # -- elements
    def page_start(self, pn: int) -> None:
        # anchors for pages with no content of their own are emitted when the next block starts
        if self.pending_anchor is not None:
            self.close()
            self.anchor_block()
        self.pending_anchor = pn

    def heading(self, ln: Line, title: str | None) -> None:
        self.close()
        self.anchor_block()
        self.out.append(title)
        self.stats["heading"] += 1

    def image(self, ln: Line, alt: dict) -> None:
        self.close()
        self.anchor_block()
        iid = f"p{ln.page:04d}-{ln.k}"
        a = alt.get(iid) or {}
        text = (a.get("alt") or "").replace("\n", " ").replace("[", "(").replace("]", ")")
        s = f"![{text}](../assets/{iid}.png)"
        if a.get("transcription"):
            tr = str(a["transcription"]).strip().splitlines()
            s += "\n\n" + "\n".join("> " + t if t else ">" for t in ["Transcription:"] + tr)
        self.out.append(s)
        self.cur = Block("none", after_image=True)
        self.stats["image"] += 1

    def table(self, ln: Line) -> None:
        self.close()
        self.anchor_block()
        rows = ln.rows  # type: ignore[attr-defined]
        cols = sorted({round(c.x0) for c in rows[0]})
        def col_of(c: Line) -> int:
            return max([i for i, x in enumerate(cols) if x <= c.x0 + 4] or [0])
        grid: list[list[list[Run]]] = []
        for r in rows:
            cells: list[list[Run]] = [[] for _ in cols]
            for c in sorted(r, key=lambda c: (col_of(c), c.y0)):
                runs = runs_of(c)
                if c.kind == "head":
                    runs = [(("bold" if st == "plain" else st), t) for st, t in runs]
                add_line(cells[col_of(c)], runs, self.vocab)
            grid.append(cells)
        def cell(runs):
            return render(runs).replace("|", "\\|").replace("\n", " ") or " "
        head = grid[0]
        lines = ["| " + " | ".join(cell(c) for c in head) + " |", "|" + "---|" * len(cols)]
        lines += ["| " + " | ".join(cell(c) for c in row) + " |" for row in grid[1:]]
        self.out.append("\n".join(lines))
        self.cur = None
        self.stats["table"] += 1

    def para_line(self, ln: Line) -> None:
        runs = runs_of(ln)
        b = self.cur
        after_image = False
        if b and b.kind == "none":   # right after an image: a caption or the next paragraph
            after_image = True
            self.cur = b = None
        if b and b.kind == "list":
            cont = ln.x0 > 100 and (ln.page != b.last.page or ln.y0 - b.last.y1 < 14)
            if cont:
                add_line(b.items[-1][1], runs, self.vocab, self.take_anchor())
                b.last = ln
                return
            self.close()
            b = None
        if b and b.kind == "para":
            same_page = ln.page == b.last.page
            indent = 88 <= ln.x0 <= 97 and not (b.after_image and ln.spans[0].italic)
            if indent or (same_page and ln.y0 - b.last.y1 > 14):
                self.close()
                b = None
        if b and b.kind not in ("para",):
            self.close()
            b = None
        if b is None:
            self.anchor_block()
            b = self.cur = Block("para", last=ln, after_image=after_image)
            add_line(b.runs, runs, self.vocab)
        else:
            add_line(b.runs, runs, self.vocab, self.take_anchor())
        b.last = ln

    def list_line(self, ln: Line) -> None:
        text = ln.text
        m = re.match(r"^(\d+\.|[-•–])\t", text)
        marker = m.group(1) if m[1] != "•" and m[1] != "–" else "-"
        # drop the marker from the first spans
        n = m.end()
        spans = []
        for s in ln.spans:
            if n >= len(s.text):
                n -= len(s.text)
                continue
            spans.append(Span(s.text[n:], s.font, s.size, s.flags))
            n = 0
        ln2 = Line(ln.page, ln.x0, ln.y0, ln.y1, spans)
        runs = runs_of(ln2)
        if runs and not runs[0][1].strip():
            runs = runs[1:]
        if runs:
            runs[0] = (runs[0][0], runs[0][1].lstrip())
        lvl = 1 if ln.x0 > 110 else 0
        if not (self.cur and self.cur.kind == "list"):
            self.close()
            self.anchor_block()
            self.cur = Block("list")
        b = self.cur
        a = self.take_anchor()
        if a is not None:
            b.items.append(("anchor", a))
        b.items.append((marker, runs, lvl))
        b.last = ln

    def code_line(self, ln: Line) -> None:
        text = "".join(s.text for s in ln.spans).rstrip()
        if not (self.cur and self.cur.kind == "code"):
            self.close()
            self.cur = Block("code")
            a = self.take_anchor()
            if a is not None:
                self.cur.anchors.append(a)
        else:
            a = self.take_anchor()
            if a is not None:
                self.cur.anchors.append(a)
        prev = self.cur.last
        joined = False
        in_multiline_string = "\n".join(self.cur.code).count('"""') % 2 == 1
        if (self.cur.code and prev is not None and prev.kind == "code" and text.strip() and text == text.lstrip()
                and self.cur.code[-1].strip() and not in_multiline_string):
            full = prev.x1 + CODE_CHAR * (1 + len(text.split()[0])) > CODE_RIGHT
            if is_wrap_tail(self.cur.code[-1], text, full):
                self.cur.code[-1] += ("" if re.search(r"[\w/]-$|/$", self.cur.code[-1]) else " ") + text   # the PDF wrapped a long line
                self.stats["code_wrap"] += 1
                self.joins.append(f"p{ln.page}: {'FULL' if full else 'OPEN'} {self.cur.code[-1][-110:]!r}")
                joined = True
            elif full:
                self.nojoins.append(f"p{ln.page}: {self.cur.code[-1][-60:]!r} // {text[:50]!r}")
        if not joined:
            self.cur.code.append(text)
        self.cur.last = ln

    def fn_line(self, ln: Line) -> None:
        text = ln.text
        m = re.match(r"^\s*(\d+)\s*\t", text)
        if m:
            self.flush_fn()
            n = m.end()
            spans = []
            for s in ln.spans:
                if n >= len(s.text):
                    n -= len(s.text)
                    continue
                spans.append(Span(s.text[n:], s.font, s.size, s.flags))
                n = 0
            runs = runs_of(Line(ln.page, ln.x0, ln.y0, ln.y1, spans))
            self.fn = {"page": ln.page, "n": m.group(1), "runs": runs}
        elif self.fn:
            add_line(self.fn["runs"], runs_of(ln), self.vocab)
        else:
            self.warn.append(f"p{ln.page}: footnote line without marker: {text[:40]!r}")
            self.para_line(ln)

    # -- headings
    def lookup(self, ln: Line, text: str) -> int | None:
        k = key(text)
        for lvl, pg in self.sec.get(k, []):
            if abs(pg - ln.page) <= 1:
                self.sec_seen.add((k, pg))
                return lvl
        return None


def dehyphen_heading(ln: Line, vocab) -> str:
    """Headings that wrapped: 'Launch Ar-' + 'guments'. Merge_headings inserted a ' ' between them."""
    t = re.sub(r"\s+", " ", "".join(s.text for s in ln.spans)).strip()
    def fix(m):
        a, b = m.group(1), m.group(2)
        return a + "-" + b if keep_hyphen(a + "-", b, vocab) else a + b
    return re.sub(r"([A-Za-z]+)- ([a-z][A-Za-z]*)", fix, t)


def render_contents(lines: list[Line]) -> str:
    """The printed table of contents (intro-contents): one bullet per entry, dot leaders dropped."""
    rows: list[list[Line]] = []
    for ln in lines:
        if ln.kind in ("skip", "image"):
            continue
        if rows and rows[-1][0].page == ln.page and abs(rows[-1][0].y0 - ln.y0) < 6:
            rows[-1].append(ln)
        else:
            rows.append([ln])
    out = []
    for r in rows:
        r.sort(key=lambda l: l.x0)
        txt = " ".join(l.text.strip() for l in r)
        txt = re.sub(r"(\. ?){3,}", " … ", txt)
        txt = re.sub(r"\s+", " ", txt).strip()
        m = re.match(r"^(.*?) … (\d+)$", txt)
        if not m:
            if txt:
                out.append("- " + esc(txt))
            continue
        lvl = max(0, round((r[0].x0 - BODY_X) / 14))
        out.append("  " * lvl + f"- {esc(m.group(1).strip())} — p.{m.group(2)}")
    return "\n".join(out)


def build_chapter(ch: dict, secs: list[dict], lines: list[Line], vocab, alt: dict, first_page: int) -> tuple[str, Chapter]:
    c = Chapter(ch, secs, vocab)
    cid = ch["id"]
    if cid == "intro-contents":
        for pn in sorted({l.page for l in lines}):
            c.out.append(f'<a id="p{pn}"></a>')
            if pn == lines[0].page:
                c.out.append(f"# {ch['title']}")
            c.out.append(render_contents([l for l in lines if l.page == pn]))
        return "\n\n".join(c.out), c
    last_page = None
    started = titled = False
    for ln in lines:
        if ln.page != last_page:
            c.page_start(ln.page)
            last_page = ln.page
        if ln.kind == "skip":
            continue
        if not started and not (ln.kind == "head" and ln.level in (32, 14)):
            started = True
            if not (ln.kind == "head" and ln.level == 24):   # untitled chapter (journal-intro)
                titled = True
                c.close(); c.anchor_block(); c.out.append(f"# {ch['title']}")
        if ln.kind == "image":
            c.image(ln, alt)
        elif ln.kind == "table":
            c.table(ln)
        elif ln.kind == "head":
            text = dehyphen_heading(ln, vocab)
            if ln.level in (32, 14):
                continue
            if ln.level == 24:
                # chapter title: emitted once by the caller; anything else at 24 is unexpected
                if not titled:
                    titled = True
                    c.close(); c.anchor_block(); c.out.append(f"# {ch['title']}")
                    continue
                c.warn.append(f"p{ln.page}: unexpected size-24 heading {text!r}")
                c.close(); c.anchor_block(); c.out.append(f"## {text}")
                continue
            lvl = c.lookup(ln, text)
            if lvl is None and ln.level in (18, 15):
                c.warn.append(f"p{ln.page}: heading not in toc.yaml: {text!r} (size {ln.level})")
                lvl = 1
            if lvl is None and ln.level == 12 and len(text) <= 70 and not re.search(r"[.:…,?!;]$", text):
                lvl = 2         # a short bold line on its own is a sub-heading the PDF outline does not list
                c.stats["bold12_heading"] += 1
                c.bold12.append(f"p{ln.page}: {text[:70]!r}")
            if lvl is None:
                c.stats["bold12_para"] += 1
                c.para_line(ln_as_bold_para(ln))
                continue
            c.heading(ln, "#" * (lvl + 1) + " " + text)
        elif ln.kind == "list":
            c.list_line(ln)
        elif ln.kind == "code":
            c.code_line(ln)
        elif ln.kind == "fn":
            c.fn_line(ln)
        else:
            if ln.cand:
                text = dehyphen_heading(ln, vocab)
                lvl = c.lookup(ln, text)
                if lvl is not None:
                    c.heading(ln, "#" * (lvl + 1) + " " + text)
                    continue
            c.para_line(ln)
    c.close()
    c.anchor_block()
    # the chapter title heading goes right after the first anchor
    return "\n\n".join(c.out), c


def ln_as_bold_para(ln: Line) -> Line:
    ln.kind = "para"
    return ln


# ---------------------------------------------------------------- driver

def split_chapters(chs: list[dict], all_lines: list[Line], warn: list[str]) -> list[list[Line]]:
    """Cut the line stream at chapter headings (size 24). Book headings (32) are dropped."""
    starts: list[int] = []
    pos = 0
    for i, ch in enumerate(chs):
        p0 = ch["pages"][0]
        idx = None
        for j in range(pos, len(all_lines)):
            ln = all_lines[j]
            if ln.page > p0:
                break
            if ln.page == p0 and ln.kind == "head" and ln.level == 24:
                t = key(dehyphen_heading(ln, {}))
                k = key(ch["title"])
                if t == k or k.startswith(t[:12]) or t.startswith(k[:12]):
                    idx = j
                    break
        if idx is None:
            # no heading of its own (intro-contents, journal-intro): first non-book-heading line of its first page
            idx = next((j for j in range(pos, len(all_lines)) if all_lines[j].page >= p0), None)
            if ch["id"] not in ("intro-contents", "journal-intro"):
                warn.append(f"{ch['id']}: heading not found on p.{p0}")
        starts.append(idx)
        pos = idx + 1 if all_lines[idx].kind == "head" and all_lines[idx].level == 24 else idx
    ends = starts[1:] + [len(all_lines)]
    return [all_lines[s:e] for s, e in zip(starts, ends)]


def export_image(page: pymupdf.Page, ln: Line, dest: Path) -> None:
    r = pymupdf.Rect(ln.bbox) & page.rect
    pix = page.get_pixmap(clip=r, dpi=144)
    pix.save(dest)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chapter", action="append", help="only this chapter id (repeatable)")
    ap.add_argument("--out", type=Path, default=ROOT / "raw", help="output root (default raw/)")
    ap.add_argument("--no-images", action="store_true")
    a = ap.parse_args()

    toc = yaml.safe_load(TOC.read_text())
    chs = [(b["key"], c) for b in toc["books"] for c in b["chapters"]]
    doc = pymupdf.open(PDF)
    if len(doc) != toc["pages"]:
        sys.exit(f"PDF has {len(doc)} pages, toc.yaml says {toc['pages']}")

    pages = [merge_headings(parse_page(doc[i], i + 1)) for i in range(len(doc))]
    vocab = build_vocab(pages)
    all_lines = [ln for p in pages for ln in p]
    warn: list[str] = []
    parts = split_chapters([c for _, c in chs], all_lines, warn)

    alt = yaml.safe_load(ALT.read_text()) if ALT.exists() else {}
    out_ch = a.out / "chapters"
    out_as = a.out / "assets"
    out_ch.mkdir(parents=True, exist_ok=True)
    out_as.mkdir(parents=True, exist_ok=True)

    total = collections.Counter()
    unmatched: list[str] = []
    bold12: list[str] = []
    joins: list[str] = []
    nojoins: list[str] = []
    for (bk, ch), lines in zip(chs, parts):
        if a.chapter and ch["id"] not in a.chapter:
            continue
        body, c = build_chapter(ch, ch.get("sections", []), lines, vocab, alt, ch["pages"][0])
        fm = "---\n" + f"id: {ch['id']}\ntitle: {json.dumps(ch['title'], ensure_ascii=False)}\nbook: {bk}\npages: [{ch['pages'][0]}, {ch['pages'][1]}]\n---\n\n"
        (out_ch / f"{ch['id']}.md").write_text(fm + body.rstrip() + "\n")
        for w in c.warn:
            warn.append(f"{ch['id']} {w}")
        for s in ch.get("sections", []):
            if (key(s["title"]), s["page"]) not in c.sec_seen and ch["id"] != "intro-contents":
                unmatched.append(f"{ch['id']} p.{s['page']} L{s['level']} {s['title']!r}")
        total.update(c.stats)
        joins.extend(f"{ch['id']} {j}" for j in c.joins); nojoins.extend(f"{ch['id']} {j}" for j in c.nojoins)
        bold12.extend(f"{ch['id']} {b}" for b in c.bold12)
        if not a.no_images:
            for ln in lines:
                if ln.kind == "image":
                    export_image(doc[ln.page - 1], ln, out_as / f"p{ln.page:04d}-{ln.k}.png")

    print(f"chapters: {len(chs) if not a.chapter else len(a.chapter)}  headings: {total['heading']}  images: {total['image']}")
    print(f"toc sections not matched to a heading: {len(unmatched)}")
    for u in unmatched[:60]:
        print("  unmatched:", u)
    print(f"code lines re-joined after a PDF wrap: {total['code_wrap']}")
    print(f"tables: {total['table']}  small images dropped as inline glyphs: see assets count {total['image']}")
    print(f"bold 12pt lines not in toc.yaml: {total['bold12_heading']} became ### headings, {total['bold12_para']} stayed bold paragraphs (labels ending in ':' etc.)")
    for b in bold12[:int(__import__('os').environ.get('SHOW_BOLD', 0))]:
        print("  bold:", b)
    import os, random
    if os.environ.get("SHOW_JOINS"):
        random.seed(1)
        for j in random.sample([j for j in joins if 'OPEN' in j], 30): print("  JOIN:", j)
        print(f"  not joined despite a full line: {len(nojoins)}")
        for j in random.sample(nojoins, min(25, len(nojoins))): print("  NOJOIN:", j)
    print(f"warnings: {len(warn)}")
    for w in warn[:60]:
        print("  warn:", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
