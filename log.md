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

## [2026-11-30] ingest | Phase 1.2: tools/extract.py
- Added `tools/extract.py` (PyMuPDF + font rules, no model). `uv run tools/extract.py` rebuilds all 107 chapters and 485 images in about 36 s; output is deterministic. Flags: `--chapter ID`, `--out DIR`, `--no-images`. It also reads an optional committed `raw/image-alt.yaml` (`pNNNN-k: {class, alt, transcription}`), so alt text from Phase 1.4 survives a rebuild.
- Rules found by probing the PDF:
  - Fonts: code block = Courier 11, inline code = Courier 12, footnote = Avenir 9 plus a superscript marker; headings are Avenir Bold 32 (book, dropped), 24 (chapter), 18 and 15 (sections).
  - Level-2 headings come in several styles: bold 12, italic 12, code-font 12, and bold mixed with code font. A line becomes a heading only if its text matches a `toc.yaml` section on that page (±1); that matched all 828 sections.
  - 224 short whole-line bold 12 pt lines are not in `toc.yaml` (e.g. "Truncation and Clipping" in `a11y-dynamic-type`). They become `###` headings; labels ending in `:`, `.`, `…` etc. stay bold paragraphs. The toc is not changed.
  - Soft hyphens are dropped. A line-end `-` is kept only if the hyphenated word occurs mid-line elsewhere in the book, else the word is joined ("Objective-C", "out-of-the-box" survive).
  - Footnotes become `[^PAGE-N]` with the definition after the block they appeared in. A page anchor that falls inside a paragraph, list or code block is kept: in a paragraph it sits on its own line between the halves (a split word stays whole); in a code block it goes before the fence. A code block that spans pages is one fence.
  - Tables (15) become markdown tables. Emoji and CJK fragments inside code lines are folded back into the line; 13 tiny inline glyph images are dropped (485 of 498 image blocks exported).
  - Code lines the PDF wrapped at the right margin (x≈526) are joined again when the line before ends on an operator, comma or keyword, or is full-width and the next line does not look like a new statement (1,125 joins). Never inside `"""` strings. This is a heuristic; check it in 1.3.
- Baseline: I did not run `pymupdf4llm`. The custom path already handles code, soft hyphens, footnotes and tables, and none of that needs a baseline to justify it.
- Check run: 8-gram coverage of the PDF's text in the output is ≥98.9% for every chapter except `intro-contents` (dot leaders and page numbers); the rest is footnote digits and the ```swift label. 0 soft hyphens, 0 ligatures, 0 unbalanced fences.
- Known issues for 1.3:
  - `journal-plist-keys` repeats the heading `UIViewControllerBasedStatusBarAppearance` on pp. 1431 and 1432; that is in the book.
  - Code fences are labelled `swift` unless a small heuristic says `bash`, `xml`, `objc` or `json`; console output and plain text are labelled `swift` too.
  - Paragraph breaks come from the first-line indent and line gaps; centred captions and list continuations are the likely failures.
  - `intro-contents` is a bullet list of titles with page numbers.

## [2026-11-30] verify | Phase 1.3: extraction QA
- Added `tools/verify_extract.py` (`check` and `sample`). Result on the 107 chapters: 0 errors, 3 warnings (a space before punctuation in `a11y-notifications`, `ux-launch-time` and `ux-website`, judged benign). Coverage is 99.980% of the PDF's normalized text (8-gram) and 100.000% of its code (whitespace-stripped, per page). No U+00AD, balanced fences, every `toc.yaml` entry matched to a heading, no empty chapter.
- Two oracles beyond the plan's list: per-page code coverage as an error, and an indentation check of every code line against the PDF's character positions.
- Visual QA: 7 rounds with Sonnet (vision), 439 page reviews, about 400 distinct pages, a quarter of the book (the plan said about 40). Each round took the pages the last fixes changed plus a fresh sample weighted toward code, lists, headings, boundary pages and footnotes. Round 5 found one new defect class (p. 786) in 60 pages, round 6 two small prose defects (p. 11, p. 959) in 45, and round 7 none in 36, so I stopped. Reviewer reports are model output; I checked every finding against the raw chapter and the page image, and two were wrong (p. 312, p. 91).
- Defect classes found and fixed in `tools/extract.py`:
  - Fences and anchors: a fence is split at a page break so each part sits under its own `pNNN` anchor, but a line the PDF wrapped across the break stays whole.
  - Code layout: tab indents (separate whitespace-only PDF lines) restored; double blank lines from two fragments on one baseline; a missing blank line between two code statements (p. 1182); emoji or CJK fragments that are code lines themselves (p. 786) folded into the line before them; a language guess that made `open var` bash.
  - Wrapped code lines (the largest class, 1,144 joins now): ternary, open string literal, `guard … else`, wraps starting with `{`, `(`, `==` or `.x`, closure `in`, comment prose, console output, and the `-->` and `--> L` exceptions. Two regressions from my own rules (`viewTwo` joined to a chain; `--> L` joined) were caught by reading the diff and the pages.
  - Hyphens: `WYSI-WYG`, `mac-OS’s`, `Voice-Over`, `Cloud-Kit`, `com.…-codesamples`; the vocabulary check now ignores a possessive and `GLUED` holds the one word it cannot recover.
  - Prose: italic mission-statement quotes split at line wraps (Design chapters, 8 pages); nested `4.1` lists lost; nested list items now indent four spaces so CommonMark nests them; an inline code span wrapped across a line (`⌘ + ⇧ + v`) is one span.
  - Headings: the repeated heading in `journal-plist-keys` is matched twice.
- Judgment calls:
  - The printed typos and truncated tokens stay as printed (`SNClassifySoundReques`, `AccessibilityNotificatio`, `trailingTex`, `timeRange.star`, `SHOLD_CREATE_DEMO_DATA`, the `Reques (` space on p. 1185, the stray backtick on p. 786).
  - The p. 999 chapter title keeps a straight apostrophe because it comes from the frozen `toc.yaml`; inline code inside a heading is rendered as plain text (p. 47).
- Known leftovers, accepted:
  - Hard line break or wrap: the PDF cannot tell them apart, and about 50 of the 181 wraps that follow a short PDF line are verified wraps (p. 1412). So `myView.focusEffect = …bounds,` / `cornerRadius: 20,` / `curve: .continuous)` on p. 893 is one line in the output. The meaning is the same.
  - The Arabic digits and letters in the p. 786 comment are in the PDF text layer's character order (visual order), with presentation forms; the verifier compares against that layer.
  - Console output and plain text in fences are labelled `swift`.
  - Alt text for the 485 images is empty until 1.4.
- Open (also in `backlog.md`): the PDF's 11 hyperlink targets are dropped, only the link text is kept.
- Files: `tools/extract.py`, `tools/verify_extract.py` (new), `AGENTS.md` (Commands), `plan.md` (1.2 and 1.3 text, 1.3 ticked), `backlog.md`. `raw/` rebuilt (gitignored). Not committed.

## [2026-11-30] ingest | Phase 1.4: image descriptions
- Added `tools/describe_images.py` (`prep`, `check`, `status`, `merge`, `verify-prep`, `verify-check`, `verify-merge`; PEP 723, PyYAML only) and two rubrics: `meta/templates/image-description.md` (writers) and `meta/templates/image-verification.md` (checkers). Working files live in `meta/work/images/` (gitignored). Result: `raw/image-alt.yaml` with all 485 exported images (the plan's 492 counted 13 tiny inline glyphs that `extract.py` drops), written into the chapters by `extract.py`.
- Method: `prep` cut the images into 24 batches of 9–24 (whole chapters, never split), each with the text before and after every image. One pilot agent, which I spot-checked against three images, then 23 Sonnet (vision) agents wrote YAML and ran `check` on it until it passed (class, one-line alt of at most 400 characters, transcription rules, balanced fences). The 20-agent concurrency cap delayed batches 23 and 24 by one round. Each agent saw only its batch.
- Result: 345 ui-screenshot, 133 diagram, 7 code-screenshot, 0 decorative (the book's images are all slides, screens and diagrams). 472 of 485 have a transcription, about 196 KB; the writers added one to almost every slide, which was more than the rubric required. The seven code screenshots are two code panels (p. 271), Info.plist editor captures (p. 739, 988), plutil output opened in Xcode (p. 1446, 1447), an Apple documentation excerpt (p. 994) and `vmmap` output (p. 1444); the book's other code is text and was covered in 1.2.
- Verification (writer ≠ checker): 7 fresh Sonnet agents re-read all 133 diagrams and 7 code screenshots plus a seeded random 15% of the ui-screenshots (52), looking at each image before the description. 182 ok, 10 fixed: 7 of 140 diagrams and code screenshots, 3 of 52 sampled ui-screenshots. Defects: callout or arrow pointing at the wrong element (p. 336, 367, 406), an omitted row (p. 374, 550), a misread word (p. 427, 447, 1386), one typo silently corrected ("Cupterino", p. 713), and code collapsed to one line with an invented semicolon (p. 1454). I checked p. 713 and p. 1454 against the images myself; both reports were right. The other 293 ui-screenshots were not re-checked (see `backlog.md`).
- Judgment calls:
  - The class label is not written into the chapter text. Only alt and transcription are, so the diagram-versus-screenshot line (callouts and labelled comparisons are `diagram`) matters less than it looks; borderline cases were left as the writers chose them.
  - Descriptions keep the book's typos and describe what the image shows when it disagrees with the text. The writers' `note` fields are not merged. Ten clashes between text and image are in `backlog.md`.
  - `tools/verify_extract.py` now ignores `> Transcription:` blocks in its PDF-text checks (descriptions are not in the PDF's text layer); without that it printed 614 warnings. Result after the rebuild: 0 errors, the same 3 benign warnings as in 1.3.
- Open (also in `backlog.md`): whether `raw/image-alt.yaml` goes into git. It holds 196 KB of the book's slide text, which conflicts with AGENTS.md rule 4. Nothing is committed.
- Files: `tools/describe_images.py` (new), `tools/verify_extract.py`, `meta/templates/image-description.md` and `image-verification.md` (new), `raw/image-alt.yaml` (new), `.gitignore` (`meta/work/`), `AGENTS.md`, `plan.md` (1.4 ticked), `backlog.md`. `raw/` rebuilt (gitignored). Not committed.
