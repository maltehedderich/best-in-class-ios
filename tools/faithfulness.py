#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""The faithfulness check (Phase 6.2): compare every wiki page with the book pages it cites.

    uv run tools/faithfulness.py prep [CLUSTER ...]   # excerpts, card notes and code diffs for a checker, per cluster
    uv run tools/faithfulness.py check [CLUSTER ...]  # validate the reports and, where present, the 6.3 decisions
    uv run tools/faithfulness.py check --decided      # also an error: a finding without a decision (the 6.3 gate)
    uv run tools/faithfulness.py merge                # write meta/verify/report.md from all reports and decisions
    uv run tools/faithfulness.py codediff [SLUG ...]  # print the code lines the cited pages do not print
    uv run tools/faithfulness.py digest-prep          # the digests' high-risk version-sensitive claims, with their book pages

A checker is a fresh agent that reads one cluster's pages against the raw pages they may cite. `prep` writes
what it needs into meta/work/verify/<cluster>/ (gitignored): `pages.md` (each page with its source ranges),
`excerpts/<chapter>.md` (the union of the cluster's cited pages, anchors kept), `notes.md` (the Notes of the
cited chapters' source cards: the book's own typos and clashes) and `codediff.md`. The checker writes
`meta/verify/reports/<cluster>.yaml`, which `check` validates and `merge` summarises. A report is a list of
findings, never an edit: Phase 6.3 decides what changes.

Phase 6.3 records one decision per finding in `meta/verify/decisions/<cluster>.yaml` (`fixed`, `rejected` or
`backlog`, each with a note), plus the backlog items and the changes it hands to another cluster's pages. The
decisions of the digest check live in `decisions/digest-high-risk.yaml`, one per item that is not `ok`.

`codediff` is the deterministic part: it removes all whitespace from each code line and looks it up in the
whitespace-free text of the page's cited ranges, so line wraps and layout do not matter. A line that is not
there was changed, added or misread. Cut markers (`// …`) and the `Adapted from` line are skipped. Blocks
that carry the `Adapted from` label are listed too; the checker judges whether the label covers the change.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf

ROOT = mf.ROOT
WIKI = ROOT / "wiki"
SOURCES = ROOT / "sources"
WORK = ROOT / "meta/work/verify"
REPORTS = ROOT / "meta/verify/reports"
DECISIONS = ROOT / "meta/verify/decisions"
MERGED = ROOT / "meta/verify/report.md"
DIGEST = "digest-high-risk"

KINDS = {
    "contradicted": "the page says the opposite of the cited pages, or changes a number, name or condition",
    "unsupported": "a claim that the cited pages do not make (none of the page's sources supports it)",
    "api-name": "an API name, signature, argument label or type that the cited pages do not print",
    "code-differs": "a snippet differs from the book's code and is not labeled `Adapted from`, or the label hides a change of behavior",
    "citation": "the cited page does not carry the claim, though another page of the page's sources does",
    "strength": "the page is firmer or softer than the book (consider -> must, always -> usually), or states a worked-example choice as a rule",
    "omitted-rule": "an explicit rule, tip or takeaway in the cited pages that no wiki page carries",
    "summary": "the summary or a table row promises more than the page, or its sources, back",
    "pointer": "a one-line pointer to another page that does not state, or misstates, the rule it points to",
    "gap-claim": "a `**Not in the book:**` bullet or 'not shown' cell that the cited pages or the rest of the book contradict",
    "other": "anything else that makes the page unfaithful",
}
SEVERITIES = ("high", "medium", "low")
VERDICTS = ("clean", "minor", "major")
DECISION_KINDS = {
    "fixed": "the finding holds; the page (or manifest, digest) was changed",
    "rejected": "the finding does not hold; the note says why",
    "backlog": "a question no page change settles; it went to backlog.md",
}

FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*(\S*)")
ANCHOR = mf.ANCHOR
ADAPTED = re.compile(r"Adapted from")
CUT = re.compile(r"^(//|#|<!--|--)\s*(…|\.\.\.)\s*(-->)?$")
STRIP = re.compile(r"\s+")


# ---------------------------------------------------------------- reading

def manifest_pages() -> list[dict]:
    return mf.pages_of(mf.load_manifest())


def cluster_ids(pages: list[dict]) -> list[str]:
    seen: list[str] = []
    for p in pages:
        if p["cluster"] not in seen:
            seen.append(p["cluster"])
    return seen


def ranges_by_chapter(sources: list[str]) -> dict[str, list[tuple[int, int]]]:
    out: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for s in sources:
        parsed = mf.parse_source(s)
        if parsed:
            out[parsed[0]].append((parsed[1], parsed[2]))
    return out


def merge_ranges(rs: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for a, b in sorted(rs):
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def span(a: int, b: int) -> str:
    return f"p.{a}" if a == b else f"pp.{a}-{b}"


def chapter_pages(cid: str, cache: dict[str, dict[int, str] | None]) -> dict[int, str] | None:
    if cid not in cache:
        cache[cid] = mf.page_texts(cid)
    return cache[cid]


def card_notes(cid: str) -> str:
    path = SOURCES / f"{cid}.md"
    if not path.exists():
        return ""
    m = re.search(r"^## Notes\s*\n(.*?)(?=^## |\Z)", path.read_text(), re.S | re.M)
    return m.group(1).strip() if m else ""


def code_blocks(text: str) -> list[dict]:
    """Fenced blocks of a wiki page: first line number, language, lines as (number, text)."""
    out: list[dict] = []
    cur: dict | None = None
    fence = ""
    for no, line in enumerate(text.splitlines(), 1):
        m = FENCE.match(line)
        if cur is None:
            if m:
                fence = m.group(1)
                cur = {"start": no, "lang": m.group(2).lower(), "lines": []}
        elif m and m.group(1).startswith(fence[0]) and len(m.group(1)) >= len(fence) and not m.group(2):
            out.append(cur)
            cur = None
        else:
            cur["lines"].append((no, line))
    return out


def stripped_text(cid: str, ranges: list[tuple[int, int]], cache: dict) -> str:
    pages = chapter_pages(cid, cache)
    if pages is None:
        return ""
    parts = []
    for a, b in ranges:
        for n in range(a, b + 1):
            if n in pages:
                parts.append(STRIP.sub("", pages[n]))
    return "".join(parts)


def codediff(page: dict, cache: dict) -> list[dict]:
    path = WIKI / f"{page['slug']}.md"
    if not path.exists():
        return []
    hay = "".join(stripped_text(cid, merge_ranges(rs), cache)
                  for cid, rs in ranges_by_chapter(page["sources"]).items())
    out = []
    for blk in code_blocks(path.read_text()):
        adapted = any(ADAPTED.search(t) for _, t in blk["lines"][:2])
        missing = []
        for no, t in blk["lines"]:
            s = STRIP.sub("", t)
            if not s or ADAPTED.search(t) or CUT.match(t.strip()) or not re.search(r"\w", s):
                continue
            if s not in hay:
                missing.append((no, t.rstrip()))
        out.append({"start": blk["start"], "lang": blk["lang"] or "text", "adapted": adapted,
                    "lines": len(blk["lines"]), "missing": missing})
    return out


# ---------------------------------------------------------------- prep

def prep_cluster(cid: str, pages: list[dict], cache: dict) -> dict:
    mine = [p for p in pages if p["cluster"] == cid]
    d = WORK / cid
    (d / "excerpts").mkdir(parents=True, exist_ok=True)
    union: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for p in mine:
        for c, rs in ranges_by_chapter(p["sources"]).items():
            union[c].extend(rs)
    words = 0
    for c, rs in sorted(union.items()):
        texts = chapter_pages(c, cache)
        if texts is None:
            sys.exit(f"raw/chapters/{c}.md is not built: run `uv run tools/extract.py`")
        out, prev = [], None
        for a, b in merge_ranges(rs):
            if prev is not None:
                out.append(f"\n<!-- pages {prev + 1}-{a - 1} of this chapter are not part of this cluster's sources -->\n")
            out.extend(texts[n] for n in range(a, b + 1) if n in texts)
            prev = b
        body = "\n".join(out)
        words += len(body.split())
        (d / "excerpts" / f"{c}.md").write_text(f"# {c}: " + ", ".join(span(a, b) for a, b in merge_ranges(rs))
                                                 + "\n\n" + body + "\n")
    notes = []
    for c in sorted(union):
        n = card_notes(c)
        if n:
            notes.append(f"## {c}\n\n{n}\n")
    (d / "notes.md").write_text("# Notes of the cited chapters' source cards\n\nThe book's own typos and clashes "
                                "(text against code against images). A page that follows the book here is faithful.\n\n"
                                + ("\n".join(notes) if notes else "_No chapter of this cluster has Notes._\n"))
    lines = [f"# Cluster {cid}: pages to check\n"]
    for p in mine:
        path = WIKI / f"{p['slug']}.md"
        n = len(path.read_text().splitlines()) if path.exists() else 0
        lines.append(f"## {p['slug']} ({p['type']}, {n} lines)\n")
        lines.append(f"- file: `wiki/{p['slug']}.md`")
        lines.append(f"- summary: {p['summary']}")
        lines.append("- sources (the book pages this page may cite):")
        for c, rs in ranges_by_chapter(p["sources"]).items():
            lines.append(f"  - `{c}`: " + ", ".join(span(a, b) for a, b in merge_ranges(rs))
                         + f"  → `excerpts/{c}.md`")
        lines.append("- links: " + (", ".join(p["links"]) or "none") + "\n")
    (d / "pages.md").write_text("\n".join(lines))
    cd = [f"# Code lines the cited pages do not print\n\nPer snippet of the cluster's pages. A line is listed when its text, "
          f"with all whitespace removed, is not in the whitespace-free text of the page's cited ranges. "
          f"`unlabeled` means the snippet has no `Adapted from` line in its first two lines. Judge each: layout "
          f"(a line the PDF wrapped, two statements split) is faithful; a changed name, label, argument or "
          f"value is not.\n"]
    nmiss = 0
    for p in mine:
        blocks = codediff(p, cache)
        hit = [b for b in blocks if b["missing"]]
        cd.append(f"## {p['slug']}: {len(blocks)} snippet(s), {len(hit)} with lines not in the cited pages\n")
        for b in hit:
            label = "adapted" if b["adapted"] else "UNLABELED"
            cd.append(f"- line {b['start']} ({b['lang']}, {b['lines']} lines, {label}):")
            for no, t in b["missing"]:
                cd.append(f"  - {no}: `{t.strip()}`")
                nmiss += 1
        cd.append("")
    (d / "codediff.md").write_text("\n".join(cd))
    return {"pages": len(mine), "chapters": len(union), "words": words, "codediff": nmiss}


def cmd_prep(a: argparse.Namespace) -> int:
    pages = manifest_pages()
    ids = a.clusters or cluster_ids(pages)
    unknown = [c for c in ids if c not in cluster_ids(pages)]
    if unknown:
        sys.exit("unknown cluster: " + ", ".join(unknown))
    cache: dict = {}
    total = 0
    for c in ids:
        r = prep_cluster(c, pages, cache)
        total += r["words"]
        print(f"{c:28} {r['pages']:3} pages  {r['chapters']:2} chapters  ~{r['words']:6} words of excerpts  "
              f"{r['codediff']:3} code lines not in the cited pages")
    print(f"total ~{total} words ({total * 4 // 3} tokens) of excerpts; wrote {WORK.relative_to(ROOT)}/")
    return 0


def digest_range(pages: list[int]) -> tuple[int, int]:
    """A digest's `pages` is `[page]` or `[first, last]` (meta/digests/schema.json): a range, not a list."""
    return pages[0], pages[-1]


def cmd_digest_prep(_: argparse.Namespace) -> int:
    """The digests' high-risk version-sensitive claims, each with the raw text of the pages it names. Phase 7 starts
    from these claims, and `ingest.py check` verifies only their form."""
    import json
    cache: dict = {}
    out = ["# High-risk version-sensitive claims of the digests, with the book pages they name\n",
           "Check that each claim is what the book says on the pages given (the digest's `pages`). The book's text "
           "follows each claim.\n"]
    n = 0
    for path in sorted((ROOT / "meta/digests").glob("*.json")):
        d = json.loads(path.read_text())
        items = [v for v in d.get("version_sensitive", []) if v.get("risk") == "high"]
        if not items:
            continue
        cid = path.stem
        texts = chapter_pages(cid, cache) or {}
        out.append(f"## {cid}\n")
        for i, v in enumerate(items, 1):
            n += 1
            first, last = digest_range(v["pages"])
            out.append(f"### {cid}#{i}\n\n- claim: {v['claim']}\n- ios: {v.get('ios')}\n- why: {v['why']}\n"
                       f"- pages: {span(first, last)}\n")
            for p in range(first, last + 1):
                out.append(f"<details><summary>book p.{p}</summary>\n\n{texts.get(p, '(page not in the chapter file)')}\n\n</details>\n")
    (WORK / "digest-high.md").write_text("\n".join(out))
    print(f"wrote {(WORK / 'digest-high.md').relative_to(ROOT)}: {n} claims")
    return 0


def cmd_codediff(a: argparse.Namespace) -> int:
    cache: dict = {}
    for p in manifest_pages():
        if a.slugs and p["slug"] not in a.slugs:
            continue
        for b in codediff(p, cache):
            if b["missing"]:
                print(f"{p['slug']} line {b['start']} ({'adapted' if b['adapted'] else 'UNLABELED'}):")
                for no, t in b["missing"]:
                    print(f"  {no}: {t.strip()}")
    return 0


# ---------------------------------------------------------------- check and merge

def load_reports(ids: list[str]) -> dict[str, dict | None]:
    out: dict[str, dict | None] = {}
    for c in ids:
        path = REPORTS / f"{c}.yaml"
        out[c] = yaml.safe_load(path.read_text()) if path.exists() else None
    return out


def check_report(cid: str, rep: dict, slugs: list[str]) -> list[str]:
    errs: list[str] = []
    if not isinstance(rep, dict):
        return ["not a mapping"]
    if rep.get("cluster") != cid:
        errs.append(f"cluster is {rep.get('cluster')!r}, expected {cid!r}")
    checked = rep.get("pages_checked") or []
    if sorted(checked) != sorted(slugs):
        missing = sorted(set(slugs) - set(checked))
        extra = sorted(set(checked) - set(slugs))
        errs.append(f"pages_checked differs from the cluster (missing {missing}, unknown {extra})")
    verdicts = rep.get("verdicts") or {}
    for s in slugs:
        if verdicts.get(s) not in VERDICTS:
            errs.append(f"verdicts[{s}] must be one of {VERDICTS}")
    seen: set[str] = set()
    for i, f in enumerate(rep.get("findings") or [], 1):
        where = f"finding {i}"
        if not isinstance(f, dict):
            errs.append(f"{where}: not a mapping")
            continue
        fid = f.get("id")
        if not fid or fid in seen:
            errs.append(f"{where}: id missing or repeated ({fid!r})")
        seen.add(fid)
        if f.get("page") not in slugs:
            errs.append(f"{where} ({fid}): page {f.get('page')!r} is not in the cluster")
        if f.get("kind") not in KINDS:
            errs.append(f"{where} ({fid}): kind {f.get('kind')!r} not in {sorted(KINDS)}")
        if f.get("severity") not in SEVERITIES:
            errs.append(f"{where} ({fid}): severity must be one of {SEVERITIES}")
        for k in ("where", "page_says", "book_says", "fix"):
            if not isinstance(f.get(k), str) or not f[k].strip():
                errs.append(f"{where} ({fid}): {k} is required")
        bs = f.get("book_says")
        if isinstance(bs, str) and f.get("kind") not in {"unsupported", "gap-claim"} and not re.search(r"@[a-z0-9-]+ pp?\.\d+", bs):
            errs.append(f"{where} ({fid}): book_says needs a citation like [@chapter-id p.N]")
    checked = rep.get("checked") or {}
    for s in slugs:
        mine = [f for f in rep.get("findings") or [] if isinstance(f, dict) and f.get("page") == s]
        n = len(mine)
        high = any(f.get("severity") == "high" for f in mine)
        v = verdicts.get(s)
        if v == "clean" and n:
            errs.append(f"verdicts[{s}] is clean but {n} finding(s) name it")
        if v in {"minor", "major"} and not n:
            errs.append(f"verdicts[{s}] is {v} but no finding names it")
        if v == "minor" and high:
            errs.append(f"verdicts[{s}] is minor but a high finding names it")
        if v == "major" and not high:
            errs.append(f"verdicts[{s}] is major but no high finding names it")
        c = checked.get(s)
        if not isinstance(c, dict) or not isinstance(c.get("claims"), int) or not isinstance(c.get("snippets"), int):
            errs.append(f"checked[{s}] needs integers claims and snippets")
        elif c["claims"] < 1:
            errs.append(f"checked[{s}]: 0 claims checked")
    return errs


def load_decisions(ids: list[str]) -> dict[str, dict | None]:
    out: dict[str, dict | None] = {}
    for c in ids:
        path = DECISIONS / f"{c}.yaml"
        out[c] = yaml.safe_load(path.read_text()) if path.exists() else None
    return out


def digest_finding_ids() -> list[str]:
    path = REPORTS / f"{DIGEST}.yaml"
    if not path.exists():
        return []
    return [i["id"] for i in yaml.safe_load(path.read_text()).get("items") or [] if i.get("verdict") != "ok"]


def decided(dec: dict | None) -> dict[str, dict]:
    """Decisions by finding id (the first one wins; `check_decisions` reports a repeat)."""
    out: dict[str, dict] = {}
    for d in (dec or {}).get("decisions") or []:
        if isinstance(d, dict) and d.get("id") not in out:
            out[d.get("id")] = d
    return out


def check_decisions(cid: str, dec: dict, finding_ids: list[str], all_slugs: set[str], complete: bool = False) -> list[str]:
    """Validate one cluster's 6.3 decisions against its report's finding ids. With `complete`, a finding
    without a decision is an error."""
    if not isinstance(dec, dict):
        return ["decisions: not a mapping"]
    errs: list[str] = []
    if dec.get("cluster") != cid:
        errs.append(f"decisions: cluster is {dec.get('cluster')!r}, expected {cid!r}")
    seen: set[str] = set()
    kinds: Counter = Counter()
    for i, d in enumerate(dec.get("decisions") or [], 1):
        where = f"decision {i}"
        if not isinstance(d, dict):
            errs.append(f"{where}: not a mapping")
            continue
        fid = d.get("id")
        if fid in seen:
            errs.append(f"{where}: {fid!r} is decided twice")
        seen.add(fid)
        if fid not in finding_ids:
            errs.append(f"{where}: {fid!r} is not a finding of the report")
        if d.get("decision") not in DECISION_KINDS:
            errs.append(f"{where} ({fid}): decision must be one of {sorted(DECISION_KINDS)}")
        kinds[d.get("decision")] += 1
        if not isinstance(d.get("note"), str) or not d["note"].strip():
            errs.append(f"{where} ({fid}): note is required (what changed, or why not)")
    if complete:
        open_ = [f for f in finding_ids if f not in seen]
        if open_:
            errs.append(f"decisions: {len(open_)} finding(s) without a decision: {', '.join(open_[:5])}"
                        + (" …" if len(open_) > 5 else ""))
    backlog = dec.get("backlog") or []
    for i, b in enumerate(backlog, 1):
        if not isinstance(b, dict) or not all(isinstance(b.get(k), str) and b[k].strip() for k in ("section", "text")):
            errs.append(f"backlog item {i}: needs section and text")
    if kinds["backlog"] and not backlog:
        errs.append("decisions: a finding is decided `backlog`, but the backlog list is empty")
    for i, h in enumerate(dec.get("handoffs") or [], 1):
        if not isinstance(h, dict) or not all(isinstance(h.get(k), str) and h[k].strip() for k in ("page", "change")):
            errs.append(f"handoff {i}: needs page and change")
        elif h["page"] not in all_slugs:
            errs.append(f"handoff {i}: {h['page']!r} is not a manifest page")
    return errs


def cmd_check(a: argparse.Namespace) -> int:
    pages = manifest_pages()
    ids = a.clusters or cluster_ids(pages)
    all_slugs = {p["slug"] for p in pages}
    bad = 0
    reports = load_reports(ids)
    decisions = load_decisions(ids + ([DIGEST] if not a.clusters else []))
    n_open = n_findings = n_decided = 0
    for c in ids:
        rep = reports[c]
        if rep is None:
            print(f"{c}: no report")
            bad += 1
            continue
        slugs = [p["slug"] for p in pages if p["cluster"] == c]
        errs = check_report(c, rep, slugs)
        fids = [f.get("id") for f in rep.get("findings") or [] if isinstance(f, dict)]
        n_findings += len(fids)
        dec = decisions[c]
        if dec is not None:
            n_decided += 1
            errs += check_decisions(c, dec, fids, all_slugs, a.decided)
        elif a.decided and fids:
            errs.append(f"no decisions file for {len(fids)} finding(s)")
        n_open += sum(1 for f in fids if f not in decided(dec))
        for e in errs:
            print(f"{c}: {e}")
        bad += bool(errs)
    if not a.clusters and (decisions.get(DIGEST) is not None or a.decided):
        fids = digest_finding_ids()
        n_findings += len(fids)
        dec = decisions.get(DIGEST)
        n_decided += dec is not None
        errs = check_decisions(DIGEST, dec, fids, all_slugs, a.decided) if dec is not None else (
            [f"no decisions file for {len(fids)} digest item(s)"] if fids else [])
        n_open += sum(1 for f in fids if f not in decided(dec))
        for e in errs:
            print(f"{DIGEST}: {e}")
        bad += bool(errs)
    print(f"{len(ids) - sum(1 for c in ids if reports[c] is None)} of {len(ids)} reports present; "
          f"{n_decided} decisions files; {n_open} of {n_findings} findings open"
          + ("" if not bad else f"; {bad} with errors"))
    return 1 if bad else 0


def cmd_merge(_: argparse.Namespace) -> int:
    pages = manifest_pages()
    ids = cluster_ids(pages)
    reports = load_reports(ids)
    present = {c: r for c, r in reports.items() if r}
    decisions = load_decisions(ids + [DIGEST])
    findings = [dict(f, cluster=c, decision=decided(decisions[c]).get(f["id"]))
                for c, r in present.items() for f in r.get("findings") or []]
    by_sev = Counter(f["severity"] for f in findings)
    by_kind = Counter(f["kind"] for f in findings)
    verdicts = Counter(v for r in present.values() for v in (r.get("verdicts") or {}).values())
    out = ["# Faithfulness report (Phase 6.2)", "",
           "Generated by `uv run tools/faithfulness.py merge` from `meta/verify/reports/`. Do not edit by hand. "
           "A finding is a claim by a fresh checker, not a verdict: Phase 6.3 confirms or rejects each one, "
           "in `meta/verify/decisions/`.", "",
           f"- Clusters reported: {len(present)} of {len(ids)}; pages checked: {sum(verdicts.values())} of {len(pages)}",
           f"- Page verdicts: clean {verdicts['clean']} · minor {verdicts['minor']} · major {verdicts['major']}",
           f"- Findings: {len(findings)} (high {by_sev['high']} · medium {by_sev['medium']} · low {by_sev['low']})", "",
           "## By kind", "", "| Kind | Meaning | high | medium | low |", "|---|---|---|---|---|"]
    for k, meaning in KINDS.items():
        c = Counter(f["severity"] for f in findings if f["kind"] == k)
        out.append(f"| `{k}` | {meaning} | {c['high']} | {c['medium']} | {c['low']} |")
    out += ["", "## By cluster", "", "| Cluster | Pages | clean | minor | major | high | medium | low |", "|---|---|---|---|---|---|---|---|"]
    for c in ids:
        r = reports[c]
        n = sum(1 for p in pages if p["cluster"] == c)
        if not r:
            out.append(f"| {c} | {n} | not reported | | | | | |")
            continue
        v = Counter((r.get("verdicts") or {}).values())
        s = Counter(f["severity"] for f in r.get("findings") or [])
        out.append(f"| {c} | {n} | {v['clean']} | {v['minor']} | {v['major']} | {s['high']} | {s['medium']} | {s['low']} |")
    claims = sum(c.get("claims", 0) for r in present.values() for c in (r.get("checked") or {}).values())
    snippets = sum(c.get("snippets", 0) for r in present.values() for c in (r.get("checked") or {}).values())
    dec_rows = ["", "## Decisions (Phase 6.3)", "",
                "| Severity | findings | fixed | rejected | backlog | open |", "|---|---|---|---|---|---|"]
    for sev in SEVERITIES:
        sel = [f for f in findings if f["severity"] == sev]
        dc = Counter((f["decision"] or {}).get("decision", "open") for f in sel)
        dec_rows.append(f"| {sev} | {len(sel)} | {dc['fixed']} | {dc['rejected']} | {dc['backlog']} | {dc['open']} |")
    n_open = sum(1 for f in findings if not f["decision"])
    out[7:7] = [f"- Checked: {claims} claims traced to the book, {snippets} snippets compared",
                f"- Decided: {len(findings) - n_open} of {len(findings)} findings ({n_open} open)"]
    by_kind_at = out.index("## By kind")
    out[by_kind_at - 1:by_kind_at - 1] = dec_rows
    for sev in SEVERITIES:
        sel = [f for f in findings if f["severity"] == sev]
        out += ["", f"## {sev.capitalize()} severity ({len(sel)})", ""]
        if not sel:
            out.append("_None._")
            continue
        for f in sorted(sel, key=lambda f: (f["cluster"], f["page"], f["id"])):
            d = f["decision"]
            out += [f"### `{f['id']}`: `{f['page']}` · {f['kind']}", "",
                    f"- Where: {f['where']}", f"- Page says: {f['page_says'].strip()}",
                    f"- Book says: {f['book_says'].strip()}", f"- Fix: {f['fix'].strip()}",
                    f"- Decision: **{d['decision']}**: {str(d.get('note', '')).strip()}" if d else "- Decision: _open_", ""]
    digest = REPORTS / "digest-high-risk.yaml"
    if digest.exists():
        items = yaml.safe_load(digest.read_text()).get("items") or []
        counts = Counter(i["verdict"] for i in items)
        out += ["", f"## Digest claims (high-risk, version-sensitive): {len(items)} checked", "",
                "The claims Phase 7 starts from, checked against the book pages they name "
                "(`uv run tools/faithfulness.py digest-prep`). Not whether they still hold today. "
                + " · ".join(f"{v} {counts[v]}" for v in ("ok", "partial", "wrong", "pages")), ""]
        ddec = decided(decisions.get(DIGEST))
        for i in items:
            if i["verdict"] != "ok":
                d = ddec.get(i["id"])
                out.append(f"- `{i['id']}` **{i['verdict']}**: {str(i.get('note', '')).strip()}"
                           + (f" Decision: **{d['decision']}**: {str(d.get('note', '')).strip()}" if d else " Decision: _open_"))
    MERGED.parent.mkdir(parents=True, exist_ok=True)
    MERGED.write_text("\n".join(out) + "\n")
    print(f"wrote {MERGED.relative_to(ROOT)}: {len(findings)} findings (high {by_sev['high']}, medium {by_sev['medium']}, "
          f"low {by_sev['low']}) from {len(present)} of {len(ids)} reports; {n_open} open")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prep")
    p.add_argument("clusters", nargs="*")
    p.set_defaults(fn=cmd_prep)
    p = sub.add_parser("check")
    p.add_argument("clusters", nargs="*")
    p.add_argument("--decided", action="store_true", help="a finding without a decision is an error")
    p.set_defaults(fn=cmd_check)
    p = sub.add_parser("codediff")
    p.add_argument("slugs", nargs="*")
    p.set_defaults(fn=cmd_codediff)
    p = sub.add_parser("merge")
    p.set_defaults(fn=cmd_merge)
    p = sub.add_parser("digest-prep")
    p.set_defaults(fn=cmd_digest_prep)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
