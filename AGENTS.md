# Best-in-Class iOS wiki: agent instructions

This repo turns Jordan Morgan's book series *A Best-in-Class iOS App* (May 2025 edition) into an **LLM wiki** that coding agents consult while they build, design or review iOS apps, and packages it as an agent skill. You, the agent, maintain the wiki: you ingest the book, compile and link pages, answer questions from them, and keep the wiki healthy. Pattern: [Karpathy's LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). The build plan is in [plan.md](plan.md).

## Non-negotiables

1. **`raw/` is read-only.** Never edit `raw/chapters/` or `raw/assets/` by hand. If extraction is wrong, fix `tools/extract.py` and rebuild.
2. **Every claim cites the book page it comes from.** That covers rules, API names, code and numbers. If you can't point to a page, the claim stays out of `sources/` and `wiki/` and goes to `backlog.md`.
3. **Never rewrite the book to make it current.** Newer information goes in a dated `## Since the book` section with its own sources. The book's claims stay as written.
4. **Keep the book's text out of git.** Paraphrase. Quote at most a sentence where the exact wording matters. Code snippets stay short (about 15 lines) and carry a citation. Mark a snippet you changed with `// Adapted from [@<chapter-id> p.N]`. For a full listing, link to the raw chapter instead of copying it.
5. **Write for an agent that is coding.** Lead with rules and decisions ("If X → do Y"). One rule per bullet. Tables over prose.
6. **Run `uv run tools/wiki.py build` and then `uv run tools/wiki.py lint` after every change.** Lint must end with 0 errors. After a change to `meta/manifest.yaml`, so must `uv run tools/manifest.py check`.

## Layers and layout

| Path | What | Who edits |
|---|---|---|
| `raw/best-in-class-ios-58.pdf` | The book. Gitignored; download it from [bestinclassiosapp.com](https://www.bestinclassiosapp.com/#downloads) | human |
| `raw/toc.yaml` | Repaired outline: books, chapters, sections, ids and page ranges. Committed | frozen; changes are a `restructure` |
| `raw/chapters/<chapter-id>.md` | Faithful markdown of one chapter, with page anchors. Gitignored | `tools/extract.py` |
| `raw/assets/pNNNN-k.png` | Images extracted from the PDF. Gitignored | `tools/extract.py` |
| `raw/image-alt.yaml` | Class, alt text and transcription of every image, injected into the chapter files by `extract.py`. See the git question in [backlog.md](backlog.md) | `tools/describe_images.py merge` |
| `sources/<chapter-id>.md` | One source card per chapter. Its `## Derived pages` block is **generated** | agent, `build` |
| `meta/digests/<chapter-id>.json` | Structured extraction per chapter | agent |
| `meta/manifest.yaml` | Every wiki page, planned before it is written: type, sources, links, writing batch | agent, human approves |
| `meta/templates/` | Starting point for every card and page, one per page type | human + agent |
| `meta/evals/` | Eval questions and scores. `runs/` is gitignored | agent |
| `wiki/<slug>.md` | Knowledge pages | agent |
| `index.md` | Catalog of all pages. **Generated** | `build` |
| `overview.md` | Map of the whole wiki | agent |
| `backlog.md` | Gaps, open questions, unverified currency checks | `build` + agent |
| `log.md` | Append-only operations log | agent |
| `tools/` | `extract.py`, `ingest.py`, `manifest.py`, `wiki.py`, `build_skill.py` | agent |
| `tests/` | `test_wiki.py`: one test per lint rule, on a tiny fixture repository | agent |
| `dist/` | The built skill. Gitignored | `build_skill.py` |

Layers: `raw/` is the source of truth and nobody edits it. `sources/` and `wiki/` belong to the LLM. This file is the schema, and `CLAUDE.md` only imports it.

Directories are flat. Categorize through frontmatter, never through folders. Never edit text between `<!-- generated:… -->` markers by hand.

## The book

The PDF has 1,461 pages, and the PDF page index equals the printed page number, so every page reference in this repo is both.

| Key | Part | Pages |
|---|---|---|
| `intro` | Introduction (the printed contents `intro-contents` is pp. 1–5) | 1–15 |
| `a11y` | Book One: Accessibility | 16–386 |
| `design` | Book Two: Design | 387–605 |
| `ux` | Book Three: User Experience | 606–1011 |
| `tech` | Book Four: iOS Technologies and Frameworks | 1012–1420 |
| `journal` | The Journal: Quick Tips from over a Decade of iOS Development | 1421–1461 |

What to know when you read it:

- Most chapters run intro → "How it Works" → "Tips" → "Three Key Takeaways". Book Two (Design), the Journal, the epilogues and the introduction chapters have no takeaways; Design chapters end with a "The TL;DR" section instead.
- Chapters start mid-page. A chapter's heading usually follows the previous chapter's takeaways on the same page (p. 34 ends `a11y-basics` and starts `a11y-voiceover`), so neighbouring chapters share a boundary page. Split chapters at the heading, never at a page break.
- The PDF outline is wrong in places. Trust `raw/toc.yaml`, not the PDF bookmarks.
- The book predates iOS 26. Advice on bars, materials, navigation chrome and Siri/App Intents may be stale. Treat anything tied to an iOS version as version-sensitive.

## Chapter ids

A chapter id is `<book-key>-<slug>`: lowercase ASCII, kebab-case. It is the filename in `raw/chapters/`, `sources/` and `meta/digests/`, and the key in every citation.

- The slug is the 1–3 words an agent would search for. Drop leading articles, punctuation, and the domain word the prefix already says ("Accessibility" in an `a11y-` id).
- Names written in CamelCase become one word (`CKSyncEngine` → `cksyncengine`, `WidgetKit` → `widgetkit`). Multi-word names get hyphens (`App Clips` → `app-clips`, `SF Symbols` → `sf-symbols`).
- A book's closing chapter is `<book-key>-epilogue`, whatever its title ("Always Onward" closes Book Four: `tech-epilogue`). Text between a book heading and its first chapter is `<book-key>-intro` (the Journal's preface, pp. 1421–1422: `journal-intro`). The printed contents is `intro-contents`.
- Ids are fixed once `raw/toc.yaml` is committed. Renaming one is a `restructure`: rewrite every citation and link, and log it.

| Chapter title | Id |
|---|---|
| Developing an Accessibility Mindset | `a11y-mindset` |
| The 10,000 Foot View: Basics | `a11y-basics` |
| The Rotor Control | `a11y-rotor` |
| Dynamic Type | `a11y-dynamic-type` |
| Epilogue: Are You Done? | `a11y-epilogue` |
| Color | `design-color` |
| Context Menus | `ux-context-menus` |
| Localization and Internationalizations | `ux-localization` |
| CKSyncEngine | `tech-cksyncengine` |
| simctl | `journal-simctl` |

### `raw/toc.yaml`

```yaml
pdf: best-in-class-ios-58.pdf
pages: 1461
books:
  - key: a11y
    title: "Book One: Accessibility"
    pages: [16, 386]
    chapters:
      - id: a11y-voiceover
        title: VoiceOver
        pages: [34, 50]          # shares p.34 with a11y-basics and p.50 with a11y-rotor
        sections:                # flat, in reading order; level 1 = child of the chapter
          - {title: How it Works, page: 35, level: 1}
          - {title: Tips, page: 36, level: 1}
          - {title: Screen Curtain, page: 41, level: 2}
          - {title: Three Key Takeaways, page: 50, level: 1}
```

Invariants: the first chapter starts on p. 1 and the last ends on p. 1461; each chapter starts on the page where the previous one ends or on the next page; no page is skipped; ids are unique and follow the rules above; section pages fall inside their chapter and never decrease.

### `raw/chapters/<chapter-id>.md`

```markdown
---
id: a11y-voiceover
title: VoiceOver
book: a11y
pages: [34, 50]
---

<a id="p34"></a>
# VoiceOver
…
<a id="p35"></a>
## How it Works
```

Chapter title is `#`, level-1 sections are `##`, level-2 sections are `###`. Every page the chapter touches gets an anchor `<a id="pNNN"></a>` (no zero padding) where its text begins. Code is fenced as ` ```swift `. Image links point to `../assets/pNNNN-k.png` (zero-padded to four digits, `k` counts images on the page) and carry alt text. A `> Transcription:` blockquote right under the link holds the text of the image (all of it for diagrams and code screenshots; most slides and screenshots have one too). Descriptions keep the book's typos. Where an image contradicts the book's text, the text wins and the clash is listed in [backlog.md](backlog.md).

## Citations

Wiki pages and source cards cite chapters by id, with a page locator:

| Form | Example |
|---|---|
| One page | `[@a11y-dynamic-type p.208]` |
| Page range | `[@a11y-dynamic-type pp.208-210]` |
| Several | `[@a11y-voiceover p.42; @a11y-rotor pp.51-53]` |

- A locator is always required. To cite a whole chapter, give its full range.
- Use a hyphen-minus in ranges and no spaces inside a locator. Lint parses `\[@[a-z0-9-]+ (p\.\d+|pp\.\d+-\d+)(; @[a-z0-9-]+ (p\.\d+|pp\.\d+-\d+))*\]`.
- The pages must fall inside the chapter's range in `raw/toc.yaml`. A shared boundary page counts for both chapters.
- Put the citation at the end of the bullet or sentence it supports. When a whole section rests on one range, put a scope line under the heading instead: `> Source: [@ux-search pp.706-712]`.
- For the full text behind a citation, link the page anchor: `[full listing](../raw/chapters/ux-search.md#p712)`. These links only resolve where `raw/` has been built.
- Sources outside the book appear only in `## Since the book` sections and in `backlog.md`, as a markdown link plus the date you checked it: `([Apple: <page title>](https://developer.apple.com/…), checked YYYY-MM-DD)`.

## Source cards

There is one card per chapter in `raw/toc.yaml`, except `intro-contents`. The format is [meta/templates/source.md](meta/templates/source.md). `uv run tools/ingest.py prep <id>` writes the skeleton: frontmatter, links, section map and the generated block come from `raw/toc.yaml`, and the agent fills in only `frameworks`, the summary, the takeaways and optional notes.

- The filename and `id` are the chapter id. `pages` and `title` come from `raw/toc.yaml`.
- `frameworks` is a list: `swiftui`, `uikit`, both, or `[]` when the chapter shows no UI-framework code.
- The summary is 3–5 sentences: what the chapter teaches, which APIs it centers on, and what it assumes.
- Paraphrase the chapter's "Three Key Takeaways", each with its page. A chapter without a takeaways section (Design, Journal, epilogues, introduction) says so and lists 1–5 main points instead; for Design chapters they come from the closing "The TL;DR".
- The section map lists every section in `raw/toc.yaml` with its page, linked to the raw anchor.
- The card holds no rules or code. Those go in the digest and then in wiki pages.
- `## Derived pages` holds only the generated block. `build` fills it with the wiki pages whose `sources` cite the chapter, with the type and the cited pages, so a changed chapter leads to the pages to update.

## Digests

`meta/digests/<chapter-id>.json` is the structured extraction Phase 3 designs the wiki from: shape of the chapter, concepts, APIs taught (and mentioned), rules, code patterns, references to other chapters, synonyms, and version-sensitive claims. Schema: [meta/digests/schema.json](meta/digests/schema.json). Rubric for the agent that writes one: [meta/templates/digest.md](meta/templates/digest.md). `uv run tools/ingest.py check` validates cards and digests: schema, pages inside the chapter, API names that occur in the chapter text, valid chapter ids, no long word-for-word copying, and a size limit that scales with the chapter.

## Wiki pages

A page holds one concept and is written for an agent that is about to write or review code. `wiki/` is flat, and the slug is the filename.

### Page types

| Type | One per | Question it answers | What it holds |
|---|---|---|---|
| `hub` | domain, plus `ipad` | Where do I start? | Routes common tasks to pages and lists every page of the domain |
| `topic` | feature, concept or design principle | What should I do, and why? | Rules first, then the mechanism, minimal code for both frameworks, pitfalls, how to test |
| `api` | type, protocol or modifier family, or one framework's implementation of a feature | How do I call it? | Symbol table, the smallest working example, gotchas |
| `playbook` | task that spans pages | In what order? | Numbered steps, each linked to the page with the detail |
| `checklist` | kind of review | Is it right? | Items a reviewer can verify, each cited and linked |
| `tool` | developer tool, command or Xcode workflow | How do I test or debug it? | Commands as the book prints them, and how to read the result |

- **Topic or api?** Rules, decisions and the two frameworks side by side belong on the topic page. An api page exists only when the book's API detail would not fit there, or when several topics share the API (`NSUserActivity`, `Transferable`). Most features have no api page.
- Playbooks and checklists hold no knowledge of their own. Every step and every item cites the book and links to the page that explains it.
- Each type has a template in `meta/templates/` with a fixed set of `##` headings in a fixed order. Drop an optional section that would be empty. Add no others, except `## Since the book`, which goes right before `## Related`.

### Frontmatter

| Field | Values | Notes |
|---|---|---|
| `type` | `hub`, `topic`, `api`, `playbook`, `checklist`, `tool` | |
| `title` | text | An api page's title is the symbol as the book spells it |
| `summary` | one line, at most 200 characters | Shown in `index.md`. State the rule or the answer, never "this page covers" |
| `aliases` | list | Every term that should lead here: API names as the book spells them, synonyms, older names |
| `domains` | `accessibility`, `design`, `ux`, `technologies`, `tooling`, `general` | One or more. `general` is for pages about the book itself |
| `frameworks` | `swiftui`, `uikit` | `[]` when the page shows no framework code |
| `platforms` | `iphone`, `ipad` | Both by default. `[ipad]` for advice that applies to iPad only |
| `sources` | `<chapter-id> p.N` or `<chapter-id> pp.N-M` | The book pages the page may cite. Equal to the manifest entry |
| `currency` | `unchecked`, `current`, `updated`, `superseded` | See [Currency](#currency) |
| `currency_checked` | date | Added when `currency` leaves `unchecked` |
| `status` | `stub`, `draft`, `reviewed` | Only the human sets `reviewed` |
| `last_reviewed` | date | The day the page was last written or checked against the book |

Copy `type`, `title`, `aliases`, `domains`, `frameworks`, `platforms` and `sources` from the manifest entry. The writer may sharpen `summary`. There is no `related` field: links live in the body, under `## Related`.

### Writing a page

- A page has at most 150 lines, frontmatter included. If the content does not fit, the page holds more than one concept: move depth to its api page, or propose a split in `backlog.md`.
- Every rule, number, API name and snippet carries a citation that lies inside the page's `sources`. If the page needs another page of the same chapter, widen the range in the manifest and the frontmatter in the same change. A claim from a chapter the page was not given goes to `backlog.md`.
- Spell API names as the book does. Where the book prints a typo or a truncated name (the source card's Notes list them), use the correct name and mention the printed form once.
- Where the book contradicts itself, or its code does not match its prose, say so under Pitfalls or Gotchas with both page references. Text beats images (see [backlog.md](backlog.md)).
- When the book shows both frameworks, show SwiftUI first, then UIKit. The sentence that introduces a snippet carries its citation.
- Link to a concept instead of repeating it. Links are relative: `[Dynamic Type](dynamic-type.md)` inside `wiki/`, `../sources/<chapter-id>.md` to a card.
- A page links to every page its manifest entry lists under `links`, and ends with `## Related`, where each entry says what the reader finds there. Linking to a planned page that does not exist yet is fine.
- A hub lists every page of its domain.

### Slugs and aliases

- A slug is lowercase kebab-case and never equals a chapter id. Topics, tools and hubs get the name an agent would search for (`voiceover-rotor`, `simctl`). A playbook starts with a verb (`make-a-list-cell-accessible`). A checklist ends in `-checklist`.
- An api page's slug is its central symbol in lowercase, written as one word like a chapter id: `undomanager`, `uiaccessibilitycustomrotor`, `accessibilityrotor`. An agent that knows the symbol can open `wiki/<symbol>.md` without searching. A page about a family of symbols, or about one framework's side of a feature, gets a descriptive slug instead (`haptic-feedback-generators`, `state-restoration-uikit`).
- An alias belongs to exactly one page, compared without case. That page is where a search for the term should land; other pages link to it. Find the owner with `rg -i '^aliases:.*<term>' wiki/`.

### Currency

`currency` records whether the book's advice still holds. The book's own claims are never edited to match newer iOS versions.

| Value | Meaning | The page shows |
|---|---|---|
| `unchecked` | Not yet compared with current Apple documentation. The default for a new page | nothing extra |
| `current` | Checked: the advice still holds | nothing extra |
| `updated` | Checked: the advice holds, and newer APIs or behavior exist | `## Since the book` |
| `superseded` | Checked: the page's central advice no longer applies | a callout under the title and `## Since the book` |

- `## Since the book` holds dated bullets, each with its source: `- **iOS 26:** what changed. ([Apple: <page title>](https://developer.apple.com/…), checked YYYY-MM-DD)`.
- The callout is one line: `> **Superseded.** <what no longer applies>. See [Since the book](#since-the-book).`
- A playbook or checklist takes the worst value among the pages it links to.
- `uv run tools/manifest.py risk` lists the pages whose cited book pages hold high-risk version-sensitive claims.

## The manifest

`meta/manifest.yaml` lists every wiki page before it is written. It is the contract between writers that work in parallel: each page has one entry and one owner, and no page exists outside it.

```yaml
pilot: [accessibility, voiceover-rotor]     # pages written first, to test the templates
clusters:
  - id: a11y-rotor-actions                  # one writing batch: pages that one writer keeps consistent
    title: Rotor, actions and custom content
    domains: [accessibility]                # default for the pages below
    pages:
      - slug: voiceover-rotor
        type: topic
        title: The VoiceOver rotor
        summary: "System rotors only list elements with the matching trait. …"
        aliases: [Rotor Control, SystemRotorType, dead rotor]
        frameworks: [swiftui, uikit]
        sources: [a11y-rotor pp.50-53, a11y-rotor pp.68-70]       # book pages the page may cite
        links: [uiaccessibilitycustomrotor, accessibility-traits]  # pages it must link to
        notes: "…"                          # optional: what belongs on another page, errata to mention
```

- A page inherits `domains` from its cluster and `platforms: [iphone, ipad]` unless it sets its own.
- Change the manifest first, then the wiki. That holds for adding, renaming, splitting, merging and dropping a page. A rename, split or merge is a `restructure`: rewrite the links and aliases that point to the page, and log it.
- A writer never adds a page. A page that seems to be missing goes under "Missing pages" in `backlog.md`, with the chapter and pages it would cite.
- `uv run tools/manifest.py check` validates slugs, types, domains, page ranges against `raw/toc.yaml`, links, alias ownership, one hub per domain, and that every chapter is cited. Where `raw/chapters/` is built, it also looks for every API-like alias in the cited chapters.
- `uv run tools/manifest.py coverage` compares the manifest with the digests: concepts and APIs that no hub, topic, api or tool page covers, APIs that are no page's alias, and book pages that nothing cites. Playbooks and checklists do not count as coverage.

## Operations

### Ingest a chapter

1. `uv run tools/ingest.py prep <chapter-id>` writes the card skeleton.
2. Read `raw/chapters/<chapter-id>.md` and nothing else from the book.
3. Fill in `sources/<chapter-id>.md` and write `meta/digests/<chapter-id>.json`, following [meta/templates/digest.md](meta/templates/digest.md).
4. `uv run tools/ingest.py check <chapter-id>` must report 0 errors.
5. Append a log entry: `## [YYYY-MM-DD] ingest | <chapter-id>`. A batch of chapters gets one entry.

### Compile a cluster

One writer takes one cluster of the manifest and writes all of its pages.

1. `uv run tools/manifest.py show <cluster-id>` prints the entries and the files to read.
2. Read the template of each page type, the source cards and digests of the cited chapters, and the cited pages of the raw chapters. Read the cards' Notes: they list the book's typos and contradictions. Read nothing else from the book.
3. Write each page from its template, following [Writing a page](#writing-a-page). Start from the digest's rules for the cited pages, then check each one against the raw text before it goes on the page. The digest is a selection, and nobody has verified its wording.
4. Write only the pages of your cluster. Link to pages of other clusters by slug, whether or not they exist yet.
5. Run `build`, then `uv run tools/wiki.py lint <cluster-id>`, and fix every error in your pages. With a name, lint reports only those pages (a slug or a cluster id). A link to a planned page that does not exist yet is a warning.
6. Append a log entry: `## [YYYY-MM-DD] compile | <cluster-id>`. Gaps you noticed go to `backlog.md`.

### Query: answer a question from the wiki

1. Find the pages. Start at the domain's hub or search: `rg -i '<term>' index.md` for titles and summaries, `rg -i '^aliases:.*<term>' wiki/` for API names and synonyms. An api page can be opened directly as `wiki/<symbol in lowercase>.md`.
2. Read the page, then the pages it links to if the answer needs them. Open the source card or the raw chapter only for exact wording or a full code listing.
3. Answer in this order: the rule or decision, the steps or code, the pitfalls. Cite the wiki pages and keep their book citations.
4. Respect `currency`. Pass on a `superseded` callout and the `## Since the book` notes. For an `unchecked` page, say that the advice is the book's, as of May 2025 (iOS 18).
5. If the wiki does not cover part of the question, say so. You may add what you know, labelled **"Outside the wiki (unverified)"** and kept apart from cited claims. The page `book-scope` lists the frameworks the book leaves out.
6. Append a log entry: `## [YYYY-MM-DD] query | <question in a few words>`. Put uncovered parts under "Missing pages" or "Open questions" in `backlog.md`.
7. File a good answer back. If the answer joined several pages into steps that no playbook has, add it as a `playbook`: put an entry in the manifest (cluster, `sources`, `links`), write the page from the template with a citation on every step, run `check`, `build` and `lint`. An answer that only repeats one page is not filed.

When the installed skill consults this wiki from another project, the wiki is read-only: skip steps 6 and 7 and report gaps in the answer.

### Lint: health check

1. Run `uv run tools/wiki.py build`, then `uv run tools/wiki.py lint`, and fix every error. Lint includes `tools/manifest.py check`. `lint <slug-or-cluster-id> …` reports only those pages. `lint --complete` also makes every unwritten manifest page an error; it is the gate for the end of Phase 5. Pages with `status: stub` skip the required sections, the citation, planned-link and hub checks. What lint checks:

   | Check | Severity |
   |---|---|
   | Frontmatter: every field present and valid, no unknown field, and `type`, `title`, `aliases`, `domains`, `frameworks`, `platforms`, `sources` equal to the manifest entry | error |
   | Headings: one `# Title` that repeats `title`; only the `##` sections of the page's type, in template order, the required ones present, `## Related` last | error |
   | An empty `##` section | warning |
   | At most 150 lines, balanced code fences, no `<!-- -->` template comment left in | error |
   | Citations: syntax, known chapter id, pages inside the chapter and inside the page's `sources`, at least one per page | error |
   | A `sources` range that no citation touches | warning |
   | A list item under Rules, Pitfalls, Gotchas, Tips, Principles, When to use, Checks or Steps, or a table row under Symbols or Usage, with no citation. A `> Source:` line under a heading covers the items below it | warning |
   | Prose copied word for word from a cited chapter, outside quotation marks and code: 12 words in a row, or 25 | warning, error |
   | Links: the file exists, the anchor resolves (`raw/chapters/<id>.md#pN` must be a page of the chapter), and every link planned in the manifest is present | error |
   | A link to a planned page that is not written yet | warning |
   | An external link outside `## Since the book`; a `## Since the book` bullet without an Apple link and `checked YYYY-MM-DD` | warning; error |
   | `currency`: `updated` and `superseded` need `## Since the book`, anything but `unchecked` needs `currency_checked`, `superseded` needs the callout | error |
   | A hub that misses a page of its domain (the `ipad` hub: an iPad-only page) | error |
   | A file in `wiki/` that the manifest does not list | error |
   | A manifest page that is not written yet | warning; error with `--complete` |
   | A page without an inbound link (hubs are exempt) | warning |
   | A broken link in `index.md`, `overview.md` or `backlog.md` | error |
   | A generated block that `build` would change | warning |

   Checks that read the book (copy detection, raw anchors) are skipped where `raw/chapters/` has not been built. `uv run --with pytest --with pyyaml pytest tests/` runs the tests of these rules.
2. Make a semantic pass over the pages changed since the last lint (see `log.md`). Look for pages that contradict each other, a rule that says more than its cited page, the same concept on two pages, links that should exist, and pages whose `currency` is older than the newest iOS release.
3. Fix what you can, put the rest in `backlog.md`, and log the pass: `## [YYYY-MM-DD] lint | <scope>`.

### Check currency

1. Take the page's version-sensitive claims from the digests of its cited chapters (`version_sensitive`, by page), highest risk first.
2. Check each one against current Apple documentation (`ctx7`, developer.apple.com, WWDC session pages).
3. Leave the book's claims as written. Add `## Since the book` where something changed, set `currency` and `currency_checked`, and add the callout for `superseded`.
4. A claim you could not verify goes under "Unverified currency checks" in `backlog.md`.
5. Log it: `## [YYYY-MM-DD] currency | <pages or cluster>`.

A new Apple release, WWDC session or documentation change is handled the same way: it becomes a dated `## Since the book` entry on the pages it affects, not a source card.

### Ingest a new edition of the book

1. Put the new PDF in `raw/`. Extract it into a second directory (`uv run tools/extract.py --out <dir>`) and compare it with the current `raw/chapters/`, chapter by chapter.
2. Update `tools/build_toc.py` and `raw/toc.yaml` for new, removed and moved chapters. Page numbers will shift: this is a `restructure`, and every citation, `sources` entry and digest page of an affected chapter has to be rewritten.
3. Re-ingest each chapter whose text changed (card and digest).
4. Add manifest entries for new material, then update or write the affected pages.
5. Run `uv run tools/manifest.py check` and `coverage`, then `build` and `lint`. Log one `ingest` entry for the edition.

## Log

`log.md` is append-only, with the newest entry at the bottom. Each entry is a heading line and a few short bullets: what changed, which files, the judgment calls you made, and anything left open (which also goes to `backlog.md`).

```
## [YYYY-MM-DD] <operation> | <subject>
```

| Operation | Use it for |
|---|---|
| `setup` | Repository structure, tooling setup |
| `decision` | A choice that settles an open question or changes the plan |
| `ingest` | Raw extraction, source cards and digests, later a new source or edition |
| `design` | Ontology, manifest, templates, schema |
| `compile` | Writing wiki pages |
| `integrate` | Cross-page passes: terminology, merges, hubs, overview |
| `verify` | Faithfulness and coverage checks, and their fixes |
| `currency` | Checks against current Apple documentation |
| `skill` | Building or changing the packaged skill |
| `eval` | Eval authoring, runs and analysis |
| `query` | Answering a question from the wiki |
| `lint` | Health checks |
| `restructure` | Renames, merges, splits, id changes |

## Commands

```bash
uv run tools/extract.py        # PDF → raw/chapters, raw/assets
uv run tools/verify_extract.py check   # coverage, structure, code and indentation checks on raw/chapters; exit 1 on errors
uv run tools/describe_images.py status # image descriptions: batches, checks, merge into raw/image-alt.yaml (see the module docstring)
uv run tools/ingest.py status  # source cards and digests: done / invalid / started / missing (also: ids, prep, check, format, stats)
uv run tools/manifest.py check # the page manifest: structure, page ranges, links, aliases; exit 1 on errors
uv run tools/manifest.py coverage  # what the digests teach that no planned page covers (also: risk, stats, show)
uv run tools/wiki.py build     # regenerate index.md, the cards' derived pages, backlog gaps
uv run tools/wiki.py lint      # structure, citation and link rules; exit 1 on errors (also: lint <slug|cluster>, lint --complete)
uv run --with pytest --with pyyaml pytest tests/   # tests of the lint rules
uv run tools/build_skill.py    # wiki → dist/best-in-class-ios
grep "^## \[" log.md | tail    # recent operations
```
