#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Image descriptions for raw/chapters (Phase 1.4): batches in, validated YAML out, merge into raw/image-alt.yaml.

    uv run tools/describe_images.py prep [--size 24]   # raw/chapters -> meta/work/images/batches/NN.md (+ batches.json)
    uv run tools/describe_images.py check [FILE ...]   # validate agent output (default: every meta/work/images/out/*.yaml)
    uv run tools/describe_images.py status             # which batches are done, class counts
    uv run tools/describe_images.py merge [--partial]  # out/*.yaml -> raw/image-alt.yaml (all 485 images unless --partial)
    uv run tools/describe_images.py verify-prep        # all diagrams and code screenshots + a sample -> meta/work/images/verify/NN.md
    uv run tools/describe_images.py verify-check [F..] # validate checker output (default: every verify-out/*.yaml)
    uv run tools/describe_images.py verify-merge [--apply]   # list (or apply) the checker's corrections in out/*.yaml

Entry format (one per image, key = image id as in raw/assets):

    p0042-1:
      class: ui-screenshot | diagram | code-screenshot | decorative
      alt: "One or two sentences on one line."
      transcription: |          # required for diagram and code-screenshot, optional for ui-screenshot, never for decorative
        ...
      note: "free text for the maintainer; never merged"   # optional

`tools/extract.py` reads raw/image-alt.yaml and writes alt and transcription into the chapter markdown.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import struct
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = ROOT / "raw/chapters"
ASSETS = ROOT / "raw/assets"
ALT = ROOT / "raw/image-alt.yaml"
WORK = ROOT / "meta/work/images"
BATCHES = WORK / "batches"
OUT = WORK / "out"
VERIFY = WORK / "verify"
VERIFY_OUT = WORK / "verify-out"

CLASSES = ("ui-screenshot", "diagram", "code-screenshot", "decorative")
NEEDS_TRANSCRIPTION = {"diagram", "code-screenshot"}
NO_TRANSCRIPTION = {"decorative"}
ALT_MAX = 400
IMG = re.compile(r"^!\[[^\]]*\]\(\.\./assets/(p\d{4}-\d+)\.png\)\s*$")
ID = re.compile(r"^p\d{4}-\d+$")
ANCHOR = re.compile(r'^<a id="p\d+"></a>$')
FENCE = re.compile(r"^```")


# ---------------------------------------------------------------- reading the chapters

def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        h = f.read(24)
    return struct.unpack(">II", h[16:24])


def scan() -> list[dict]:
    """Every image link in raw/chapters, in book order, with its surroundings."""
    toc = yaml.safe_load((ROOT / "raw/toc.yaml").read_text())
    order = [ch["id"] for b in toc["books"] for ch in b["chapters"]]
    found: list[dict] = []
    for cid in order:
        f = CHAPTERS / f"{cid}.md"
        if not f.exists():
            continue
        lines = f.read_text().splitlines()
        heading = ""
        in_fence = False
        heads: list[str] = []          # heading in force at each line
        for ln in lines:
            if FENCE.match(ln):
                in_fence = not in_fence
            elif not in_fence and re.match(r"^#{1,3} ", ln):
                heading = ln.lstrip("#").strip()
            heads.append(heading)
        for i, ln in enumerate(lines):
            m = IMG.match(ln)
            if not m:
                continue
            found.append(dict(
                id=m.group(1), chapter=cid, line=i + 1, section=heads[i],
                before=context(lines, i, -1, 700), after=context(lines, i, +1, 450),
            ))
    return found


def context(lines: list[str], i: int, step: int, limit: int) -> str:
    """Text next to line i in direction `step`, nearest first, cut at `limit` characters or a heading."""
    out: list[str] = []
    n = 0
    j = i + step
    while 0 <= j < len(lines) and n < limit:
        ln = lines[j]
        j += step
        if not ln.strip() or ANCHOR.match(ln):
            continue
        m = IMG.match(ln)
        if m:
            ln = f"[image {m.group(1)}]"
        elif re.match(r"^#{1,3} ", ln):
            out.append(f"[heading] {ln}")
            break
        out.append(ln)
        n += len(ln)
    if step < 0:
        out.reverse()
    text = "\n".join(out)
    if len(text) > limit:
        text = ("…" + text[-limit:]) if step < 0 else (text[:limit] + "…")
    return text


def make_batches(images: list[dict], size: int) -> list[list[dict]]:
    """Consecutive chapters grouped up to `size` images; a chapter is never split."""
    batches: list[list[dict]] = []
    cur: list[dict] = []
    by_ch: dict[str, list[dict]] = {}
    for im in images:
        by_ch.setdefault(im["chapter"], []).append(im)
    for group in by_ch.values():
        if cur and len(cur) + len(group) > size:
            batches.append(cur)
            cur = []
        cur += group
    if cur:
        batches.append(cur)
    return batches


def cmd_prep(args) -> int:
    images = scan()
    batches = make_batches(images, args.size)
    BATCHES.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    for old in BATCHES.glob("*.md"):
        old.unlink()
    index = {}
    for n, b in enumerate(batches, 1):
        name = f"{n:02d}"
        chapters = list(dict.fromkeys(im["chapter"] for im in b))
        index[name] = [im["id"] for im in b]
        parts = [f"# Batch {name}: {len(b)} images in {', '.join(chapters)}\n",
                 f"Write your answer to `meta/work/images/out/{name}.yaml` (one entry per image below, nothing else).\n"]
        for im in b:
            png = ASSETS / f"{im['id']}.png"
            w, h = png_size(png)
            parts.append(
                f"## {im['id']}\n"
                f"- image: `raw/assets/{im['id']}.png` ({w}×{h})\n"
                f"- chapter: `{im['chapter']}`, page {int(im['id'][1:5])}, section: {im['section'] or '(none)'}; "
                f"link at `raw/chapters/{im['chapter']}.md` line {im['line']}\n"
                f"- text before the image:\n\n```text\n{im['before'] or '(none)'}\n```\n\n"
                f"- text after the image:\n\n```text\n{im['after'] or '(none)'}\n```\n"
            )
        (BATCHES / f"{name}.md").write_text("\n".join(parts))
    (WORK / "batches.json").write_text(json.dumps(index, indent=1))
    print(f"{len(images)} images, {len(batches)} batches (sizes {[len(b) for b in batches]})")
    return 0


# ---------------------------------------------------------------- validation

def validate_entries(data, expected: set[str] | None, where: str) -> tuple[dict, list[str], list[str]]:
    """Returns (clean entries, errors, warnings)."""
    errs: list[str] = []
    warns: list[str] = []
    clean: dict[str, dict] = {}
    if not isinstance(data, dict):
        return clean, [f"{where}: top level must be a mapping of image id to entry"], warns
    for iid, e in data.items():
        if not isinstance(iid, str) or not ID.match(iid):
            errs.append(f"{where}: bad image id {iid!r}")
            continue
        if expected is not None and iid not in expected:
            errs.append(f"{where}: {iid} is not part of this batch")
            continue
        if not isinstance(e, dict):
            errs.append(f"{where}: {iid}: entry must be a mapping")
            continue
        extra = set(e) - {"class", "alt", "transcription", "note"}
        if extra:
            errs.append(f"{where}: {iid}: unknown keys {sorted(extra)}")
        cls = e.get("class")
        if cls not in CLASSES:
            errs.append(f"{where}: {iid}: class must be one of {', '.join(CLASSES)} (got {cls!r})")
            continue
        alt = e.get("alt")
        if not isinstance(alt, str) or not alt.strip():
            errs.append(f"{where}: {iid}: alt is missing or empty")
            continue
        alt = " ".join(alt.split())
        if len(alt) > ALT_MAX:
            errs.append(f"{where}: {iid}: alt has {len(alt)} chars (max {ALT_MAX}); keep it to 1-2 sentences and move detail to transcription")
        if re.search(r"[\[\]]|!\[|<[a-z/]", alt):
            errs.append(f"{where}: {iid}: alt must not contain [ ] or HTML/markdown image syntax")
        tr = e.get("transcription")
        if tr is not None and not isinstance(tr, str):
            errs.append(f"{where}: {iid}: transcription must be a string")
            tr = None
        tr = tr.strip("\n") if isinstance(tr, str) else None
        if tr is not None and not tr.strip():
            tr = None
        if cls in NEEDS_TRANSCRIPTION and not tr:
            errs.append(f"{where}: {iid}: {cls} needs a transcription")
        if cls in NO_TRANSCRIPTION and tr:
            errs.append(f"{where}: {iid}: decorative images get no transcription (reclassify it if it carries information)")
        if tr and re.search(r"!\[|<a id=", tr):
            errs.append(f"{where}: {iid}: transcription must not contain image links or page anchors")
        if cls == "code-screenshot" and tr and not tr.lstrip().startswith("```"):
            warns.append(f"{where}: {iid}: code-screenshot transcription should be a fenced block with a language tag")
        if tr and sum(1 for ln in tr.splitlines() if FENCE.match(ln)) % 2:
            errs.append(f"{where}: {iid}: unbalanced code fence in transcription")
        entry = {"class": cls, "alt": alt}
        if tr:
            entry["transcription"] = tr
        if e.get("note"):
            entry["note"] = " ".join(str(e["note"]).split())
        clean[iid] = entry
    if expected is not None:
        missing = sorted(expected - set(clean) - {i for i in data if isinstance(i, str)})
        if missing:
            errs.append(f"{where}: missing {len(missing)} image(s): {', '.join(missing[:8])}{' …' if len(missing) > 8 else ''}")
    return clean, errs, warns


def batch_index() -> dict[str, list[str]]:
    p = WORK / "batches.json"
    if not p.exists():
        sys.exit("no batches yet; run `prep` first")
    return json.loads(p.read_text())


def load_yaml(path: Path):
    try:
        return yaml.safe_load(path.read_text()), None
    except yaml.YAMLError as ex:
        return None, f"{path.name}: YAML does not parse: {str(ex).splitlines()[0] if str(ex) else ex}" \
                     f" ({getattr(ex, 'problem_mark', '') and 'line %d' % (ex.problem_mark.line + 1)})"


def cmd_check(args) -> int:
    index = batch_index()
    files = [Path(f) for f in args.files] or sorted(OUT.glob("*.yaml"))
    bad = 0
    for f in files:
        data, err = load_yaml(f)
        if err:
            print(err)
            bad += 1
            continue
        expected = set(index[f.stem]) if f.stem in index else None
        clean, errs, warns = validate_entries(data, expected, f.name)
        for m in errs + warns:
            print(("ERROR " if m in errs else "warn  ") + m)
        bad += len(errs)
        if not errs:
            cls = {c: sum(1 for e in clean.values() if e["class"] == c) for c in CLASSES}
            print(f"{f.name}: ok, {len(clean)} images {cls}")
    return 1 if bad else 0


def collect(partial: bool) -> tuple[dict, list[str]]:
    """All validated entries from out/*.yaml plus the problems found."""
    index = batch_index()
    allv: dict[str, dict] = {}
    problems: list[str] = []
    for name, ids in index.items():
        f = OUT / f"{name}.yaml"
        if not f.exists():
            if not partial:
                problems.append(f"batch {name}: no output yet")
            continue
        data, err = load_yaml(f)
        if err:
            problems.append(err)
            continue
        clean, errs, _ = validate_entries(data, set(ids), f.name)
        problems += errs
        allv.update(clean)
    return allv, problems


def cmd_status(args) -> int:
    index = batch_index()
    done = [n for n in index if (OUT / f"{n}.yaml").exists()]
    print(f"{len(done)}/{len(index)} batches have output; pending: {[n for n in index if n not in done] or 'none'}")
    allv, problems = collect(partial=True)
    cls = {c: sum(1 for e in allv.values() if e["class"] == c) for c in CLASSES}
    print(f"{len(allv)} valid images {cls}")
    for p in problems:
        print("  problem:", p)
    return 0


def cmd_merge(args) -> int:
    allv, problems = collect(args.partial)
    if problems:
        print("\n".join("ERROR " + p for p in problems))
        return 1
    notes = {i: e["note"] for i, e in allv.items() if e.get("note")}
    final = {i: {k: v for k, v in e.items() if k != "note"} for i, e in sorted(allv.items())}
    if not args.partial:
        have = {p.stem for p in ASSETS.glob("*.png")}
        if have != set(final):
            print(f"ERROR: {len(have - set(final))} assets without entry, {len(set(final) - have)} entries without asset")
            return 1
    ALT.write_text("# Image descriptions (Phase 1.4). Written by tools/describe_images.py merge; read by tools/extract.py.\n"
                   + yaml.dump(final, allow_unicode=True, sort_keys=False, width=100, Dumper=Dumper))
    print(f"wrote {ALT.relative_to(ROOT)}: {len(final)} images")
    for i, n in notes.items():
        print(f"  note {i}: {n}")
    return 0


class Dumper(yaml.SafeDumper):
    pass


def _str(dumper, s):
    if "\n" in s:
        return dumper.represent_scalar("tag:yaml.org,2002:str", s + ("\n" if not s.endswith("\n") else ""), style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", s, style='"')


Dumper.add_representer(str, _str)


# ---------------------------------------------------------------- verification pass (a second agent looks again)

def cmd_verify_prep(args) -> int:
    allv, problems = collect(False)
    if problems:
        sys.exit("\n".join(problems))
    rng = random.Random(args.seed)
    where = {im["id"]: im for im in scan()}
    must = sorted(i for i, e in allv.items() if e["class"] in NEEDS_TRANSCRIPTION)
    rest = sorted(i for i in allv if i not in must)
    pick = must + sorted(rng.sample(rest, min(len(rest), round(len(rest) * args.fraction))))
    pick.sort()
    VERIFY.mkdir(parents=True, exist_ok=True)
    VERIFY_OUT.mkdir(parents=True, exist_ok=True)
    for old in VERIFY.glob("*.md"):
        old.unlink()
    chunks = [pick[i:i + args.size] for i in range(0, len(pick), args.size)]
    vindex = {}
    for n, ids in enumerate(chunks, 1):
        name = f"{n:02d}"
        vindex[name] = ids
        parts = [f"# Verification batch {name}: {len(ids)} images\n",
                 f"Write your answer to `meta/work/images/verify-out/{name}.yaml`.\n"]
        for iid in ids:
            e = allv[iid]
            w, h = png_size(ASSETS / f"{iid}.png")
            im = where[iid]
            parts.append(f"## {iid}\n- image: `raw/assets/{iid}.png` ({w}×{h})\n"
                         f"- chapter: `{im['chapter']}`, link at `raw/chapters/{im['chapter']}.md` line {im['line']}\n"
                         f"- class: {e['class']}\n- alt: {e['alt']}\n"
                         + (f"- writer's note: {e['note']}\n" if e.get("note") else "")
                         + (f"- transcription:\n\n```text\n{e['transcription']}\n```\n" if e.get("transcription") else ""))
        (VERIFY / f"{name}.md").write_text("\n".join(parts))
    (WORK / "verify.json").write_text(json.dumps(vindex, indent=1))
    print(f"{len(pick)} images to verify ({len(must)} diagrams and code screenshots + {len(pick) - len(must)} sampled) in {len(chunks)} batches")
    return 0


def check_verify_file(f: Path, vindex: dict, allv: dict) -> tuple[dict, list[str]]:
    """Validate one verify-out file. Returns (fixes by id, errors)."""
    errs: list[str] = []
    fixes: dict[str, dict] = {}
    data, err = load_yaml(f)
    if err:
        return fixes, [err]
    if not isinstance(data, dict):
        return fixes, [f"{f.name}: top level must be a mapping of image id to verdict"]
    ids = vindex.get(f.stem)
    if ids is None:
        return fixes, [f"{f.name}: not a verification batch (known: {', '.join(vindex)})"]
    for iid in data:
        if iid not in ids:
            errs.append(f"{f.name}: {iid} is not part of this batch")
    for iid in ids:
        e = data.get(iid)
        if not isinstance(e, dict) or e.get("verdict") not in ("ok", "fix"):
            errs.append(f"{f.name}: {iid}: needs an entry with verdict ok or fix")
            continue
        extra = set(e) - {"verdict", "issue", "class", "alt", "transcription"}
        if extra:
            errs.append(f"{f.name}: {iid}: unknown keys {sorted(extra)}")
        if e["verdict"] == "ok":
            if extra or any(k in e for k in ("class", "alt", "transcription", "issue")):
                errs.append(f"{f.name}: {iid}: an ok verdict carries no other fields")
            continue
        if not isinstance(e.get("issue"), str) or not e["issue"].strip():
            errs.append(f"{f.name}: {iid}: a fix needs an issue")
        if not any(k in e for k in ("class", "alt", "transcription")):
            errs.append(f"{f.name}: {iid}: a fix needs a corrected class, alt or transcription")
            continue
        cand = dict(allv[iid])
        for k in ("class", "alt", "transcription"):
            if k in e:
                cand[k] = e[k]
        _, errs2, _ = validate_entries({iid: cand}, {iid}, f"{f.name} (after fix)")
        errs += errs2
        fixes[iid] = e
    return fixes, errs


def cmd_verify_check(args) -> int:
    allv, problems = collect(False)
    if problems:
        sys.exit("\n".join(problems))
    vindex = json.loads((WORK / "verify.json").read_text())
    bad = 0
    for f in [Path(x) for x in args.files] or sorted(VERIFY_OUT.glob("*.yaml")):
        fixes, errs = check_verify_file(f, vindex, allv)
        for m in errs:
            print("ERROR " + m)
        bad += len(errs)
        if not errs:
            n = len(vindex[f.stem])
            print(f"{f.name}: ok, {n} verdicts, {len(fixes)} fix")
    return 1 if bad else 0


def cmd_verify_merge(args) -> int:
    """Apply checker corrections from verify-out/*.yaml to out/*.yaml (verdict ok|fix per image)."""
    allv, problems = collect(False)
    if problems:
        sys.exit("\n".join(problems))
    vindex = json.loads((WORK / "verify.json").read_text())
    fixes: dict[str, dict] = {}
    n_ok = 0
    bad = 0
    for name, ids in vindex.items():
        f = VERIFY_OUT / f"{name}.yaml"
        if not f.exists():
            print(f"verify batch {name}: no output yet")
            bad += 1
            continue
        fx, errs = check_verify_file(f, vindex, allv)
        for m in errs:
            print("ERROR " + m)
        bad += len(errs)
        fixes.update(fx)
        n_ok += len(ids) - len(fx)
    print(f"verdicts: {n_ok} ok, {len(fixes)} fix")
    if bad:
        return 1
    if not args.apply:
        for iid, e in fixes.items():
            fields = [k for k in ("class", "alt", "transcription") if k in e]
            print(f"  {iid} [{', '.join(fields)}]: {' '.join(str(e['issue']).split())}")
        print("rerun with --apply to write the corrections into out/*.yaml, then `merge`")
        return 0
    for name, ids in batch_index().items():
        hit = [i for i in ids if i in fixes]
        if not hit:
            continue
        f = OUT / f"{name}.yaml"
        data, _ = load_yaml(f)
        for iid in hit:
            for k in ("class", "alt", "transcription"):
                if k in fixes[iid]:
                    data[iid][k] = fixes[iid][k]
        f.write_text(yaml.dump(data, allow_unicode=True, sort_keys=False, width=100, Dumper=Dumper))
        print(f"updated {f.name}: {', '.join(hit)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prep"); p.add_argument("--size", type=int, default=24); p.set_defaults(fn=cmd_prep)
    p = sub.add_parser("check"); p.add_argument("files", nargs="*"); p.set_defaults(fn=cmd_check)
    p = sub.add_parser("status"); p.set_defaults(fn=cmd_status)
    p = sub.add_parser("merge"); p.add_argument("--partial", action="store_true"); p.set_defaults(fn=cmd_merge)
    p = sub.add_parser("verify-prep")
    p.add_argument("--fraction", type=float, default=0.15, help="share of the other images (not diagram or code-screenshot) to sample")
    p.add_argument("--size", type=int, default=30)
    p.add_argument("--seed", type=int, default=58)
    p.set_defaults(fn=cmd_verify_prep)
    p = sub.add_parser("verify-check"); p.add_argument("files", nargs="*"); p.set_defaults(fn=cmd_verify_check)
    p = sub.add_parser("verify-merge"); p.add_argument("--apply", action="store_true"); p.set_defaults(fn=cmd_verify_merge)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
