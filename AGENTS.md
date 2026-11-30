# Best-in-Class iOS wiki: agent instructions

This repo turns Jordan Morgan's book series *A Best-in-Class iOS App* (May 2025 edition) into an **LLM wiki** that coding agents consult while they build, design or review iOS apps, and packages it as an agent skill. You, the agent, maintain the wiki: you ingest the book, compile and link pages, answer questions from them, and keep the wiki healthy. Pattern: [Karpathy's LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). The build plan is in [plan.md](plan.md).

## Non-negotiables

1. **`raw/` is read-only.** Never edit `raw/chapters/` or `raw/assets/` by hand. If extraction is wrong, fix `tools/extract.py` and rebuild.
2. **Every claim cites the book page it comes from.** That covers rules, API names, code and numbers. If you can't point to a page, the claim stays out of `sources/` and `wiki/` and goes to `backlog.md`.
3. **Never rewrite the book to make it current.** Newer information goes in a dated `## Since the book` section with its own sources. The book's claims stay as written.
4. **Keep the book's text out of git.** Paraphrase. Quote at most a sentence where the exact wording matters. Code snippets stay short (about 15 lines) and carry a citation. Mark a snippet you changed with `// Adapted from [@<chapter-id> p.N]`. For a full listing, link to the raw chapter instead of copying it.
5. **Write for an agent that is coding.** Lead with rules and decisions ("If X → do Y"). One rule per bullet. Tables over prose.
6. **Run `uv run tools/wiki.py build` and then `uv run tools/wiki.py lint` after every change.** Lint must end with 0 errors.

## Layers and layout

| Path | What | Who edits |
|---|---|---|
| `raw/best-in-class-ios-58.pdf` | The book. Gitignored; download it from [bestinclassiosapp.com](https://www.bestinclassiosapp.com/#downloads) | human |
| `raw/toc.yaml` | Repaired outline: books, chapters, sections, ids and page ranges. Committed | frozen; changes are a `restructure` |
| `raw/chapters/<chapter-id>.md` | Faithful markdown of one chapter, with page anchors. Gitignored | `tools/extract.py` |
| `raw/assets/pNNNN-k.png` | Images extracted from the PDF. Gitignored | `tools/extract.py` |
| `raw/image-alt.yaml` | Class, alt text and transcription of every image, injected into the chapter files by `extract.py`. See the git question in [backlog.md](backlog.md) | `tools/describe_images.py merge` |
| `sources/<chapter-id>.md` | One source card per chapter | agent |
| `meta/digests/<chapter-id>.json` | Structured extraction per chapter | agent |
| `meta/manifest.yaml` | Every planned wiki page and its owner | agent, human approves |
| `meta/templates/` | Starting point for every card and page | human + agent |
| `meta/evals/` | Eval questions and scores. `runs/` is gitignored | agent |
| `wiki/<slug>.md` | Knowledge pages | agent |
| `index.md` | Catalog of all pages. **Generated** | `build` |
| `overview.md` | Map of the whole wiki | agent |
| `backlog.md` | Gaps, open questions, unverified currency checks | `build` + agent |
| `log.md` | Append-only operations log | agent |
| `tools/` | `extract.py`, `wiki.py`, `build_skill.py` | agent |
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

## Digests

`meta/digests/<chapter-id>.json` is the structured extraction Phase 3 designs the wiki from: shape of the chapter, concepts, APIs taught (and mentioned), rules, code patterns, references to other chapters, synonyms, and version-sensitive claims. Schema: [meta/digests/schema.json](meta/digests/schema.json). Rubric for the agent that writes one: [meta/templates/digest.md](meta/templates/digest.md). `uv run tools/ingest.py check` validates cards and digests: schema, pages inside the chapter, API names that occur in the chapter text, valid chapter ids, no long word-for-word copying, and a size limit that scales with the chapter.

## Wiki pages

- `wiki/` is flat. The slug is lowercase kebab-case and equals the filename; the type goes in frontmatter.
- Every page is listed in `meta/manifest.yaml`, and only the agent assigned to it may write it. If you notice a missing page, add it to `backlog.md`; don't create it.
- One concept per page, at most 150 lines. Link to a concept instead of repeating it.
- Links are relative markdown links: `[Dynamic Type](dynamic-type.md)` inside `wiki/`, `../sources/<chapter-id>.md` to a card. Every page ends with `## Related`.
- Status runs `stub` → `draft` → `reviewed`. Only the human sets `reviewed`.
- `currency` records whether the book's advice still holds: `current`, `updated` or `superseded`.

## Operations

### Ingest a chapter

1. `uv run tools/ingest.py prep <chapter-id>` writes the card skeleton.
2. Read `raw/chapters/<chapter-id>.md` and nothing else from the book.
3. Fill in `sources/<chapter-id>.md` and write `meta/digests/<chapter-id>.json`, following [meta/templates/digest.md](meta/templates/digest.md).
4. `uv run tools/ingest.py check <chapter-id>` must report 0 errors.
5. Append a log entry: `## [YYYY-MM-DD] ingest | <chapter-id>`. A batch of chapters gets one entry.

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
uv run tools/wiki.py build     # regenerate index.md, backlinks, backlog gaps
uv run tools/wiki.py lint      # structure and citation rules; exit 1 on errors
uv run tools/build_skill.py    # wiki → dist/best-in-class-ios
grep "^## \[" log.md | tail    # recent operations
```
