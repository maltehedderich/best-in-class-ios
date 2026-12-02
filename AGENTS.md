# Best-in-Class iOS wiki: agent instructions

This repo turns Jordan Morgan's book series *A Best-in-Class iOS App* (May 2025 edition) into an **LLM wiki** that coding agents consult while they build, design or review iOS apps, and packages it as an agent skill. You, the agent, maintain the wiki: you ingest the book, compile and link pages, answer questions from them, and keep the wiki healthy. Pattern: [Karpathy's LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). The build plan is in [plan.md](plan.md).

## Non-negotiables

1. **`raw/` is read-only.** Never edit `raw/chapters/` or `raw/assets/` by hand. If extraction is wrong, fix `tools/extract.py` and rebuild.
2. **Every claim cites the book page it comes from.** That covers rules, API names, code and numbers. If you can't point to a page, the claim stays out of `sources/` and `wiki/` and goes to `backlog.md`.
3. **Never rewrite the book to make it current.** Newer information goes in a dated `## Since the book` section with its own sources. The book's claims stay as written.
4. **Keep the book's text out of git.** Paraphrase. Quote at most a sentence where the exact wording matters. Code snippets stay short (about 15 lines) and carry a citation. For a full listing, link to the raw chapter instead of copying it.
5. **Code comes from the book.** A snippet shows what the cited pages print, shortened if need be. Never fix its logic, translate it to the other framework or add an API the pages do not print. Nobody compiles the code here, so a writer's fix goes unverified. Rules: [Code](#code).
6. **Write for an agent that is coding, designing or reviewing.** Lead with rules and decisions ("If X → do Y"). One rule per bullet. Tables over prose.
7. **Run `uv run tools/wiki.py build` and then `uv run tools/wiki.py lint` after every change.** Lint must end with 0 errors. After a change to `meta/manifest.yaml`, so must `uv run tools/manifest.py check`.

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
| `meta/verify/` | Faithfulness check: one report per cluster in `reports/` (findings, not edits), one decision per finding in `decisions/`, and the merged `report.md` (generated) | agent, `tools/faithfulness.py merge` |
| `meta/verify/currency/` | Currency pass: `facts.md` (cross-cutting changes since the book, with their Apple sources) and one report per cluster (a verdict for every version-sensitive claim and open question of its pages); the merged `meta/verify/currency.md` (generated) | agent, `tools/currency.py merge` |
| `meta/verify/coverage/` | Coverage check: one report per batch of chapters (a verdict for every takeaway and Tips section, with the gaps and, later, how each was resolved), and the merged `meta/verify/coverage.md` (generated) | agent, `tools/coverage.py merge` |
| `meta/evals/` | The eval set: `tasks/<book>.yaml` (tasks written from the raw chapters), `files/` (code the tasks hand over), `review/` (a fresh checker's verdicts), `triggers.json` (prompts that should and should not load the skill), the generated `targets.yaml` and `evals.json`, `grading/` (the graders' verdicts per run batch), `trace/` (the claim-traceability checks), `results/` (one committed report per eval iteration, without answer text). `runs/` is gitignored | agent, `tools/evals.py`, `tools/eval_runs.py` |
| `wiki/<slug>.md` | Knowledge pages | agent |
| `index.md` | Catalog of all pages. **Generated** | `build` |
| `overview.md` | Map of the whole wiki | agent |
| `backlog.md` | Gaps, open questions, suspected book errors, unverified currency checks | `build` + agent |
| `log.md` | Append-only operations log | agent |
| `skill/SKILL.src.md` | The skill's entry point: description, routing, lookup protocol, how to apply the guidance. `build_skill.py` copies it to the bundle's root as `SKILL.md`; its paths point into `references/`. Only the bundle may hold a file named `SKILL.md`: `npx skills add` scans the repository and would install a second one of the same name, without `references/` | agent |
| `skill/LICENSE.txt` | The skill's terms, which `SKILL.md`'s `license` field names. `build_skill.py` copies it to the bundle's root | human |
| `LICENSE` | MIT for `tools/`, `tests/` and `.github/`; the content is not under an open source license | human |
| `tools/` | `extract.py`, `ingest.py`, `manifest.py`, `wiki.py`, `faithfulness.py`, `coverage.py`, `currency.py`, `build_skill.py`, `evals.py`, `eval_runs.py` | agent |
| `tests/` | `test_wiki.py`: one test per lint rule, on a tiny fixture repository; `test_faithfulness.py`, `test_coverage.py`, `test_currency.py` for the three checks, `test_build_skill.py` for the skill build and the marketplace, `test_evals.py` for the eval set, `test_eval_runs.py` for the eval runs and their grading | agent |
| `dist/` | Local skill builds, with the book's text where `raw/` is built. Gitignored. A build with the book's text goes nowhere else in the repo: `build_skill.py` refuses | `build_skill.py` |
| `skills/best-in-class-ios/` | The built skill without the book's text (`--no-raw`), committed: `npx skills add`, the marketplace and tarball installs read it from `main`. **Generated**: never edit it by hand | `build` |
| `.claude-plugin/marketplace.json` | Claude Code marketplace `maltehedderich` with one plugin, `best-in-class-ios`, whose source is `skills/best-in-class-ios/`. No `version`, so each change to that folder is an update | agent |
| `.github/workflows/ci.yml` | CI on every pull request and push to `main`: `build` must change nothing (generated blocks and `skills/`), then `lint` and the tests. Read-only token. `.github/dependabot.yml` keeps its pinned actions current | agent |

Layers: `raw/` is the source of truth and nobody edits it. `sources/` and `wiki/` belong to the LLM. This file is the schema, and `CLAUDE.md` only imports it.

Directories are flat. Categorize through frontmatter, never through folders. Never edit text between `<!-- generated:… -->` markers, or anything in `skills/`, by hand.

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
| `topic` | feature, concept or design principle | What should I do, and why? | Rules first, then the mechanism, minimal code for each framework the book shows, pitfalls, how to test |
| `api` | type, protocol or modifier family, or one framework's implementation of a feature | How do I call it? | Symbol table, the smallest working example, gotchas |
| `playbook` | task that spans pages | In what order? | Numbered steps, each linked to the page with the detail |
| `checklist` | kind of review | Is it right? | Items a reviewer can verify, each cited and linked |
| `tool` | developer tool, command or Xcode workflow | How do I test or debug it? | Commands as the book prints them, and how to read the result |

- **Topic or api?** Rules, decisions and the two frameworks side by side belong on the topic page. An api page exists only when the book's API detail would not fit there, or when several topics share the API (`NSUserActivity`, `Transferable`). Most features have no api page.
- Playbooks and checklists hold no knowledge of their own. Every step and every item cites the book and links to the page that explains it: a topic, api or tool page whose `sources` include the book pages the step or item cites. The manifest's `sources` tell you which page that is. If the cited pages are split across the `sources` of two pages, link both. If that page only gives an overview and the fix is on another page, link both: the reader needs the page with the fix. If no planned page cites them, keep the step or item, link the closest page, and list the gap under "Missing pages" in `backlog.md`. Another playbook or checklist is never the explaining link; it goes under Done when or Related.
- **Playbooks.** The decision that changes the route comes first, under Before you start. It is often the framework, sometimes the approach: a SwiftUI control can get a stock control as a stand-in, or modifiers on the view itself. Each of its bullets names the steps it adds, replaces or skips: "If the control is SwiftUI → do step 1, then go to step 6."
- A playbook step holds the rule in a sentence or two, then the API for each framework; detail stays on the linked page. A step that applies to one framework says so in its bold action: `1. **Make it an element (UIKit).** …`. Where both frameworks have an API for the step, name both, each with its citation. Where one book page prints both, one citation covers both.
- **Checklists.** An item that can only be verified in the running app (with VoiceOver, a device setting or a tool) starts with `**Run:**`. On a design review, an item that can only be verified in the design file or a mockup starts with `**Mockup:**`. An item without either marker can be verified from the code. Split an item that is part code, part running app into two items. A reviewer who has only the code reports `**Run:**` and `**Mockup:**` items as "not verified", never as passed. An item for advice the book hedges ("consider", "prefer", "can", "probably", or the author's own preference) starts with `**Consider:**`, after `**Run:**` or `**Mockup:**` where one applies: a reviewer reports a miss as a suggestion, never as a fail, and the checklist's How to use says so.
- Each type has a template in `meta/templates/` with a fixed set of `##` headings in a fixed order. Drop an optional section that would be empty. Add no others, except `## Since the book`, which goes right before `## Related`.
- The templates are locked since the pilot (Phase 5.1). Changing one is a `design` operation: log it, bring every page of that type in line, and run a full `lint`.

### Frontmatter

| Field | Values | Notes |
|---|---|---|
| `type` | `hub`, `topic`, `api`, `playbook`, `checklist`, `tool` | |
| `title` | text | An api page's title is the symbol as the book spells it |
| `summary` | one line, at most 200 characters | Shown in `index.md`. State the rule or the answer, never "this page covers". Equal to the manifest entry |
| `aliases` | list | Every term that should lead here: API names as the book spells them, synonyms, older names |
| `domains` | `accessibility`, `design`, `ux`, `technologies`, `tooling`, `general` | One or more. `general` is for pages about the book itself |
| `frameworks` | `swiftui`, `uikit` | The frameworks the page's advice applies to. `[]` when the page is not about framework code (design principles, tools), also when it only mentions a framework as a design tool. A page may apply to both and show code for one only: see [What the book leaves out](#what-the-book-leaves-out) |
| `platforms` | `iphone`, `ipad` | Both by default. `[ipad]` for advice that applies to iPad only |
| `sources` | `<chapter-id> p.N` or `<chapter-id> pp.N-M` | The book pages the page may cite. Equal to the manifest entry |
| `currency` | `unchecked`, `current`, `updated`, `superseded` | See [Currency](#currency) |
| `currency_checked` | date | Added when `currency` leaves `unchecked` |
| `status` | `stub`, `draft`, `reviewed` | Only the human sets `reviewed` |
| `last_reviewed` | date | The day the page was last written or checked against the book |

Copy `type`, `title`, `summary`, `aliases`, `domains`, `frameworks`, `platforms` and `sources` from the manifest entry; lint compares them. The writer may sharpen `summary`, and then writes the same text into the manifest entry in the same change. There is no `related` field: links live in the body, under `## Related`.

### Writing a page

- A page has at most 150 lines, frontmatter included; `## Since the book` and the `currency_checked` line are left out. That section has its own limit of 20 lines, so a currency check never pushes book content off a page. If the content does not fit, the page holds more than one concept: move depth to its api page, or list the page as a split candidate instead of cutting rules (see [Compile a cluster](#compile-a-cluster), step 6).
- Every rule, number, API name and snippet carries a citation that lies inside the page's `sources`. If the page needs another page of the same chapter, widen the range, or add a second range of that chapter, in the manifest and the frontmatter in the same change. A claim from a chapter the page was not given goes to `backlog.md`. One exception: a contradiction about, or a second spelling of, an API in the page's `aliases` goes on the page even from another chapter; add that range to the manifest and the frontmatter.
- Navigation is not a claim. A sentence that only sends the reader to another page (``"`.isTabBar` is on [Accessible custom tab bars](custom-tab-bar-accessibility.md)."``) needs no citation, and may name an API or a page title outside the page's `sources`. It says nothing about the API except where to find it.
- A table carries its citations in a Page column, or in the sentence that introduces it when every row rests on the same pages. A table row is a claim: a route with no citable page goes in a sentence under the table.
- Spell API names as the book does. Where the book prints a typo or a truncated name (the source card's Notes list them), use the correct name and mention the printed form once. That holds when the Notes call it a slip and the book prints the intended form somewhere (in the same sample, a file name, another chapter): `ORDAssetFetch` becomes `ODRAssetFetch`, the name of its file. A Notes entry that records a form "as printed" (`⌘+R` for redo), or whose fix would need an API the book does not print (`DispatchQueue.global.main.async`), keeps the printed form and flags it under Pitfalls or Gotchas. A name that looks like a slip but is not in the Notes (the footnote on a11y-voiceover p.35 prints `UIAccessibilityPath`) keeps its printed form and goes under "Suspected book errors" in `backlog.md`. This holds for API names only: a product name in prose ("AutoLayout") is spelled the usual way, without comment.
- Keep the book's strength of claim. "Consider" stays "consider", and opinion is marked as the book's ("the book argues", "the author prefers"). A choice the book makes only for its worked example (MiniStocks, Spend Stack) is written as that choice, unless the book generalizes it. Playbook steps and checklist items keep the hedge too: a step or a Done when bullet says "consider" or "if you want" where the book does, and a checklist item for hedged advice takes `**Consider:**`.
- A Rule rests on the book's text. A figure (its transcription) may support Examples, How it works or a table row, but never a Rule on its own. The exception is a figure the text adopts as its procedure (tech-cloudkit p.1066 introduces a diagram of "what steps your syncing layer should work in"): its steps count as text, and the page says they come from the diagram.
- When two pages cite the same book page, each rule from it lives on one page: the one whose aliases or summary it serves. The other page gives it a line and a link.
- Where the book contradicts itself, give both versions under Pitfalls or Gotchas (Tips on a tool page), each with its page, and do not pick one unless the book does. Text beats images (see [backlog.md](backlog.md)). Code that does not match its prose follows [Code](#code).
- Link to a concept instead of repeating it. Links are relative: `[Dynamic Type](dynamic-type.md)` inside `wiki/`, `../sources/<chapter-id>.md` to a card.
- A page links to every page its manifest entry lists under `links`, and ends with `## Related`, where each entry says what the reader finds there. An entry describes its target and needs no citation, but it never states the target's rule more firmly than the target does. Linking to a planned page that does not exist yet is fine.
- A hub lists every page of its domain.

### Code

Nobody compiles the wiki's code: Swift is not installed on this host. A writer's fix would be a guess, so a snippet shows what the book prints.

- Take a snippet from the cited pages of the raw chapter, never from the digest or from memory. Keep it to about 15 lines; lint warns above 20.
- The sentence that introduces a snippet carries its citation. A sample that crosses a page break is cited with both pages; widen the range if the second page lies outside it. When the book shows both frameworks, show SwiftUI first, then UIKit.
- Start a snippet you changed with `// Adapted from [@<chapter-id> p.N]`. Adapted means lines cut, samples from the cited pages joined, the layout changed (line breaks, indentation, `let result = …` and `return result` folded into one `return`), or a name fixed as the next bullet allows. It never covers a change of behavior, a translation to the other framework, or an API, argument label or spelling that the cited pages do not print.
- Keep the sample's names. Where the book's samples print two names for one thing (`textview` and `textView`; `customRotorNames` for the declared `customRotorNamespace`), use the declared one. A typo or truncated name that the source card's Notes list gets the correct name, as [Writing a page](#writing-a-page) says.
- Mark every place where you cut code lines with `// …`, and link the full listing: `[full listing](../raw/chapters/<id>.md#pN)`. Dropping the book's comments (its `// Xcode -> File.swift` line too), blank lines or the enclosing declaration (`struct … : View`, `var body`, `viewDidLoad()`) needs no marker. Keep the lines in the book's order, and do not invent a name for what you cut.
- Where the book prints two spellings of an API (`.accessibility(label:)` in early chapters, `.accessibilityLabel(_:)` later), use the spelling of the page you cite. Name the other spelling once under Pitfalls or Gotchas, with its page. Where a page's snippets use both spellings, one bullet names both, each with its page. Do not say which one is newer or deprecated: that is a currency question, and it goes to `backlog.md`. Prose shorthand for a call that the same pages print in full (`.searchable(text)` for the printed `.searchable(text: $searchTerm)`, ux-search p.712) is not a second spelling: use the printed call; the page need not name the shorthand.
- Book code with a syntax slip (a missing brace, an unterminated string literal) stays as printed and is flagged under Pitfalls or Gotchas; or cut the broken line with `// …` and flag the cut. Never repair it. Two statements that the PDF runs together on one line may be split: that is layout.
- Commands, plists and JSON follow the same rules as Swift. Mark an adapted one in its own comment syntax: `# Adapted from [@id p.N]`, `<!-- Adapted from [@id p.N] -->`. A tool page may list commands that need no explanation of their own in a Usage table, in inline code, one per row with its page.
- If the book's code looks wrong, keep its logic. "Looks wrong" needs evidence in the book: the code against its prose, or two samples against each other. Say under Pitfalls or Gotchas what does not match, cite both, and do not pick a side unless the book does. A doubt that only a compiler or a device could settle is written as a doubt ("probably", "not compiled"), or as a `**Not in the book:**` bullet that says what the page prints and what it leaves out. Add every such case under "Suspected book errors" in `backlog.md`. A correction appears on the page only under `## Since the book`, once someone has verified it.
- One snippet lives on one page. Where an api page exists for the symbol, the full example (the smallest sample that works) is there; a topic page shows at most the few lines that make a rule concrete, and links to the api page. Without an api page, the page that owns the symbol's alias has the snippet. Lint warns when two pages share four consecutive lines of code.
- An api page's Example does not repeat the topic's snippet. It shows the next form: the builder, the closure, the text-range variant.

### What the book leaves out

A page that is silent about a gap reads as complete, and the agent fills the gap from memory without noticing. Say where the book stops.

- When the cited pages leave out something an implementer needs (a helper whose body is not printed, the trait or setting an API depends on, the step between two samples), write a bullet under Pitfalls or Gotchas (Tips on a tool page) that starts with `**Not in the book:**`. Say what is missing and cite the pages where it would belong.
- Playbooks and checklists have no Pitfalls section. A step or item that runs into a gap says so itself, with `**Not in the book:**` and what is missing, and links the page that carries the bullet. That bullet holds the citation, so the step needs none for the gap, even when the gap's pages lie outside the playbook's `sources`: `**Not in the book:** the helper's body; see [Custom rotors](uiaccessibilitycustomrotor.md).`
- Before you write the bullet, search the whole book (`rg -il '<term>' raw/chapters/`). If another chapter covers the gap, say so in one line and link the page that cites that chapter: the gap is then in the page's `sources`, not in the book. If no page cites that chapter, link its raw page anchor instead (`[ux-quick-look p.682](../raw/chapters/ux-quick-look.md#p682)`) and list the topic under "Missing pages" in `backlog.md`.
- On a page without code, flag a gap when a rule on the page depends on it (a time-box with no length) or when an alias leads a reader to expect it. Do not list every method the book does not teach.
- Do not supply the answer. Add the question under "Open questions" in `backlog.md`; the currency pass answers it under `## Since the book`.
- Code that belongs to neither UI framework (CloudKit, Vision, Foundation calls) goes straight under the section, without `###` headings and without a line about a missing framework.
- When the cited pages show code for one framework only, keep only that framework's `###` heading, and put one line above it that says what is missing: "The cited pages show no SwiftUI code for grouping." If another wiki page has the other framework's route, link it in that line.
- When the only sample lives on the api page, the topic has no Implementation section; the rule that needs the code links the api page.
- Leave no table cell blank. Write "not shown" where the cited pages give no value; a blank cell reads as "does not exist".

```markdown
- **Not in the book:** pp.77-78 list `accessibilityIncrement()` and `accessibilityDecrement()`, but print no sample and do not say what else an element needs before VoiceOver offers them. [@a11y-actions pp.77-78]
- **Not in the book:** the text rotor calls a helper, `versionTextPosition(in:)`, whose body is not printed. [@a11y-rotor p.58]
```

### Slugs and aliases

- A slug is lowercase kebab-case and never equals a chapter id. Topics, tools and hubs get the name an agent would search for (`voiceover-rotor`, `simctl`). A playbook starts with a verb (`make-a-list-cell-accessible`). A checklist ends in `-checklist`.
- An api page's slug is its central symbol in lowercase, written as one word like a chapter id: `undomanager`, `uiaccessibilitycustomrotor`, `accessibilityrotor`. An agent that knows the symbol can open `wiki/<symbol>.md` without searching. A page about a family of symbols, or about one framework's side of a feature, gets a descriptive slug instead (`haptic-feedback-generators`, `state-restoration-uikit`).
- An alias belongs to exactly one page, compared without case. That page is where a search for the term should land; other pages link to it. Find the owner with `rg -i '^aliases:.*<term>' wiki/`.
- A playbook or checklist has 2 to 5 aliases: the task or the review as an agent would phrase it ("make a slider accessible", "VoiceOver review"). Without them, that search never lands on one.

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
- A playbook or checklist takes the worst value among the topic, api and tool pages its body links to (`## Related` aside): `superseded` over `updated` over `current`. `uv run tools/currency.py rollup` computes it.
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
- `uv run tools/manifest.py check` validates slugs, types, domains, page ranges against `raw/toc.yaml`, links, alias ownership, at least two aliases on every playbook and checklist, one hub per domain, and that every chapter is cited. Where `raw/chapters/` is built, it also looks for every API-like alias in the cited chapters.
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
2. Read the template of each page type, the source cards and digests of the cited chapters, and the cited pages of the raw chapters. Read the cards' Notes: they list the book's typos and contradictions, including those between two pages of a chapter. A contradiction about an API in your page's `aliases` goes on your page even when one of the two pages lies outside your `sources`: widen the range, as [Writing a page](#writing-a-page) describes. Read nothing else from the book.
3. Write each page from its template, following [Writing a page](#writing-a-page), [Code](#code) and [What the book leaves out](#what-the-book-leaves-out). Start from the digest's rules for the cited pages, then check each one against the raw text before it goes on the page. The digest is a selection, and nobody has verified its wording. Take code from the raw chapter, never from the digest or from memory.
4. Write only the pages of your cluster. Link to pages of other clusters by slug, whether or not they exist yet.
5. Run `build`, then `uv run tools/wiki.py lint <cluster-id>`, and fix every error in your pages. With a name, lint reports only those pages (a slug or a cluster id). A link to a planned page that does not exist yet is a warning.
6. Append a log entry: `## [YYYY-MM-DD] compile | <cluster-id>`. Gaps you noticed go to `backlog.md`. So does a page that ends under 40 lines although it holds everything its sources have, or that cannot fit in 150: list it under "Split and merge candidates". Do not pad a page, and do not cut rules to fit.

### Query: answer a question from the wiki

1. Find the pages. Start at the domain's hub or search: `rg -i '<term>' index.md` for titles and summaries, `rg -i '^aliases:.*<term>' wiki/` for API names and synonyms. An api page can be opened directly as `wiki/<symbol in lowercase>.md`.
2. Read the page, then the pages it links to if the answer needs them. Open the source card or the raw chapter only for exact wording or a full code listing.
3. Answer in this order: the rule or decision, the steps or code, the pitfalls. Cite the wiki pages and keep their book citations.
4. Respect `currency`. Pass on a `superseded` callout and the `## Since the book` notes. For an `unchecked` page, say that the advice is the book's, as of May 2025 (iOS 18: the newest release the book names is iOS 18.2, on a11y-settings p.348).
5. If the wiki does not cover part of the question, say so. The same holds when the answer hits a `**Not in the book:**` bullet: the wiki has no answer for that part. You may add what you know, labelled **"Outside the wiki (unverified)"** and kept apart from cited claims. The page `book-scope` lists the frameworks the book leaves out.
6. Append a log entry: `## [YYYY-MM-DD] query | <question in a few words>`. Put uncovered parts under "Missing pages" or "Open questions" in `backlog.md`.
7. File a good answer back. If the answer joined several pages into steps that no playbook has, add it as a `playbook`: put an entry in the manifest (cluster, `sources`, `links`), write the page from the template with a citation on every step, run `check`, `build` and `lint`. An answer that only repeats one page is not filed.

When the installed skill consults this wiki from another project, the wiki is read-only: skip steps 6 and 7 and report gaps in the answer. There the answer follows `skill/SKILL.src.md`: it carries no book citations, which stay on the pages as internal sourcing.

### Lint: health check

1. Run `uv run tools/wiki.py build`, then `uv run tools/wiki.py lint`, and fix every error. Lint includes `tools/manifest.py check`. `lint <slug-or-cluster-id> …` reports only those pages. `lint --complete` also makes every unwritten manifest page an error; it is the gate for the end of Phase 5. Pages with `status: stub` skip the required sections, the citation, planned-link and hub checks. What lint checks:

   | Check | Severity |
   |---|---|
   | Frontmatter: every field present and valid, no unknown field, and `type`, `title`, `summary`, `aliases`, `domains`, `frameworks`, `platforms`, `sources` equal to the manifest entry | error |
   | Headings: one `# Title` that repeats `title`; only the `##` sections of the page's type, in template order, the required ones present, `## Related` last | error |
   | An empty `##` section | warning |
   | At most 150 lines without `## Since the book`, at most 20 in it, balanced code fences, no `<!-- -->` template comment left in | error |
   | Citations: syntax, known chapter id, pages inside the chapter and inside the page's `sources`, at least one per page | error |
   | A `sources` range that no citation touches | warning |
   | A list item under Rules, Pitfalls, Gotchas, Tips, Principles, When to use, Checks, Steps, How to test or Examples, or a table row under Symbols, Usage, How it works, Reading the result or Examples, with no citation. A sentence that only sends the reader to another page is written as a paragraph, not a list item. A `> Source:` line under a heading covers the items below it; a citation in the sentence right above a table covers its rows | warning |
   | Prose copied word for word from a cited chapter, outside quotation marks and code: 12 words in a row, or 25 | warning, error |
   | Code that uses an API-like name (a member call such as `.accessibilityHint(`, or a type name) that no chapter in the page's `sources` prints | warning |
   | The same code block, or four or more consecutive lines of one, on two wiki pages | warning |
   | A code block longer than 20 lines | warning |
   | A checklist item or playbook step that links no topic, api or tool page whose `sources` have the cited book pages | warning |
   | A playbook or checklist with fewer than two aliases (`manifest.py check`) | error |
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

   Checks that read the book (copy detection, API names in code, raw anchors) are skipped where `raw/chapters/` has not been built. `uv run --with pytest --with pyyaml pytest tests/` runs the tests of these rules.
2. Make a semantic pass over the pages changed since the last lint (see `log.md`). Look for pages that contradict each other, a rule that says more than its cited page, the same concept on two pages, links that should exist, and pages whose `currency` is older than the newest iOS release.
3. Fix what you can, put the rest in `backlog.md`, and log the pass: `## [YYYY-MM-DD] lint | <scope>`.

### Check faithfulness

A fresh checker, never the page's writer, compares each page with the raw pages its `sources` allow. It reports; it edits nothing.

1. `uv run tools/faithfulness.py prep [cluster-id …]` writes `meta/work/verify/<cluster>/`: each page with its source ranges, the cited raw pages (`excerpts/`), the source cards' Notes, and `codediff.md` (code lines that the cited pages do not print, whitespace ignored).
2. One checker per cluster follows [meta/templates/faithfulness.md](meta/templates/faithfulness.md) and writes `meta/verify/reports/<cluster>.yaml`. `uv run tools/faithfulness.py check` validates the reports; `merge` writes `meta/verify/report.md`.
3. A second agent decides every finding (Phase 6.3, rubric [meta/templates/adjudication.md](meta/templates/adjudication.md)): fix the page, reject the finding, or move the question to `backlog.md`. It records each decision with a note in `meta/verify/decisions/<cluster>.yaml`. A fix that changes a page's rules, code or sources follows the manifest and lint rules like any edit. `check --decided` makes a finding without a decision an error; `merge` writes the decisions into `report.md`. Log it as `verify`.
4. `digest-prep` lists the digests' high-risk version-sensitive claims with their book pages, for the same kind of check before a currency pass.

### Check coverage

The faithfulness check goes from the page to the book. This check goes the other way: does every takeaway and every Tips section of the book reach a wiki page? A fresh checker, never the page's writer, judges it; it reports and edits nothing.

1. `uv run tools/coverage.py units` lists the **units**: each chapter's takeaways (or, for a chapter without that section, the main points of its source card), and its Tips subsections, every `###` heading of the Tips section, also those that `raw/toc.yaml` leaves out (or, for a chapter without Tips, its content sections). `batches` groups the chapters; `prep [batch …]` writes `meta/work/coverage/<batch>/units.md`: the raw text of every unit, the wiki items whose citations touch its pages, and the API-like names it prints that no wiki page mentions.
2. One checker per batch follows [meta/templates/coverage.md](meta/templates/coverage.md) and writes `meta/verify/coverage/<batch>.yaml`: a verdict for every unit (`covered`, `partial`, `missing`, `no-rule`), evidence as a verbatim line of a wiki page, and a gap for each piece of guidance that no page carries. `uv run tools/coverage.py check` validates the reports and proves every quoted line is on the page it names.
3. Fix the gaps (Phase 6.4 step 3): add the rule to the page that owns the topic, in a bullet that cites the book, or move it to `backlog.md` ("Missing pages" or "Open questions"), or reject the gap with a reason. Record each as `resolution` on the gap. A fixed gap follows the manifest and lint rules like any edit. `check --resolved` makes an open gap an error; `merge` writes `meta/verify/coverage.md`. Log it as `verify`.

### Check currency

A checker compares each page with Apple's current documentation, one manifest cluster at a time. Rubric: [meta/templates/currency.md](meta/templates/currency.md). Only Apple's documentation is a source (developer.apple.com, the Human Interface Guidelines, technotes, release notes, WWDC session pages); memory is not.

1. `uv run tools/currency.py prep [cluster-id …]` writes `meta/work/currency/<cluster>/pages.md`: each page with its **claims** (the digests' `version_sensitive` items on its cited pages, id `<chapter-id>:V<n>`, highest risk first) and the backlog's open questions that name it (id `Q-…`). Read [meta/verify/currency/facts.md](meta/verify/currency/facts.md) first: the cross-cutting changes, already checked.
2. Look each claim and each API the page names up with `uv run tools/currency.py apple <path or URL>`: availability, deprecation and replacement, the guideline's current text. `--refs <regex>` finds a symbol's path from its parent.
3. Leave the book's claims as written. Add `## Since the book` where something changed, set `currency` and `currency_checked`, and add the callout for `superseded`. Write a verdict for every claim and question in `meta/verify/currency/<cluster>.yaml`.
4. `uv run tools/currency.py check [cluster-id …]` validates the reports against the pages (`--complete`: no page left `unchecked`), `links` fetches every Apple link, `rollup` gives each playbook and checklist its currency, and `merge` writes `meta/verify/currency.md` and the unverified claims into `backlog.md` ("Unverified currency checks").
5. Log it: `## [YYYY-MM-DD] currency | <pages or cluster>`.

A new Apple release, WWDC session or documentation change is handled the same way: it becomes a dated `## Since the book` entry on the pages it affects, not a source card.

### Evaluate the skill

The eval set measures whether an agent with the skill answers realistic tasks the way the book advises, better than with the raw chapters and `grep` or with nothing (Phase 9).

1. Tasks are written from the raw chapters, never from the wiki, so the wiki's gaps show up as failures. Rubric: [meta/templates/eval-task.md](meta/templates/eval-task.md). One file per book in `meta/evals/tasks/`, plus `cross.yaml` for tasks that span books. Every key point cites the book pages it rests on; at least half of a task's points are marked `distinctive` (what a capable developer without the book would not say).
2. A fresh checker verifies each file against the cited pages (`uv run tools/evals.py prep <book>`, rubric [meta/templates/eval-verification.md](meta/templates/eval-verification.md)) and writes `meta/evals/review/<book>.yaml`. Every finding then gets a `resolution` (fixed or rejected); `check --reviewed` is the gate.
3. `uv run tools/evals.py targets` writes the wiki pages whose `sources` overlap each key point (the pages a run should reach); `export` writes `meta/evals/evals.json` in skill-creator's format. `meta/evals/triggers.json` is skill-creator's trigger set as is.
4. Changing a task after the runs started makes old and new scores incomparable: log it as `eval`, and rerun the conditions it affects.
5. **Run.** `uv run tools/eval_runs.py run --model <sonnet|opus> --config <with_skill|raw_grep|no_skill> --iteration N` runs headless `claude -p` sessions in sandboxes under `meta/evals/runs/iteration-N/` (gitignored); a rerun redoes only the runs that failed. `triggers --model <m> --iteration N` runs `triggers.json` three times per prompt. `nav --iteration N` prints how fast the with_skill runs reached a target page. A later iteration that changes only the skill or the wiki may `carry --from <earlier> --iteration N` the baselines instead of rerunning them; carried runs are regraded with the new ones.
6. **Grade.** `grade-prep --iteration N` writes blind packets (answers labelled A–F across models and configs, the key, out of the graders' sight). One Opus grader per batch follows [meta/templates/eval-grading.md](meta/templates/eval-grading.md) and writes `meta/evals/grading/iteration-N/<batch>.yaml`; `grade-check`, then `grade-merge`. The supervisor reviews the hardest calls and corrects a verdict only with a note in the file.
7. **Trace.** `trace-prep --iteration N` (with_skill and raw_grep; `--configs` to narrow) writes packets with each answer, the files it read and its search results. One Sonnet tracer per batch follows [meta/templates/eval-trace.md](meta/templates/eval-trace.md) and writes `meta/evals/trace/iteration-N/<batch>.yaml`; `trace-check`, then `trace-merge`.
8. **Report and analyze.** `report --iteration N` writes `meta/evals/results/iteration-N.md`: the Phase 9 targets, with paired per-task differences and their 95% interval, headline scores per config, per-task scores and navigation. An analyst (Fable) turns the failures into structural fixes, written to `meta/evals/results/iteration-N-analysis.md`. Fix routing in `skill/SKILL.src.md` and the wiki under the usual rules (every new claim cites the book), never the tasks or the metric, then rebuild the skill and run the next iteration.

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
uv run tools/wiki.py build     # regenerate index.md, the cards' derived pages, backlog gaps and skills/best-in-class-ios
uv run tools/wiki.py lint      # structure, citation and link rules; exit 1 on errors (also: lint <slug|cluster>, lint --complete)
uv run tools/faithfulness.py check     # validate the checkers' reports and the 6.3 decisions (also: check --decided, prep, merge, codediff, digest-prep)
uv run tools/coverage.py check         # validate the coverage reports (also: units, batches, prep, check --resolved, merge)
uv run tools/currency.py apple <path>  # an Apple documentation page as text: availability, deprecation, body (also: prep, check, links, rollup, status, merge)
uv run --with pytest --with pyyaml pytest tests/   # tests of the lint rules
uv run tools/build_skill.py    # wiki → dist/best-in-class-ios (--no-raw: without the book's text, the variant `build` commits to skills/)
uv run tools/evals.py check    # validate the eval tasks, triggers and reviews (also: check --reviewed, stats, prep, targets, export)
uv run tools/eval_runs.py run --model sonnet --config with_skill  # eval runs, grading and trace plumbing, scores, report (also: nav, grade-prep, grade-check, grade-merge, trace-prep, trace-check, trace-merge, triggers, report)
grep "^## \[" log.md | tail    # recent operations
```
