#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Build the agent skill (Phase 8.2): wiki → dist/best-in-class-ios.

    uv run tools/build_skill.py                 # the full bundle, with the raw chapter text
    uv run tools/build_skill.py --no-raw        # without raw/: the variant that can be shared
    uv run tools/build_skill.py --out DIR       # another output directory (its name must be the skill name)

`uv run tools/wiki.py build` also writes the shareable variant (without raw/) to skills/best-in-class-ios/, which the
repository commits: `npx skills add`, the Claude Code marketplace in .claude-plugin/ and the tarball install all read
it from `main`. A build with the book's text goes to dist/ (gitignored) or outside the repository, never elsewhere in it.

The bundle:

    best-in-class-ios/
    ├── SKILL.md                # skill/SKILL.src.md, unchanged
    ├── LICENSE.txt             # skill/LICENSE.txt, unchanged: the terms SKILL.md's `license` field points to
    └── references/
        ├── index.md            # catalog of every page
        ├── overview.md         # map of the wiki
        ├── wiki/*.md           # the pages
        ├── sources/*.md        # one card per chapter
        └── raw/chapters/*.md   # the book's text (left out with --no-raw)

`references/` mirrors the repository, so the relative links between pages, cards, the index and the raw
chapters keep working as they are. What the bundle leaves out is cut like this:

- A link to a file that is not in the bundle (`log.md`, `backlog.md`, `meta/`, and `raw/` with `--no-raw`)
  becomes its plain text. `--no-raw` marks the text of such a link "(not in this build)".
- A link to a file the repository does not have is an error: the source is broken.
- Images (`raw/assets/` is not bundled) become `*[Image: alt text]*`; the transcription under an image stays.
- Repo-only passages go: the digest link of a source card, the line that links its raw chapter when raw is
  left out, the "Maintain the wiki" section of `overview.md` and the generator sentence of `index.md`.

After assembling, the script checks the bundle on its own: SKILL.md has a valid name and description, every
path and page that SKILL.md names exists, and every relative link, image and anchor in every file resolves
inside the bundle. A bundle with errors is not installed: the previous one stays.
"""
from __future__ import annotations

import argparse
import posixpath
import re
import shutil
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = "best-in-class-ios"
SHARED = Path("skills") / SKILL_NAME  # the bundle without raw/ that the repository commits and shares
# The skill's source. Not named SKILL.md: installers that scan the repository (`npx skills add`) would find it
# before SHARED, take it for the skill because it has the same name, and install it without references/.
SOURCE = Path("skill") / "SKILL.src.md"
MAX_DESCRIPTION = 1024  # the limit for a skill description
MAX_SKILL_LINES = 500
REF = "references"

# --- reading markdown -------------------------------------------------------------------------------------------------

FENCE = re.compile(r"^\s*(```|~~~)")
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
LINK = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
ANCHOR_ID = re.compile(r'<a\s+id="([^"]+)"')
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
IMAGE_TARGET = re.compile(r"^\.\./assets/")


def split_code(line: str) -> list[tuple[str, bool]]:
    """Cut a line into (text, is_code_span) pieces."""
    out, pos = [], 0
    for m in CODE_SPAN.finditer(line):
        if m.start() > pos:
            out.append((line[pos:m.start()], False))
        out.append((m.group(0), True))
        pos = m.end()
    if pos < len(line):
        out.append((line[pos:], False))
    return out


def prose_lines(text: str):
    """Yield (index, line) for every line outside fenced code."""
    fenced = False
    for i, line in enumerate(text.split("\n")):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            yield i, line


def slug(heading: str) -> str:
    """GitHub's anchor for a heading."""
    s = re.sub(r"`", "", heading).strip().lower()
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors_of(text: str) -> set[str]:
    """Heading slugs (GitHub numbering for repeats) and explicit `<a id>` anchors of a markdown file."""
    found: set[str] = set(ANCHOR_ID.findall(text))
    seen: Counter = Counter()
    for _, line in prose_lines(text):
        m = HEADING.match(line)
        if m:
            s = slug(m.group(2))
            found.add(s if not seen[s] else f"{s}-{seen[s]}")
            seen[s] += 1
    return found


def split_frontmatter(text: str) -> tuple[dict, str] | None:
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return None
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return None
    return (data, text[m.end():]) if isinstance(data, dict) else None


# --- the bundle -------------------------------------------------------------------------------------------------------


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    unlinked: Counter = field(default_factory=Counter)
    parts: dict[str, tuple[int, int]] = field(default_factory=dict)  # part -> (files, bytes)


def bundle_path(repo_rel: str) -> str:
    return "SKILL.md" if repo_rel == "SKILL.md" else f"{REF}/{repo_rel}"


def bundled_files(root: Path, include_raw: bool) -> dict[str, Path]:
    """Repo-relative path → source file, for everything that goes into references/."""
    files: dict[str, Path] = {}
    for d in ("wiki", "sources") + (("raw/chapters",) if include_raw else ()):
        for f in sorted((root / d).glob("*.md")):
            files[f"{d}/{f.name}"] = f
    for name in ("index.md", "overview.md"):
        if (root / name).exists():
            files[name] = root / name
    return files


def drop_section(text: str, heading: str) -> tuple[str, bool]:
    """Remove a `## heading` section, up to the next `## ` heading or the end."""
    lines = text.split("\n")
    start = next((i for i, ln in enumerate(lines) if ln.strip() == f"## {heading}"), None)
    if start is None:
        return text, False
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[:start] + lines[end:]).rstrip("\n") + "\n", True


def repo_only_text(rel: str, text: str, include_raw: bool, rep: Report) -> str:
    """Cut the passages that only make sense in the repository."""
    if rel == "overview.md":
        text, ok = drop_section(text, "Maintain the wiki")
        if not ok:
            rep.warnings.append("overview.md: no section 'Maintain the wiki' to leave out")
    elif rel == "index.md":
        new = re.sub(r"\s*Generated by `[^`]*`, so edit frontmatter, not this file\.", "", text, count=1)
        if new == text:
            rep.warnings.append("index.md: the generator sentence is gone; update repo_only_text()")
        text = new
    elif rel.startswith("sources/"):
        text = re.sub(r"[ \t]*·[ \t]*Digest:[ \t]*\[[^\]]*\]\(\.\./meta/digests/[^)\s]*\)", "", text)
        if not include_raw:
            text = re.sub(r"^Raw text:.*\n(\n)?", "", text, flags=re.M)
    return text


def rewrite_links(rel: str, text: str, kept: set[str], root: Path, include_raw: bool, rep: Report) -> str:
    """Unlink what the bundle does not hold, turn images into text, and report links to nothing."""
    base = posixpath.dirname(rel)
    lines = text.split("\n")
    fenced = False
    for i, line in enumerate(lines):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue

        def fix(m: re.Match) -> str:
            bang, label, target = m.group(1), m.group(2), m.group(3)
            if EXTERNAL.match(target) or target.startswith("#"):
                return m.group(0)
            path, _, _anchor = target.partition("#")
            repo = posixpath.normpath(posixpath.join(base, path))
            if bang:
                if IMAGE_TARGET.match(path) or repo.startswith("raw/assets/"):
                    return f"*[Image: {label}]*" if label else "*[Image]*"
                rep.errors.append(f"{rel}:{i + 1}: image outside raw/assets: {target}")
                return m.group(0)
            if repo in kept:
                return m.group(0)
            if repo.startswith("raw/") and not include_raw:
                rep.unlinked["raw/ (left out)"] += 1
                return f"{label} (not in this build)"
            if not (root / repo).exists():
                rep.errors.append(f"{rel}:{i + 1}: link to a file the repository does not have: {target}")
                return m.group(0)
            rep.unlinked[repo.split("/")[0] if "/" in repo else repo] += 1
            return label

        lines[i] = "".join(piece if is_code else LINK.sub(fix, piece) for piece, is_code in split_code(line))
    return "\n".join(lines)


def assemble(root: Path, stage: Path, include_raw: bool, rep: Report) -> None:
    skill = root / SOURCE
    if not skill.exists():
        rep.errors.append(f"{SOURCE.as_posix()} does not exist")
        return
    if include_raw and not any((root / "raw/chapters").glob("*.md")):
        rep.errors.append("raw/chapters/ is not built: run `uv run tools/extract.py`, or build with --no-raw")
        return
    files = bundled_files(root, include_raw)
    for need in ("wiki", "sources"):
        if not any(k.startswith(need + "/") for k in files):
            rep.errors.append(f"{need}/ has no pages")
            return
    kept = set(files)

    shutil.copyfile(skill, stage / "SKILL.md")
    rep.parts["SKILL.md"] = (1, skill.stat().st_size)
    license = root / "skill" / "LICENSE.txt"
    if license.exists():
        shutil.copyfile(license, stage / "LICENSE.txt")
        rep.parts["LICENSE.txt"] = (1, license.stat().st_size)

    for rel, src in files.items():
        text = src.read_text(encoding="utf-8")
        text = repo_only_text(rel, text, include_raw, rep)
        text = rewrite_links(rel, text, kept, root, include_raw, rep)
        dest = stage / bundle_path(rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = text.encode("utf-8")
        dest.write_bytes(data)
        part = rel.rsplit("/", 1)[0] if "/" in rel else "index.md, overview.md"
        n, size = rep.parts.get(part, (0, 0))
        rep.parts[part] = (n + 1, size + len(data))


# --- checking the bundle ----------------------------------------------------------------------------------------------


def check_links(stage: Path, rep: Report) -> None:
    """Every relative link, image and anchor in every markdown file resolves inside the bundle."""
    texts = {f: f.read_text(encoding="utf-8") for f in sorted(stage.rglob("*.md"))}
    anchors: dict[Path, set[str]] = {}

    def anchors_in(f: Path) -> set[str]:
        if f not in anchors:
            anchors[f] = anchors_of(texts[f] if f in texts else f.read_text(encoding="utf-8"))
        return anchors[f]

    for f, text in texts.items():
        rel = f.relative_to(stage).as_posix()
        for i, line in prose_lines(text):
            for piece, is_code in split_code(line):
                if is_code:
                    continue
                for m in LINK.finditer(piece):
                    target = m.group(3)
                    if EXTERNAL.match(target):
                        continue
                    path, _, anchor = target.partition("#")
                    dest = f if not path else (f.parent / path).resolve()
                    where = f"{rel}:{i + 1}: {target}"
                    if stage.resolve() not in dest.parents and dest != stage.resolve():
                        rep.errors.append(f"{where}: leaves the bundle")
                    elif not dest.is_file():
                        rep.errors.append(f"{where}: no such file in the bundle")
                    elif anchor and dest.suffix == ".md" and anchor not in anchors_in(dest):
                        rep.errors.append(f"{where}: no such anchor")


def check_skill(stage: Path, include_raw: bool, rep: Report) -> None:
    """SKILL.md: frontmatter, and every path and page it names."""
    text = (stage / "SKILL.md").read_text(encoding="utf-8")
    fm = split_frontmatter(text)
    if fm is None:
        rep.errors.append("SKILL.md: no valid frontmatter")
        return
    meta, body = fm
    if meta.get("name") != SKILL_NAME:
        rep.errors.append(f"SKILL.md: name is {meta.get('name')!r}, expected {SKILL_NAME!r}")
    desc = meta.get("description")
    if not isinstance(desc, str) or not desc.strip():
        rep.errors.append("SKILL.md: description is missing")
    elif len(desc) > MAX_DESCRIPTION:
        rep.errors.append(f"SKILL.md: description has {len(desc)} characters, the limit is {MAX_DESCRIPTION}")
    if "LICENSE.txt" in str(meta.get("license", "")) and not (stage / "LICENSE.txt").exists():
        rep.errors.append("SKILL.md: license points to LICENSE.txt, which is not in the bundle (add skill/LICENSE.txt)")
    n_lines = text.count("\n") + 1
    if n_lines > MAX_SKILL_LINES:
        rep.warnings.append(f"SKILL.md has {n_lines} lines; keep it under {MAX_SKILL_LINES}")

    # Paths: every `references/…` that has no placeholder.
    for m in sorted(set(re.findall(r"references/[A-Za-z0-9_.\-/]*", body))):
        p = m.rstrip(".,/-")
        if not include_raw and (p == f"{REF}/raw" or p.startswith(f"{REF}/raw/")):
            continue
        if not (stage / p).exists():
            rep.errors.append(f"SKILL.md names {m}, which is not in the bundle")

    # Bare page files (`undomanager.md`) and the pages of the Hubs and Tasks tables.
    wiki = stage / REF / "wiki"
    for name in sorted(set(re.findall(r"`([a-z0-9-]+)\.md`", body))):
        if not (wiki / f"{name}.md").exists():
            rep.errors.append(f"SKILL.md names the page {name}.md, which is not in the bundle")
    for section in ("Hubs", "Tasks"):
        m = re.search(rf"^## {section}\n(.*?)(?=^## |\Z)", body, re.S | re.M)
        if not m:
            rep.warnings.append(f"SKILL.md has no '## {section}' section to check")
            continue
        for row in (ln for ln in m.group(1).split("\n") if ln.startswith("|")):
            for name in re.findall(r"`([a-z0-9-]+)`", row):
                if not (wiki / f"{name}.md").exists():
                    rep.errors.append(f"SKILL.md ({section}) names the page `{name}`, which is not in the bundle")


# --- main -------------------------------------------------------------------------------------------------------------


def build(root: Path, out: Path, include_raw: bool = True) -> Report:
    rep = Report()
    stage = out.parent / f".build-{out.name}"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    try:
        assemble(root, stage, include_raw, rep)
        if not rep.errors:
            check_skill(stage, include_raw, rep)
            check_links(stage, rep)
        if rep.errors:
            return rep
        if out.is_symlink() or out.is_file():
            out.unlink()
        elif out.exists():
            shutil.rmtree(out)
        stage.rename(out)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    return rep


def snapshot(d: Path) -> dict[str, bytes]:
    """Every file under d, by relative path."""
    return {p.relative_to(d).as_posix(): p.read_bytes() for p in d.rglob("*") if p.is_file()} if d.is_dir() else {}


def build_shared(root: Path) -> tuple[Report, bool]:
    """Write the shareable bundle (without raw/) to root/skills/best-in-class-ios. Returns the report and whether any
    file changed. On errors the previous bundle stays."""
    out = root / SHARED
    before = snapshot(out)
    rep = build(root, out, include_raw=False)
    return rep, not rep.errors and snapshot(out) != before


def kb(n: int) -> str:
    return f"{n / 1024:,.0f} KB"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Build the skill bundle from the wiki.")
    ap.add_argument("--out", type=Path, default=ROOT / "dist" / SKILL_NAME, help="output directory")
    ap.add_argument("--no-raw", action="store_true", help="leave raw/chapters out of the bundle")
    args = ap.parse_args(argv)
    out = args.out.resolve()
    if out.name != SKILL_NAME:
        print(f"error: the output directory must be named {SKILL_NAME!r}, not {out.name!r}", file=sys.stderr)
        return 2
    root = ROOT.resolve()
    if not args.no_raw and out.is_relative_to(root) and not out.is_relative_to(root / "dist"):
        print(f"error: a build with the book's text goes to dist/ or outside the repository, which commits {SHARED}; "
              "build with --no-raw", file=sys.stderr)
        return 2

    rep = build(ROOT, out, include_raw=not args.no_raw)
    for w in rep.warnings:
        print(f"warning: {w}")
    if rep.errors:
        for e in rep.errors[:50]:
            print(f"error: {e}")
        if len(rep.errors) > 50:
            print(f"… and {len(rep.errors) - 50} more")
        print(f"\n{len(rep.errors)} errors: nothing was installed", file=sys.stderr)
        return 1

    total_files = sum(n for n, _ in rep.parts.values())
    total = sum(s for _, s in rep.parts.values())
    print(f"built {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    for part, (n, size) in rep.parts.items():
        print(f"  {part:<22} {n:>4} files  {kb(size):>9}")
    print(f"  {'total':<22} {total_files:>4} files  {kb(total):>9}   {'with' if not args.no_raw else 'without'} raw chapters")
    if rep.unlinked:
        left = ", ".join(f"{k}: {v}" for k, v in sorted(rep.unlinked.items()))
        print(f"  links turned into plain text (target not in the bundle): {left}")
    print(f"  {len(rep.warnings)} warnings, 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
