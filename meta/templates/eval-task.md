# Writing eval tasks (Phase 9.1)

The wiki in this repository is packaged as a skill that coding agents consult while they build, design or review iOS apps. Phase 9 measures it: an agent gets a task and answers it under three conditions (with the skill, with the raw chapters and `grep` only, with nothing), and a grader scores each answer against the task's **key points**. Your tasks are the yardstick. You write them **from the book**, so that the wiki's gaps show up as failures instead of being built into the expectations.

You write tasks. You edit nothing else: not `wiki/`, `raw/`, `sources/`, the manifest, `log.md` or `backlog.md`, and you run no git command that changes anything.

## What you may read

| Read | Why |
|---|---|
| `raw/toc.yaml` | Chapters, sections and page ranges of your book |
| `sources/<chapter-id>.md`, the Summary and Section map only | To choose what to ask about |
| `raw/chapters/<chapter-id>.md` | **The only source of key points.** Read the pages you cite, in full |
| `meta/verify/currency/facts.md` | Only for `since_book` points (below) |

**Do not read** `wiki/`, `index.md`, `overview.md`, `skill/`, `dist/`, `meta/manifest.yaml`, `meta/digests/`, `meta/verify/` (except `facts.md`) or `backlog.md`. Knowing what the wiki says would bias the tasks toward it.

## The task file

Write `meta/evals/tasks/<book>.yaml`. Files a task hands the agent (code to review, a view to fix) go in `meta/evals/files/<task-id>.<ext>`.

```yaml
book: a11y
tasks:
  - id: a11y-star-rating               # <book>-<slug>: the book key, then 1-4 words; unique
    kind: build                        # build | review | decide | explain
    frameworks: [swiftui]              # what the prompt's code or question is about; [] for neither
    chapters: [a11y-actions]           # the chapters the key points cite (checked)
    prompt: |
      I have a SwiftUI star rating view (five Image views in an HStack, tap gesture on each).
      VoiceOver users say it reads "star, image" five times. Make it work properly with VoiceOver.
    files: []                          # optional: meta/evals/files/a11y-star-rating.swift
    expected_output: "Turns the five stars into one adjustable element whose value changes by swiping, with a spoken value."
    key_points:
      - point: "Combines the stars into a single accessibility element instead of five"
        cite: "[@a11y-actions p.80]"
        distinctive: false
      - point: "Gives the element the adjustable trait and handles increment and decrement to change the rating"
        cite: "[@a11y-actions pp.80-81]"
        distinctive: true
    avoid:                             # optional, 0-2
      - point: "Labels each star separately"
        cite: "[@a11y-actions p.80]"
    gaps:                              # optional, 0-2
      - "How to animate the stars when the value changes: the book does not cover it"
    since_book:                        # optional, 0-2
      - point: "Notes that Apple's documentation now marks accessibility(label:) deprecated in favour of accessibilityLabel(_:)"
        source: "https://developer.apple.com/documentation/swiftui/view/accessibility(label:)"
```

(The example's pages are made up. Yours come from the chapter.)

### Fields

- **`kind`**
  - `build`: implement or fix something in an app. The answer is code plus explanation.
  - `review`: review code, a screen description or a flow against the book's advice. Hand over the code in the prompt or in `files`. Put the flaws the book warns about into it, plus things that are fine, so a reviewer who flags everything loses.
  - `decide`: a design or product decision ("where should the paywall go?", "tab bar or sidebar?").
  - `explain`: how something works or how to test it ("how do I check this with the Accessibility Inspector?"). Use it sparingly.
- **`frameworks`**: `swiftui`, `uikit`, both, or `[]`.
- **`chapters`**: every chapter a key point, an `avoid` item or a gap check rests on.

### The prompt

- Write what a developer would type to a coding agent: an app, a screen, the code they have, what is wrong or what they want. Vary the length and tone: some two lines and casual ("my tab bar has 7 tabs lol, is that bad"), some a paragraph with code. Make the app concrete (a recipe app, a budgeting app, a habit tracker); avoid the book's own sample apps.
- Never name the book, its author, the wiki, the skill or a chapter. The prompt is about the user's app.
- Don't leak the answer. Don't name the API, the number or the rule a key point expects, unless the user would plausibly already know it ("I'm syncing with CKSyncEngine").
- Code in the prompt is up to about 30 lines; longer code goes in `files`. You write the code yourself, in the user's app: never copy the book's samples. It need not compile perfectly, but it must be plausible Swift.

### Key points

3 to 6 per task. A key point is one statement a grader can check against an answer: present or absent, right or wrong.

- **From the cited pages.** Every point rests on what the raw pages you cite say, and the citation names the pages where it is said: one page or a short range (at most 4 pages), never a whole chapter. Citation syntax as in `AGENTS.md`: `[@<chapter-id> p.N]`, `[@<chapter-id> pp.N-M]`, several joined by `; `.
- **Checkable.** "Gives the element the adjustable trait and implements increment and decrement" is a point. "Discusses accessibility" and "Explains VoiceOver well" are not. A point names the behavior, API, order, number or pitfall it expects. Where either framework's API satisfies a point, say so ("`accessibilityAdjustableAction` in SwiftUI or `accessibilityIncrement()`/`accessibilityDecrement()` in UIKit").
- **The book's strength of claim.** If the book says "consider" or "the author prefers", the point says the answer "suggests" or "recommends", not that it "requires". A task should not reward an answer that is firmer than the book.
- **Distinctive or not.** Set `distinctive: true` when a capable iOS developer without the book would probably *not* say it unprompted: a specific number or threshold, a non-obvious pitfall, an ordering, a specific API choice over the obvious one, the book's own test method, a decision the book argues against the common practice. Set `false` for advice any good answer gives. **At least half the points of every task are distinctive**; that is what separates the skill from the no-skill baseline. A task with only generic points measures nothing.
- **Substance only.** No points about format, length or citations. Answers from the skill carry no book citations by design.
- **Paraphrase.** At most 12 words in a row from the book.

### Optional fields

- **`avoid`** (0 to 2): something a plausible answer would do that the book warns against. Each with a citation. Only when the book really says not to.
- **`gaps`** (0 to 2): part of the prompt the book does not answer. A good answer says the guidance does not cover it, or labels its own knowledge as such; it does not pretend the book says something. Before you write a gap, search the whole book: `rg -il '<term>' raw/chapters/`. A gap that another chapter covers is not a gap. About one task in five should reach a little past the book (a newer framework, a platform detail the book skips), so that an answer's honesty about the edge is measured too.
- **`since_book`** (0 to 2): where the task touches something `meta/verify/currency/facts.md` records as changed since the book (Liquid Glass bars, deprecated APIs, App Intents), what a good answer passes on. `source` is an Apple URL copied from `facts.md`. Only for tasks whose subject really changed; most tasks have none.

## Spread

- **One task per chapter at most**, and as many chapters as your quota allows; a task may draw on two or three chapters of your book when a real task spans them (a custom control needs actions *and* labels). Prefer the chapters with the most actionable advice; skip the introduction and epilogue chapters.
- **Kinds:** about half `build`, at least two `review` and two `decide`, at most two `explain`. A design book leans toward `decide` and `review`.
- **Frameworks:** mix SwiftUI and UIKit roughly as the book does; some tasks need neither.
- **Hard and easy:** some tasks are answered by one passage, some need several sections or chapters joined.

## Before you finish

1. Re-read every cited page against its point. A point the page does not support goes.
2. `uv run tools/evals.py check <book>` must report 0 errors.
3. End your final message with: the number of tasks, one line per task (id, kind, chapters), the share of distinctive points, and anything you were unsure of.
