# Plan: _A Best-in-Class iOS App_ → LLM wiki → agent skill

## Goal

Turn `best-in-class-ios-58.pdf` (Jordan Morgan's five-book series _A Best-in-Class iOS App_, May 2025 edition, a [free download](https://www.bestinclassiosapp.com/#downloads)) into two things:

1. **An LLM wiki** following [Karpathy's pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). It has three layers: immutable raw sources, a wiki of interlinked markdown pages that the LLM owns, and a schema file (`AGENTS.md`) that defines conventions and the ingest, query and lint workflows.
2. **An installable agent skill.** Coding agents use it to reach the right guidance in a few reads while they build, design or review iOS apps.

## Progress

Tick a step when its "Done when" holds, and tick the phase once all its steps are ticked. [log.md](log.md) has the details. Phase 10 is ongoing maintenance, so it has no box.

- [x] **Phase 0: Set up**
    - [x] Create the layout and move the PDF to `raw/`
    - [x] `AGENTS.md`, `CLAUDE.md`, source-card template
    - [x] Settle the decisions and log them
    - [x] Commit
- [x] **Phase 1: Extract the book into the raw layer**
    - [x] 1.1 Repair the outline → `raw/toc.yaml`
    - [x] 1.2 Write `tools/extract.py`
    - [x] 1.3 Verify extraction (automatic checks + visual comparison)
    - [x] 1.4 Describe images
    - [x] 1.5 Freeze `raw/`, human skim of three chapters
- [x] **Phase 2: Source cards and digests for every chapter**
- [x] **Phase 3: Design the wiki**
    - [x] Page types, templates, frontmatter schema
    - [x] `meta/manifest.yaml`
    - [x] `AGENTS.md` v1
    - [x] Checkpoint: human review of manifest and templates
- [x] **Phase 4: Build and lint tooling**
- [x] **Phase 5: Compile the wiki**
    - [x] 5.1 Pilot cluster, critique, templates locked
    - [x] 5.2 Fan out over all manifest clusters
    - [x] 5.3 Every manifest page exists as `draft`, lint reports 0 errors
- [x] **Phase 6: Integrate and verify**
    - [x] 6.1 Integration and `overview.md`
    - [x] 6.2 Faithfulness check
    - [x] 6.3 Adjudicate and fix
    - [x] 6.4 Coverage check
- [x] **Phase 7: Currency pass**
- [x] **Phase 8: Build the skill**
    - [x] 8.1 `SKILL.md`
    - [x] 8.2 `tools/build_skill.py`
    - [x] 8.3 Install and test from another project
- [x] **Phase 9: Evaluate and iterate**
    - [x] 9.1 Eval set
    - [x] 9.2 Runs (with skill, raw + grep, no skill)
    - [x] 9.3 Grade and analyze failures
    - [x] 9.4 Fix and rerun until the targets are met

## What we're working with

Findings from probing the PDF with PyMuPDF:

| Fact                                                                                                                                                                                                                                                                                            | Consequence                                                                                           |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 1,461 pages. The PDF page index equals the printed page number.                                                                                                                                                                                                                                 | Citations can use PDF page numbers directly.                                                          |
| Parts: Introduction (pp. 1–15), Book One: Accessibility (16–386), Book Two: Design (387–605), Book Three: User Experience (606–1011), Book Four: iOS Technologies and Frameworks (1012–1420), The Journal: quick tips (1421–1461). About 100 chapters.                                          | The four books make a natural first-level domain split.                                               |
| Real text layer, about 1.65M characters (≈400k tokens).                                                                                                                                                                                                                                         | No OCR needed. The whole book fits in a 1M context, but no single step should need to read all of it. |
| Consistent fonts: body `AvenirNext-Regular` 12, headings `AvenirNext-Bold` 18/12, code `CourierNewPSMT` 11–12.                                                                                                                                                                                  | Headings and code blocks can be detected from the font, so extraction can be a script.                |
| Body text is full of soft hyphens (U+00AD), has line-end hyphenation, and each page starts with its page number.                                                                                                                                                                                | Cleanup rules are needed. Naive extraction turns "accessibility" into "ac­ces­si­bil­ity".            |
| The PDF outline has 939 entries with nesting errors. For example, every chapter from "In-App Purchases" (p. 688) and from "Share and Action Extensions" (p. 1308) onward sits at level 1, and some "How it Works" and "Tips" sections hang off the wrong parent. The printed TOC is on pp. 1–5. | The outline has to be repaired before chapters can be split.                                          |
| 492 images on 480 pages (485 exported; 13 tiny inline glyphs are dropped), mostly UI screenshots and diagrams. 17 pages have almost no text.                                                                                                                                                    | Agents won't see the images, so informative ones need text descriptions.                              |
| Chapters repeat one pattern: intro → "How it Works" → "Tips" → "Three Key Takeaways". Design chapters, Journal chapters, epilogues and the introduction chapters have no takeaways; Design chapters end with a TL;DR section instead.                                                           | Summaries and rule lists come almost free.                                                            |
| Chapters start mid-page: a chapter's heading follows the previous chapter's takeaways on the same page (p. 34 ends Basics and starts VoiceOver).                                                                                                                                                | Neighbouring chapters share a boundary page. Extraction splits at headings, not page breaks.          |
| Published May 2025, before iOS 26 (Liquid Glass) and later releases.                                                                                                                                                                                                                            | Some advice is stale, especially on bars, materials and newer APIs. That needs explicit handling.     |

## Principles

1. **Three layers.** `raw/` (PDF, faithful markdown, images) is frozen after Phase 1 and only read from then on. `sources/` and `wiki/` belong to the LLM. `AGENTS.md` is the schema, and `CLAUDE.md` points to it.
2. **Reuse the founder-playbook conventions** (`~/Projects/founder-playbook`): flat `wiki/` with categories in frontmatter, one template per page type, ≤150 lines per page, one concept per page, relative links plus `## Related`, a generated `index.md`, `log.md`, `backlog.md`, `tools/wiki.py build|lint`, and `stub → draft → reviewed` status.
    - Difference: there is only one source, so evidence tiers and confidence badges don't apply. They are replaced by page-level citations (`[@a11y-dynamic-type p.208]`) and a `currency` field for staleness (see Phase 7).
3. **Write for an agent that is coding.** Lead with rules and decisions ("If X → do Y"). Include Do/Don't lists, SwiftUI and UIKit code side by side, pitfalls, and how to test. The wiki is not a book summary.
4. **Scripts for deterministic work, models for judgment.** Extraction, index building, link checks and skill packaging are all scripts.
5. **One owner per page.** A manifest fixed before writing starts says which agent writes which page, so parallel writers can't create near-duplicates.
6. **Navigation budget.** An agent should reach the right page in ≤3 reads (SKILL.md → hub or index grep → page), using under about 10k tokens on navigation.
7. **Writer ≠ checker.** Pages are verified by a different model with fresh context, and a third pass settles disputes.

## Target layout

```
best-in-class-ios/
├── AGENTS.md                  # schema: conventions + ingest / query / lint workflows
├── CLAUDE.md                  # just "@AGENTS.md"
├── plan.md
├── raw/                       # frozen after Phase 1
│   ├── best-in-class-ios-58.pdf      # gitignored (93 MB)
│   ├── toc.yaml               # repaired outline: book → chapter → section, ids, page ranges
│   ├── chapters/<chapter-id>.md      # faithful markdown with page anchors <a id="p208"></a>
│   └── assets/p0208-1.png     # extracted images (alt text lives in the chapter files)
├── sources/<chapter-id>.md    # one card per chapter: pages, summary, takeaways, derived pages
├── wiki/<slug>.md             # flat; type in frontmatter: hub | topic | api | playbook | checklist | tool
├── meta/
│   ├── digests/<chapter-id>.json     # structured extraction per chapter (Phase 2)
│   ├── manifest.yaml          # every planned page (Phase 3); drives compilation
│   ├── verify/                # 6.2: reports/<cluster>.yaml and the merged report.md
│   ├── templates/             # one per page type
│   └── evals/                 # questions, runs, scores (Phase 9)
├── index.md                   # generated catalog
├── overview.md                # map of the whole wiki
├── backlog.md                 # gaps, unverified currency checks, open questions
├── log.md                     # append-only: "## [YYYY-MM-DD] op | subject"
├── skill/SKILL.src.md         # the skill's entry point (Phase 8.1), SKILL.md in the bundle; paths point into references/
├── tools/
│   ├── extract.py             # PDF → raw/
│   ├── manifest.py            # check the manifest, compare it with the digests
│   ├── faithfulness.py        # 6.2: prep checker inputs, validate and merge their reports
│   ├── wiki.py                # build (index, backlinks) + lint
│   ├── build_skill.py         # wiki → dist/
│   └── evals.py               # 9.1: check the eval set, write targets and evals.json
└── dist/best-in-class-ios/    # generated skill (Phase 8)
```

## Model assignment rules

| Class                            | Use it for                                                                                                                                                                                    | Why                                                                                                                                    |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **Script** (no model)            | Extraction, cleanup, index build, link and schema lint, skill build                                                                                                                           | Deterministic, repeatable, free                                                                                                        |
| **Sonnet 5.5** ($2/$10 per MTok) | High-volume work with a clear spec and checkable output: outline repair, extraction QA, image descriptions, source cards and digests, API cards, faithfulness checks, tooling code, eval runs | It handles well-specified tasks fine, and these phases read the most tokens                                                            |
| **Opus 5.5** ($4/$20)            | Synthesis and writing that needs judgment at moderate volume: topic, playbook, checklist and hub pages, integration, the currency pass, SKILL.md, eval authoring and grading                  | Best writing quality per dollar                                                                                                        |
| **Fable 5.2** ($8/$40)           | A few small-input, high-impact decisions: the wiki's structure (ontology and manifest), the pilot critique, and the eval failure analysis                                                     | Most capable model. A better decision here saves rework across hundreds of pages, and its inputs are digests rather than the full book |

**Execution:** each step runs as a Claude Code subagent with a `model` override. The fan-out steps (1.4, 2, 5.2, 6.2, 9.2) also suit a Workflow run if you ask for one.

---

## Phase 0: Set up · Opus (small)

- Create the layout above. Move the PDF to `raw/` and gitignore it. `.git` already exists, so commit at the end of every phase.
- Write `AGENTS.md` v0: the layers, chapter id scheme, citation syntax, log format, and the source-card template. Page types come in Phase 3.
- Settle the decisions listed at the end of this plan and record them in `log.md`.

**Done when:** the skeleton is committed and decisions are logged.

## Phase 1: Extract the book into the raw layer

**1.1 Repair the outline** · Sonnet + script
Dump the 939 outline entries and the printed TOC (pp. 1–5). Sonnet produces `raw/toc.yaml` with correct nesting, stable ids (`a11y-voiceover`, `design-color`, `ux-context-menus`, `tech-cksyncengine`, `journal-simctl`) and page ranges, following the id rules in `AGENTS.md`. A script then checks that ranges are contiguous and cover pp. 1–1461, that only neighbouring chapters share a page, and that ids are unique.

**1.2 Write `tools/extract.py`** · Sonnet writes it; the script does the work
PyMuPDF with font-aware rules:

- strip U+00AD, join line-end hyphenation (never inside code), drop running page numbers;
- turn `CourierNewPSMT` spans into fenced ` ```swift ` blocks, keep indentation (tab indents are separate whitespace-only PDF lines), and split a fence at a page break so that each part sits under its own page anchor, but re-join a line the PDF wrapped across the break;
- turn `AvenirNext-Bold` 18/12 lines into headings, with levels taken from `toc.yaml`;
- convert `-\t` and `1.\t` items to markdown lists, and keep bold and italic spans;
- export images to `raw/assets/pNNNN-k.png` with a placeholder link at their position;
- put a page anchor `<a id="pNNN"></a>` at each page start;
- write one file per chapter, with frontmatter `id, title, book, pages`.

First run `pymupdf4llm` on 20 sample pages as a baseline. Use it only if it handles code blocks and soft hyphens at least as well as the custom path.

**1.3 Verify** · script + Sonnet (vision)

- Automatic checks: ≥99% of the PDF's normalized characters appear in the output, no U+00AD remains, code fences are balanced, every `toc.yaml` entry appears as a heading, and no chapter is empty. `uv run tools/verify_extract.py check` runs them (plus per-page code coverage and an indentation check against the PDF's character positions); `sample` renders the pages and markdown slices for the visual part.
- Visual check: Sonnet compares about 40 rendered pages (weighted toward code-heavy and list-heavy pages) with their markdown and reports defects. Fix the script, rerun, and repeat until the report is clean.

**1.4 Describe images** · Sonnet (vision), batched
For each of the 485 exported images, write 1–2 sentences of alt text and a class: `ui-screenshot`, `diagram`, `code-screenshot` or `decorative`. Diagrams and code screenshots get a full transcription, because agents can't look at the image later. `tools/describe_images.py` builds 24 batches (about 20 images each, with the text around every image), validates the agents' YAML and merges it into `raw/image-alt.yaml`; `extract.py` writes it into the chapter markdown. The rubric is `meta/templates/image-description.md`. A fresh set of agents then re-reads all diagrams and code screenshots plus a 15% sample of the rest (`meta/templates/image-verification.md`).

**1.5 Freeze `raw/`**
Commit `toc.yaml` and log `## [date] ingest | raw extraction`. `raw/chapters/` and `raw/assets/` stay out of git (see `.gitignore`), and `tools/extract.py` rebuilds them from the PDF. From here on, `raw/` is read-only.

**Done when:** all chapter files pass 1.3 and a human skim of three chapters finds them clean.

## Phase 2: Ingest one chapter at a time (source cards + digests) · Sonnet, parallel

A fresh agent per chapter reads only that chapter and writes two files:

- `sources/<chapter-id>.md`: page range, a 3–5 sentence summary, the chapter's "Three Key Takeaways" (paraphrased, with page refs), and a section map with page anchors.
- `meta/digests/<chapter-id>.json`: candidate concepts; APIs and types the chapter really teaches (with pages); rules (do/don't, if→then); code patterns (what each shows, with pages); references to other chapters; synonyms; **version-sensitive claims** (anything tied to an iOS version or likely changed since May 2025); and whether the chapter covers SwiftUI, UIKit or both.

A script validates every digest against a JSON schema. `tools/ingest.py` does that and more: `prep` writes the card skeleton, `check` validates cards and digests (schema, pages inside the chapter, API names that occur in the chapter text, no long word-for-word copying, a size limit that scales with the chapter), `status` and `stats` report progress and size. The schema is `meta/digests/schema.json`; the rubric every agent follows is `meta/templates/digest.md`.

This step comes before the structure design for a reason: Fable can then see the whole book's conceptual inventory in about 150k tokens instead of rereading 400k.

**Result:** 106 cards and digests, 0 errors. The inventory came out larger than planned: cards plus digests are about 258k tokens (cards 72k, digests 185k), against 483k tokens of raw text. Phase 3 should read the digests first and open the cards only where it needs a chapter's takeaways or section map.

**Done when:** every chapter has a card and a valid digest.

## Phase 3: Design the wiki (ontology, manifest, schema) · **Fable**

Inputs: `toc.yaml`, all digests and source cards, `AGENTS.md` v0, and founder-playbook's `AGENTS.md` and templates as a reference. Fable decides and writes the following.

**Page types and templates.** One template per type in `meta/templates/`, each with a fixed set of sections:

| Type        | One per                                                                                                                                                                                                                                              | Sections                                                                                              |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `hub`       | Domain (accessibility, design, ux, technologies, tooling), plus a cross-cutting `ipad` hub                                                                                                                                                           | Start here (task → page) · Pages (every page of the domain) · Principles · Related                    |
| `topic`     | Feature, concept or design principle (Dynamic Type, VoiceOver, modality, loading states, context menus…)                                                                                                                                             | Rules · How it works · Examples · Implementation (SwiftUI / UIKit) · Pitfalls · How to test · Related |
| `api`       | Type, protocol or modifier family the book teaches in depth, or one framework's side of a feature (`UIAccessibilityCustomRotor`, `UndoManager`, `CKSyncEngine`…). Only where the detail does not fit the topic page, or several topics share the API | When to use · Setup · Symbols · Example · Gotchas · Related                                           |
| `playbook`  | Task that spans topics ("make a custom control accessible", "add a paywall", "polish an app for iPad")                                                                                                                                               | Before you start · Steps · Done when · Related                                                        |
| `checklist` | Review agents can run against code or UI (accessibility audit, iPad readiness, localization, privacy)                                                                                                                                                | How to use · Checks · Related                                                                         |
| `tool`      | Developer tool, command or Xcode workflow: the Journal's entries (simctl, plutil, launch arguments, schemes) and the test tools of the other books (Accessibility Inspector, Screen Curtain)                                                         | When to use · Setup · Usage · Reading the result · Tips · Related                                     |

The starting proposal called the last type `tip`. It became `tool` because every page of that type describes a tool, a command or an Xcode workflow.

**Frontmatter schema:** `type, title, summary` (one line, shown in the index), `aliases` (API names and synonyms for grep; each alias belongs to one page), `domains`, `frameworks` (swiftui/uikit), `platforms` (iphone/ipad), `sources` (chapter ids + pages), `currency` (starts as `unchecked`), `status`, `last_reviewed`. There is no `related` field: links live in the body under `## Related`, and the manifest lists the planned ones.

**`meta/manifest.yaml`:** every page with its slug, type, title, summary, aliases, cited chapters and page ranges, and planned outgoing links, grouped into clusters for batching. Topics the book covers in more than one place are merged here into one page: Dynamic Type (Book One and "Text that Works"), Dark Mode and semantic colors (Design › Color and Book Four), search bars (Design › Bars and UX › Search), `NSUserActivity` (state restoration, Handoff, Spotlight, windows), `Transferable` (data I/O, AirDrop, drag and drop). `uv run tools/manifest.py check` validates it, and `coverage` compares it with the digests.

**`AGENTS.md` v1:** the final conventions plus the operations: compile a cluster, query (including how a good answer is filed back as a playbook), lint, check currency, and ingest a new edition.

**Result:** 295 pages in 37 clusters: 6 hubs, 152 topics, 89 api pages, 18 playbooks, 14 checklists and 16 tool pages. `check` reports 0 errors. `coverage` finds a hub, topic, api or tool page for every one of the digests' 758 concepts and 816 APIs, and for every book page from 5 to 1461. 76 pages cite book pages with a high-risk version-sensitive claim (`uv run tools/manifest.py risk`). Fable read a condensed inventory of the digests (about 75k tokens: concepts, API names, code patterns, references, synonyms and card summaries), not the 258k of cards and digests, and did not read the rules.

**Checkpoint (you):** review the manifest and templates. This is the cheapest point to change the structure. `uv run tools/manifest.py stats` gives the overview, `show <cluster-id>` one batch.

**Approved on 2026-11-30, with no changes.** The page type stays `tool`, external sources get no source card, and the 18 playbooks and 14 checklists stand as planned. The pilot decides which pages to split or merge; the candidates are in `backlog.md`.

## Phase 4: Tooling · Sonnet

Adapt founder-playbook's `tools/wiki.py`:

- `build`: generate `index.md` (grouped by domain and type, one line per page from `summary`), backlinks, and the generated block in `backlog.md`.
- `lint`: the checks listed in `AGENTS.md` under "Lint: health check": frontmatter against the schema and the manifest entry; the section headings allowed for each page type; broken links and anchors; planned links that are missing; orphans; manifest pages missing from the wiki and wiki pages missing from the manifest; citations that fall outside the chapter or outside the page's `sources`; hubs that miss a page of their domain; pages over 150 lines; missing `## Related`; unbalanced code fences. Reuse `tools/manifest.py` for everything about the manifest itself (it already checks alias ownership).

**Done when:** lint runs on the Phase 2 output and on an empty `wiki/` without crashing.

**Result:** `tools/wiki.py` has `build` and `lint`; `tests/test_wiki.py` has 69 tests, one or more per rule, run on a two-chapter fixture repository.

- `build` writes only between `<!-- generated:… -->` markers: the catalog in `index.md` (by domain, then page type, then title, plus the 106 source cards by book), the `## Derived pages` block of every card (the pages that cite the chapter: that is the backlinks, since wiki pages have no room for a generated section), and the gaps block of `backlog.md` (progress per cluster, stubs, currency counts). It is idempotent and writes atomically. `ingest.py check` now accepts a filled block.
- `lint` runs `manifest.py check` and then the rules in `AGENTS.md` (a table of checks with their severity). `lint <slug|cluster>` limits the report to those pages, and `lint --complete` makes every unwritten manifest page an error. Unwritten pages are a warning until then, so a batch can link to pages that other batches write.
- Added to the planned list, because they enforce the non-negotiables: a warning for a claim bullet without a citation, a warning or error for prose copied from a cited chapter (12 or 25 words in a row outside quotation marks), an error for a template comment left in a page, and the `## Since the book` bullet format.
- Checked on the real data: the frontmatter of all 295 manifest entries, written the way a writer copies it, matches the manifest (no YAML quirks among the 1,718 aliases), and a full lint of 295 pages takes 2 s. A hand-written `screen-curtain` page cited from the real raw text lints clean, and a copy-pasted variant is caught (41 words).
- Hub sizes under the "a hub lists every page of its domain" rule: accessibility 75, design 52, ux 86, technologies 93, tooling 16, ipad 17. The `technologies` hub is the one to watch against the 150-line limit.

## Phase 5: Compile the wiki

**5.1 Pilot** · Opus writes, **Fable** critiques
Build the 14 pages the manifest lists under `pilot`, around accessibility basics and VoiceOver: the hub, 6 topics, 4 api pages, 1 tool page, 1 playbook and 1 checklist. Run lint. Fable then reads the pilot as an agent that has to implement a feature from it and reports what is missing, unclear or wrongly shaped. You review too. Adjust the templates and `AGENTS.md`, then lock them.

**Result (critique done, your review open):** The 14 pages are written and fixed, 58 to 126 lines each, and every snippet matches its raw page. The critique found six defects, each from a missing rule: snippets that changed the book's code (5 pages), the same snippet on two pages, gaps the pages were silent about, playbook steps without framework tags, checklist items that need the running app but did not say so, and playbooks and checklists without aliases. `AGENTS.md` has two new sections for this ("Code", "What the book leaves out"), and lint has seven new checks; `tests/test_wiki.py` is at 106 tests. The templates are locked. Details are in `log.md` (`design | Phase 5.1`). The pilot had accessibility pages only: no design topic with `## Examples`, no api page with `## Setup`, no command-line tool page. Treat the first design cluster and the first tooling cluster of 5.2 as a second pilot before fanning out.

**5.2 Fan out** · Opus and Sonnet in parallel, batched by manifest cluster (5–10 related pages per agent, so wording and links stay consistent)

- `topic`, `playbook`, `checklist` and `hub` pages: **Opus**.
- `api` and `tool` pages: **Sonnet**.

Each agent receives `AGENTS.md`, the templates, the manifest (the list of valid link targets), its source cards, and the raw chapter excerpts for the cited page ranges, never the whole book. It writes only its assigned pages, appends to `log.md`, and puts gaps it notices into `backlog.md` instead of creating unplanned pages.

**5.3** Run `build` and `lint <cluster-id>` after every batch, and fix errors before the next one.

**Done when:** every manifest page exists with `status: draft` and `lint --complete` reports 0 errors.

**Result (5.2 and 5.3 done):** All 295 manifest pages exist as `draft`: 152 topics, 89 api pages, 16 tools, 18 playbooks, 14 checklists and 6 hubs, about 27,400 lines in all. `lint --complete` reports 0 errors and 0 warnings, `manifest.py check` is clean, and the 107 tests pass.

How the work ran:
- **Writers:** 49 agents, each with a notes file. They wrote in three stages, so that later pages could link what earlier ones say:
  - Opus wrote topics first.
  - Sonnet wrote each cluster's api and tool pages next, showing the next form of a sample instead of repeating the topic's.
  - Opus wrote playbooks, checklists and hubs last, so they could link the pages that carry each `**Not in the book:**` bullet.
- **Second pilot:** the first design and tooling clusters served as one. It led to rules for framework-neutral code, syntax slips in book code, commands and plists, cross-chapter citations for contradictions about an owned API, the strength of claims, and grepping the whole book before declaring a gap. Lint now also requires citations under How to test and Examples.
- **New checklist item kind:** the design checklists added `**Mockup:**` for items that can only be checked in the design file.
- **Manifest changes:** writers widened `sources` ranges inside their chapters and sharpened summaries the book did not support. That came to 80 changed manifest lines.
- **Central edits by the orchestrator:** platform, framework and domain fixes, a contrast rule moved to its owning page, one duplicated sample removed, a digest and a source card corrected, and an extraction artifact (reversed right-to-left digits on ux-localization p.786) named as such.

The pages carry 652 `**Not in the book:**` bullets. Writers' open questions, suspected book errors, split candidates, cross-page changes for 6.1 and rule friction are merged into `backlog.md`; the log has one `compile` entry per cluster.

## Phase 6: Integrate and verify

**6.1 Integration** · Opus, one long-context session over the whole wiki
Unify terminology, merge overlaps the manifest missed, make `## Related` links go both ways, write `overview.md` and finalize the hubs. Where the book contradicts itself across chapters, record both positions with page refs.

**Result (6.1 done):** Terminology is unified on 15 pages. No page needed a merge; 26 pages that repeated another page's rule now point to it. Every cross-chapter contradiction has one owning page with both versions, and `overview.md` lists all 13. Related links rose from 1,547 to 1,948, and every one-way pair left involves a hub. `overview.md` maps the domains, page types, tasks, reviews and threads across the books. All 31 cross-page changes are settled, and each of the 42 rule-friction items has a status and an owner in `backlog.md`. `lint --complete` reports 0 errors and 0 warnings. Details are in `log.md` (`integrate | Phase 6.1`).

**6.2 Faithfulness check** · Sonnet, parallel, fresh context per batch
Compare each page with its cited raw pages. Flag unsupported claims, wrong API names or signatures, code that differs from the book without being labeled as adapted, and important rules from the cited sections that the page left out. The output is a report, not edits.

**Result (6.2 done):** 37 fresh Sonnet checkers, one per manifest cluster, read all 295 pages against the pages they cite; one more checked the digests' 56 high-risk version-sensitive claims. Output: `meta/verify/reports/<cluster>.yaml` and the generated `meta/verify/report.md`. Nothing in `wiki/` changed.

- **Tooling:** `tools/faithfulness.py` prepares each cluster's cited raw pages and lists code lines the pages do not print; the rubric is `meta/templates/faithfulness.md`; 13 new tests (120 in all).
- **Calibration:** a pilot cluster first, then a canary: nine errors planted in copies of two pages the pilot called clean. The checker found 8 of 9 (all the high ones; it missed a "may be" hardened to "use X instead"). Eight findings re-checked by hand held.
- **Findings:** 512 (0 high, 29 medium, 483 low) on 295 pages; 45 pages clean, 250 minor, none major. 10,227 claims traced and 511 snippets compared. No checker found a snippet that changes the book's behavior. The defects are mostly hardened hedges (213), rules resting on a figure or on no source (96), false `**Not in the book:**` bullets (47), and citations one page off (42).
- **Digest claims:** 43 of 56 ok, 6 partial, 7 with the wrong pages, 0 wrong.
- **Not covered:** the 293 screenshots no one re-checked; the checkers read their transcriptions. Details and the order of work for 6.3 are in `log.md` (`verify | Phase 6.2`) and `backlog.md` (Faithfulness findings).

**6.3 Adjudicate and fix** · Opus
Resolve the flagged items and rerun lint.

**Result (6.3 done):** Every finding is decided: 525 in all (the 512 page findings and the 13 digest claims that did not hold), 518 fixed, 7 rejected, none open. All 29 medium findings were fixed. I decided a pilot cluster and the digest claims myself; ten Opus agents took the other 36 clusters in related groups, each deciding every finding against the raw pages. Each agent wrote `meta/verify/decisions/<cluster>.yaml` and listed the changes that pages outside its group needed; I applied those afterwards. 254 wiki pages changed; the manifest got 63 new summaries and 16 widened `sources`.

- **Rubric and tooling:** `meta/templates/adjudication.md`. `tools/faithfulness.py check --decided` makes an open finding an error, and `merge` writes the decisions into `report.md`. `digest-prep` printed a `[first, last]` range as two pages, which caused four of the seven wrong-page digest verdicts; it now expands the range. 5 new tests (125 in all).
- **Rules:** the `**Consider:**` checklist marker for advice the book hedges (81 items on 14 checklists; a miss is a suggestion, never a fail). AGENTS.md now settles figures the text adopts as procedure, the Notes correction rule, prose shorthand against a second spelling, gaps that lie outside a playbook's sources, raw anchors where no page cites the chapter that fills a gap, Related entries, hedges in Done when, and the iOS 18 claim (iOS 18.2 on a11y-settings p.348). This closes 8 of the rule-friction items from 5.2.
- **Rejected (7):** four low findings, where the book says it in a caption, an aside or a prose plural, or a framework name is spelled as a product name, and three digest verdicts. The reasons are in the decisions files.
- **Backlog:** four suspected book errors and two open questions, each with its page. The template revision is now due (the items marked "Open, template revision").
- **Gate:** `check --decided` reports 0 of 525 open, `lint --complete` 0 errors and 0 warnings, and `manifest.py check` and `ingest.py check` 0 errors. Details are in `log.md` (`verify | Phase 6.3`).

**6.4 Coverage check** · script + Sonnet
Every chapter's takeaways and Tips map to at least one wiki page. Anything left over goes into a page or into `backlog.md`.

**Done when:** lint is clean, the faithfulness report has no open high-severity items, and the coverage report is complete.

**Result (6.4 done):** All 910 units (the takeaways, or main points, and the Tips subsections or sections of 106 chapters) are judged, and `meta/verify/coverage.md` is the report: covered 889, partial 5, missing 2, no-rule 14. Seven pieces of `detail` guidance were on no page; all seven are now on one, and nothing at `rule` level was missing. 22 Sonnet checkers took the batches after a pilot and a canary with planted deletions (5 of 5 found). They also showed that `raw/toc.yaml` lacks 30 `###` headings of the Tips sections; the tool now makes a unit of each, and six supplement checks found all 27 covered.

- **Audit:** three Opus agents re-judged 24 long `covered` units blind (about 200 pieces) and found 3 missing details in 2 units, none at rule level. That is the best estimate of what the checkers miss: small details, not rules.
- **Rubric and tooling:** `meta/templates/coverage.md`; `tools/coverage.py check --resolved` makes an open gap an error and proves each quoted line is on its page; `merge` writes the report. 14 new tests (139 in all).
- **Backlog:** the details left out on purpose, three questions for a faithfulness pass, and the open question about listing the 30 headings in `raw/toc.yaml` ("Coverage check (6.4)").
- **Gate:** `check --resolved` 23 of 23 reports ok; `lint --complete` 0 errors and 0 warnings; `manifest.py check`, `ingest.py check` 0 errors; `faithfulness.py check --decided` 0 of 525 open. Details are in `log.md` (`verify | Phase 6.4`).

## Phase 7: Currency pass · Opus, with documentation lookups (recommended for v1)

The book predates iOS 26. Agents building apps today need to know where it is out of date.

- Start from the version-sensitive claims collected in Phase 2 (`uv run tools/manifest.py risk` lists the pages that hold high-risk ones), then sweep the topics most likely affected: bars, navigation and materials under Liquid Glass; App Intents versus older Siri Shortcuts APIs; SwiftUI APIs added since iOS 18; deprecations.
- Check each claim against current Apple documentation (ctx7, developer.apple.com, WWDC session pages).
- **Never rewrite the book's claims.** Add a dated, sourced `## Since the book` section, and set `currency` (every page starts as `unchecked`) to `current`, `updated` or `superseded`. Pages with superseded advice get a warning callout at the top.
- Put claims that couldn't be verified into `backlog.md`.

**Done when:** every page with a version-sensitive claim has been checked and tagged.

**Result:** All 295 pages are checked and tagged: 86 `current`, 206 `updated`, 3 `superseded` (On-Demand Resources is deprecated in iOS 27; first-run-experience takes `superseded` from its linked page). 837 claim verdicts (261 holds, 118 changed, 31 outdated, 342 not on the page, 85 unverified, all 85 in `backlog.md`) and 400 verdicts on backlog questions (279 answered). `meta/verify/currency.md` is the report.

- **Method:** a pilot and two waves of Opus checkers, one per cluster, sharing the checked cross-cutting changes in `meta/verify/currency/facts.md`; a cleanup round between clusters; then the 32 playbooks and checklists from `rollup`.
- **Verification:** 10 Sonnet batches checked all 827 `## Since the book` bullets against the Apple pages they link: 675 ok, 152 partly supported, none wrong. Opus fixers settled all 152.
- **Tooling:** `tools/currency.py` reads Apple's documentation as text, sweeps for deprecated APIs no bullet names, checks every link (2378, all resolving), computes the rollup and merges the reports. 29 new tests (171 in all).
- **Rule change:** `## Since the book` no longer counts toward the 150-line limit and has its own limit of 20 lines, so a currency check never pushes book content off a page.
- **Gate:** `currency.py check --complete` 0 errors; `lint --complete` 0 errors and 0 warnings; `manifest.py check` 0 errors. Details are in `log.md` (`currency | Phase 7`).

## Phase 8: Build the skill

**8.1 Design `SKILL.md`** · Opus, using the `skill-creator` skill

- Name `best-in-class-ios`. The description should trigger when an agent builds, designs or reviews iOS/iPadOS apps (accessibility, design, UX polish, frameworks such as CloudKit, WidgetKit, App Clips, Handoff) and should not trigger for general Swift or debugging questions.
- Body of about 150 lines or fewer:
    - domain map linking to the hubs;
    - routing table from common tasks to pages;
    - lookup protocol: hub or index → page → source card → raw chapter, the last only when exact wording or full code is needed;
    - `rg` recipes over `aliases`;
    - how to apply the guidance: respect `currency` warnings and say when advice comes from outside the wiki. Answers carry no book citations: they stay on the pages as internal sourcing, for verification and evals;
    - read-only rule for use from other projects.

**8.1 result:** `skill/SKILL.md`, 130 lines (8.8 KB); the description is 902 characters. It holds only what an agent needs to find and apply a page: nothing about the author, the edition or how the wiki was made, and answers carry no book page citations. Besides the list above it has a task table (31 tasks → build and review pages), how to read each page type and its markers, and rules for writing code, reviewing and answering (deployment target before a `## Since the book` API; `**Run:**` and `**Mockup:**` items "not verified" from code; the page's hedges and currency notes passed on). Paths point into `references/`, the layout 8.2 builds. The alias lookup table from Phase 4 is not needed: one `rg` over `title` and `aliases` lines does the job.

- **Smoke test:** three tasks (a VoiceOver fix for a star rating, paywall placement in onboarding, CKSyncEngine with SwiftData) run by Sonnet against a temporary bundle, twice. Round 1 reached the answering page by read 4 or 5 but kept going (15 to 22 tool calls, about 88k tokens, raw chapters re-read to double-check). After the fixes (stop rule, a `paywall-timing` row, spelling tip, citation syntax), round 2 made 7, 8 and 14 reads, opened no raw chapter except to confirm that SwiftData is absent, and took 72 to 86 s instead of 93 to 100 s. All 132 citations in the six answers lie inside their chapters; round 1 had one malformed locator, round 2 none. Outputs are in `meta/work/skill-smoke/` (gitignored). The full benchmark with baselines and trigger accuracy is Phase 9.

**8.2 Build script** · Sonnet
`tools/build_skill.py` copies `skill/SKILL.md` to the bundle's root and `wiki/`, `sources/`, `index.md`, `overview.md` and, depending on Decision 2, `raw/chapters/` into `dist/best-in-class-ios/references/`. It rewrites links to be relative inside the bundle, leaves out `log.md`, `backlog.md` and `meta/`, checks that every link resolves inside the bundle, and reports the size.

**8.2 result:** `tools/build_skill.py` builds `dist/best-in-class-ios/` in 1 s: `SKILL.md` at the root and `references/` with `index.md`, `overview.md`, `wiki/` (295), `sources/` (106) and `raw/chapters/` (107): 511 files, 4.8 MB (2.9 MB with `--no-raw`, 404 files, the variant to share). `references/` mirrors the repository, so links between pages, cards, index and raw chapters keep working without rewriting; links to what the bundle leaves out (`log.md`, `backlog.md`, `meta/`, and `raw/` with `--no-raw`) become plain text, images become `*[Image: alt]*` (the transcription stays), and repo-only passages go (the digest link of each card, `overview.md`'s "Maintain the wiki", the generator sentence of `index.md`). Code spans and fences are never touched.

- **Checks on the finished bundle:** SKILL.md has the right name and a description of at most 1,024 characters; every `references/…` path, every `` `page.md` `` and every page in the Hubs and Tasks tables exists; every relative link, image and anchor in every file resolves inside the bundle. A link to a file the repository lacks is an error.
- **Install is atomic:** it builds beside the target and swaps on success, so a failed build keeps the previous bundle and a symlink to `dist/best-in-class-ios` stays valid.
- **Tests:** `tests/test_build_skill.py`, 18 tests (189 in all).

**8.3 Install**
Symlink `dist/best-in-class-ios` into `~/.claude/skills/`, the same way your other skills are installed. Rebuilding updates the installed skill.

**Done when:** the skill loads in a fresh session in another project and answers a sample question from the right wiki page (its read log shows which).

**8.3 result:** `~/.claude/skills/best-in-class-ios` links to `dist/best-in-class-ios`. A fresh `claude -p` session in an empty directory loaded the skill from its description and answered the paywall question from `paywall-timing.md`, read first after `SKILL.md`; five page reads in all, no raw chapter, 8 turns, 23 s. Headless runs need read access to the skill directory (`--add-dir`, `--allowedTools Read Grep Glob`), or the reads are denied; the Phase 9 runs must set that. Details are in `log.md` (`skill | Phase 8.3`).

## Phase 9: Evaluate and iterate

**9.1 Eval set** · Opus, written from the raw chapters, not from the wiki
About 50 realistic agent tasks across the four books, each with expected key points and source pages. Examples: "make this custom rating control work with VoiceOver and Switch Control", "where should the paywall sit in onboarding?", "set up CKSyncEngine sync". Add about 20 prompts that should or shouldn't trigger the skill.

**9.1 result:** 50 tasks in six files under `meta/evals/tasks/`: 12 Accessibility, 9 Design, 12 UX, 11 Technologies, 3 Journal and 3 cross-book. They span 57 chapters with 291 key points, 68% of them distinctive. `meta/evals/triggers.json` holds 20 trigger prompts, 10 that should load the skill and 10 that should not. Opus authors wrote the tasks from the raw chapters, never from the wiki. Fresh Opus checkers judged every key point against the cited pages: 238 were supported, 42 partial and 11 not distinctive, none unsupported, and one prompt leaked its answer. 53 findings were fixed and 1 rejected. `tools/evals.py` validates the tasks (`check --reviewed` is the gate). It also writes the pages each key point should reach (`targets.yaml`) and the skill-creator `evals.json` (50 evals, 322 expectations). `tests/test_evals.py` has 21 tests. Rubrics: `meta/templates/eval-task.md` and `eval-verification.md`. Details are in `log.md` (`eval | Phase 9.1`).

**9.2 Runs** · Sonnet and Opus as consumers
Three conditions:

- with the skill;
- raw chapters plus grep only, which tests whether the compiled wiki beats plain retrieval;
- no skill at all.

Measure whether the right page was reached, answer correctness against the expected points, reads and tokens per answer, and whether every claim in the answer traces to a page the run read. Answers carry no book citations, so each run logs the files it read, as in the 8.1 smoke test. Use `skill-creator`'s benchmark and description-optimization tooling.

**9.3 Grade and analyze** · Opus grades, **Fable** analyzes failures
Fable turns the failures into structural fixes: missing pages, weak aliases, routing gaps, pages that are too long or too thin.

**9.4 Fix and rerun**

**Done when:** the right page is reached in ≤3 reads for ≥90% of tasks, the with-skill condition beats both baselines on correctness, and trigger accuracy is ≥95%.

**9.2 result:** `tools/eval_runs.py` runs each task as a headless `claude -p` session in a sandbox: with the skill, with the raw chapters and grep only, or with nothing. Iteration 1 made 300 runs (50 tasks × 3 configs × Sonnet and Opus) and ran the 20 trigger prompts three times per model. Each run keeps its transcript, the files it read and its answer, all gitignored. Navigation metrics come from the transcripts: Skill, Read, Grep and Glob calls, excluding the task's own files. Details are in `log.md` (`eval | Phase 9.2`).

**9.3 result:** Ten Opus graders scored every answer blind against its key points, with answers from both models and all three configs mixed in each packet. Sonnet tracers checked whether each with_skill and raw_grep claim comes from a file the run read. Fable analyzed iteration 1 (`meta/evals/results/iteration-1-analysis.md`).
- Iteration 1 found:
  - Navigation fell short: 52% and 70% reached the target page within 3 reads.
  - Opus with_skill tied raw_grep (0.92 vs 0.93).
  - Triggers were 19/20 and 18/20.
- The causes were routing, not content: a thin SKILL.md task table, a description without the developer tools, and playbooks read in place of the topic page.

**9.4 result:** The fixes were:
- **SKILL.md:** a three-read rule, 12 new task rows with a "Rules and code" column, and a new description.
- **Wiki:** link and alias fixes on about 30 pages, and four SwiftUI items on the accessibility audit checklist. Every new claim cites the book.

Iteration 2 reran with_skill and carried the baselines, regraded blind. All targets pass for both models:

| Target | Sonnet | Opus |
|---|---|---|
| Target page within 3 reads | 98% | 98% |
| Points, with_skill | 0.94 | 0.94 |
| Points, raw_grep | 0.88 | 0.92 |
| Points, no_skill | 0.64 | 0.70 |
| Triggers | 20/20 | 20/20 |

How firm the win is: graders changed 2–10% of verdicts on the same answers, and the report gives paired 95% intervals. The win over no_skill and Sonnet's win over raw_grep (+0.06, interval +0.03 to +0.09) are clear. Opus's win over raw_grep (+0.02, interval −0.005 to +0.05) is within noise. For Opus the skill mainly saves the search through 1,461 pages.

Left for later (backlog.md):
- with_skill answers labelled book gaps less often than in iteration 1;
- the SKILL.md task rows were tuned on the eval topics, so a held-out task set should confirm them.

Reports are in `meta/evals/results/`; details are in `log.md` (`eval | Phase 9.4`).

## Phase 10: Maintenance (ongoing)

These are Karpathy's three operations, defined in `AGENTS.md`:

- **Ingest:** a new edition of the book goes into `raw/`, is diffed chapter by chapter, and the changed chapters get new cards and digests before the affected pages are updated. A WWDC session or an Apple documentation change gets no source card: it becomes a dated, linked `## Since the book` entry on the pages it affects. Each ingest gets a log entry.
- **Query:** good answers worked out inside the repo are filed back as `playbook` pages.
- **Lint:** run `tools/wiki.py lint` regularly, plus an LLM pass for stale claims, orphans and concepts that lack a page.

Rebuild the skill after every change.

---

## Step → model summary

| #   | Step                                        | Model                                    |
| --- | ------------------------------------------- | ---------------------------------------- |
| 0   | Set up, AGENTS.md v0                        | Opus                                     |
| 1.1 | Repair outline → `toc.yaml`                 | Sonnet + script                          |
| 1.2 | Extraction script                           | Sonnet (writes) → script (runs)          |
| 1.3 | Extraction QA                               | Script + Sonnet (vision)                 |
| 1.4 | Image descriptions                          | Sonnet (vision)                          |
| 2   | Source cards + digests                      | Sonnet (parallel)                        |
| 3   | Ontology, manifest, templates, AGENTS.md v1 | **Fable**                                |
| 4   | Build and lint tooling                      | Sonnet                                   |
| 5.1 | Pilot cluster                               | Opus writes, **Fable** critiques         |
| 5.2 | Topic, playbook, checklist, hub pages       | Opus (parallel)                          |
| 5.2 | API and tool pages                          | Sonnet (parallel)                        |
| 6.1 | Integration, overview, hubs                 | Opus                                     |
| 6.2 | Faithfulness check                          | Sonnet (parallel)                        |
| 6.3 | Adjudicate and fix                          | Opus                                     |
| 6.4 | Coverage check                              | Script + Sonnet                          |
| 7   | Currency pass                               | Opus                                     |
| 8.1 | SKILL.md and description                    | Opus                                     |
| 8.2 | Skill build script                          | Sonnet                                   |
| 9.1 | Eval set                                    | Opus                                     |
| 9.2 | Eval runs                                   | Sonnet + Opus (as consumers)             |
| 9.3 | Grading / failure analysis                  | Opus / **Fable**                         |
| 10  | Maintenance                                 | Sonnet for lint passes, Opus for ingests |

**Where the tokens go:** Sonnet does most of the reading. The ≈400k-token book is read about three times in total, across source cards, the faithfulness check and QA samples. Opus writes the bulk of the pages but reads only the excerpts each page cites. Fable sees about 250k tokens across its three steps.

## Decisions

All four were settled on 2026-11-30 with the recommended option (see [log.md](log.md)).

1. **Skill packaging.** _Recommended:_ a self-contained snapshot built into `dist/` and symlinked into `~/.claude/skills/`. You asked for something installable, and this source rarely changes. _Alternative:_ a pointer skill that reads the live repo, as founder-playbook does.
2. **Ship the raw chapter text inside the skill?** _Recommended for private use:_ yes. Agents can then pull full code samples and exact wording behind a citation. The book is free, but its text is still Jordan Morgan's copyright, so keep that build local and share only a variant without `raw/`.
3. **Currency pass in v1?** _Recommended:_ yes, because the Design book predates Liquid Glass. Skipping it saves one Opus phase but leaves stale design advice unmarked.
4. **Git.** _Settled:_ `.gitignore` keeps the PDF, `raw/chapters/`, `raw/assets/` and `dist/` out of git. Anyone can rebuild them from the free PDF, and the README sends readers to the author's site for it.

## Risks and mitigations

| Risk                                             | Mitigation                                                                                                  |
| ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Extraction defects spread into every later layer | Phase 1 has the strictest gate: automatic checks plus visual comparison before `raw/` is frozen             |
| Invented APIs or code in wiki pages              | Page-level citations, writer ≠ checker, lint that checks citations resolve to real page ranges              |
| Near-duplicates or too many tiny pages           | Manifest fixed in Phase 3 with one owner per page; writers send gaps to the backlog instead of adding pages |
| Stale advice presented as current                | `currency` field, `## Since the book` sections, warning callouts                                            |
| Navigation too expensive for agents              | Hubs, aliases and routing table, with reads and tokens per answer measured in Phase 9                       |
