#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""The eval set (Phase 9.1): validate the tasks, find the wiki pages they target, export them for skill-creator.

    uv run tools/evals.py check [BOOK ...]      # validate meta/evals/tasks/, triggers.json and the reviews; exit 1 on errors
    uv run tools/evals.py check --reviewed      # also an error: a task without a review, a finding without a resolution
    uv run tools/evals.py stats                 # tasks by book, kind and framework; chapters covered; distinctive share
    uv run tools/evals.py prep [BOOK ...]       # write meta/work/evals/<book>.md: each task with the raw pages it cites
    uv run tools/evals.py targets               # write meta/evals/targets.yaml: the wiki pages that cite each key point
    uv run tools/evals.py export                # write meta/evals/evals.json in skill-creator's format

Tasks are written from the raw chapters, never from the wiki (rubric: meta/templates/eval-task.md), one file per
book in `meta/evals/tasks/<book>.yaml`, plus `cross.yaml` for tasks that span books. A task holds a prompt, the files
it hands over, and 3 to 6 key points, each cited to the book pages it rests on, so a grader can score an answer
and a checker can verify the point against the book.

A fresh verifier checks each file against the raw pages (rubric: meta/templates/eval-verification.md) and writes
`meta/evals/review/<book>.yaml`:

    book: a11y
    tasks:
      - id: a11y-star-rating
        prompt: ok                    # ok | leak | unrealistic; otherwise prompt_note, later prompt_resolution
        points:                       # one per key point, in order
          - verdict: supported        # supported | partial | unsupported | wrong-page | not-distinctive
            note: ""
            resolution: {kind: fixed, note: "..."}    # written afterwards, never by the verifier
        avoid: [{verdict: supported}]
        gaps: [{verdict: confirmed}]  # confirmed | covered (another chapter covers it)

`targets` is mechanical: a key point's targets are the wiki pages whose manifest `sources` overlap its citation,
hubs left out. Phase 9.2 counts a page as reached when a run read one of them.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf
import wiki as wk

ROOT = mf.ROOT
EVALS = ROOT / "meta/evals"
WORK = ROOT / "meta/work/evals"
FACTS = ROOT / "meta/verify/currency/facts.md"

SKILL_NAME = "best-in-class-ios"
CROSS = "cross"
KINDS = ("build", "review", "decide", "explain")
TASK_KEYS = {"id", "kind", "frameworks", "chapters", "prompt", "files", "expected_output", "key_points",
             "avoid", "gaps", "since_book", "notes"}
POINT_KEYS = {"point", "cite", "distinctive"}
POINTS_MIN, POINTS_MAX = 3, 6
OPTIONAL_MAX = 2
CITE_SPAN_MAX = 4                  # pages in one citation part
COPY_RUN = 12                      # words in a row from the cited chapter
PROMPT_BANNED = re.compile(r"\b(?:wiki|best[- ]in[- ]class|jordan morgan|the book|this book)\b|\[@", re.I)
PROMPT_VERDICTS = ("ok", "leak", "unrealistic")
POINT_VERDICTS = ("supported", "partial", "unsupported", "wrong-page", "not-distinctive")
GAP_VERDICTS = ("confirmed", "covered")
RESOLUTIONS = ("fixed", "rejected")


def tasks_dir() -> Path:
    return EVALS / "tasks"


def review_dir() -> Path:
    return EVALS / "review"


# ---------------------------------------------------------------- loading

def books() -> list[str]:
    keys = {ch["book"] for ch in mf.load_toc().values()}
    return sorted(keys) + [CROSS]


def load_file(path: Path) -> dict:
    data = yaml.safe_load(path.read_text()) or {}
    return data if isinstance(data, dict) else {"_bad": True}


def load_tasks(selected: list[str] | None = None) -> dict[str, dict]:
    """book -> parsed task file."""
    out = {}
    for path in sorted(tasks_dir().glob("*.yaml")):
        if selected and path.stem not in selected:
            continue
        out[path.stem] = load_file(path)
    return out


def all_tasks(files: dict[str, dict]) -> list[tuple[str, dict]]:
    return [(book, t) for book, f in files.items() for t in (f.get("tasks") or []) if isinstance(t, dict)]


def cite_parts(cite) -> list[tuple[str, int, int, bool]] | None:
    if not isinstance(cite, str) or not wk.CITE_LIKE.fullmatch(cite.strip()):
        return None
    return wk.parse_cite(cite.strip())


# ---------------------------------------------------------------- check

class Report:
    def __init__(self) -> None:
        self.items: list[tuple[str, str, str]] = []

    def error(self, where: str, msg: str) -> None:
        self.items.append(("error", where, msg))

    def warn(self, where: str, msg: str) -> None:
        self.items.append(("warning", where, msg))

    @property
    def errors(self) -> int:
        return sum(1 for s, _, _ in self.items if s == "error")


def copied_run(text: str, source: str, n: int = COPY_RUN) -> str | None:
    """The first run of `n` words of `text` that also appears in `source`, or None."""
    w = wk.words(text)
    if len(w) < n:
        return None
    src = " " + " ".join(wk.words(source)) + " "
    for i in range(len(w) - n + 1):
        run = " ".join(w[i:i + n])
        if f" {run} " in src:
            return run
    return None


def check_cite(rep: Report, where: str, cite, task_chapters: set[str], toc: dict) -> list[tuple[str, int, int]]:
    parts = cite_parts(cite)
    if parts is None:
        rep.error(where, f"malformed citation {cite!r}; use [@<chapter-id> p.N] or [@<chapter-id> pp.N-M]")
        return []
    out = []
    for ch, a, b, single in parts:
        if ch not in toc:
            rep.error(where, f"unknown chapter {ch}")
            continue
        lo, hi = toc[ch]["pages"]
        if not (lo <= a <= b <= hi):
            rep.error(where, f"{ch} {wk.span_text(a, b)} lies outside the chapter (pp.{lo}-{hi})")
            continue
        if not single and a == b:
            rep.error(where, f"{ch} pp.{a}-{b}: write a single page as p.{a}")
        if b - a + 1 > CITE_SPAN_MAX:
            rep.warn(where, f"{ch} pp.{a}-{b} spans {b - a + 1} pages; cite where the point is said (at most {CITE_SPAN_MAX})")
        if ch not in task_chapters:
            rep.error(where, f"{ch} is cited but missing from the task's chapters")
        out.append((ch, a, b))
    return out


def cited_text(parts: list[tuple[str, int, int]]) -> str:
    chunks = []
    for ch, a, b in parts:
        pages = mf.page_texts(ch) or {}
        chunks.extend(pages.get(p, "") for p in range(a, b + 1))
    return "\n".join(chunks)


def check_tasks(files: dict[str, dict], rep: Report) -> None:
    toc = mf.load_toc()
    valid_books = set(books())
    facts = FACTS.read_text() if FACTS.exists() else ""
    seen: dict[str, str] = {}
    for book, f in files.items():
        rel = f"meta/evals/tasks/{book}.yaml"
        if f.get("_bad") or not isinstance(f.get("tasks"), list):
            rep.error(rel, "expected a mapping with `book` and a `tasks` list")
            continue
        if book not in valid_books:
            rep.error(rel, f"unknown book {book!r}; the file name is a book key or {CROSS!r}")
        if f.get("book") != book:
            rep.error(rel, f"`book` must equal the file name ({book})")
        for i, t in enumerate(f["tasks"], 1):
            if not isinstance(t, dict):
                rep.error(rel, f"task {i} is not a mapping")
                continue
            check_task(rep, book, t, i, toc, facts, seen)


def check_task(rep: Report, book: str, t: dict, i: int, toc: dict, facts: str, seen: dict[str, str]) -> None:
    tid = t.get("id")
    where = f"{book}:{tid or f'#{i}'}"
    for k in sorted(set(t) - TASK_KEYS):
        rep.error(where, f"unknown field {k!r}")
    id_re = re.compile(rf"^{re.escape(book)}(-[a-z0-9]+){{1,5}}$")
    if not isinstance(tid, str) or not id_re.match(tid):
        rep.error(where, f"id must be `{book}-<slug>`: lowercase kebab-case, 1 to 5 words after the book key")
    elif tid in seen:
        rep.error(where, f"duplicate id (also in {seen[tid]})")
    else:
        seen[tid] = book
    if t.get("kind") not in KINDS:
        rep.error(where, f"kind must be one of {', '.join(KINDS)}")
    fw = t.get("frameworks")
    if not isinstance(fw, list) or any(x not in mf.FRAMEWORKS for x in fw):
        rep.error(where, "frameworks must be a list of swiftui, uikit (or [])")

    chapters = t.get("chapters")
    if not isinstance(chapters, list) or not chapters:
        rep.error(where, "chapters must list the chapters the key points cite")
        chapters = []
    for ch in chapters:
        if ch not in toc:
            rep.error(where, f"unknown chapter {ch}")
        elif book != CROSS and toc[ch]["book"] != book:
            rep.error(where, f"{ch} belongs to {toc[ch]['book']}, not {book}; put a task that spans books in {CROSS}.yaml")
    task_chapters = set(chapters)

    prompt = t.get("prompt")
    if not isinstance(prompt, str) or len(prompt.strip()) < 20:
        rep.error(where, "prompt is missing or too short")
    else:
        m = PROMPT_BANNED.search(prompt)
        if m:
            rep.error(where, f"the prompt names {m.group(0)!r}: a user asks about their app, not about the book or the wiki")
    files = t.get("files") or []
    if not isinstance(files, list):
        rep.error(where, "files must be a list")
        files = []
    for p in files:
        path = ROOT / str(p)
        if not str(p).startswith("meta/evals/files/"):
            rep.error(where, f"{p}: task files live in meta/evals/files/")
        elif not path.is_file():
            rep.error(where, f"{p} does not exist")
    if not isinstance(t.get("expected_output"), str) or not t["expected_output"].strip():
        rep.error(where, "expected_output is missing")

    cited_chapters: set[str] = set()
    points = t.get("key_points")
    if not isinstance(points, list) or not (POINTS_MIN <= len(points) <= POINTS_MAX):
        rep.error(where, f"key_points must hold {POINTS_MIN} to {POINTS_MAX} points")
        points = points if isinstance(points, list) else []
    distinctive = 0
    for n, p in enumerate(points, 1):
        pw = f"{where} point {n}"
        if not isinstance(p, dict):
            rep.error(pw, "a key point is a mapping with point, cite, distinctive")
            continue
        for k in sorted(set(p) - POINT_KEYS):
            rep.error(pw, f"unknown field {k!r}")
        if not isinstance(p.get("point"), str) or not p["point"].strip():
            rep.error(pw, "point is missing")
        if not isinstance(p.get("distinctive"), bool):
            rep.error(pw, "distinctive must be true or false")
        elif p["distinctive"]:
            distinctive += 1
        parts = check_cite(rep, pw, p.get("cite"), task_chapters, toc)
        cited_chapters.update(ch for ch, _, _ in parts)
        if parts and isinstance(p.get("point"), str):
            run = copied_run(p["point"], cited_text(parts))
            if run:
                rep.warn(pw, f"copies {COPY_RUN} words from the book: “{run}”; paraphrase")
    if points and distinctive * 2 < len(points):
        rep.error(where, f"{distinctive} of {len(points)} key points are distinctive; at least half must be")

    for field in ("avoid", "gaps", "since_book"):
        items = t.get(field) or []
        if not isinstance(items, list) or len(items) > OPTIONAL_MAX:
            rep.error(where, f"{field} must be a list of at most {OPTIONAL_MAX} items")
            continue
        for n, item in enumerate(items, 1):
            iw = f"{where} {field} {n}"
            if field == "gaps":
                if not isinstance(item, str) or not item.strip():
                    rep.error(iw, "a gap is one sentence")
                continue
            if not isinstance(item, dict) or not isinstance(item.get("point"), str):
                rep.error(iw, f"{field} items are mappings with point and {'cite' if field == 'avoid' else 'source'}")
                continue
            if field == "avoid":
                if set(item) - {"point", "cite"}:
                    rep.error(iw, "avoid items have point and cite only")
                parts = check_cite(rep, iw, item.get("cite"), task_chapters, toc)
                cited_chapters.update(ch for ch, _, _ in parts)
            else:
                if set(item) - {"point", "source"}:
                    rep.error(iw, "since_book items have point and source only")
                src = item.get("source")
                if not isinstance(src, str) or not src.startswith("https://developer.apple.com/"):
                    rep.error(iw, "source must be a developer.apple.com URL")
                elif facts and src not in facts:
                    rep.error(iw, f"source is not in {FACTS.relative_to(ROOT)}; copy the URL from there")
    for ch in sorted(task_chapters - cited_chapters):
        rep.warn(where, f"{ch} is listed in chapters but no key point or avoid item cites it")


def check_triggers(rep: Report) -> None:
    path = EVALS / "triggers.json"
    rel = "meta/evals/triggers.json"
    if not path.exists():
        rep.warn(rel, "no trigger eval set yet")
        return
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        rep.error(rel, f"invalid JSON: {e}")
        return
    if not isinstance(data, list):
        rep.error(rel, "expected a list of {query, should_trigger}")
        return
    seen = set()
    for i, q in enumerate(data, 1):
        if not isinstance(q, dict) or set(q) != {"query", "should_trigger"} \
                or not isinstance(q["query"], str) or not isinstance(q["should_trigger"], bool):
            rep.error(rel, f"item {i}: expected exactly {{query: str, should_trigger: bool}}")
            continue
        key = q["query"].strip().lower()
        if key in seen:
            rep.error(rel, f"item {i}: duplicate query")
        seen.add(key)
    pos = sum(1 for q in data if isinstance(q, dict) and q.get("should_trigger") is True)
    neg = len(data) - pos
    if min(pos, neg) * 3 < max(pos, neg) * 2:
        rep.warn(rel, f"{pos} should trigger, {neg} should not: keep the two sides within 2:3")


def check_reviews(files: dict[str, dict], rep: Report, reviewed: bool, selected: bool = False) -> None:
    """`selected`: only some task files were loaded, so a review of another book is skipped, not an error."""
    tasks = {t.get("id"): (book, t) for book, t in all_tasks(files)}
    seen = set()
    for path in sorted(review_dir().glob("*.yaml")) if review_dir().exists() else []:
        rel = f"meta/evals/review/{path.name}"
        data = load_file(path)
        if path.stem not in files:
            if selected:
                continue
            rep.error(rel, f"no task file meta/evals/tasks/{path.stem}.yaml")
            continue
        for r in data.get("tasks") or []:
            tid = r.get("id") if isinstance(r, dict) else None
            if tid not in tasks or tasks[tid][0] != path.stem:
                rep.error(rel, f"{tid}: no such task in {path.stem}.yaml")
                continue
            seen.add(tid)
            t = tasks[tid][1]
            where = f"{rel} {tid}"
            pv = r.get("prompt")
            if pv not in PROMPT_VERDICTS:
                rep.error(where, f"prompt must be one of {', '.join(PROMPT_VERDICTS)}")
            elif pv != "ok":
                check_resolution(rep, f"{where} prompt", {"resolution": r.get("prompt_resolution")}, reviewed)
            for field, verdicts, ok in (("points", POINT_VERDICTS, "supported"), ("avoid", POINT_VERDICTS, "supported"),
                                        ("gaps", GAP_VERDICTS, "confirmed")):
                items = r.get(field) or []
                want = len(t.get({"points": "key_points"}.get(field, field)) or [])
                if len(items) != want and not any(isinstance(x, dict) and x.get("resolution") for x in items):
                    rep.error(where, f"{field}: {len(items)} verdicts for {want} items")
                for n, item in enumerate(items, 1):
                    v = item.get("verdict") if isinstance(item, dict) else None
                    if v not in verdicts:
                        rep.error(f"{where} {field} {n}", f"verdict must be one of {', '.join(verdicts)}")
                    elif v != ok:
                        check_resolution(rep, f"{where} {field} {n}", item, reviewed)
    if reviewed:
        for tid, (book, _) in tasks.items():
            if tid not in seen:
                rep.error(f"meta/evals/review/{book}.yaml", f"{tid} has no review")


def check_resolution(rep: Report, where: str, item: dict, reviewed: bool) -> None:
    res = item.get("resolution")
    if res is None:
        if reviewed:
            rep.error(where, "finding without a resolution")
        return
    if not isinstance(res, dict) or res.get("kind") not in RESOLUTIONS or not res.get("note"):
        rep.error(where, f"resolution needs kind ({', '.join(RESOLUTIONS)}) and a note")


def cmd_check(a: argparse.Namespace) -> int:
    files = load_tasks(a.books or None)
    rep = Report()
    if not files:
        rep.error("meta/evals/tasks/", "no task files")
    check_tasks(files, rep)
    if not a.books:
        check_triggers(rep)
    check_reviews(files, rep, a.reviewed, selected=bool(a.books))
    for sev, where, msg in rep.items:
        print(f"{sev}: {where}: {msg}")
    n = len(all_tasks(files))
    print(f"{n} tasks in {len(files)} files: {rep.errors} errors, {len(rep.items) - rep.errors} warnings")
    return 1 if rep.errors else 0


# ---------------------------------------------------------------- stats

def cmd_stats(_: argparse.Namespace) -> int:
    files = load_tasks()
    toc = mf.load_toc()
    tasks = all_tasks(files)
    print(f"{len(tasks)} tasks")
    print(f"{'book':<8} {'tasks':>5} {'chapters':>9} {'points':>6} {'distinct':>8} {'avoid':>5} {'gaps':>4} {'since':>5}  kinds")
    for book in books():
        ts = [t for b, t in tasks if b == book]
        if not ts:
            continue
        chs = {c for t in ts for c in t.get("chapters") or []}
        total = sum(1 for ch in toc.values() if ch["book"] == book) if book != CROSS else 0
        pts = [p for t in ts for p in t.get("key_points") or []]
        dist = sum(1 for p in pts if p.get("distinctive"))
        kinds = Counter(t.get("kind") for t in ts)
        print(f"{book:<8} {len(ts):>5} {len(chs):>4}/{total:<4} {len(pts):>6} {dist / max(len(pts), 1):>8.0%} "
              f"{sum(len(t.get('avoid') or []) for t in ts):>5} {sum(len(t.get('gaps') or []) for t in ts):>4} "
              f"{sum(len(t.get('since_book') or []) for t in ts):>5}  "
              + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
    fw = Counter(tuple(sorted(t.get("frameworks") or [])) for _, t in tasks)
    print("frameworks: " + ", ".join(f"{'+'.join(k) or 'none'} {v}" for k, v in fw.most_common()))
    print("with files: " + str(sum(1 for _, t in tasks if t.get("files"))))
    return 0


# ---------------------------------------------------------------- prep

def cmd_prep(a: argparse.Namespace) -> int:
    files = load_tasks(a.books or None)
    WORK.mkdir(parents=True, exist_ok=True)
    for book, f in files.items():
        out = [f"# Eval tasks to verify: {book}", "",
               "Rubric: meta/templates/eval-verification.md. Each task: the prompt, its files, the key points, "
               "then the raw text of every page the task cites.", ""]
        for t in f.get("tasks") or []:
            out += [f"## {t.get('id')} ({t.get('kind')})", "", "### Prompt", "", (t.get("prompt") or "").rstrip(), ""]
            for p in t.get("files") or []:
                path = ROOT / p
                body = path.read_text() if path.is_file() else "(missing)"
                out += [f"### File `{p}`", "", "```swift", body.rstrip(), "```", ""]
            out += ["### Key points", ""]
            for n, p in enumerate(t.get("key_points") or [], 1):
                tag = "distinctive" if p.get("distinctive") else "generic"
                out.append(f"{n}. ({tag}) {p.get('point')} {p.get('cite')}")
            for field in ("avoid", "gaps", "since_book"):
                items = t.get(field) or []
                if items:
                    out += ["", f"### {field}", ""]
                    for n, it in enumerate(items, 1):
                        out.append(f"{n}. " + (it if isinstance(it, str) else f"{it.get('point')} {it.get('cite') or it.get('source')}"))
            pages: dict[str, set[int]] = defaultdict(set)
            for p in (t.get("key_points") or []) + (t.get("avoid") or []):
                for ch, a_, b, _ in cite_parts(p.get("cite")) or []:
                    pages[ch].update(range(a_, b + 1))
            out += ["", "### Cited raw pages", ""]
            for ch in sorted(pages):
                texts = mf.page_texts(ch) or {}
                for pg in sorted(pages[ch]):
                    out += [f"#### {ch} p.{pg}", "", texts.get(pg, "(raw/chapters not built)").strip(), ""]
        path = WORK / f"{book}.md"
        path.write_text("\n".join(out) + "\n")
        print(f"{path.relative_to(ROOT)}: {len(f.get('tasks') or [])} tasks, {len(''.join(out)) // 4:,} tokens (approx.)")
    return 0


# ---------------------------------------------------------------- targets

def point_targets(parts: list[tuple[str, int, int, bool]], pages: list[dict]) -> list[str]:
    """Non-hub pages whose sources overlap the citation: topic, api and tool pages first, narrowest source first."""
    hits: dict[str, tuple[int, int]] = {}
    for p in pages:
        if p["type"] == "hub":
            continue
        for s in p["sources"]:
            parsed = mf.parse_source(s)
            if not parsed:
                continue
            ch, lo, hi = parsed
            for cch, a, b, _ in parts:
                if ch == cch and lo <= b and a <= hi:
                    rank = (1 if p["type"] in mf.SYNTHESIS_TYPES else 0, hi - lo)
                    hits[p["slug"]] = min(hits.get(p["slug"], rank), rank)
    return sorted(hits, key=lambda s: (hits[s], s))


def compute_targets(files: dict[str, dict], pages: list[dict]) -> tuple[dict, list[str]]:
    types = {p["slug"]: p["type"] for p in pages}
    out, missing = {}, []
    for _, t in all_tasks(files):
        per_point = []
        for n, p in enumerate(t.get("key_points") or [], 1):
            slugs = point_targets(cite_parts(p.get("cite")) or [], pages)
            per_point.append(slugs)
            if not slugs:
                missing.append(f"{t.get('id')} point {n} {p.get('cite')}")
        counts = Counter(s for slugs in per_point for s in slugs)
        union = sorted(counts, key=lambda s: (types[s] in mf.SYNTHESIS_TYPES, -counts[s], s))
        out[t.get("id")] = {
            "pages": [s for s in union if types[s] not in mf.SYNTHESIS_TYPES],
            "synthesis": [s for s in union if types[s] in mf.SYNTHESIS_TYPES],
            "points": [[s for s in slugs if types[s] not in mf.SYNTHESIS_TYPES] for slugs in per_point],
        }
    return out, missing


def cmd_targets(_: argparse.Namespace) -> int:
    files = load_tasks()
    out, missing = compute_targets(files, mf.pages_of(mf.load_manifest()))
    header = ("# Generated by `uv run tools/evals.py targets`; do not edit.\n"
              "# For each task: `pages`, the topic, api and tool pages whose manifest sources overlap a key point's\n"
              "# citation (most points served first); `synthesis`, the playbooks and checklists that do; `points`, the\n"
              "# topic, api and tool pages per key point, narrowest source first. Hubs are left out.\n")
    path = EVALS / "targets.yaml"
    path.write_text(header + yaml.safe_dump(out, sort_keys=False, width=120, allow_unicode=True))
    print(f"{path.relative_to(ROOT)}: {len(out)} tasks")
    for m in missing:
        print(f"no target: {m}")
    return 0


# ---------------------------------------------------------------- export

def expectations(t: dict) -> list[str]:
    out = [p["point"] for p in t.get("key_points") or []]
    out += [f"Does not do this, which the guidance warns against: {a['point']}" for a in t.get("avoid") or []]
    out += [f"Says the guidance does not cover this, or marks its own advice on it as unverified: {g}"
            for g in t.get("gaps") or []]
    out += [s["point"] for s in t.get("since_book") or []]
    return out


def cmd_export(_: argparse.Namespace) -> int:
    files = load_tasks()
    evals = []
    for n, (book, t) in enumerate(all_tasks(files), 1):
        evals.append({
            "id": n,
            "name": t["id"],
            "book": book,
            "kind": t["kind"],
            "prompt": t["prompt"].rstrip(),
            "expected_output": t["expected_output"],
            "files": t.get("files") or [],
            "expectations": expectations(t),
        })
    path = EVALS / "evals.json"
    path.write_text(json.dumps({"skill_name": SKILL_NAME, "evals": evals}, indent=2, ensure_ascii=False) + "\n")
    print(f"{path.relative_to(ROOT)}: {len(evals)} evals, {sum(len(e['expectations']) for e in evals)} expectations")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("books", nargs="*")
    p.add_argument("--reviewed", action="store_true", help="every task reviewed, every finding resolved")
    p.set_defaults(fn=cmd_check)
    sub.add_parser("stats").set_defaults(fn=cmd_stats)
    p = sub.add_parser("prep")
    p.add_argument("books", nargs="*")
    p.set_defaults(fn=cmd_prep)
    sub.add_parser("targets").set_defaults(fn=cmd_targets)
    sub.add_parser("export").set_defaults(fn=cmd_export)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
