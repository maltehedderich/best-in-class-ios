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

## [2026-11-30] ingest | Phase 2: source cards and digests
- Added `tools/ingest.py` (`ids`, `prep`, `check`, `status`, `format`, `stats`; PEP 723, PyYAML and jsonschema), `meta/digests/schema.json` and the rubric `meta/templates/digest.md`. `AGENTS.md` gained a Digests section and a five-step ingest operation; `meta/templates/source.md` now describes the list form of `frameworks` and the no-takeaways variant.
- Method: `prep` writes the card skeleton (frontmatter, links, section map and generated block come from `raw/toc.yaml`), and one fresh Sonnet agent per chapter reads only that chapter, fills the card and writes the digest. A pilot of four chapters (`a11y-rotor`, `design-copy`, `journal-simctl`, `ux-context-menus`) came first, then the other 102, up to 20 agents at a time (the harness cap).
- Result: 106 cards and digests, `check --all` ends with 0 errors and 69 warnings, all of them "digest over target size". Totals: 758 concepts, 816 APIs, 1,458 rules, 299 code patterns, 94 references, 400 version-sensitive claims (56 high, 212 medium, 132 low). 86 of 106 cards have a Notes section.
- What the check enforces: schema, `id` equals filename, every page inside the chapter, API names that occur in the chapter text, valid chapter ids in `references`, no run of 12 or more words copied from the chapter, card sections and takeaway count, and a size limit that scales with the chapter (error above 1.3 times the target). It does not check that a rule says what the book says; that is the faithfulness pass in Phase 6.2.
- Pilot findings that changed the rubric:
  - Agents guessed `references` from chapter titles, which they had not read. The rubric now allows only pointers the chapter's own text contains, and the four pilot digests were cleaned.
  - Command-dense Journal chapters hit the size limit and crammed subcommands into one rule. The rubric now makes every command, flag and key an `apis` entry, and the size floor went up.
  - One agent dropped a `version_sensitive` item to fit the size limit. The rubric now says never to.
- Review after the fan-out:
  - All 100 references were read against the cited pages. Six that only named a topic or drew an analogy were removed (`a11y-rotor` to `a11y-voiceover` and `a11y-basics`, `a11y-custom-content` to `a11y-rotor`, `ux-localization` to `ux-sf-symbols`, `ux-website` to `tech-app-clips`, `ux-pointer` to `tech-drag-and-drop`).
  - `journal-vmmap` and `journal-plist-keys` had been cut to fit the old limit. The Journal book now gets a rate of 0.5 per raw byte instead of 0.25 in `digest_cap`, and `-interleaved` and `-submaps` went back into the `journal-vmmap` digest. `journal-plist-keys` still lists all 13 keys but has no synonyms, mentions or code patterns, which I accepted.
  - `design-bars` left out three minor rules to fit its limit (drop a redundant title, a segmented control in the toolbar, the search bar placeholder).
  - One agent (`ux-sf-symbols`) edited its card with an inline `python3` call and two scratch scripts in `/tmp`, against the uv rule. Its card passes `check`.
  - `ingest.py format` rewrote all digests into the canonical layout.
- Book quirks found:
  - `a11y-assistive-access` has no text about Assistive Access. p. 355 holds the previous chapter's takeaways and a bare heading, and p. 356 has SwiftUI and UIKit takeaways before the next chapter starts. I checked this against the PDF: the book is that way, the extraction is fine. Its card says so.
  - `a11y-scenarios` calls the same property `accessibilityDragPointDescriptors` on p. 314 and `accessibilityDragSourceDescriptors` on pp. 308 and 310, and its multi-drop sample on p. 316 does not compile as printed.
  - Other text/code/image clashes are in the Notes sections of the cards; they are not copied to `backlog.md`.
- Judgment calls:
  - A digest above its target is a warning, not an error, up to 1.3 times the target. 69 of 106 digests are over. The largest are `ux-transitions` (12.7 KB), `tech-widgetkit` (12.8 KB), `tech-drag-and-drop` (12.8 KB), `a11y-swiftui` (12.3 KB) and `a11y-dynamic-type` (12.2 KB).
  - The cap on a digest stays at 10,000 bytes for normal chapters. Raising it would make the inventory larger still.
- Open (also in `backlog.md`): cards plus digests come to about 258k tokens, not the 150k the plan assumed; Phase 3 should read the digests first. Not committed.
- Files: `tools/ingest.py`, `meta/digests/schema.json`, `meta/digests/*.json` (106), `sources/*.md` (106), `meta/templates/digest.md`, `meta/templates/source.md`, `AGENTS.md`, `plan.md` (Phase 2 ticked and described).

## [2026-11-30] design | Phase 3: page types, manifest, AGENTS.md v1
- Wrote `meta/manifest.yaml` (295 pages in 37 clusters), six page templates, `tools/manifest.py` (`check`, `coverage`, `risk`, `stats`, `show`, `inventory`) and the wiki sections of `AGENTS.md`: page types, frontmatter, writing rules, slugs and aliases, currency, the manifest, and the operations compile, query, lint, check currency and ingest a new edition.
- Method: one Fable session. It did not read the 258k tokens of cards and digests. It read a condensed inventory of about 75k tokens (`uv run tools/manifest.py inventory`): per chapter the card summary, sections, concepts with gists, API names with pages, code patterns, references and synonyms. The 1,458 rules were not read. founder-playbook is not on this host (`~/Projects/` does not exist), so its `AGENTS.md` and templates came from a shallow clone of the private GitHub repo into `/tmp`.
- Result: 6 hubs, 152 topics, 89 api pages, 18 playbooks, 14 checklists, 16 tool pages; 1,718 aliases and 1,192 planned links. By domain: accessibility 76, design 54, ux 88, technologies 95, tooling 17 (a page can sit in two).
- Checks:
  - `check`: 0 errors, 0 warnings. It verifies page ranges against `raw/toc.yaml`, link targets, that an alias has one owner, one hub per domain, that every chapter is cited, and that every API-like alias occurs in the text of a cited chapter.
  - `coverage`: every one of the digests' 758 concepts and 816 APIs lies inside the cited pages of a hub, topic, api or tool page, and so does every book page from 5 to 1461. Playbooks and checklists cite whole chapters, so they are not counted. 15 API names are no page's alias, title or slug; all are generic (`Text`, `Image`, `ScrollView`, `UIButton`, `present`, `font`, `-r`).
  - `risk`: all 400 version-sensitive claims fall inside some page's cited pages; 76 pages hold a high-risk one. `app-shortcuts`, `appintent`, `appshortcutsprovider`, `search` and `modal-presentation-styles` lead the list.
  - I re-read all 295 summaries against the inventory and reworded 26 that said more than the digest supports (for example "never in user defaults" on `keychain`, "choose CKSyncEngine unless…" on the sync playbook).
- Design decisions:
  - Page type `tip` became `tool`: every page of that type is a tool, a command or an Xcode workflow, and test tools from the other books (Accessibility Inspector, Screen Curtain, launch measurement) belong with the Journal's. `journal-focus` is a topic.
  - `api` is narrow. A topic page carries the rules and minimal code for both frameworks; an api page exists only where the API detail would not fit, or where topics share the API (`nsuseractivity`, `transferable`, `uttype`, `nsitemprovider`, `uiviewcontrollerrepresentable`, `app-groups`, `scene-entry-points`). An api slug is the symbol in lowercase as one word, so `wiki/undomanager.md` can be guessed.
  - Domains: `accessibility`, `design`, `ux`, `technologies`, `tooling`, `general`. Book Four's domain is not called "frameworks", because `frameworks` is already the swiftui/uikit field. Each domain has one hub; `ipad` is a sixth, cross-cutting hub (18 iPad-only pages).
  - Frontmatter: no `related` field (links live in the body, the manifest plans them); `currency` starts as `unchecked`, with `currency_checked` once Phase 7 has looked; `sources` uses the citation syntax (`a11y-rotor pp.50-53`).
  - An alias belongs to exactly one page, compared without case. That forced an owner for every shared symbol.
  - Merged across chapters: Dynamic Type (`a11y-dynamic-type`, `ux-text`, `a11y-adaptable`), Dark Mode, semantic colors and materials (`design-color`, `tech-dark-mode`), search (`design-bars`, `ux-search`), modal styles and sheets (`design-modality`, `ux-transitions`), status bar (`design-bars`, `design-devices`, `ux-controllers`), reduce motion and transparency (`a11y-adaptable`, `a11y-preferences`, `a11y-notifications`), Universal Links (`ux-website`, `tech-url-schemes`, `tech-app-clips`), spring loading, text content types, launch arguments.
  - Chapters without their own page: the three introduction chapters share `book-scope`; epilogues and book openers feed the hubs, `accessibility-mindset` and `learning-design`. `a11y-assistive-access` has no body, so `assistive-access` rests on `a11y-settings` pp.351-353.
  - Playbooks and checklists own no content: each step and item cites the book and links to the page with the detail.
  - `plan.md`, Phase 10: a WWDC session or an Apple documentation change gets no source card. It becomes a dated `## Since the book` entry, as the citation rules from Phase 0 already said. Only a new edition of the book is ingested into `raw/`.
- Limits, to keep in mind at the checkpoint and in the pilot:
  - Page ranges come from the digests' locators. I did not read the raw chapters. A writer may widen a range inside a chapter it was given, in the manifest and the page together.
  - Summaries are written from digests whose wording nobody has verified. The pilot and Phase 6.2 test them.
  - `design-playfulness`, `ux-micro-animations` and `a11y-textual-context` each map to a single page of up to 16 rules. The pilot will show whether 150 lines hold that.
  - The `technologies` hub has to list 95 pages in 150 lines; the hub template puts a topic and its api pages on one line for that reason.
- Open (also in `backlog.md`): the human checkpoint; whether `build` should write an alias lookup table.
- Files: `meta/manifest.yaml`, `meta/templates/{hub,topic,api,playbook,checklist,tool}.md`, `tools/manifest.py` (new); `AGENTS.md`, `plan.md` (three Phase 3 steps ticked, Phase 3 rewritten with the result, type name and lint list updated in Phases 4, 5, 7 and 10), `README.md`, `backlog.md`. Not committed.

## [2026-11-30] decision | Phase 3 checkpoint approved
- The human reviewed the manifest and templates and approved them without changes.
- Settled: the page type is `tool`, not `tip`. External sources (a WWDC session, an Apple documentation change) get no source card and become dated `## Since the book` entries. The 18 playbooks and 14 checklists stand as planned. The `general` domain keeps one page and no hub.
- Still open, moved to "Left open by the Phase 3 manifest" in `backlog.md`: the split and merge candidates (for the pilot), page ranges taken from the digests (lint should report unused `sources`), and the alias lookup table (Phase 4 or 8).
- Files: `plan.md` (Phase 3 and its checkpoint ticked), `backlog.md`.

## [2026-11-30] setup | Phase 4: build and lint tooling
- Wrote `tools/wiki.py` (`build`, `lint`; PEP 723, PyYAML; imports `tools/manifest.py` for the manifest and its checks) and `tests/test_wiki.py` (69 tests on a two-chapter fixture repository, `uv run --with pytest --with pyyaml pytest tests/`). founder-playbook's `wiki.py` was the starting point (shallow clone into `/tmp`; the repo is not on this host). Its evidence tiers, badges and coverage file did not carry over; its structure (document loading, generated blocks, build and lint split) did.
- `build` regenerates three things between `<!-- generated:… -->` markers and nothing else: the catalog block of `index.md`, the `## Derived pages` block of each of the 106 source cards (pages whose `sources` cite the chapter: this is the backlinks) and the gaps block of `backlog.md`. First run: `index.md`, `backlog.md` and 106 cards updated; a second run changes nothing.
- `lint` runs `manifest.py check` and the rules in `AGENTS.md`. On the real repository (empty `wiki/`): 0 errors, 1 warning (295 pages not written). `ingest.py check --all`: 0 errors. A scratch copy with 295 stub pages generated from the manifest (frontmatter written the way a writer copies it) linted with 0 errors in 2 s, so no manifest value breaks the frontmatter comparison.
- Judgment calls:
  - Unwritten manifest pages and links to them are warnings, so a cluster can be linted alone while other clusters are still missing. `lint --complete` makes each unwritten page an error and is the 5.3 gate. `lint <slug|cluster>` filters the report to those pages, which parallel writers need.
  - Hubs are exempt from the orphan warning, as in `manifest.py`: SKILL.md and `overview.md` route to them.
  - A hub must link every page of its domain; the `ipad` hub every iPad-only page. Required counts: accessibility 75, design 52, ux 86, technologies 93, tooling 16, ipad 17.
  - Added beyond the list in `AGENTS.md`, each enforcing a non-negotiable: uncited claim bullets and table rows (warning), copied prose (warning at 12 words in a row, error at 25; quotation marks, code and inline code are exempt), template comments left in (error), the `## Since the book` bullet format (error), external links outside that section (warning).
  - `ingest.py check` no longer requires the Derived-pages block to be empty. It requires the markers, once each.
  - Backlinks live on the source cards only. Wiki pages allow no sections beyond the template's, so a generated "linked from" block would break the schema; `lint` reports orphans instead.
- Not done: the alias lookup table moved to Phase 8 (`build_skill.py`); recorded in `backlog.md`.
- Files: `tools/wiki.py`, `tests/test_wiki.py` (new); `tools/ingest.py`, `AGENTS.md` (layout, source cards, compile step 5, lint section as a table, commands), `plan.md` (Phase 4 ticked with its result; 5.3 uses `lint --complete`), `backlog.md`, `README.md`, `index.md`, `backlog.md` and `sources/*.md` (generated blocks). Not committed.

## [2026-11-30] compile | pilot
- Wrote the 14 pilot pages of Phase 5.1, all `status: draft`, `currency: unchecked`:
  - hub: `accessibility`
  - topics: `accessibility-elements`, `accessibility-labels-hints-values`, `accessibility-traits`, `voiceover`, `flattening-accessibility-hierarchy`, `voiceover-rotor`
  - api pages: `accessibilityelement-children`, `uiaccessibilitycustomrotor`, `accessibilityrotor`, `uiaccessibilityaction`
  - tool: `screen-curtain`
  - playbook: `make-a-custom-control-accessible`
  - checklist: `accessibility-audit-checklist` (33 items)
- Lint on the pilot pages: 0 errors and 11 warnings, every one a link to a planned page not written yet. Full lint: 0 errors. `manifest.py check`: 0 errors, 0 warnings. Pages run 57–96 lines; the hub lists all 76 accessibility pages in 125.
- Manifest widenings, each made in the manifest and the frontmatter together:
  - `accessibility`: a11y-swiftui pp.318-321 → pp.318-323
  - `accessibility-elements`: a11y-basics pp.21-28 → pp.21-30
  - `accessibility-labels-hints-values`: a11y-basics pp.28-34 → pp.23-34
  - `voiceover-rotor`: a11y-rotor pp.50-53 → pp.50-56, plus p.60
  - `uiaccessibilitycustomrotor`: a11y-rotor p.68 and pp.71-73 → pp.68-73
- Judgment calls:
  - After writing, I checked each page's claims against the raw pages and fixed eight. Examples: "most elements need no hint or value" became "many" (p.33). Magic Tap is a two-finger tap on p.87, not a double tap. `accessibilityRepresentation` brings a button's label and trait, not "steps 2 to 4".
  - A claim that sat outside a page's `sources` was dropped instead of widening again. Example: Control Center (a11y-shortcuts p.381) on `screen-curtain`.
  - Each book erratum is named once, on the page that owns the API:
    - `isAccessibilityItem` on `voiceover-rotor`
    - the namespace names on `accessibilityrotor`
    - the `.next` mapping on `uiaccessibilitycustomrotor`
    - `UIAccessibilitySCrollDirection`, `accessibilityMagicTap` and the two-finger tap wording on `uiaccessibilityaction`
    - the SwiftUI play icon without a button trait, and the `UIAccessibilityLabel` headings, on `accessibility-labels-hints-values`
  - The UIKit rotor example is adapted so that `.next` moves forward and a row is entered at its first or last item. Gotchas says so, and the question is in `backlog.md`.
  - Citations also appear where lint does not require them: How it works tables, Before you start, Done when, Reading the result. Phase 6.2 can then check those claims too.
- Notes for the rest of 5.1 (critique and review):
  - The topic "How it works" table and the tool "Reading the result" table needed a citation column, and the templates do not show one.
  - No page came near 150 lines, so the pilot gives no reason to split pages.
  - The hub's one line per topic held 76 pages in 125 lines.
- Also changed: the a11y-rotor card's Notes (two errata: `isAccessibilityItem`, and a `flatMap` one-liner that probably does not type-check), and three Open questions in `backlog.md`: `.adjustable`, the adapted rotor samples, uncompiled code.
- Open: the Fable critique and the human review of the pilot, and locking the templates. 5.1 stays unticked in `plan.md`. Not committed.

## [2026-11-30] design | Phase 5.1: pilot critique, rules and templates locked
- Fable 5.2 read the 14 pilot pages as an agent that has to implement from them, and compared every snippet with the raw pages. Opus subagents made the fixes in two rounds; Fable reviewed each result against the raw chapters.
- What held up: rules first, summaries that state the rule, citation density, errata named on the owning page, the UIKit/SwiftUI trait table, the hub, the checklist's "→ page" form. Pages run 58–126 lines; none needs a split or a merge.
- Six defects, each traced to a missing rule:
  - Code drift on 5 pages. Snippets fixed the book's logic (`uiaccessibilitycustomrotor` flipped `.next` and `.previous`), translated a sample to the other framework, dropped structure (`accessibilityrotor` lost the `HStack` wrappers), or used a spelling the book never prints (`.accessibilityHint(`).
  - The same snippet on two pages (3 pairs).
  - Silent gaps: nothing said that the book never ties `.adjustable` to increment and decrement, pages showed one framework without saying so, tables had blank cells.
  - The playbook did not mark its steps by framework, and its SwiftUI shortcut was step 7 of 10.
  - The checklist did not mark the items that need the running app, and three items linked a page that does not hold the cited book pages.
  - 31 of 32 playbooks and checklists had no aliases.
- `AGENTS.md`: new non-negotiable 5 (code comes from the book) and two new sections, "Code" and "What the book leaves out" (`**Not in the book:**` bullets, "not shown" cells). New rules for playbook routes and framework tags, `**Run:**` items, explaining links, navigation sentences, table citations, `summary` equal to the manifest, 2–5 aliases on playbooks and checklists. 374 → 416 lines.
- Templates: topic, api, playbook, checklist and tool follow the new rules; hub is unchanged. All six are locked from here, and a change is a `design` operation.
- Lint (`tools/wiki.py`): code that uses an API-like name the cited chapters do not print; the same code on two pages; a code block over 20 lines; a step or item that links no topic, api or tool page holding its citation; uncited table rows under How it works and Reading the result; `summary` differs from the manifest (error). `manifest.py check`: a playbook or checklist with fewer than two aliases (error). Tests 69 → 106.
- Manifest: aliases for the 31 playbooks and checklists. `sources` widened for `voiceover` (pp.34-39, pp.45-50), `voiceover-rotor` (pp.59-60), `uiaccessibilityaction` (a11y-actions pp.81-82, a11y-voiceover p.36 and p.41) and `make-a-custom-control-accessible` (a11y-voiceover p.40). Summaries of `accessibility-labels-hints-values` and `uiaccessibilityaction` corrected.
- Pages: 13 of 14 changed; the hub needed nothing. Every snippet now matches its raw page. `uiaccessibilitycustomrotor` shows the book's direction mapping and flags it under Gotchas. `voiceover` lost its Implementation section, because `uiaccessibilityaction` owns the `SlideControl` sample. The playbook starts with the route decision. The checklist has 5 `**Run:**` items.
- Judgment calls:
  - A snippet keeps book code that looks wrong, and the page flags it. Nobody compiles here, so a writer's fix would be a guess.
  - The permission to rename a sample's variables is gone. The pilot's renames added nothing, and the API-name lint would flag them.
  - `summary` must equal the manifest. Two of 14 pages had drifted, and one manifest summary was wrong ("Each returns a Bool").
  - A page does not pick a side between two book versions (the Magic Tap and activate gestures) unless the book does.
- `backlog.md`: new "Suspected book errors" table (6 rows) and "Split and merge candidates"; 7 open questions, one images row (the scoreboard, pp.26-27), one missing-page entry (the SwiftUI Dynamic Type fix, a11y-inspector pp.365-368).
- State: `manifest.py check` 0 errors, lint 0 errors and 12 warnings (11 links to planned pages, 1 count of unwritten pages), 106 tests pass. Not committed.
- Open: the human review of the pilot, so 5.1 stays unticked in `plan.md`. The pilot only had accessibility pages. It did not exercise a design topic (`## Examples`, no code), an api page with `## Setup`, or a command-line tool page: treat the first design cluster and the first tooling cluster of 5.2 as a second pilot before fanning out.

## [2026-11-30] compile | a11y-foundations
- Wrote 2 pages: `accessibility-mindset`, `voiceover-gestures`. The other 6 (`accessibility`, `accessibility-elements`, `accessibility-labels-hints-values`, `accessibility-traits`, `voiceover`, `screen-curtain`) are pilot pages from 5.1.
- Manifest: `voiceover-gestures` widened by a11y-voiceover p.48, a11y-actions pp.81-82 and pp.85-87, and a11y-navigation pp.180-184. The reason: cite both of the book's versions of the activate and Magic Tap gestures, and the read-all page turn.
- `voiceover-gestures` has a gesture table, then a second table that maps gestures to the overrides they call. `accessibility-mindset` has no code and no Examples.
- Open: the two-finger swipe down reads "from the bottom" on a11y-voiceover p.37 but reads to the end on a11y-navigation pp.183-184. See backlog.

## [2026-11-30] compile | a11y-voiceover-navigation
- Wrote 6 pages: `screen-change-notifications`, `accessible-modal-dismissal`, `accessible-gesture-controls`, `accessible-navigation`, `voiceover-reading-order`, `accessibility-scrolling`. `flattening-accessibility-hierarchy` and `accessibilityelement-children` came from the 5.1 pilot. No manifest changes.
- `screen-change-notifications` puts the SwiftUI sample that crashes on purpose under Pitfalls, and keeps Implementation for working UIKit code.
- `accessible-modal-dismissal` shows the p.46 escape override as printed, without `override`, and flags it. `accessible-navigation` has no code; its Examples hold the chapter's three screenshots.
- `voiceover-reading-order` owns the alias `accessibility(hidden:)` but could not name the second spelling on a11y-custom-content p.118, which lay outside its sources. AGENTS.md now allows it; listed for 6.1.
- Open: `.layoutChanged` with `nil`, `accessibilityViewIsModal` code, the VoiceOver-only navigation button, a UIKit sort priority, three-finger scroll directions; four suspected book errors. See backlog.

## [2026-11-30] compile | a11y-rotor-actions
- Wrote 4 pages: `custom-accessibility-actions`, `magic-tap`, `accessibility-custom-content`, `axcustomcontent` (144 lines). `voiceover-rotor`, `uiaccessibilitycustomrotor`, `accessibilityrotor` and `uiaccessibilityaction` came from the 5.1 pilot.
- Manifest: `magic-tap` sources a11y-actions pp.86-88 → pp.85-88. Its summary now describes the gesture without choosing between the book's two versions.
- `custom-accessibility-actions` shows Toggle Favorite (p.80) and the image variant (p.83). The game-list sample (a11y-preferences pp.273-274) lives on `assistive-technology-status`. The p.81 snippet cuts the broken string label and flags the cut. The "Pizza Receipe" title is corrected.
- Open: the unnamed SwiftUI action (a11y-preferences p.274), where Magic Tap is dispatched, custom content on a composite SwiftUI view; one image clash (a11y-actions pp.76-77). See backlog.

## [2026-11-30] compile | a11y-assistive-tech
- Wrote 7 pages: `switch-control`, `accessibilitynavigationstyle`, `actions-on-accessibility-focus`, `voice-control`, `accessibility-input-labels` (136), `accessibility-focus`, `accessibilityfocusstate`.
- No manifest changes by the writer. Later the orchestrator added a11y-voice-control p.111 and a How to test section to `switch-control`, and fixed the "Big Three" in the a11y-voice-control digest.
- All SwiftUI focus code is on `accessibilityfocusstate`; `accessibility-focus` is UIKit only and says so.
- The run-together line on a11y-switch-control p.90 is split, as layout. `trailingTex` becomes `trailingText:`, as the card's Notes list it.
- Open: the relaxed timeout, Switch Control order in SwiftUI, the 0.35 s focus delay, `BasicTableViewCell`; eight suspected book errors and one image clash (a11y-switch-control pp.92-93). See backlog.

## [2026-11-30] compile | a11y-content
- Wrote 10 pages. Topics: `textual-context` (134), `zoom-support`, `accessible-drag-and-drop`, `custom-tab-bar-accessibility` (69). Api pages: `uiaccessibilityreadingcontent`, `accessibility-speech-attributes`, `axnamefromcolor`, `axmfihearingdevice`, `accessibilitypath`, `accessibilityrepresentation`.
- Manifest: `accessible-drag-and-drop` + a11y-scenarios p.303, for the statement that drag descriptors are UIKit only as of iOS 15.
- Syntax slips:
  - The unbalanced sample on a11y-textual-context pp.168-169 is kept and flagged.
  - The broken line on a11y-scenarios p.316 is cut, and the cut is flagged.
  - `accessibilitypath` shows the `set { }` of p.305, not the p.313 form, where the brace sits inside a comment.
- `AccessibilityNotificatio` and `.accessibilityZoonAction` get the names the card's Notes give.
- `custom-tab-bar-accessibility` stays a page at 69 lines. The Phase 3 merge question is settled.
- Open: what each textual context changes, Zoom's coordinate space and Zoom in SwiftUI, drop points, speech attribute values, the hearing-device API; nine suspected book errors. See backlog.

## [2026-11-30] compile | a11y-dynamic-type
- Wrote 9 pages:
  - topics: `dynamic-type`, `dynamic-type-custom-fonts`, `dynamic-type-layout` (141), `dynamic-type-size-limits`, `image-scaling-for-accessibility-sizes`, `text-truncation-and-wrapping`
  - api pages: `dynamic-type-uikit`, `uifontmetrics`
  - tool: `dynamic-type-testing`
- Manifest:
  - `dynamic-type` + a11y-inspector pp.365-368. This closes the Missing pages item on the Inspector's SwiftUI fix.
  - `text-truncation-and-wrapping` + ux-text p.928.
  - The orchestrator added `tooling` to the domains of `dynamic-type-testing`.
- One text-style table on `dynamic-type` merges three chapters. `UIImage(imageNamed:)` stays as printed and is flagged.
- Open: bundling a custom font, a SwiftUI point cap, image scaling in SwiftUI, `#Preview`; seven suspected book errors, and the shortcut menu image (a11y-shortcuts p.380). See backlog.

## [2026-11-30] compile | a11y-settings-core
- Wrote 8 pages: `accessibility-preferences`, `reduce-motion`, `reduce-transparency`, `swiftui-conditional-modifiers`, `accessibility-color-settings`, `bold-text-and-button-shapes`, `accessibility-environment-values`, `environmentkey`.
- Manifest:
  - `accessibility-preferences` sources a11y-adaptable pp.227-232 → pp.227-236.
  - The `accessibility-environment-values` summary now speaks of "the nine accessibility settings the book reads through SwiftUI's `@Environment`".
- The ternary and `nil` forms appear inline, so the page does not repeat the sample with the unterminated `Text("Test)`. The inverted default value in the `environmentkey` sample (a11y-preferences pp.286-287) is kept and flagged.
- Open: Increase Contrast and Grayscale responses, Differentiate Without Color and Button Shapes in UIKit, `VisualEffectView(visualFX:)`, live changes of a custom key; five suspected book errors. See backlog.

## [2026-11-30] compile | a11y-settings-apis
- Wrote 6 pages: `uiaccessibility-notifications`, `voiceover-announcements`, `assistive-technology-status`, `accessibilitysettings` (134), `animated-images-preference`, `assistive-access`.
- Manifest: `voiceover-announcements` a11y-notifications pp.255-257 → pp.254-257; `accessibilitysettings` a11y-settings pp.347-351 → pp.347-353.
- `accessibilitysettings` keeps the book's grouping in a five-column Symbols table with a Group column. The p.352 block splits into its SwiftUI and UIKit halves.
- `UISupportsFullScreenInAssisstiveAccess` keeps its printed spelling, as the manifest note asks, because the book never prints the correct key.
- Open: announcement queueing, SwiftUI announcement completion, AXPublisher's publishers, `AccessibilitySettings` availability (iOS 17 or 18); nine suspected book errors. See backlog.

## [2026-11-30] compile | a11y-tools
- Wrote 4 pages: `accessibility-inspector` (80), `accessibility-inspector-audit`, `accessibility-inspector-settings`, `accessibility-shortcuts`.
- Manifest: `accessibility-inspector` sources pp.373-374 → pp.372-374.
- The audit page covers the SwiftUI Fix 3; the Fix 4 snippet is on the settings page.
- Open: the Inspector's settings toggles (a11y-inspector p.369), the audit categories, Guided Access missing from the shortcut menu; the Fix 3 file heading (p.368). See backlog.

## [2026-11-30] compile | a11y-playbooks
- Wrote 5 pages: `make-a-list-cell-accessible`, `adapt-to-accessibility-settings`, `support-dynamic-type`, `test-accessibility`, `dynamic-type-checklist`.
- `make-a-custom-control-accessible` and `accessibility-audit-checklist` came from the 5.1 pilot. The orchestrator later added a11y-actions p.85 and a link to `voiceover-gestures` to the first.
- Manifest: `test-accessibility` + a11y-voice-control pp.100-103.
- Two links the manifest requires share no book pages with the playbook's sources: `voiceover-reading-order` on `make-a-list-cell-accessible`, and `accessibility-inspector-settings` on `adapt-to-accessibility-settings`. Both are written as uncited navigation.
- Each step that runs into a gap repeats the `**Not in the book:**` bullet of the page it links. `test-accessibility` starts with a Voice Control scan when work has barely started. `dynamic-type-checklist` adds an "Other text features" group.
- Open: no new gaps; rule friction in backlog.

## [2026-11-30] compile | design-process
- Wrote 9 pages:
  - topics: `learning-design`, `app-mission-statement`, `target-audience`, `version-one-scope`, `flow-sketching`, `high-or-low-fidelity`, `keep-or-cut`
  - hub: `design`
  - playbook: `start-an-app-design`
- Manifest: `start-an-app-design` design-voice pp.447-450 → pp.440-450.
- Every topic uses Examples and has no Implementation. The book's hedges stay. A book page shared by two topics gives each rule one home.
- "Rule of 3" ended up an alias of `onboarding`; `flow-sketching` shows it as an Example and links there. The hub owns the design-versus-UX distinction and the book's "opinionated" stance.
- `target-audience` keeps the printed "AutoLayout", the spelling of design-your-app p.414. The later product-name rule makes this a 6.1 fix, not a book error.
- Open: HIG content, audience research, North Star apps, time-box length, a loose design system. See backlog.

## [2026-11-30] compile | design-voice
- Wrote 7 pages: `app-voice`, `voice-types`, `interface-copy`, `formatting-dates-numbers-plurals`, `playfulness`, `feedback-and-reinforcement`, and the checklist `copy-review-checklist`. No manifest changes. No page has code.
- `playfulness` (85) and `feedback-and-reinforcement` (82) did not need the split that Phase 3 considered.
- "Procreate" and "Gauthier" are spelled correctly. "UIKitDynamics" stays as printed.
- Open: how a voice maps to concrete values, number and date style APIs, plurals in other languages, playfulness code; two suspected book errors and one image clash (design-voice p.442). The printed "UIKitDynamics" is a 6.1 question under the product-name rule. See backlog.

## [2026-11-30] compile | design-navigation
- Wrote 12 pages:
  - topics: `navigation-structure`, `navigation-on-ipad`, `row-selection-on-pop`, `choosing-a-bar`, `navigation-bars`, `tab-bars`, `sidebars`, `toolbars`, `status-bar`, `bar-material-appearance` (51), `spring-loading`
  - playbook: `choose-navigation-and-bars`
- Manifest:
  - `choosing-a-bar` + design-bars p.475, p.477, pp.480-481, p.483
  - `tab-bars` + p.488
  - `toolbars` + pp.470-471
  - `spring-loading` summary: "cell" → "custom view"
  - The orchestrator set `spring-loading` to both platforms.
- The Bars chapter prints no code, so its pages name the missing APIs instead. Each rule has one home. The tab limit follows the text ("fewer than five"), not the screenshot.
- Open: the segmented-control contradiction (design-bars pp.472-473 against design-navigation p.467), SwiftUI containers, the undefined `SplitView()`, bar APIs. See backlog and the 6.1 list.

## [2026-11-30] compile | presentation
- Wrote 10 pages. Topics: `modality`, `system-modals`, `modal-presentation-styles`, `sheets-and-detents`, `reducing-modality-on-ipad`, `custom-view-controller-transitions`. Api pages: `uiviewcontrolleranimatedtransitioning`, `uipresentationcontroller`, `uiviewcontrollertransitioncoordinator`, `system-chrome-preferences` (147).
- Manifest, with the new ranges:

  | Page | Change |
  |---|---|
  | `modality` | + design-modality p.505 |
  | `system-modals` | summary sharpened |
  | `modal-presentation-styles` | + ux-transitions p.761, p.768 |
  | `custom-view-controller-transitions` | → pp.758-761 |
  | `uiviewcontrolleranimatedtransitioning` | → pp.759-764, pp.768-771 |
  | `uipresentationcontroller` | → pp.764-768 |
  | `uiviewcontrollertransitioncoordinator` | → pp.767-771 |
  | `system-chrome-preferences` | → ux-controllers pp.987-999 |

  Two of these edits were made with a one-line `sed`.
- The contradiction between `.overFullScreen` (ux-transitions p.761) and `.custom` (p.768) appears on both topics that use it, with no side taken. The `==` one-liner (p.756) gets no snippet.
- Open:
  - SwiftUI presentation modifiers have no owner (Missing pages).
  - Detent values, interactive progress, `matchedGeometryEffect`.
  - Eight suspected book errors.
  - `reducing-modality-on-ipad` could narrow to design-devices pp.579-580.

## [2026-11-30] compile | design-color
- Wrote 9 pages: `color-hierarchy`, `semantic-colors`, `dark-mode`, `interface-style`, `materials-and-vibrancy`, `app-themes` (48), `tint-and-accent-color` (42), `color-contrast`, and the checklist `dark-mode-checklist`.
- Manifest:
  - `semantic-colors` + tech-dark-mode p.1104
  - `dark-mode` + p.1106
  - `color-contrast` + design-color p.533; the orchestrator later added tech-dark-mode p.1109
  - `tint-and-accent-color` summary sharpened
- `Text("Hey there!)` stays as printed and is flagged. `materials-and-vibrancy` keeps `.backgroundStyle(.thinMaterial)` on a `VStack` and states the doubt, not compiled. `dark-mode` gives both places where the book toggles Dark Mode, Notification Center and Control Center.
- Open: no page owns the alias `colorSchemeContrast`. `app-themes` and `tint-and-accent-color` are merge candidates. See backlog.

## [2026-11-30] compile | design-platform
- Wrote 11 pages:
  - topics: `gesture-design`, `safe-area`, `ipad-design`, `size-classes`, `ios-design-themes`, `breaking-conventions`
  - checklists: `design-review-checklist`, `design-robustness-checklist`
  - iPad pages: the hub `ipad`, the playbook `polish-for-ipad`, the checklist `ipad-readiness-checklist`
- Manifest:

  | Page | Change |
  |---|---|
  | `ipad-design` | → design-devices p.572, pp.578-583 |
  | `ipad` | → pp.578-583 |
  | `design-review-checklist` | → design-bars pp.480-488; summary drops "one voice" |
  | `design-robustness-checklist` | summary drops "and no data" |
  | `polish-for-ipad` | widened to ux-keyboards pp.877-887, ux-pointer pp.900-908, tech-scenes pp.1205-1221, tech-drag-and-drop pp.1115-1123 |
  | `ipad-readiness-checklist` | → tech-scenes pp.1205-1222 |
  | `safe-area` | frameworks set to both, by the orchestrator |
- The design checklists use `**Mockup:**` items, which the orchestrator then added to AGENTS.md. Mail's bulk-select gesture follows the text (three fingers), and Pitfalls names the figure's two. Rotation items rest on ux-onboarding p.618.
- Open: tap-and-hold duration, safe-area margins, multitasking window sizes. Ten iPad pages do not link `polish-for-ipad`, and the readiness checklist has no Apple Pencil group. See backlog and the 6.1 list.

## [2026-11-30] compile | ux-first-run
- Wrote 10 pages:
  - topics and api pages: `onboarding`, `onboarding-state` (130), `deferred-login`, `launch-time`, `cold-launch-phases`, `measuring-launch-time`, `on-demand-resources`, `nsbundleresourcerequest` (134)
  - hub: `user-experience` (136)
  - playbook: `first-run-experience`
- Manifest: `first-run-experience` ux-launch-time pp.627-629 → pp.627-637, and ux-purchases pp.693-700 → pp.693-704.
- Judgment calls:
  - `ORDAssetFetch` becomes `ODRAssetFetch`, as the card's Notes list it.
  - The `@main` sample (ux-onboarding p.622) is kept and flagged.
  - `measuring-launch-time` lists 19 `DYLD_` variables.
  - The hub lists all 86 pages with `ux` in `domains`.
  - `first-run-experience` routes by business model first.
- Open: onboarding screen code, the viewed flag, SwiftUI launch work, MetricKit, ODR hosting and failures; seven suspected book errors. The hub is near the limit, and `deferred-login` could narrow to p.625. See backlog.

## [2026-11-30] compile | ux-business
- Wrote 6 pages: `paywall-design`, `paywall-timing`, `subscription-management`, `app-website`, the playbook `add-a-paywall` and the checklist `paywall-checklist`. No manifest changes by the writers; the orchestrator set `subscription-management` to `frameworks: []`.
- The paywall pages group their rules under bold labels. The website's HTML sits in an `html` fence under How it works. No rule rests on an image alone: the checklist asks for free and paid "side by side", not for a table.
- Checklist items from "consider" advice read "has been considered". The pricing gap sits under Before you start of `add-a-paywall`.
- Open: purchase state from StoreKit, pricing, paywall thresholds, refund status, offer codes, Open Graph image sizes. See backlog.

## [2026-11-30] compile | ux-performance
- Wrote 5 pages: `scrolling-performance`, `list-prefetching-and-lazy-stacks`, `cell-layout-and-blending`, `image-downsampling`, `performance-checklist`. No manifest changes.
- `DispatchQueue.global.main.async` (ux-scrolling p.658) stays as printed and is flagged. `prefetchDatasource` gets the corrected name.
- The checklist points every item at the topic pages, never at the book's samples. It also links `cold-launch-phases`, which the manifest did not plan, because that page holds pp.630-632.
- Open: prefetch helpers and cancelling, cached-height helpers, the thread and cache for downsampling; five suspected book errors. See backlog.

## [2026-11-30] compile | ux-content-states
- Wrote 9 pages: `loading-states`, `loading-controls`, `progress`, `reloading-data`, `animated-list-updates`, `empty-states` (145), `search`, `search-refinements`, and the playbook `polish-a-list-screen`.
- Manifest: no changes by the writers. The orchestrator dropped "Foundation" from the `progress` summary.
- `empty-states` owns every `ContentUnavailableView` sample, and the contradiction between the search chapter (ux-search p.718) and Reloading Data (pp.868-869). The playbook names that contradiction in step 6.
- `polish-a-list-screen` runs eight steps in build order. It routes by framework, cached data, filter-only search and rows with nothing to act on.
- Open: refresh control API, failed loads, `Progress` from real work, `UISearchController` setup, tokens; six suspected book errors and one image clash. `empty-states` is a split candidate. See backlog.

## [2026-11-30] compile | ux-feedback
- Wrote 5 pages: `micro-animations`, `haptics`, `haptic-feedback-generators`, `undo-and-redo`, `undomanager` (133). No manifest changes.
- `micro-animations` (69) needed no split. It flags the missing Reduce Motion advice with a `**Not in the book:**` bullet, a judgment call, since the chapter is not about accessibility.
- The truncated subreddit link sits in a code span. Book errors are kept and flagged.
- Open: the animation API, the haptics opt-out helper, Core Haptics, SwiftUI haptics, `prepare()`, the SwiftUI shake wrapper; five suspected book errors and one image clash (ux-undo p.828). See backlog.

## [2026-11-30] compile | ux-menus-text
- Wrote 8 pages. Topics: `context-menus`, `pull-down-buttons` (48), `text-principles`, `text-content-types`. Api pages: `context-menu-previews`, `uimenu`, `edit-menu-custom-actions`, `viewthatfits`.
- Manifest: `context-menus` summary sharpened ("one submenu level and about three groups").
- "Make as Favorite" (a string label) and `TextEntry` stay as printed. The clipping sample is kept.
- Open: pull-down button code, menus on blank space, targeted previews, the edit menu in SwiftUI, the `ViewThatFits` axis; seven suspected book errors. `pull-down-buttons` is a merge candidate. See backlog.

## [2026-11-30] compile | ux-ipad-input
- Wrote 7 pages. Topics: `hardware-keyboard-support`, `keyboard-focus-navigation`, `pointer-support`. Api pages: `uikeycommand`, `keyboardshortcut`, `uipointerinteraction`, `band-selection` (74).
- Manifest: `hardware-keyboard-support` ux-keyboards pp.877-880 → pp.877-885; `pointer-support` → pp.907-913. Topic and api ranges now overlap, so the topics' framework tables can cite the walkthroughs.
- `band-selection` stays a page at 74 lines. The Phase 3 merge question is settled.
- Open: SwiftUI shortcut categories, `UIKeyCommand` modifier flags, a custom focus style, pointer shapes in SwiftUI; eight suspected book errors. See backlog.

## [2026-11-30] compile | ux-continuity
- Wrote 7 pages:
  - topics: `state-restoration`, `handoff` (127)
  - api pages: `nsuseractivity`, `state-restoration-uikit`, `state-restoration-swiftui`, `scene-entry-points`
  - playbook: `route-user-activities`
- Manifest:
  - `state-restoration` → pp.736-745, pp.747-752
  - `nsuseractivity` + ux-state-restoration p.748
  - `state-restoration-uikit` → pp.737-743, pp.747-750
  - `route-user-activities`: summary sharpened, since the book validates in each handler and has no single routing function. Sources widened to ux-state-restoration pp.741-745 and pp.747-748, ux-handoff pp.919-923, tech-url-schemes pp.1412-1416, tech-quick-actions pp.1346-1352.
- The playbook gives the order only and sends "which callback gets what" to `scene-entry-points`. It names two contradictions in its steps: the root-controller casts (step 3) and `completionHandler(true)` (step 10).
- Open: where a URL or a Handoff that cold-launches the app arrives (`urlContexts` is nowhere in the book), migrating off `UIStateRestoration`, payloads over 3 KB; six suspected book errors. See backlog and the 6.1 list.

## [2026-11-30] compile | ux-i18n
- Wrote 7 pages: `internationalization`, `text-direction-and-length`, `cultural-color-meaning`, `testing-localization`, `measurement`, the playbook `localize-an-app` and the checklist `localization-checklist`.
- Manifest: summaries sharpened for `cultural-color-meaning`, `localize-an-app` and `localization-checklist`. The checklist dropped "no slang", dates and pseudo-languages: p.778 allows tactful slang, and ux-localization covers neither dates nor pseudo-languages.
- "160,934 km" is not an error. The Arabic output on `measurement` (ux-localization p.786) turned out to be an extraction artifact, and the orchestrator reworded the card's note. The checklist cites only ux-localization; dates and plurals go to `copy-review-checklist`.
- Open: localizing strings, icons by territory, `arrow.uturn` mirroring, UIKit layout direction; two image clashes (pp.781, 783). See backlog.

## [2026-11-30] compile | ux-symbols
- Wrote 4 pages: `sf-symbols`, `sf-symbols-rendering-modes` (140), `sf-symbols-variable-value`, `symboleffect`. No manifest changes.
- Open: weight and variant code, the automatic rendering mode, the loading recipe, effect state and layers; four suspected book errors. `sf-symbols-rendering-modes` is near the limit. See backlog.

## [2026-11-30] compile | ux-data
- Wrote 6 pages. Topics: `quick-look`, `data-import-and-export`, `share-sheet`. Api pages: `qlpreviewcontroller` (149), `transferable`, `uttype`.
- Manifest: `share-sheet` + tech-airdrop p.1049; `uttype` → ux-data-io pp.970-975, tech-airdrop pp.1046-1049.
- Quick Look's smallest sample is two lines (ux-quick-look p.678): the topic keeps it, and the api page shows the next form. `UIPasteBoard` keeps its printed spelling.
- Open: Quick Look for custom formats, PDF and CSV export, the import flow, custom share activities, manual `Codable` representations; seven suspected book errors. `qlpreviewcontroller` sits at the limit. See backlog.

## [2026-11-30] compile | tech-sharing
- Wrote 9 pages:
  - topics: `airprint`, `airdrop`, `share-and-action-extensions`
  - api pages: `uiprintinteractioncontroller`, `uiactivityitemsource`, `nsextensioncontext`, `app-groups`
  - hub: `technologies` (130)
  - playbook: `share-content`
- Manifest:
  - `share-and-action-extensions` tech-extensions pp.1317-1320 → pp.1316-1320
  - `app-groups` summary: "files" → "other stores"
  - `share-content` tech-extensions pp.1308-1312 → pp.1308-1324, for the one-extension limit, App Groups and telling people the extension exists
- The hub lists all 94 non-hub pages with `technologies` in `domains`, in 12 groups, with shortened summaries. Its Principles come from tech-heart and tech-epilogue.
- `share-content` routes by the content (simple types or a custom model) and by the route (print, drag and drop, extension). The framework changes only step 3.
- Open: AirPrint helpers, ending security-scoped access, the extension context in SwiftUI, activation rule keys; six suspected book errors. See backlog.

## [2026-11-30] compile | tech-drag-drop
- Wrote 6 pages. Topic: `drag-and-drop`. Api pages: `uidraginteraction` (150), `drag-and-drop-swiftui` (142), `table-view-drag-and-drop`, `nsitemprovider`, `uiviewcontrollerrepresentable`.
- Manifest: `drag-and-drop` + tech-drag-and-drop pp.1139-1140; `nsitemprovider` pp.1117-1118 → pp.1117-1119.
- Other pages own every sample of `uiviewcontrollerrepresentable`, a pattern page, so it links them instead of showing the manifest's "one minimal wrapper".
- Open: undo after a drop, flocking, loading in `onDrop`, collection view protocols; four suspected book errors. `uidraginteraction` and `drag-and-drop-swiftui` are split candidates. See backlog.

## [2026-11-30] compile | tech-cloudkit
- Wrote 10 pages:
  - topics: `cloudkit`, `cloudkit-sharing` (150), `cksyncengine-rules`
  - api pages: `cloudkit-data-model`, `cloudkit-subscriptions`, `cloudkit-account-status`, `cksyncengine` (140), `cksyncengine-sync-layer` (137)
  - playbook: `sync-data-with-cloudkit`
  - checklist: `cloudkit-sync-checklist`
- Manifest:
  - `cksyncengine-rules` + tech-cksyncengine pp.1085-1086
  - `cloudkit-account-status` + p.1086, p.1096
  - `cksyncengine` + pp.1093-1094, p.1098
  - `sync-data-with-cloudkit` → tech-cloudkit pp.1055-1078
  - `cloudkit-sync-checklist` → pp.1059-1078
  - The orchestrator added tech-cksyncengine p.1078 to `cloudkit`.
- The playbook and checklist mark route steps "(CKSyncEngine)" and "(by hand)". Steps 4, 7 and 10 rest on the p.1067 data-flow diagram, which the prose on p.1066 adopts as the procedure.
- The source-of-truth contradiction (p.1100 against p.1078 and p.1101) appears in both versions on `cksyncengine-rules`.
- Open: project setup, `NSPersistentCloudKitContainer`, accepting a share, resetting the engine, undefined helpers; twelve suspected book errors. `cloudkit-sharing` is a split candidate. See backlog.

## [2026-11-30] compile | tech-entry-points
- Wrote 8 pages:
  - topics: `app-clips`, `custom-url-schemes`, `universal-links`, `quick-actions`
  - api pages: `app-clip-testing-and-size`, `url-scheme-handling`, `uiapplicationshortcutitem` (131)
  - playbook: `deep-linking`
- Manifest:
  - `url-scheme-handling` → p.1408, pp.1411-1418.
  - The `deep-linking` summary is sharpened. The book never says how a full app receives a Universal Link, so "one router behind both" claimed more than the book.
- The orchestrator replaced the SwiftUI adaptor sample on `uiapplicationshortcutitem` with a link to `scene-entry-points`, which brought the page from 150 to 131 lines.
- `deep-linking` decides the kind of link first:
  - a custom scheme for deep links only
  - Universal Links when the link must work on the web
  - nothing to register when the app only opens other apps
- Open: how a full app receives a Universal Link, App Clip setup, the association file, quick action subtitles; eight suspected book errors and one image clash. See backlog.

## [2026-11-30] compile | tech-system-surfaces
- Wrote 6 pages. Topics: `app-shortcuts`, `spotlight`. Api pages: `appintent`, `appshortcutsprovider`, `cssearchableindex` (137). Playbook: `surface-app-content`.
- Manifest: `appintent` + tech-siri-shortcuts p.1304.
- `spotlight` states what `isEligibleForPrediction` does as a gap: the digest claimed more than the pages say.
- `surface-app-content` routes by the kind of content and flags Live Activities with a `**Not in the book:**` bullet. Its required link to `notifications` shares no chapter with its sources, so it is uncited navigation.
- Open: SiriKit intents, `AppEnum` and `AppEntity`, bulk indexing, `becomeCurrent()` in SwiftUI, Live Activities; six suspected book errors. See backlog.

## [2026-11-30] compile | tech-widgets-notifications
- Wrote 10 pages:
  - topics: `widgets`, `notifications`
  - api pages: `timelineprovider` (139), `interactive-widgets`, `smart-stack-relevance`, `unusernotificationcenter` (142), `local-notifications`
  - playbook: `add-a-widget`
  - checklists: `widget-checklist`, `notification-checklist`
- Manifest:
  - `widgets` → tech-widgetkit pp.1378-1387 and p.1391
  - `timelineprovider` + p.1396
  - `interactive-widgets` pp.1384-1385 → pp.1382-1385 and p.1406
- The checklists leave out checks that rest only on what a sample happens to do, such as re-reading the count on a scene-phase change, or `.containerBackground` on every widget.
- The Focus `**Run:**` item points at the interruption-level table. Which levels break through comes only from an image (tech-notifications p.1235), and an image cannot carry a rule.
- Open: dynamic configuration, `WidgetBundle`, `Toggle(intent:)`, spellings of the interruption levels, APNS setup, calendar and location triggers; six suspected book errors. See backlog.

## [2026-11-30] compile | tech-device
- Wrote 11 pages:
  - topics: `low-power-mode`, `multiple-windows`, `privacy-principles`, `safari-view-controller`
  - api pages: `processinfo`, `multiple-windows-uikit`, `multiple-windows-swiftui`, `keychain`, `lacontext`, `sfsafariviewcontroller` (146)
  - checklist: `privacy-and-security-checklist`
- No manifest changes. The checklist's required link to `safari-view-controller` shares no chapter with its sources and is uncited navigation.
- `sfsafariviewcontroller` prints some samples as prose plus a link to the raw page, to stay under 150 lines.
- Open: `pauseNetworkCalls()`, window presentation styles, HealthKit helpers, the ATT request, keychain read, update and delete, `LAContext` gaps; eight suspected book errors. `sfsafariviewcontroller` is a split candidate. See backlog.

## [2026-11-30] compile | tech-media
- Wrote 8 pages. Topics: `live-photos`, `maps` (146), `pencilkit`. Api pages: `phlivephotoview` (146), `mklocalsearch`, `lookaroundpreview`, `pkcanvasview` (138), `apple-pencil-interactions`.
- Manifest: `pencilkit` pp.1249-1252 → pp.1248-1253.
- The orchestrator moved the framework-neutral code on `live-photos` under Implementation, without a framework heading.
- Open: the LIVE badge, creating Live Photos, `.applePark`, location permission, Pencil hover, the tool picker; ten suspected book errors. `maps`, `phlivephotoview` and `pkcanvasview` are near the limit. See backlog.

## [2026-11-30] compile | tech-ml
- Wrote 9 pages:
  - topics: `machine-learning-frameworks`, `visionkit`
  - api pages: `vnimagerequesthandler`, `nllanguagerecognizer`, `sfspeechrecognizer`, `snclassifysoundrequest`, `datascannerviewcontroller`, `imageanalysisinteraction`, `vndocumentcameraviewcontroller`
- Manifest:
  - `machine-learning-frameworks` + p.1176, p.1179, p.1188, with the summary sharpened to "mostly on the device"
  - `visionkit` + pp.1362-1363, p.1370
  - `datascannerviewcontroller` + tech-visionkit pp.1376-1377
- The tech-machine-learning card's note about saliency cites p.1170, but the Vision list is on p.1169. Listed for 6.1.
- Open: Core ML code, Vision request types, bridging VisionKit to SwiftUI, Speech permission, `SNAudioStreamAnalyzer`; seven suspected book errors. See backlog.

## [2026-11-30] compile | tooling-journal
- Wrote 11 pages:
  - hub: `developer-tooling`
  - tools: `launch-arguments`, `environment-variables`, `simctl`, `vmmap`, `plutil`, `xcode-schemes`, `development-assets`
  - api page: `info-plist-keys`
  - topics: `focus-for-side-projects`, `book-scope`
- Manifest: `environment-variables` journal-environment pp.1427-1430 → pp.1422-1430.
- Commands appear as printed. The book's contradictions go under Tips, since the tool template has no Gotchas.
- `book-scope` checks its aliases against the whole book. Its sentence on the edition (May 2025) is uncited, because the book never prints it.
- Open: the `simctl` version and outputs, `plutil -r` and `-insert`, memgraph export, valueless launch arguments, iOS versions of the plist keys; four suspected book errors. `book-scope` could cite the chapter closers (6.1 list). See backlog.

## [2026-11-30] design | Phase 5.2: second pilot and rules added during the fan-out
- The second pilot was the first design cluster (`design-process`) and the first tooling cluster (`tooling-journal`). Their pages held, and the friction their writers reported became rules:
  - `AGENTS.md`, Writing a page: keep the book's strength of claim, and write a worked-example choice as one. A figure never carries a Rule alone. A rule shared by two pages lives on the page that owns it. A contradiction about, or a second spelling of, an owned API may cite another chapter. Product names in prose are spelled the usual way.
  - `AGENTS.md`, Code: a syntax slip is kept or cut and then flagged, never repaired. Commands, plists and JSON follow the Swift rules with their own `Adapted` comment. Tool pages may use Usage tables.
  - `AGENTS.md`, What the book leaves out: grep the whole book before a `**Not in the book:**` bullet. On pages without code, flag only gaps that a rule depends on. Code that belongs to neither framework goes without `###` headings.
- Templates: `topic` covers design and UX pages under How it works, Examples and How to test. `tool` puts contradictions in Tips. `api` takes neutral code directly under Example. `checklist` gains `**Mockup:**` items, which the design checklists introduced; `AGENTS.md` names the new kind too.
- Lint: items under How to test and Examples, and table rows under Examples, need a citation, and one test was added. A line that only navigates is a paragraph, not a list item.
- Alias `Rule of 3` moved from `flow-sketching` to `onboarding`.

## [2026-11-30] compile | Phase 5.2: fan-out finished
- 49 writer agents in three stages:
  - A: Opus wrote the topics.
  - B: Sonnet wrote each cluster's api and tool pages after its topics, so they show the next form of a sample.
  - C: Opus wrote the playbooks, checklists and hubs last, so they link the pages that carry each gap.
- Writers kept notes files in `meta/work/compile/` (gitignored); one agent merged them into the per-cluster entries above and into `backlog.md`.
- Central edits by the orchestrator:
  - Platforms, frameworks and domains: `spring-loading` → `[iphone, ipad]` (design-bars p.486; the demo on tech-drag-and-drop p.1135 runs on an iPhone); `safe-area` → `[swiftui, uikit]`; `subscription-management` → `[]`; `dynamic-type-testing` joins `tooling`.
  - Sources and rules: `color-contrast` takes the 4.5:1 rule (tech-dark-mode p.1109), and `semantic-colors` links to it. `cloudkit` cites tech-cksyncengine p.1078 for CKSyncEngine on iOS 17+. `switch-control` gets a How to test from a11y-voice-control p.111. `make-a-custom-control-accessible` names the activate-gesture contradiction (a11y-actions p.85).
  - Samples: `uiapplicationshortcutitem` drops its copy of the delegate-adaptor sample and links `scene-entry-points`. `live-photos` moves its framework-neutral code under Implementation.
  - Text fixes: the `a11y-voice-control` digest names the Big Three correctly, and the `ux-localization` card no longer calls "160,934 km" an error.
- Judgment call: the Arabic result on ux-localization p.786 reads as 16.093 km with the digits reversed, probably by right-to-left extraction. `measurement` now says so, and `extract.py` is in the backlog.
- Kept: the `.backgroundStyle` doubt on `materials-and-vibrancy`. It is a doubt that only a compiler can settle, which `AGENTS.md` allows; it is listed under Suspected book errors.
- Result: 295 of 295 pages are `draft`; `lint --complete` reports 0 errors and 0 warnings, `manifest.py check` is clean, and 107 tests pass. Nine pages sit at 145–150 lines (split candidates).
- Open: 31 cross-page changes and 42 rule-friction items for 6.1. Among them are markers for "consider"-strength checklist items and route tags other than the framework in playbook steps. See `backlog.md`.

## [2026-12-01] integrate | Phase 6.1
- Terminology, in prose only (code, inline code and link targets untouched), on 15 pages: Universal Links, Home Screen, Simulator, sign-up, Auto Layout for the printed "AutoLayout", UIKit Dynamics for "UIKitDynamics" (the alias keeps the printed form). 37 Related entries now use their target's title as link text.
- Overlaps: no page was merged. Where two pages stated the same rule from the same book page, the page that owns the alias or prints the code kept it, and the other got a cited line and a link (26 pages).
- Cross-chapter contradictions: each has one owning page, with both versions and their pages; other pages link there. New this pass: Magic Tap and the activate gesture (`magic-tap`, `uiaccessibilityaction`), the segmented control in the title view (`navigation-bars`), the Handoff root-controller cast (`handoff`), and `.combine` against `.contain` for rotors (`accessibilityelement-children`, linked from `accessibilityrotor`). `overview.md` lists all 13 cross-chapter disagreements.
- Manifest, before the pages: aliases `accessibilityHidden` (`voiceover-reading-order`), UIKit Dynamics (`playfulness`), large title (`navigation-bars`), `colorSchemeContrast` (`semantic-colors`). Sources added: a chapter closer and a TL;DR page for `book-scope`, design-color p.537 for `design-review-checklist`, an empty-state range for `design-robustness-checklist`, tech-safari p.1290 for `privacy-and-security-checklist`, tech-notifications p.1222 for `surface-app-content`, ux-state-restoration p.742 for `handoff`, a11y-voiceover p.36 for `magic-tap`. Ranges narrowed on `reducing-modality-on-ipad` and `deferred-login`.
- Related links go both ways: 1,547 → 1,948 links; one-way pairs 411 → 22, all of them to or from a hub (hubs list every page under Pages and are exempt). Back-links to topic, api and tool pages carry a descriptor of the linking page; back-links to playbooks and checklists share one line per page ("Playbooks that use this page: …"). On `uidraginteraction` and `cloudkit-sharing`, at 150 lines, the back-link joins an existing entry.
- Hubs: the accessibility hub links the technologies and iPad hubs, its Start here routes the Dynamic Type checklist, and every playbook and checklist is now routed from a hub. `book-scope` links the iPad hub.
- `overview.md` written: how to find a page, the six domains with their hubs, the page types, all 18 playbooks and 14 checklists by task, eight threads across the books, page conventions, and the cross-chapter contradictions with citations. It links no file that the skill bundle leaves out.
- Backlog: the 31 cross-page changes are done but seven, which were settled without a change and are listed with reasons. Each of the 42 rule-friction items has a status: settled, accepted, or open with an owner (6.3, tooling, or one template revision after 6.2). Suspected book errors and split candidates are updated.
- Judgment calls: string-literal typos follow the existing Code rule (corrected only when the card's Notes list them); `cloudkit-subscriptions` stays `[uikit]`; `overview.md` gives the edition, not an iOS version, because the book prints none.
- Helper scripts are in `meta/work/integrate/` (gitignored). Result: `manifest.py check` and `lint --complete` report 0 errors and 0 warnings; 107 tests pass.
- Open: the template revision and lint items listed in `backlog.md`, and a semantic re-check of the duplicate-to-pointer edits in 6.2.

## [2026-12-01] verify | Phase 6.2: faithfulness check
- Tooling: `tools/faithfulness.py` (`prep`, `check`, `merge`, `codediff`, `digest-prep`) with `tests/test_faithfulness.py` (13 tests, 120 in all); rubric `meta/templates/faithfulness.md`; `AGENTS.md` gained the layout rows, the "Check faithfulness" operation and the commands. `prep` cuts each cluster's cited raw pages into excerpts, collects the source cards' Notes and lists the code lines that the cited pages do not print (whitespace ignored).
- Method: 37 fresh Sonnet checkers, one per manifest cluster, each reading its pages in full against the cited pages, plus one for the digests' 56 high-risk version-sensitive claims. Reports are `meta/verify/reports/<cluster>.yaml`; `meta/verify/report.md` is generated. Nothing in `wiki/`, `raw/` or the manifest was edited.
- Calibration before the fan-out: the pilot (`a11y-rotor-actions`) came back valid and specific, and three findings I re-checked against the raw pages held. Its six rubric gaps (derived facts, dropped declarations, a rule backed by text plus a figure detail, footnote pages, severity of `strength`, unit of `claims`) went into the rubric. Then a canary: nine errors planted in copies of the two pages the pilot called clean (a flipped return value, an invented modifier, swapped colors in a snippet, an invented rule, a wrong citation, a wrong scroll description, "declines" for "ends", "all return a Bool" in a summary, "use X instead" for "X may be better"). A fresh checker found 8 of 9, each with the right kind and place (five high, two medium, one low); the miss was the hardened "may be" wording. Five medium findings from the real run, re-checked against the raw chapters, held (the delay sample, `.onOpenURL`, the security-scoped release, `willPresent` never tied to the foreground, notification scheduling).
- Result: 295 of 295 pages read; clean 45, minor 250, major 0. 512 findings: **0 high, 29 medium, 483 low**; 10,227 claims traced, 511 snippets compared. By kind: strength 213, unsupported 96, gap-claim 47, citation 42, code-differs 36, summary 29, other 15, api-name 14, omitted-rule 9, pointer 8, contradicted 3.
- What they say: no checker found a snippet that changes the book's behavior (36 low `code-differs`), and contradictions are rare (3 of 512, one medium). API names slipped 14 times (2 medium, 12 low). The bulk of the defects are dropped hedges ("can", "consider", "probably" written as imperatives, 213), rules that rest on a figure alone, a citation one page off, summaries that promise more than the page, and unmarked code cuts (a dropped property, guard or print). The 29 mediums: 4 `**Not in the book:**` bullets that another chapter contradicts (`.onOpenURL` on p.1050 for `url-scheme-handling`, the GCD delay sample on pp.842-843 for `context-menu-previews`, the security-scoped release on ux-handoff for `airdrop`, notification scheduling for `subscription-management`); 10 unsupported claims (for example `willPresent` described as the foreground hook, a Control Center gesture, "both required", a flow-chart-only step); 4 summaries that promise more (`lacontext`, `xcode-schemes`, `uimenu`, `scrolling-performance`); 3 citations on the wrong page; 3 hardened hedges; 2 API names (`loadTransferable(type:completion)`, `onOpenURL` cited to chapters that print no SwiftUI route); 2 pointers (`cksyncengine` and `cksyncengine-sync-layer` send the reader to each other for the p.1085 apply loop, which neither prints; `app-shortcuts` points to `interactive-widgets` for a listing that page lacks); and 1 contradiction (`uiviewcontrollertransitioncoordinator`: where a dimming view lives).
- Digest claims: of 56, 43 are `ok`, 6 `partial` (tech-siri-shortcuts #2 and #5, tech-spotlight #1, tech-widgetkit #2, design-navigation #1, ux-quick-look #1), 7 name the wrong pages (a11y-swiftui #1, design-bars #1 and #3, design-devices #1, tech-scenes #1, ux-context-menus #1, ux-search #1), none `wrong`. Phase 7 should fix those before it reads them.
- The reports quote at most one sentence of the book; a scan for runs of 20 or more copied words found two single sentences.
- Not covered: the checkers read the image transcriptions, not the images, so the 293 unverified screenshots are still unverified (`backlog.md`). A checker's silence is not proof: a canary miss rate of one in nine means some subtle strength drift remains.
- Open: Phase 6.3 decides all 512 findings (`meta/verify/report.md`); every cluster report's `notes` holds the checker's judgment calls. Then 6.4.

## [2026-12-01] verify | Phase 6.3: adjudication
- Decided all 525 findings (512 page findings, 13 digest claims): 518 fixed, 7 rejected, none open. All 29 medium findings fixed. I took the pilot cluster (a11y-foundations, 13 fixed) and the digest claims (10 fixed, 3 rejected). Ten Opus agents took the other 36 clusters in related groups, using the rubric `meta/templates/adjudication.md`.
- Files: `meta/verify/decisions/<cluster>.yaml` (38), the regenerated `meta/verify/report.md`, 254 wiki pages, `meta/manifest.yaml` (63 summaries, 16 `sources` widened), 9 digests, the Notes of `sources/tech-visionkit.md`.
- Tooling: `faithfulness.py check --decided` and the decisions in `merge`. `digest-prep` printed a digest's `[first, last]` range as two pages, which caused 4 of the 7 wrong-page verdicts; fixed. 5 new tests, 125 pass.
- Rules (AGENTS.md, templates): the `**Consider:**` checklist marker (81 items on 14 checklists; How to use says a miss is a suggestion). Also settled: a figure the text adopts as procedure, the Notes correction rule, shorthand against a second spelling, gaps outside a playbook's sources, raw anchors where no page cites the chapter that fills a gap, Related entries, hedges in Done when bullets, and grounding iOS 18 in iOS 18.2 (a11y-settings p.348).
- Handoffs: the agents proposed 11 changes to pages outside their groups; I applied 9. Its owner had already fixed the make-a-list-cell-accessible step. I declined the `**Consider:**` for the cover-flow item of accessibility-audit-checklist: the caption on p.190 says "ensure", so the item stays a check, as its owner decided. I also cut the copy-review-checklist item on plurals in other languages, which p.550 does not support (the question stays in backlog). I marked the blurred-screen item of privacy-and-security-checklist `**Consider:**`, turned the uncited Inspector line on dynamic-type-testing into navigation, and named the array call in a cssearchableindex gap.
- Judgment calls: I upheld all seven rejections after reading the book. accessibility-audit-checklist-3: the p.190 caption is printed text. app-website-1: "Just in case" on p.1007 is an aside. playfulness-2: product-name clause. pencilkit-1: a prose plural. design-bars#1 and #3, ux-search#1: the digest claims hold on the expanded range.
- Backlog: four suspected book errors (tech-app-clips p.1025, tech-cksyncengine p.1087, tech-pencilkit p.1255, tech-url-schemes p.1416) and two open questions (image adjusting scope, when `willPresent` runs). Rule friction from 6.3 added. The 6.2 section is rewritten as the outcome.
- Gate: `check --decided` 0 of 525 open; `lint --complete` 0 errors, 0 warnings; `manifest.py check` and `ingest.py check` 0 errors (69 existing digest-size warnings).
- Open: the template revision (a `design` operation over the "Open, template revision" items), then 6.4.

## [2026-12-01] verify | Phase 6.4: coverage check
- Tooling: `tools/coverage.py` (`units`, `batches`, `prep`, `check [--resolved]`, `merge`) with `tests/test_coverage.py` (14 tests, 139 in all); rubric `meta/templates/coverage.md`; `AGENTS.md` gained the layout rows, the "Check coverage" operation and the commands. A unit is a takeaway (or, for the 33 chapters without that section, a main point of the source card) or a Tips subsection (a content section where a chapter has no Tips). `prep` writes each unit's raw text, the wiki items whose citations touch its pages and the API-like names that no page mentions. `check` proves every evidence quote is on the page it names, so a checker cannot invent a "covered".
- Method: 910 units in 23 batches. 22 Sonnet checkers, one per batch, each wrote `meta/verify/coverage/<batch>.yaml` (a verdict per unit, quoted evidence, a gap for each piece of guidance no page carries). Calibration first: a pilot batch (a11y-06: 13 covered, 0 gaps), then three canaries, where I deleted 5 facts from wiki copies and the checkers found all 5.
- A tool bug the checkers found: `raw/toc.yaml` lists not every `###` heading of the Tips sections, so 30 subsections (12 chapters) were no units and no checker had seen them. Fixed in `chapter_units`: each such heading is a unit numbered after the listed ones (27 units, the TL;DR headings excluded), without a change to any batch. Six supplement checkers judged the 27 new units: all covered. Whether the TOC should list them is left open (`backlog.md`).
- Result: covered 889, partial 5, missing 2, no-rule 14. 7 gaps, **0 `rule`, 7 `detail`**, all fixed: a11y-basics p.21 (the four areas, on `accessibility-mindset`, whose `sources` gained that boundary page), a11y-dynamic-type p.210 (`dynamic-type`), ux-sf-symbols p.968 (`sf-symbols`, `sources` widened), tech-low-power p.1147 (the LLDB command, on `processinfo`), tech-machine-learning p.1183 (the label helper, on `snclassifysoundrequest`), ux-keyboards pp.887-888 (the shortcut for each edit function, on `uikeycommand`) and ux-context-menus pp.846-847 (why the dividers, on `context-menus`). The last two came from the audit below.
- Audit of the checkers: I re-read 5 long `covered` units against their evidence (all held). Then three Opus agents re-judged 24 long units (about 200 pieces) blind, and looked for what was missing: 3 pieces in 2 units, all `detail`, none softened or reversed. So the checkers are right at rule level on that sample and a little generous on detail.
- Rubric and docs: `meta/templates/coverage.md` took six clarifications from the checkers' notes (quote length, quotes across two cells, list items under a cited lead-in, takeaways checked against the chapter only, takeaways that point at another chapter, hint names that are not APIs). `wiki/book-scope.md` lost a typo (a missing verb).
- Left in `backlog.md` ("Coverage check (6.4)"): about 20 details no rule depends on, three questions for a faithfulness pass (`keychain` line 22, takeaway 5 of design-playfulness, `environment-variables` line 89), and the cap of three evidence quotes.
- Gate: `check --resolved` 23 of 23 reports ok, 0 gaps open (7 warnings, all quotes from an item whose citation sits in a lead-in or on another chapter's page); `lint --complete` 0 errors, 0 warnings; `manifest.py check` 0 errors; `ingest.py check` 0 errors; `faithfulness.py check --decided` 0 of 525 open; 139 tests pass.
- Open: the template revision from 6.3 (a `design` operation), then Phase 7.

## [2026-12-01] design | Phase 7: line limit and `## Since the book`
- Checkers were deleting blank lines and moving bullets out to make room for `## Since the book` on pages near 150 lines. Rule changed so a currency check never pushes book content off a page: the 150 lines leave out `## Since the book` and the `currency_checked` line, and the section has its own limit of 20 lines.
- Files: `tools/wiki.py` (`MAX_SINCE_LINES`), two tests in `tests/test_wiki.py`, `AGENTS.md` (Writing a page, lint table), `meta/templates/currency.md`. The pages that had been compacted (cloudkit-sharing, uidraginteraction and four others) were restored.

## [2026-12-01] currency | Phase 7
- Tooling: `tools/currency.py` (`apple`, `find`, `prep`, `check [--complete]`, `links`, `rollup`, `deprecations`, `status`, `merge`) with `tests/test_currency.py` (29 tests, 171 in all); rubric `meta/templates/currency.md`; shared, checked facts in `meta/verify/currency/facts.md`. The `deprecations` sweep compares every API name on a page with Apple's deprecation data and lists those no Since bullet names; it gained enum cases and properties, assignments (`preferredBarTintColor = …`) and selectors in prose and tables during the pass. `apple` cuts long pages short, so the rubric says to add `--full` before concluding a page is silent. `links` and `deprecations` now reject an unknown slug (several slugs passed as one argument used to give 0 results silently). `merge` now lists the backlog questions the pass answered, with the pages, and its links resolve from `meta/verify/`.
- Method: a pilot (`design-navigation`), then two waves of Opus checkers, one per cluster (18, then 17; wave 2 hit the usage limit and resumed from its transcripts). Each read `facts.md` first, looked up every claim and API with `currency.py apple`, and wrote `meta/verify/currency/<cluster>.yaml`. Lessons went into `facts.md` and the rubric between waves. A cleanup round passed findings between clusters checked at the same time (19 bullets on 12 pages). Stage 2 gave the 32 playbooks and checklists their currency from `rollup` and their own Since bullets.
- Verification of the bullets: 10 Sonnet batches checked all 827 Since bullets against the Apple pages they link: 675 ok, 152 partly, 0 wrong, 0 broken. Most `partly` were true claims whose proof sat on an unlinked page. Five Opus fixers (writer ≠ checker) fixed all 152 (links added, unsupported detail cut, labels corrected), rejected none and changed no page's currency. Claims of absence ("the HIG no longer frames iOS around clarity, deference and depth") are now stated as what the current page lists.
- Result: 0 unchecked, 86 current, 206 updated, 3 superseded (on-demand-resources and nsbundleresourcerequest, deprecated in iOS 27; first-run-experience by rollup, as it links on-demand-resources). 837 claim verdicts: 261 holds, 118 changed, 31 outdated, 342 not-on-page, 85 unverified (in `backlog.md`, "Unverified currency checks"). 400 question verdicts: 279 answered, 37 undocumented, 84 not-currency. 828 Since bullets, 404 beyond the listed claims and questions. Report: `meta/verify/currency.md`.
- Judgment calls: `**Apple docs:**` for a change nothing dates; beta deprecations as `**iOS 27.3 (beta):**` in their own bullet; HIG guidance older than the book that disagrees with it gets `**HIG:**` (the three Writing bullets labelled `HIG, 2023-02` were relabelled, as that date is only the page's creation); the hardware label takes a year only if a linked page states it. Show Borders is iOS 26.1 in UIKit (`AccessibilitySettings.showBordersEnabled`); SwiftUI's `accessibilityShowBorders` is back-deployed to iOS 14. Control Center editing inside Control Center is iOS 18, per the iOS 18 edition of the iPhone User Guide.
- Backlog: about 14 suspected book errors found by the checkers (UIPasteButton, `printerID`, `present(animated:)` on iPad, search tokens, `willPresent` and others); answered questions stay in the backlog as written, with their answers listed in `meta/verify/currency.md`.
- Limits: support.apple.com rate-limited the checkers (HTTP 429) for long stretches; a few claims that rest only on support pages stay unverified. A checker's `ok` was not re-audited blind.
- Gate: `currency.py check --complete` 0 errors on 295 pages; `links` 2378 links (1158 distinct), 0 not resolving; `deprecations` 0 unnamed; `rollup` matches; `lint --complete` 0 errors, 0 warnings; `manifest.py check` 0 errors; 171 tests pass.
- Open: Phase 8, the skill.

## [2026-12-01] skill | Phase 8.1: SKILL.md
- Wrote `skill/SKILL.md` with the skill-creator skill: the description (trigger list across the four books and iPad; not for Swift language, build errors, crashes, concurrency or other platforms), lookup in three reads, search recipes over `title` and `aliases`, the six hubs, a task table of 31 tasks → build and review pages, how to read a page, and how to apply it (currency, deployment target, code, reviews, answers, read-only). Paths point into `references/`, the bundle layout of 8.2.
- Judgment calls: the source lives in `skill/` and `build_skill.py` copies it to the bundle's root (`AGENTS.md` layout and `plan.md` 8.2 updated). No alias table: one `rg -i '^(title|aliases):.*<word>'` prints each hit's alias list, so the agent picks the owner from the output; the Phase 4 backlog item is settled. The search recipes are bullets, not a table, because `\|` in a table cell would break the regex for an agent that copies it.
- Found while testing the recipes: a phrase can miss (`voiceover rotor` matches no alias), so the skill says to search one word, and to try other spellings (`CoreData`, `Core Data`).
- Smoke test, two rounds of three Sonnet runs against a temporary bundle (symlinks into the repo, `/tmp/bic-skill`): round 1 found the right page by read 4 or 5 but read on (15 to 22 tool calls, about 88k tokens, raw chapters re-read). Fixes: a stop rule, a `paywall-timing` row, the notification-permission route, the spelling tip and the citation form. Round 2: 7, 8 and 14 reads, 80k to 86k tokens, 72 to 86 s. Six answers, 132 citations, all inside their chapters; one malformed locator in round 1, none in round 2. Each answer kept its own knowledge under "Outside the wiki (unverified)" and passed on the currency notes.
- `overview.md` still said no page had been currency-checked; it now gives the Phase 7 result and what each `currency` value means. It ships in the skill.
- Backlog ("From the skill smoke test (8.1)"): SwiftData is absent from the book and missing from `book-scope`; the SwiftUI adjustable route sits only in `## Since the book` of the custom-control playbook; no alias leads a rating, stepper or slider search to that playbook.
- Open: 8.2 `tools/build_skill.py`, then 8.3.
- Trimmed after review: the skill holds only what an agent needs to find and apply a page. Cut the author, edition and page counts, the currency-check date, the hubs' book parts, the `overview.md` and source-card pointers, and the reasons behind rules; kept the routing, the search recipes and the rules for applying pages. 140 → 131 lines, 12.0 → 9.1 KB (1,874 → 1,370 words); the description lost the author and the page count (981 → 908 characters) but keeps the book's title, since a user may ask for the book by name. Not rerun against the smoke tasks: routing and recipes are unchanged.
- Second trim: answers from the skill carry no book page citations. The `[@…]` markers stay on the pages as internal sourcing for verification and evals; SKILL.md tells the agent to skip them, to leave them out of answers and code, and to drop the `// Adapted from …` line from snippets. Cut the citation-format rules and the citing example; a raw-only search hit is answered from the passage, without an anchor. Kept: marking unverified gap-filling, passing on hedges and currency notes. 131 → 130 lines, 9.1 → 8.8 KB. `plan.md` 8.1, 8.3 "Done when" and 9.2 now measure the pages a run read instead of citation validity; `AGENTS.md` (Query) says the skill's answers follow SKILL.md.

## [2026-12-01] skill | Phase 8.2: tools/build_skill.py
- Wrote `tools/build_skill.py` and `tests/test_build_skill.py` (18 tests, 189 in all). `uv run tools/build_skill.py` builds `dist/best-in-class-ios/`: `SKILL.md` at the root, `references/{index.md, overview.md, wiki/, sources/, raw/chapters/}`; 511 files, 4.8 MB. `--no-raw` leaves the book's text out (404 files, 2.9 MB), the variant that Decision 2 allows to share.
- Judgment calls: `references/` mirrors the repo layout, so no link needs a new path; the script only unlinks (links to `log.md`, `backlog.md`, `meta/`, and `raw/` under `--no-raw` become text, 1,134 under `--no-raw`, none otherwise because the repo-only passages are cut first), and turns the 485 images into `*[Image: alt]*`. Cut repo-only passages: the digest link on each card, the "Maintain the wiki" section of `overview.md`, the generator sentence in `index.md`, and under `--no-raw` the card's "Raw text" line. A link to a file the repository does not have is an error, not an unlink. Code fences and inline code are never rewritten.
- The finished bundle is checked on its own: SKILL.md frontmatter (name, description ≤ 1,024 characters), every `references/…` path and page that SKILL.md names (including the Hubs and Tasks tables, which checks the routing), every link, image and anchor. The bundle is built beside the target and swapped in only when clean, so a failed build leaves the installed one alone.
- Gate: build 0 errors, 0 warnings, both variants; the `rg` recipes of SKILL.md work from the bundle; 189 tests pass.
- Open: 8.3, install into `~/.claude/skills/` and test from another project.

## [2026-12-01] skill | Phase 8.3: install and test from another project
- Rebuilt `dist/best-in-class-ios/` (0 errors, 0 warnings) and linked it: `~/.claude/skills/best-in-class-ios -> <repo>/dist/best-in-class-ios`. A rebuild swaps the bundle atomically, so the link stays valid.
- Test: `claude -p --model sonnet` in `/tmp/ios-skill-test` (no repo files), the question "I'm building a SwiftUI paywall. Where should it sit in onboarding, and what should I watch for?". The skill loaded on its own from the description. Read log of the second run: `SKILL.md` → `paywall-timing.md` (the answering page, read 1) → `add-a-paywall.md` → `paywall-checklist.md` → `first-run-experience.md` → `paywall-design.md`; 8 turns, 23 s, $0.19, no raw chapter. The answer gives the book's rule (last onboarding step when a subscription is required, none when there is a free tier), the trial-timeline, eligibility and skip-button pitfalls, the iOS 17 `SubscriptionStoreView` note from `## Since the book`, and a "what the wiki doesn't cover" list. It carries no book citations.
- First run, without read access to the skill directory (headless mode asks before reading outside the project): the skill triggered and the agent chose the right three pages, but the reads were denied, so it answered from general knowledge and said so. In an interactive session the user approves the reads once. `--add-dir ~/.claude/skills/best-in-class-ios --allowedTools Read Grep Glob` is what a headless run, and the Phase 9 eval runs, need.
- Not checked: the other skill directories are symlinks into `~/.agents/skills`; this one links straight to `dist/`.
- Done: Phase 8. Next: Phase 9.1, the eval set.

## [2026-12-01] eval | Phase 9.1: eval set
- Wrote the eval tooling: `tools/evals.py` (`check`, `check --reviewed`, `stats`, `prep`, `targets`, `export`), the rubrics `meta/templates/eval-task.md` (authoring) and `meta/templates/eval-verification.md` (checking), and `tests/test_evals.py` (21 tests). `AGENTS.md` gains the `meta/evals/` layout row and "Evaluate the skill".
- Tasks: one Opus author per book, reading only the raw chapters, the cards' summaries and section maps, and `facts.md` (for `since_book`). They never read the wiki, manifest, digests or backlog. 50 tasks in `meta/evals/tasks/`: a11y 12, design 9, ux 12, tech 11, journal 3, plus 3 cross-book tasks I wrote. They span 57 chapters, and no chapter has two tasks. There are 291 key points, 68% marked distinctive, every task at least half. Also 9 `avoid` items, 11 gaps and 11 `since_book` points. 14 tasks hand over code in `meta/evals/files/`.
- Triggers: `meta/evals/triggers.json`, 20 prompts, 10 that should load the skill and 10 that should not (a Swift build error, concurrency, Compose, a web audit, CI, App Review, macOS).
- Verification: a fresh Opus checker per file, judging against the book only. Key points: 238 supported, 42 partial, 11 not distinctive, none unsupported or wrong-page. Avoid items: 9 supported. Gaps: 11 confirmed. Prompts: 49 ok, 1 leak (`a11y-banking-switch-control` asked "do we need to detect anything at runtime?").
- Resolutions: 53 fixed, 1 rejected. Most fixes restore the book's hedges ("suggests", "the author prefers"), drop a detail the cited pages do not give (`.isHeader`, ImageIO, "sessions", "batches"), or mark a point not distinctive. The rejected finding: `design-workout-feedback` point 5 stays distinctive, since keeping one haptic for a moment worth reinforcing goes beyond the prompt's "buzzes constantly". `check --reviewed` reports 0 errors.
- Judgment calls:
  - My first cross tasks reused chapters the book authors had covered, so I rewrote them on unused chapters.
  - I checked the `since_book` points against `facts.md` myself, since the checkers skip them. The broad App Intents point on `tech-hydration-intent` could not be graded, and its prompt's Spotlight request is already answered by the book's App Shortcuts, so I dropped it.
  - `targets.yaml` is mechanical: non-hub pages whose manifest `sources` overlap a point's citation. Topic, api and tool pages are listed first, playbooks and checklists separately.
  - Book slips the checkers met (`.systemLabel` on tech-dark-mode p.1107, `init(for:) where Value == Bool` on a11y-focus p.135, the two LAContext policies on tech-security p.1269, and the toolbar remedy on design-bars p.485 against p.488) are already in `backlog.md`, so nothing new was added there.
- Gate: `evals.py check --reviewed` 0 errors, 0 warnings. `targets` covers 50 tasks; `export` writes `meta/evals/evals.json` (50 evals, 322 expectations). 210 tests pass. `wiki.py lint` reports 0 errors, 0 warnings.
- Open: 9.2, the runs (with the skill, raw chapters with grep, no skill). Headless runs need `--add-dir` and `--allowedTools Read Grep Glob` (see 8.3).

## [2026-12-02] eval | Phase 9.2: runs, iteration 1
- Wrote `tools/eval_runs.py` (run, nav, grade-prep/check/merge, trace-prep/check/merge, triggers, report) and `tests/test_eval_runs.py`, with the rubrics `meta/templates/eval-grading.md` and `meta/templates/eval-trace.md`. `AGENTS.md` lists the tool, its tests and the new `meta/evals/` directories.
- Runs: 50 tasks × 3 configs × 2 models (Sonnet 5.5, Opus 5.5), one run each, 300 runs, 0 errors. Headless `claude -p` in a sandbox per run. `--isolated` gives each run project settings only, so the user's CLAUDE.md and other skills stay out, and installs the skill as a project skill. with_skill: Read, Grep, Glob, Skill on the bundle. raw_grep: Read, Grep, Glob on a copy of the 107 raw chapters, no skill. no_skill: Read, Grep, Glob only. Transcripts live in `meta/evals/runs/iteration-1/` (gitignored).
- Triggers: the 20 queries of `triggers.json`, 3 runs each, in the real user environment (about 40 other skills installed). Sonnet 19/20, Opus 18/20. False positives: CloudKit unit tests with XCTest (both models), App Review 5.1.1 purpose string (Opus).
- Fixes along the way:
  - Opus hit the 5-hour usage limit mid-run. A run that ends in an error result is no longer counted as finished, and a trigger run that errors raises instead of counting as "not triggered". The rate-limited runs were redone, and Opus triggers were remeasured (a first 20/20 was discarded).
  - Navigation no longer counts reads of the task's own input files (`files/`).
- Judgment calls:
  - The nav metric counts Skill, Read, Grep and Glob calls; the Skill call is read 1.
  - Targets are the topic, api and tool pages whose sources overlap a key point (`targets.yaml`). Playbooks and checklists count as synthesis, not as targets, even where they answered the task. The definition stays fixed for comparison across iterations.
  - One run per cell, so a 0.01–0.03 difference in mean points is within noise.

## [2026-12-02] eval | Phase 9.3: grading and claim tracing, iteration 1
- Grading: 10 blind batches (5 tasks × 6 answers each, labels shuffled, `key.json` kept from graders), one Opus grader each, rubric `eval-grading.md`. Graders saw only the task, its key points and the cited raw pages. The b01 pilot tuned the rubric (parentheses are optional, the action alone in a two-part point is partial, deferred suggestions are partial), and b01 was rescored. `grade-check` reports 0 errors; `grade-merge` wrote `grading.json` for 300 runs.
- Supervisor correction in b05: the book prints `-NSDoubleLocalizedString` (ux-localization p.782, journal-environment pp.1423-1426), but Apple's argument is `-NSDoubleLocalizedStrings`. Two answers that printed Apple's spelling were moved from partial to pass, and their "errors" were removed. The slip goes to `backlog.md`.
- Tracing: 20 Sonnet batches of 10 runs (with_skill and raw_grep), rubric `eval-trace.md`. Each claim is traced, untraced or labelled against the files the run read and the search results it saw. The pilot showed that raw_grep runs take their guidance from Grep output, so packets now carry each run's search results (as `grep:N`, cut at 6,000 characters; several tracers checked the cut part in the transcript). `trace-check` reports 0 errors; `trace-merge` wrote `trace.json` for 200 runs.
- Results (`meta/evals/results/iteration-1.md`):

  | | Sonnet with_skill | Sonnet raw_grep | Sonnet no_skill | Opus with_skill | Opus raw_grep | Opus no_skill |
  |---|---|---|---|---|---|---|
  | Points | 0.89 | 0.86 | 0.62 | 0.92 | 0.93 | 0.68 |
  | Traced share | 75% | 56% | – | 76% | 58% | – |
  | Since-book mentioned | 100% | 36% | 55% | 100% | 36% | 55% |
  | Errors per answer | 0.04 | 0.06 | 0.32 | 0.08 | 0.06 | 0.12 |
  | Target page in ≤3 reads | 52% | | | 70% | | |
  | Mean tokens | 70k | 36k | 12k | 85k | 50k | 17k |

- Targets:
  - Target page in ≤3 reads: FAIL for both models.
  - with_skill beats both baselines on points: PASS for Sonnet, FAIL for Opus (0.92 vs 0.93, within noise).
  - Trigger accuracy ≥95%: PASS for Sonnet (95%), FAIL for Opus (90%).
- Main navigation cause: about 40% of with_skill runs open a playbook or checklist first, as SKILL.md's task table routes them. Sonnet did not load the skill in 3 tasks (running-app scope, memory from the terminal, a simulator QA script).
- Limits:
  - Blinding is partial, since some with_skill answers mention "the wiki".
  - Tracer verdicts on cut search results rest partly on the transcript.
- Next: the Fable failure analysis, written to `meta/evals/results/iteration-1-analysis.md`.

## [2026-12-02] eval | Phase 9.4: wiki fixes from the iteration-1 analysis

- Manifest (C1-C4): `accessibility-audit-checklist` gets `a11y-swiftui pp.329-342`, links to `accessibilityrepresentation`, `zoom-support`, `custom-tab-bar-accessibility`, and the alias "SwiftUI accessibility review"; `accessibilityfocusstate` widens to `a11y-focus pp.128-131` and links `actions-on-accessibility-focus`; the B5 and B8 links; aliases for `keep-or-cut` ("what ships in 1.0", "launch scope"), `vmmap` ("memory footprint", "memory from Terminal") and `status-bar` ("content under the status bar"), all unowned before.
- Pages with new content (B1-B4, B6): `accessibility-audit-checklist` (four SwiftUI items from a11y-swiftui pp.330-342: representation, tab bar trait, sort priority, zoom action), `accessibilityfocusstate` (one line and a link for the focus-action test, pp.130-131), `environment-variables` (launch arguments override a `UserDefaults` value for the current process and are removed when it ends, pp.1423), `vmmap` (clean, dirty and compressed memory and the page size moved to the top of Reading the result, no new claims), `lacontext` (the cover is a blur view; the sample's overlay fills a `Rectangle` with `.thinMaterial`, pp.1270-1273).
- Navigation only (B5, B7, B8): `color-hierarchy`, `dark-mode`, `color-contrast`, `low-power-mode`, `accessibility-scrolling`, `modality`, `sheets-and-detents`, `multiple-windows`, `feedback-and-reinforcement`, `haptics`, `local-notifications`, `localization-checklist`, `localize-an-app`, `tab-bars`, `toolbars`, `navigation-bars`, `ipad-readiness-checklist`. Alias-only frontmatter: `keep-or-cut`, `status-bar`.
- `launch-arguments`: a Tips bullet that the book prints `-NSDoubleLocalizedString` in the singular in both chapters and that the spelling is unverified (already under "Suspected book errors"). `testing-localization` does not print the name, so it gets no flag.
- Backlog: a "From the eval runs (9.3)" subsection under Open questions with the ten section-D items. They add 11 currency questions without a verdict, so `currency.py check` now reports 16 errors (5 from the 8.1 items were there before); the next currency pass answers them.
- Judgment calls: the four SwiftUI checklist items go into the existing groups, not a new SwiftUI group. The sort-priority item says "containers", not "combined element", because the book's example is a plain container. The B7 sentence is purely navigational ("Backing off when the device runs hot … is on ProcessInfo"), so it needs no citation.
- `build`, `lint` and `manifest.py check`: 0 errors, 0 warnings.

## [2026-12-02] eval | Phase 9.4: iteration 2 started, paused at the usage limit
- Applied the Fable analysis (`meta/evals/results/iteration-1-analysis.md`): SKILL.md fixes A1-A4 (routing to topic pages, task table with a "Rules and code" column, new description of 1,018 characters, two "Apply it" lines); wiki and manifest fixes are in the entry above. Rebuilt `dist/` (0 errors). Wiki lint 0 errors, 0 warnings.
- `tools/eval_runs.py`: new `carry` (reuse unchanged baseline runs; they are regraded blind) and `trace-prep --configs`; 2 new tests, 76 pass. Carried 200 raw_grep and no_skill runs from iteration 1 into iteration 2.
- The with_skill reruns hit the account's 5-hour limit: sonnet 14/50 and opus 10/50 finished; the rest ended in an error result, which `run` reruns automatically. The iteration-2 trigger runs started at the same time and need a rerun (`triggers` stops on a failed run).
- Resume: `run --model sonnet|opus --config with_skill --iteration 2 --isolated --jobs 4`; `triggers --model sonnet|opus --iteration 2`; `nav`; `grade-prep --iteration 2` and 10 blind Opus graders; `trace-prep --iteration 2 --configs with_skill` and 10 Sonnet tracers; `grade-merge`, `trace-merge`, `report --iteration 2`; then plan.md, the log and the commit.

## [2026-12-02] eval | Phase 9.4: iteration 2 results, Phase 9 done
- Iteration 2 reran with_skill for both models after the SKILL.md routing fixes and the wiki fixes from the iteration-1 analysis. The baselines (raw_grep, no_skill) were carried from iteration 1 with `carry` and regraded blind next to the new answers. Ten Opus graders and ten Sonnet tracers did the work; the trigger set was rerun three times per prompt for each model. Report: `meta/evals/results/iteration-2.md`.
- Targets, Sonnet then Opus:
  - Target page within 3 reads: 98% and 98% (iteration 1: 52% and 70%).
  - Points: with_skill 0.94 and 0.94; raw_grep 0.88 and 0.92; no_skill 0.64 and 0.70.
  - Triggers: 20/20 and 20/20 (iteration 1: 19/20 and 18/20).
  - All six target rows pass.
- How firm the score win is:
  - Grader noise, measured on the 200 carried baseline answers graded twice: 2–10% of point verdicts changed, and each config's mean moved by at most 0.02.
  - The report now shows paired per-task differences with a seeded bootstrap 95% interval.
  - With_skill beats no_skill clearly for both models (+0.30 and +0.24).
  - Sonnet beats raw_grep too: +0.058, CI +0.030 to +0.091, 21 wins and 4 losses.
  - **Opus beats raw_grep only narrowly:** +0.023, CI −0.005 to +0.053, 18 wins and 9 losses. Iteration 1 had −0.001. The target holds on the mean, but the margin is within noise. Opus already does well from the raw chapters with grep, so the wiki's advantage for Opus is cost and navigation more than correctness.
- Traced share of with_skill claims: Sonnet 82% (iteration 1: 75%), Opus 75% (76%). The tracers' untraced themes are mostly guidance the book does not have: CLDR plural categories, `UndoManager` observability, `sensoryFeedback` trigger rules, simctl shutdown and boot, SwiftData with CKSyncEngine, `SubscriptionStoreView`, the 44 pt hit target, and SwiftUI's `navigationBarDrawer`. The wiki cannot add these without a book page, so they stay out. Notes: `meta/work/eval-analysis/iteration-2/notes.md` (gitignored).
- Regressions to watch:
  - Gap honesty for with_skill fell: Sonnet 100% → 82% honest, Opus 82% → 64%. Opus's since_book mentions fell from 100% to 91%.
  - These rest on a handful of gap and since-book items per config, so they are noisy. A likely cause is the new SKILL.md stop rule ("answer from a topic, api or tool page"): runs read fewer pages and miss more `**Not in the book:**` bullets.
  - Listed in backlog.md as a follow-up for the next skill change.
- Supervisor corrections:
  - b05: removed an error whose stated reason was "no iOS 27 exists"; per facts.md, iOS 27 shipped in 2026.
  - b08: the grader left iOS 27 dates as non-errors, which is right.
- Tools: `eval_runs.py` gained `carry` and `trace-prep --configs`, and `report` now prints paired differences (`paired_difference`). 77 tests in `tests/test_eval_runs.py`. AGENTS.md "Evaluate the skill" now describes the run, grade, trace, report and analyze steps (steps 5–8).
- Caveat: SKILL.md's new task-table rows follow the eval topics. They are written as general features, but iteration 2 is not a held-out test of them. A future eval should add tasks the routing table was not tuned on.

## [2026-12-02] currency | iPhone Duo
- Read Apple's two primary sources: HIG "Designing for iPhone Duo" (new 2026-09-09) and "Preparing your app for iPhone Duo". Looked up every API named with `currency.py apple`; the Duo APIs are iOS 27.1, `presentationPlacement(_:)`, `preferredPlacement`, `topBarPinnedTrailing` and UIKit `visibilityPriority` iOS 27.0.
- Added `**iOS 27.1:**` bullets under `## Since the book` (no book content changed) on `size-classes` (2: compact outer / regular inner display, no idiom or orientation checks; `ArrangementView`, `UIArrangementViewController`), `toolbars` (2: vertical bars only for navigation containers' bars; symbol plus title, grouping, overflow, `axisBehavior`), `tab-bars` (vertical compression), `navigation-bars` (item order), `status-bar`, `sheets-and-detents`, `safe-area` (uneven safe area, background extension, fold layout), `custom-tab-bar-accessibility` (a hand-built bar gets no vertical placement), `text-direction-and-length` (vertical bars do not mirror). `choosing-a-bar`, `target-audience` and `accessibility-inspector` already had Duo bullets.
- `facts.md`: a row with the two primary sources and the pages that carry Duo bullets.
- `skill/SKILL.md`: a task row for iPhone Duo and "iPhone Duo" in the description, which stays at 1,024 characters by trimming two words ("whenever" → "when", "even when" → "even if"). The description change affects trigger evals; rerun `triggers` before comparing with iteration 2.
- Judgment calls: no new wiki pages, since nothing about the device is in the book (AGENTS.md: a new Apple release becomes Since-the-book bullets, not a source card); `currency_checked` left at 2026-12-01 because the pages were not rechecked in full, the bullets carry 2026-12-02.
- Left open: camera handling on iPhone Duo (`AVFoundation` camera direction, capture accessory on the outer display) and multiple displays/scenes have no page that owns them. `currency.py check` still reports 16 errors from earlier backlog questions without a verdict, unchanged by this pass.

## [2026-12-02] skill | CI build and the skill branch
- Added `.github/workflows/skill.yml`. Job `check` (every pull request and push to `main`): `wiki.py build` must leave the tree unchanged, then `lint`, the tests and `build_skill.py --no-raw`. Job `publish` (`main` only, after `check`): builds `--no-raw` again and commits the bundle to the `skill` branch, one commit per build on top of the last, so a user's `git pull` stays a fast-forward. No commit when the bundle is unchanged. Actions are pinned by commit (checkout v7.0.1, setup-uv v10.4.1).
- README: install is now `git clone --depth 1 --branch skill … ~/.claude/skills/best-in-class-ios` (git only, no uv), update is `git -C … pull`, a project install downloads the branch tarball. The full build with the book's text stays local and is linked as before. AGENTS.md lists the workflow.
- Checked before committing: in a clean copy of HEAD without `raw/`, `build` changes nothing, lint has 0 errors and 0 warnings, 287 tests pass, and the `--no-raw` bundle is identical to a local one and to a second build. The publish step ran against a local bare repo: first run creates the branch (`SKILL.md` and `references/` only), a rerun commits nothing, a changed page gives one commit that a clone pulls as a fast-forward.
- Judgment call: the publish step switches the job's own checkout to `skill` rather than using a git worktree, so the push uses the credentials `actions/checkout` stores for that checkout.
- Left open: the workflow has not run on GitHub yet. The first push to `main` creates the `skill` branch; until then the README's clone command fails.

## [2026-12-02] skill | The built skill on main, a Claude Code marketplace
- Replaces the `skill` branch of the entry above before it was merged. A review found three problems with it: a slower or re-run older build could publish over a newer one; the publish job held a write token while it ran repo code with an unpinned PyPI dependency; and `npx skills add maltehedderich/best-in-class-ios` (the command skills.sh lists) reads `main`, where its fallback search finds `skill/SKILL.md` without `references/` and installs a broken skill (from the CLI's docs; not run).
- `skills/best-in-class-ios/` now holds the `--no-raw` bundle on `main`. `wiki.py build` regenerates it (`build_skill.build_shared`), so CI's existing up-to-date check covers it. A build in a copy without `raw/` is byte-identical to one with it. `build_skill.py` refuses a build with the book's text anywhere in the repo but `dist/`. `.gitattributes` marks `skills/` generated; `.ignore` keeps ripgrep out of it.
- `.claude-plugin/marketplace.json`: marketplace `maltehedderich` (not the plugin's own name, so the id is `best-in-class-ios@maltehedderich`), one plugin, source `./skills/best-in-class-ios`, no `version`, so each change to that folder reaches users. `claude plugin validate` passes. As a plugin the skill's full command is `/best-in-class-ios:best-in-class-ios`; the bare `/best-in-class-ios` works unless another command takes it.
- Workflow renamed to `.github/workflows/ci.yml`: check job only, no publish job, no write permission; `timeout-minutes`, superseded PR runs cancelled. `.github/dependabot.yml` updates the pinned actions weekly with a 7-day cooldown. zizmor (pedantic) reports nothing.
- README: install via `/plugin install … --marketplace …` (Claude Code), `npx skills add` (all agents), or a tarball of `main` (tested with bsdtar only). AGENTS.md: layout rows and commands. 4 new tests in `test_build_skill.py`; 291 pass.
- Left open: the repository has no license, which the skills.sh listing and project installs make more pressing (the owner's decision, given the terms of Jordan's permission). The Antigravity global path `~/.gemini/config/skills` is not in Antigravity's docs, which list `~/.gemini/skills/` or `~/.gemini/antigravity-cli/skills/` for the CLI. uv and Python are unpinned in CI. Evals ran with the skill as a personal skill, not as a plugin.

## [2026-12-02] decision | License
- `LICENSE`: MIT for the code (`tools/`, `tests/`, `.github/`). Everything else, the wiki and the skill above all, is not under an open source license: it summarizes and quotes the book, Jordan agreed to its publication, and the book's text, code samples and images are his copyright. Users may read the content and install the skill for their own work; other copying needs permission.
- Why not one license for all: a license passes rights on to everyone, and the repo can only pass on rights it holds. Jordan's permission covers publishing the repo, not others copying, changing or selling his excerpts (492 Swift snippets on 189 pages, the image transcriptions in `raw/image-alt.yaml`).
- The skill carries its own terms: `skill/LICENSE.txt`, copied to the bundle's root by `build_skill.py`, and `license: "Not open source: see LICENSE.txt"` in `SKILL.md`. The build fails if `SKILL.md` names a `LICENSE.txt` the bundle lacks. README: a License section.
- Left open: ask Jordan in writing for a license on the content (for example CC BY 4.0 for the wiki, his snippets under the same or MIT); then update `LICENSE`, `skill/LICENSE.txt` and the README. `raw/image-alt.yaml` with 472 image transcriptions is public on `main` although the backlog says not to commit it, and the README's "does not contain or redistribute the book" does not hold while it is.

## [2026-12-02] skill | Rename the skill source so `npx skills add` installs the bundle
- `npx skills add maltehedderich/best-in-class-ios` (skills 1.10.0) installed `SKILL.md` and `LICENSE.txt` only, without `references/`. The CLI checks every top-level folder for a `SKILL.md` before it looks in `skills/`, so it found `skill/SKILL.md` first. That file has the same name as the bundle, so it skips `skills/best-in-class-ios/` as a duplicate. The entry above expected committing the bundle to fix this; it did not.
- `skill/SKILL.md` → `skill/SKILL.src.md` (`build_skill.SOURCE`). The bundle's `SKILL.md` is unchanged (byte-identical copy; `build` changed nothing). Install from a local checkout now copies all 405 files.
- New test: `skills/best-in-class-ios/SKILL.md` is the only tracked `SKILL.md` (case-insensitive). AGENTS.md, README, plan.md's layout tree and backlog point to the new name; older log entries, plan results and eval analyses keep the old one as history.
- Left open: installs made before this fix carry `skillPath: skill/SKILL.md` in their `skills-lock.json`; they need `npx skills remove best-in-class-ios` and a new `add`.
