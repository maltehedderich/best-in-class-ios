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
