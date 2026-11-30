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
