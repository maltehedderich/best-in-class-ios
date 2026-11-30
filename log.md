# Log

Append-only record of operations, newest at the bottom. Format and operation names are in [AGENTS.md](AGENTS.md#log).

## [2026-11-30] setup | Repository skeleton and AGENTS.md
- Created the layout from plan.md: `raw/`, `sources/`, `wiki/`, `meta/digests/`, `meta/templates/`, `meta/evals/`, `tools/`. Moved the PDF to `raw/` (gitignored by `*.pdf`).
- Wrote `AGENTS.md` (layers, book map, chapter id scheme, `raw/toc.yaml` and raw chapter formats, citation syntax, source cards, wiki page rules, log format), `CLAUDE.md`, `meta/templates/source.md`, and the skeletons of `index.md` and `backlog.md`. `overview.md` waits for Phase 6.1.
- `AGENTS.md` holds only lasting facts and rules. Phase status and progress go in this log and in `plan.md`.
- PDF findings:
  - The printed contents runs pp. 1–5, not pp. 1–4. Pages 1–4 become `intro-contents`; Welcome starts on p. 5.
  - Chapters start mid-page, right after the previous chapter's takeaways (p. 34 ends `a11y-basics` and starts `a11y-voiceover`). Neighbouring chapters share a boundary page, so the Phase 1.1 check now allows that instead of requiring each page to belong to exactly one chapter. Extraction must split at headings.
  - The Journal has an untitled preface (pp. 1421–1422) before its first chapter: `journal-intro`.
  - "Always Onward" (pp. 1419–1420) congratulates the reader on finishing Book Four, so it is `tech-epilogue`.
  - Journal chapters and the epilogues have no "Three Key Takeaways". The source-card template covers that case.
- `plan.md` updated for the contents range, the shared boundary pages and the missing takeaways.

## [2026-11-30] decision | Plan decisions 1–4
- Packaging: a self-contained snapshot built into `dist/best-in-class-ios` and symlinked into `~/.claude/skills/`. A pointer skill would need the repo at a fixed path, and the book rarely changes.
- Raw text in the skill: included in the local build, so agents can read full code samples and exact wording behind a citation. `dist/` stays gitignored. A build meant for sharing must leave `raw/` out, because the text is Jordan Morgan's copyright.
- Currency pass: in v1 (Phase 7). The Design book predates iOS 26 and Liquid Glass.
- Git: as settled in the plan. The PDF, `raw/chapters/`, `raw/assets/` and `dist/` stay out of git; `tools/extract.py` rebuilds `raw/` from the free PDF.

## [2026-11-30] restructure | Phase 1.1: repaired outline → raw/toc.yaml
- Added `tools/build_toc.py`. It takes chapters from the printed contents (pp. 1–5, which match the PDF outline entry for entry), takes sections from the outline and re-levels them relative to their chapter, then checks the invariants from AGENTS.md. `uv run tools/build_toc.py` rewrites `raw/toc.yaml`; `--check` only validates. No model was needed: the outline's errors were few and rule-based.
- Result: 107 chapters, 828 sections, 0 check errors. Ids are the fixed table in the script (e.g. `a11y-actions`, `design-home`, `ux-purchases`, `tech-heart`).
- Outline repairs: chapters from `ux-purchases` and `tech-extensions` onward, plus `a11y-assistive-access`, `a11y-inspector`, `a11y-shortcuts` and the epilogues, sat one level too high; "Three Key Takeaways" often hung off the preceding section (forced to level 1); in `ux-quick-look` "Tips" and "Three Key Takeaways" were chapter-level entries and the tip headings were un-nested (now level 2 under Tips); `a11y-settings` "Live Checks" was at chapter level.
- Judgment calls:
  - `intro-contents` is pp. 1–5, because Welcome starts mid-p. 5 below the end of the contents. The Phase 0 note said pp. 1–4.
  - A chapter whose heading is the first text on its page does not share it with the previous chapter (3 of 106 boundaries), so ranges stay tight; every other boundary page is shared.
  - Book headings ("Book Two: Design") sit above the first chapter on the same page and are not chapters. `journal-intro` is the untitled Journal preface (pp. 1421–1422), titled "Preface".
- Found: Design chapters have no "Three Key Takeaways" (they open with a "TL;DR"), unlike what Phase 0 assumed. Only 73 of 107 chapters have takeaways. AGENTS.md and plan.md corrected; source cards for Design must use the TL;DR instead.
- Open: sections in `a11y-dynamic-type` (Tips children at pp. 223–225 only) are sparse in the PDF outline; extraction in 1.2 detects headings from fonts and can fill the gap.
