#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml", "jsonschema"]
# ///
"""Source cards and digests for every chapter (Phase 2): skeletons in, validation out.

    uv run tools/ingest.py ids                    # chapter ids, page ranges, titles (valid targets for `references`)
    uv run tools/ingest.py prep ID [ID ...]       # write the skeleton sources/ID.md (--force overwrites)
    uv run tools/ingest.py check [ID ...]         # validate cards and digests (default: every file that exists)
    uv run tools/ingest.py check --all            # same, and every chapter must have both files
    uv run tools/ingest.py status                 # done / started / missing, per book
    uv run tools/ingest.py format [ID ...]        # rewrite digests in the canonical layout
    uv run tools/ingest.py stats                  # sizes of cards and digests (token estimate)

A skeleton holds everything that follows from raw/toc.yaml (frontmatter, links, section map, generated
block). The agent fills in `frameworks`, the summary, the takeaways and the optional notes, and writes
meta/digests/ID.json. Rubric: meta/templates/digest.md. Schema: meta/digests/schema.json.
Exit status is 1 when `check` finds an error.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
TOC = ROOT / "raw/toc.yaml"
CHAPTERS = ROOT / "raw/chapters"
SOURCES = ROOT / "sources"
DIGESTS = ROOT / "meta/digests"
SCHEMA = DIGESTS / "schema.json"

SKIP = {"intro-contents"}                      # the printed contents: no card, no digest
TAKEAWAYS = "Three Key Takeaways"
NO_TAKEAWAYS = "The chapter has no takeaways section"
CARD_SECTIONS = ["Summary", TAKEAWAYS, "Section map", "Notes", "Derived pages"]
MAX_POINTS_NO_TAKEAWAYS = 5
DERIVED_OPEN, DERIVED_CLOSE = "<!-- generated:derived -->", "<!-- /generated:derived -->"

CITE = re.compile(r"\[@([a-z0-9-]+) (?:p\.(\d+)|pp\.(\d+)-(\d+))((?:; @[a-z0-9-]+ (?:p\.\d+|pp\.\d+-\d+))*)\]")
CITE_PART = re.compile(r"@([a-z0-9-]+) (?:p\.(\d+)|pp\.(\d+)-(\d+))")
ALL_CITE_LIKE = re.compile(r"\[@[^\]]*\]")

COPY_N = 8          # n-gram size for the verbatim check
COPY_WARN = 9       # words copied in a row
COPY_ERR = 12


# ---------------------------------------------------------------- toc and raw text

class Chapter:
    def __init__(self, book: dict, ch: dict):
        self.id: str = ch["id"]
        self.title: str = ch["title"]
        self.book: str = book["key"]
        self.lo, self.hi = ch["pages"]
        self.sections: list[dict] = ch.get("sections", [])
        self._text: str | None = None

    @property
    def text(self) -> str:
        if self._text is None:
            self._text = (CHAPTERS / f"{self.id}.md").read_text()
        return self._text

    @property
    def card(self) -> Path:
        return SOURCES / f"{self.id}.md"

    @property
    def digest(self) -> Path:
        return DIGESTS / f"{self.id}.json"

    @property
    def takeaways_page(self) -> int | None:
        for s in self.sections:
            if s["title"] == TAKEAWAYS:
                return s["page"]
        return None

    @property
    def digest_cap(self) -> int:
        """Soft size limit of the canonical digest in bytes.

        Journal chapters are command references: every flag or key is its own `apis`
        entry, so they need about twice the room per byte of text."""
        rate = 0.5 if self.book == "journal" else 0.25
        return int(min(10000, max(2500, 1500 + rate * len(self.text.encode()))))


def load_toc() -> list[Chapter]:
    toc = yaml.safe_load(TOC.read_text())
    return [Chapter(b, c) for b in toc["books"] for c in b["chapters"] if c["id"] not in SKIP]


def by_id() -> dict[str, Chapter]:
    return {c.id: c for c in load_toc()}


def all_ids() -> set[str]:
    toc = yaml.safe_load(TOC.read_text())
    return {c["id"] for b in toc["books"] for c in b["chapters"]}


# ---------------------------------------------------------------- the skeleton

def md_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]").replace("|", "\\|")


def section_map(ch: Chapter) -> str:
    if not ch.sections:
        return "The chapter has no sections in `raw/toc.yaml`."
    rows = ["| Section | Page |", "|---|---|"]
    for s in ch.sections:
        prefix = "› " if s["level"] == 2 else ""
        rows.append(f"| {prefix}[{md_escape(s['title'])}](../raw/chapters/{ch.id}.md#p{s['page']}) | {s['page']} |")
    return "\n".join(rows)


def skeleton(ch: Chapter) -> str:
    if ch.takeaways_page is not None:
        takeaways = "\n".join(f"{i}. TODO [@{ch.id} p.{ch.takeaways_page}]" for i in (1, 2, 3))
    else:
        takeaways = f"{NO_TAKEAWAYS}. TODO\n\n- TODO [@{ch.id} p.{ch.lo}]"
    return f"""---
type: source
id: {ch.id}
title: {json.dumps(ch.title, ensure_ascii=False)}
book: {ch.book}
pages: [{ch.lo}, {ch.hi}]
frameworks: [TODO]
ingested: {dt.date.today().isoformat()}
---

# {ch.title}

Raw text: [raw/chapters/{ch.id}.md](../raw/chapters/{ch.id}.md) · Digest: [meta/digests/{ch.id}.json](../meta/digests/{ch.id}.json)

## Summary

TODO

## {TAKEAWAYS}

{takeaways}

## Section map

{section_map(ch)}

## Derived pages

{DERIVED_OPEN}
{DERIVED_CLOSE}
"""


# ---------------------------------------------------------------- shared checks

def words(text: str) -> list[str]:
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.findall(r"[a-z0-9']+", text.lower())


class Copy:
    """Finds long word-for-word runs from the chapter in agent-written text."""

    def __init__(self, ch: Chapter):
        w = words(re.sub(r"^<a id=.*$", "", ch.text, flags=re.M))
        self.grams = {tuple(w[i:i + COPY_N]) for i in range(len(w) - COPY_N + 1)}

    def longest_run(self, text: str) -> int:
        w = words(text)
        covered = [False] * len(w)
        for i in range(len(w) - COPY_N + 1):
            if tuple(w[i:i + COPY_N]) in self.grams:
                for j in range(i, i + COPY_N):
                    covered[j] = True
        best = run = 0
        for c in covered:
            run = run + 1 if c else 0
            best = max(best, run)
        return best


class Report:
    def __init__(self, ch: Chapter, kind: str):
        self.ch, self.kind = ch, kind
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def check_copy(self, copy: Copy, where: str, text: str) -> None:
        n = copy.longest_run(text)
        if n >= COPY_ERR:
            self.err(f"{where}: {n} words in a row are copied from the chapter; paraphrase")
        elif n >= COPY_WARN:
            self.warn(f"{where}: {n} words in a row match the chapter")

    def check_pages(self, where: str, pages: list[int]) -> None:
        ch = self.ch
        if len(pages) == 2 and pages[0] > pages[1]:
            self.err(f"{where}: pages {pages} are not in order")
        for p in pages:
            if not ch.lo <= p <= ch.hi:
                self.err(f"{where}: page {p} is outside the chapter ({ch.lo}-{ch.hi})")


def parse_cites(text: str) -> list[tuple[str, int, int]]:
    out = []
    for m in CITE.finditer(text):
        for cid, p, lo, hi in CITE_PART.findall(m.group(0)):
            out.append((cid, int(p or lo), int(hi or p)))
    return out


def check_cites(rep: Report, chapters: dict[str, Chapter], where: str, text: str, own_only: bool,
                min_page: int | None = None) -> int:
    n_syntax = len(ALL_CITE_LIKE.findall(text))
    cites = parse_cites(text)
    if n_syntax != len(CITE.findall(text)):
        rep.err(f"{where}: malformed citation (form: [@{rep.ch.id} p.12] or [@{rep.ch.id} pp.12-14])")
    for cid, lo, hi in cites:
        c = chapters.get(cid)
        if c is None:
            rep.err(f"{where}: citation of unknown chapter {cid!r}")
        elif own_only and cid != rep.ch.id:
            rep.err(f"{where}: cites {cid}; this section may cite only {rep.ch.id}")
        elif lo > hi or lo < c.lo or hi > c.hi:
            rep.err(f"{where}: [@{cid} {lo}-{hi}] is outside {cid}'s pages ({c.lo}-{c.hi})")
        elif min_page is not None and lo < min_page:
            rep.err(f"{where}: page {lo} is before the takeaways section (p.{min_page})")
    return len(cites)


# ---------------------------------------------------------------- source cards

def split_card(text: str) -> tuple[dict | None, str, dict[str, str], list[str]]:
    """frontmatter, text after it, `## ` sections by name, section order."""
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return None, text, {}, []
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        fm = None
    body = m.group(2)
    parts = re.split(r"^## (.+?)\s*$", body, flags=re.M)
    names = parts[1::2]
    secs = {n: parts[2 + 2 * i].strip("\n") for i, n in enumerate(names)}
    return fm, body, secs, names


def sentence_count(text: str) -> int:
    t = re.sub(r"\b(e\.g|i\.e|vs|etc|p|pp|no)\.", r"\1", text)
    t = re.sub(r"\d+\.\d+", "N", t)
    return len(re.findall(r"[.!?](?:\s|$)", t))


def check_card(ch: Chapter, chapters: dict[str, Chapter]) -> Report:
    rep = Report(ch, "card")
    if not ch.card.exists():
        rep.err("card missing")
        return rep
    raw = ch.card.read_text()
    if re.search(r"\bTODO\b", raw):
        rep.err("placeholder TODO is still in the card")
    if "```" in raw:
        rep.err("the card holds no code fences; code belongs in the digest and the wiki")
    fm, body, secs, order = split_card(raw)
    if not isinstance(fm, dict):
        rep.err("frontmatter missing or not valid YAML")
        return rep

    want = {"type": "source", "id": ch.id, "title": ch.title, "book": ch.book, "pages": [ch.lo, ch.hi]}
    for k, v in want.items():
        if fm.get(k) != v:
            rep.err(f"frontmatter {k}: {fm.get(k)!r}, expected {v!r}")
    extra = set(fm) - set(want) - {"frameworks", "ingested"}
    if extra:
        rep.err(f"unknown frontmatter keys: {sorted(extra)}")
    fw = fm.get("frameworks")
    if not (isinstance(fw, list) and all(f in ("swiftui", "uikit") for f in fw) and len(set(fw)) == len(fw)):
        rep.err(f"frontmatter frameworks: {fw!r}; use a list of swiftui and/or uikit, [] for none")
        fw = None
    ing = fm.get("ingested")
    if not (isinstance(ing, dt.date) or (isinstance(ing, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", ing))):
        rep.err(f"frontmatter ingested: {ing!r}; use YYYY-MM-DD")

    # fixed parts must equal what the script generates
    gen = skeleton(ch)
    _, gbody, gsecs, _ = split_card(gen)
    heading = f"# {ch.title}"
    if heading not in body.splitlines():
        rep.err(f"heading {heading!r} missing")
    link = next(l for l in gbody.splitlines() if l.startswith("Raw text:"))
    if link not in body.splitlines():
        rep.err("the 'Raw text … Digest …' line was changed")
    expected = [s for s in CARD_SECTIONS if s != "Notes" or "Notes" in order]
    if order != expected:
        rep.err(f"sections are {order}, expected {expected}")
    if secs.get("Section map", "").strip() != gsecs["Section map"].strip():
        rep.err("section map differs from raw/toc.yaml; rerun `prep --force` to see the expected text")
    derived = secs.get("Derived pages", "").strip()
    if not (derived.startswith(DERIVED_OPEN) and derived.endswith(DERIVED_CLOSE)
            and derived.count(DERIVED_OPEN) == derived.count(DERIVED_CLOSE) == 1):
        rep.err("'Derived pages' must contain only the generated block (`uv run tools/wiki.py build` fills it)")

    copy = Copy(ch)
    summary = secs.get("Summary", "").strip()
    n = sentence_count(summary)
    if not summary:
        rep.err("summary is empty")
    elif not 2 <= n <= 7:
        rep.err(f"summary has {n} sentences; write 3-5")
    elif not 3 <= n <= 5:
        rep.warn(f"summary has {n} sentences; the target is 3-5")
    if "\n\n" in summary:
        rep.warn("summary should be one paragraph")
    rep.check_copy(copy, "summary", summary)

    # takeaways
    t = secs.get(TAKEAWAYS, "").strip()
    lines = [l for l in t.splitlines() if l.strip()]
    if ch.takeaways_page is not None:
        items = [re.match(r"(\d+)\. (.+)", l) for l in lines]
        if len(lines) != 3 or not all(items) or [int(m.group(1)) for m in items if m] != [1, 2, 3]:
            rep.err("expected exactly three numbered takeaways, one line each (1. 2. 3.)")
        else:
            for m in items:
                assert m
                txt = m.group(2)
                if check_cites(rep, chapters, f"takeaway {m.group(1)}", txt, True, ch.takeaways_page) != 1:
                    rep.err(f"takeaway {m.group(1)}: needs exactly one citation at the end")
                elif not txt.rstrip().endswith("]"):
                    rep.err(f"takeaway {m.group(1)}: the citation goes at the end")
                rep.check_copy(copy, f"takeaway {m.group(1)}", CITE.sub("", txt))
    else:
        if not lines or not lines[0].startswith(NO_TAKEAWAYS):
            rep.err(f"the section must start with the sentence '{NO_TAKEAWAYS}.'")
        pts = lines[1:]
        if lines and not 1 <= len(pts) <= MAX_POINTS_NO_TAKEAWAYS:
            rep.err(f"list 1-{MAX_POINTS_NO_TAKEAWAYS} main points under it, one per line (found {len(pts)})")
        for i, l in enumerate(pts, 1):
            if not re.match(r"(?:- |\d+\. )", l):
                rep.err(f"main point {i}: start the line with '- '")
            if check_cites(rep, chapters, f"main point {i}", l, True) != 1:
                rep.err(f"main point {i}: needs exactly one citation")
            rep.check_copy(copy, f"main point {i}", CITE.sub("", l))
        if lines:
            rep.check_copy(copy, "takeaways intro", CITE.sub("", lines[0]))
    notes = secs.get("Notes")
    if notes is not None:
        if not notes.strip():
            rep.err("empty Notes section: delete it")
        check_cites(rep, chapters, "notes", notes, False)
        rep.check_copy(copy, "notes", CITE.sub("", notes))

    # frameworks agree with the digest
    if fw is not None and ch.digest.exists():
        try:
            d = json.loads(ch.digest.read_text())
            if sorted(d.get("frameworks", [])) != sorted(fw):
                rep.err(f"frameworks differ: card {fw}, digest {d.get('frameworks')}")
        except json.JSONDecodeError:
            pass
    return rep


# ---------------------------------------------------------------- digests

FIELD_ORDER = ["id", "shape", "frameworks", "concepts", "apis", "mentions", "rules",
               "code_patterns", "references", "synonyms", "version_sensitive"]


def dumps(d: dict) -> str:
    """Canonical layout: one top-level key per line, one array item per line."""
    def j(v) -> str:
        return json.dumps(v, ensure_ascii=False, separators=(", ", ": "))
    out = []
    for k in FIELD_ORDER + [k for k in d if k not in FIELD_ORDER]:
        if k not in d:
            continue
        v = d[k]
        if isinstance(v, list) and v and isinstance(v[0], dict):
            out.append(f"{j(k)}: [\n" + ",\n".join("  " + j(x) for x in v) + "\n]")
        else:
            out.append(f"{j(k)}: {j(v)}")
    return "{\n" + ",\n".join(out) + "\n}\n"


def check_digest(ch: Chapter, chapters: dict[str, Chapter], validator: Draft202012Validator, ids: set[str]) -> Report:
    rep = Report(ch, "digest")
    if not ch.digest.exists():
        rep.err("digest missing")
        return rep
    try:
        d = json.loads(ch.digest.read_text())
    except json.JSONDecodeError as e:
        rep.err(f"not valid JSON: {e}")
        return rep
    problems = sorted(validator.iter_errors(d), key=lambda e: list(e.absolute_path))
    for e in problems[:12]:
        loc = "/".join(str(p) for p in e.absolute_path) or "(top)"
        rep.err(f"schema {loc}: {e.message[:200]}")
    if len(problems) > 12:
        rep.err(f"... and {len(problems) - 12} more schema errors")
    if problems:
        return rep
    if d["id"] != ch.id:
        rep.err(f"id is {d['id']!r}, expected {ch.id!r}")

    text = ch.text
    copy = Copy(ch)
    seen: set[str] = set()
    for i, c in enumerate(d["concepts"]):
        where = f"concepts[{i}] {c['name']!r}"
        rep.check_pages(where, c["pages"])
        rep.check_copy(copy, where, c["gist"])
        key = c["name"].lower()
        if key in seen:
            rep.err(f"{where}: duplicate concept name")
        seen.add(key)
    seen = set()
    for i, a in enumerate(d["apis"]):
        where = f"apis[{i}] {a['name']!r}"
        rep.check_pages(where, a["pages"])
        rep.check_copy(copy, where, a["note"])
        if re.sub(r"\(.*\)$", "", a["name"].strip()) not in text:
            rep.err(f"{where}: the name does not occur in the chapter text; check it against the book")
        if a["name"] in seen:
            rep.err(f"{where}: duplicate API name")
        seen.add(a["name"])
    for i, m in enumerate(d["mentions"]):
        if re.sub(r"\(.*\)$", "", m.strip()).lower() not in text.lower():
            rep.warn(f"mentions[{i}] {m!r}: not found in the chapter text")
    in_apis = {re.sub(r"\(.*\)$", "", a["name"]).lower() for a in d["apis"]}
    for m in d["mentions"]:
        if re.sub(r"\(.*\)$", "", m).lower() in in_apis:
            rep.err(f"mentions: {m!r} is already in apis")
    for i, r in enumerate(d["rules"]):
        where = f"rules[{i}]"
        rep.check_pages(where, r["pages"])
        rep.check_copy(copy, where, r["rule"])
    for i, c in enumerate(d["code_patterns"]):
        where = f"code_patterns[{i}]"
        rep.check_pages(where, c["pages"])
        rep.check_copy(copy, where, c["shows"])
    refs = set()
    for i, r in enumerate(d["references"]):
        where = f"references[{i}] {r['to']!r}"
        rep.check_pages(where, r["pages"])
        if r["to"] not in ids:
            rep.err(f"{where}: not a chapter id (see `uv run tools/ingest.py ids`)")
        elif r["to"] == ch.id:
            rep.err(f"{where}: a chapter cannot reference itself")
        elif r["to"] in SKIP:
            rep.err(f"{where}: {r['to']} has no digest; do not reference it")
        if r["to"] in refs:
            rep.err(f"{where}: duplicate reference; merge them")
        refs.add(r["to"])
    for i, v in enumerate(d["version_sensitive"]):
        where = f"version_sensitive[{i}]"
        rep.check_pages(where, v["pages"])
        rep.check_copy(copy, where, v["claim"])
    shape_quiet = d["shape"] in ("narrative", "overview")
    if not d["rules"] and not shape_quiet:
        rep.err("no rules: every chapter that is not narrative or overview teaches something actionable")
    if not d["apis"] and d["shape"] == "api-guide":
        rep.err("an api-guide chapter must list the APIs it teaches")
    if d["code_patterns"] and not d["frameworks"] and any(c["framework"] in ("swiftui", "uikit", "both") for c in d["code_patterns"]):
        rep.err("code_patterns use swiftui or uikit but `frameworks` is empty")
    used = {c["framework"] for c in d["code_patterns"]}
    for fw, tags in (("swiftui", {"swiftui", "both"}), ("uikit", {"uikit", "both"})):
        if used & tags and fw not in d["frameworks"]:
            rep.err(f"code_patterns show {fw} code but `frameworks` lacks {fw!r}")

    size = len(dumps(d).encode())
    if size > 1.3 * ch.digest_cap:
        rep.err(f"digest is {size} bytes, over the limit of {int(1.3 * ch.digest_cap)} for this chapter; keep the items that matter most")
    elif size > ch.digest_cap:
        rep.warn(f"digest is {size} bytes; the target for this chapter is {ch.digest_cap}")
    return rep


# ---------------------------------------------------------------- commands

def pick(ids: list[str]) -> list[Chapter]:
    ch = by_id()
    out = []
    for i in ids:
        if i not in ch:
            sys.exit(f"unknown chapter id {i!r} (intro-contents has no card). `uv run tools/ingest.py ids` lists them.")
        out.append(ch[i])
    return out or list(ch.values())


def cmd_ids(_: argparse.Namespace) -> int:
    for c in load_toc():
        pp = f"{c.lo}" if c.lo == c.hi else f"{c.lo}-{c.hi}"
        print(f"{c.id:28} pp.{pp:10} {c.title}")
    return 0


def cmd_prep(a: argparse.Namespace) -> int:
    SOURCES.mkdir(exist_ok=True)
    for c in pick(a.ids):
        if c.card.exists() and not a.force:
            print(f"{c.id}: sources/{c.id}.md exists (use --force to overwrite)")
            continue
        c.card.write_text(skeleton(c))
        print(f"{c.id}: wrote {c.card.relative_to(ROOT)}; digest to write: {c.digest.relative_to(ROOT)} "
              f"(target ≤ {c.digest_cap} bytes; takeaways: "
              f"{'three, from p.' + str(c.takeaways_page) if c.takeaways_page else 'none, list the main points'})")
    return 0


def cmd_check(a: argparse.Namespace) -> int:
    chapters = by_id()
    ids = set(all_ids())
    validator = Draft202012Validator(json.loads(SCHEMA.read_text()))
    targets = pick(a.ids)
    n_err = n_warn = n_ok = 0
    for c in targets:
        if not a.ids and not a.all and not (c.card.exists() or c.digest.exists()):
            continue
        reps = []
        for exists, fn in ((c.card.exists(), lambda: check_card(c, chapters)),
                           (c.digest.exists(), lambda: check_digest(c, chapters, validator, ids))):
            if exists or a.ids or a.all:
                reps.append(fn())
        errs = [f"{r.kind}: {m}" for r in reps for m in r.errors]
        warns = [f"{r.kind}: {m}" for r in reps for m in r.warnings]
        n_err += len(errs)
        n_warn += len(warns)
        if errs or warns:
            print(c.id)
            for m in errs:
                print(f"  ERROR {m}")
            for m in warns:
                print(f"  warn  {m}")
        if not errs:
            n_ok += 1
        if a.ids and c.digest.exists():
            size = len(dumps(json.loads(c.digest.read_text())).encode()) if not errs else c.digest.stat().st_size
            print(f"{c.id}: digest {size} bytes (target {c.digest_cap}, limit {int(1.3 * c.digest_cap)})")
    print(f"{n_ok} chapters ok, {n_err} errors, {n_warn} warnings")
    return 1 if n_err else 0


def state(c: Chapter, chapters, validator, ids) -> str:
    has_card, has_digest = c.card.exists(), c.digest.exists()
    if not has_card and not has_digest:
        return "missing"
    if not (has_card and has_digest):
        return "started"
    bad = check_card(c, chapters).errors or check_digest(c, chapters, validator, ids).errors
    return "invalid" if bad else "done"


def cmd_status(a: argparse.Namespace) -> int:
    chapters = by_id()
    ids = set(all_ids())
    validator = Draft202012Validator(json.loads(SCHEMA.read_text()))
    books: dict[str, dict[str, list[str]]] = {}
    for c in load_toc():
        books.setdefault(c.book, {}).setdefault(state(c, chapters, validator, ids), []).append(c.id)
    total = {"done": 0, "invalid": 0, "started": 0, "missing": 0}
    for b, st in books.items():
        print(f"{b:8}" + "  ".join(f"{k} {len(st.get(k, []))}" for k in total))
        for k in total:
            total[k] += len(st.get(k, []))
    print(f"{'total':8}" + "  ".join(f"{k} {v}" for k, v in total.items()))
    if a.verbose:
        for st in books.values():
            for k in ("invalid", "started", "missing"):
                for i in st.get(k, []):
                    print(f"  {k}: {i}")
    return 0


def cmd_format(a: argparse.Namespace) -> int:
    for c in pick(a.ids):
        if not c.digest.exists():
            continue
        d = json.loads(c.digest.read_text())
        new = dumps(d)
        if c.digest.read_text() != new:
            c.digest.write_text(new)
            print(f"{c.id}: reformatted")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    rows = {}
    for c in load_toc():
        cb = c.card.stat().st_size if c.card.exists() else 0
        db = c.digest.stat().st_size if c.digest.exists() else 0
        r = rows.setdefault(c.book, [0, 0, 0, 0])
        r[0] += 1
        r[1] += cb
        r[2] += db
        r[3] += len(c.text.encode())
    print(f"{'book':8}{'n':>4}{'cards':>10}{'digests':>10}{'raw':>11}   (bytes)")
    tot = [0, 0, 0, 0]
    for b, r in rows.items():
        print(f"{b:8}{r[0]:>4}{r[1]:>10}{r[2]:>10}{r[3]:>11}")
        tot = [x + y for x, y in zip(tot, r)]
    print(f"{'total':8}{tot[0]:>4}{tot[1]:>10}{tot[2]:>10}{tot[3]:>11}")
    print(f"cards + digests ≈ {(tot[1] + tot[2]) // 4:,} tokens (bytes / 4)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("ids").set_defaults(fn=cmd_ids)
    p = sub.add_parser("prep")
    p.add_argument("ids", nargs="+")
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_prep)
    p = sub.add_parser("check")
    p.add_argument("ids", nargs="*")
    p.add_argument("--all", action="store_true", help="every chapter must have a card and a digest")
    p.set_defaults(fn=cmd_check)
    p = sub.add_parser("status")
    p.add_argument("-v", "--verbose", action="store_true")
    p.set_defaults(fn=cmd_status)
    p = sub.add_parser("format")
    p.add_argument("ids", nargs="*")
    p.set_defaults(fn=cmd_format)
    sub.add_parser("stats").set_defaults(fn=cmd_stats)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
