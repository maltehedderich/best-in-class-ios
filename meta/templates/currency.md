# Checking a cluster of wiki pages against current Apple documentation (Phase 7)

The wiki says what the book says, as of May 2025 (iOS 18). Coding agents read it in late 2026, when the current release is iOS 27 and iOS 26 has redesigned bars, materials and icons around Liquid Glass. You are the currency checker for one manifest cluster. For each page you find out whether its advice still holds on current iOS, record each verdict, and tell the reader what changed in a dated `## Since the book` section. You never change what the page says the book says.

## Read first

1. `AGENTS.md`: "Non-negotiables" (rule 3), "Currency", "Check currency", "Writing a page" (the 150-line limit).
2. `meta/verify/currency/facts.md`: cross-cutting changes already checked, with their sources. Reuse its links and its wording for the same change, and still open the linked page to confirm what your page needs from it.
3. `meta/work/currency/<cluster>/pages.md`: each page of your cluster with its **claims** (the digests' version-sensitive items on the page's cited book pages, id `<chapter>:V<n>`) and the **open questions** of `backlog.md` that name the page (id `Q-…`).
4. Each page, `wiki/<slug>.md`, in full.

## Looking things up

Only Apple's documentation counts as a source: developer.apple.com (documentation, the Human Interface Guidelines, technotes, release notes, WWDC session pages) and support.apple.com. Your memory is not a source, and it ends before iOS 27: anything you "know" about iOS 26 or later must be confirmed on a page before it is written down.

- `uv run tools/currency.py apple <path or URL>` prints a documentation page as text: availability per platform with `introducedAt` and any deprecation, the deprecation note, the abstract and the body, cut short on long pages: add `--full` before you conclude that a page does not say something. Paths: `swiftui/view/accessibilitylabel(_:)`, `uikit/uitabbarcontroller`, `design/human-interface-guidelines/tab-bars`, `updates/swiftui`, `technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle`. A WWDC URL (`https://developer.apple.com/videos/play/wwdc2025/219/`) prints the session's title and description.
- `uv run tools/currency.py find <framework> <regex>` searches every symbol and article of a framework by title or path, with deprecated ones marked: the way to find a symbol's exact path (`find swiftui 'navigationTitle'`, `find uikit 'UICollectionLayoutListConfiguration'`). `apple <page> --refs <regex>` lists one page's references; `--topics` its topic groups.
- `bx` may be unavailable (no API key); don't depend on it. `apple` reads developer.apple.com only; for a support.apple.com page use a web fetch, and cite it only if the page you read says the thing.
- `ctx7 library <name> "<question>"` then `ctx7 docs <id> "<question>"` for a second opinion on usage; `bx context "site:developer.apple.com <term>"` to find a page you cannot locate. Neither is a source by itself: cite the Apple page it leads you to, after you have opened it with `apple`.
- Symbol paths are lowercase; some carry a suffix (`-swift.struct`). Paste them into a link as `find` prints them; parentheses are fine.
- Apple's pages sometimes disagree (the HIG against a symbol's reference, an old article against a new one). Write both, each with its link, and prefer neither unless one is clearly newer (an "updated" date, a release note).

## What to check, page by page

1. **Claims.** For each listed claim, find what Apple documents now and give one verdict:

   | Verdict | When | Page gets |
   |---|---|---|
   | `holds` | The documentation still agrees: the API exists and is not deprecated, the guideline still says this | nothing |
   | `changed` | The advice still works, but the look, the behavior or the recommended API has moved on (Liquid Glass bars, a newer modifier, a new option) | a `## Since the book` bullet |
   | `outdated` | The claim no longer holds: the API is deprecated or removed, the guideline now says otherwise, a limit changed | a `## Since the book` bullet |
   | `not-on-page` | The claim's book pages overlap the page's sources, but the page does not make the claim (another page of the cluster or of the wiki owns it) | nothing |
   | `unverified` | You could not settle it from Apple's documentation | nothing; the claim goes to `backlog.md` (the merge does it) |

   A claim about the book's screenshots ("the chapter's screenshots show iOS 15") holds or changes only as far as the page relies on them; if the page states nothing that depends on the old look, it is `not-on-page`. `holds`, `changed` and `outdated` need the Apple URL you read in `source`.

2. **The page's own APIs and rules.** Look up every API the page names in Rules, Implementation, Symbols, Setup, Usage and its code (the aliases are a good list) that the claims did not cover. One `apple` call per symbol settles whether it is deprecated and what replaces it. Also look for statements tied to a release ("as of iOS 15", "new in iOS 17", "the only way") and check them. For a design rule, read the matching HIG page: where the HIG now says otherwise (it prefers symbols where the book prefers text, it places Done where the book was unsure), that is a change too, even though no claim lists it. A deprecation, a replacement, a release statement that no longer holds or a guideline that now says otherwise gets a bullet; count these bullets in `extra`. Run `uv run tools/currency.py deprecations <your slugs>`: it lists the Apple symbols in the pages' code that Apple marks deprecated and that no bullet names yet. Each gets a bullet (facts.md has the common ones), unless `apple` shows the match is a different symbol.

3. **Open questions.** For each question listed for the page:

   | Verdict | When |
   |---|---|
   | `answered` | Apple's documentation answers it: write a bullet with the answer and the `source` |
   | `undocumented` | It is a question about current iOS that the documentation does not answer; say what you looked at in `note` |
   | `not-currency` | It is about the book itself (the body of a helper it does not print, a typo, an undeclared variable, a choice of wording) or about the wiki's structure: nothing for this pass. Say so in `note` |

   "The book names no API for X" or "the book shows no SwiftUI route" is a question for this pass: answer it if Apple documents the API, as a `**Book gap:**` bullet. Only the body of the book's own unprinted code is `not-currency`.

   A question that names several pages is answered once, on the page that owns the API or topic; the other pages give it `answered` with a `note` that names that page, and get no bullet. If that page is outside your cluster, also send the answer in `handoff`.

4. **Handoffs.** `pages.md` lists what checkers of other clusters found for your pages. Verify each against its source, then add the bullet if it holds and belongs on the page; count it in `extra`.

5. **`**Not in the book:**` gaps.** A gap on the page that Apple's documentation fills directly (the missing modifier, the trait an API needs) may get a bullet; count it in `extra`. Do this for gaps an implementer would hit, not for every helper the book leaves unprinted.

6. **Cases between the verdicts.**
   - A claim the book got wrong at the time (Apple documents the API since iOS 13, the book says it does not exist): `outdated`, labelled with the release Apple gives (`**iOS 13:**`), or `**Apple docs:**`. Start the `note` with "Book error:" so it reaches backlog.md.
   - Apple's documentation disagrees with the page, but no release changed it (Apple's example uses `.contain` where the book uses `.combine`): `changed`, labelled `**Apple docs:**`, both stated without picking a side.
   - A claim that holds, or stays unverified, while Apple documents something the reader needs next to it (the iPad shows the prompt elsewhere): the verdict stays; the bullet counts in `extra`.
   - A question that is part currency, part book: answer the currency part (`answered`) and say in the `note` which part is about the book.
   - Check the platform list of an enum case or option too, not just its type: a modifier may exist on iOS while one of its values is visionOS-only.

## Writing `## Since the book`

- The section goes right before `## Related`. Nothing else on the page changes: not the rules, the code, the summary, the citations, the `**Not in the book:**` bullets, `last_reviewed` or `status`. The book's text is history; the bullets say what is true now.
- One change per bullet, one or two sentences: what changed, and what an agent should do now. Name the replacement API. Then the source and the date:

  ```markdown
  - **iOS 26:** Tab bars float above content on Liquid Glass and can minimize on scroll (`tabBarMinimizeBehavior(_:)`); on iPad the tab bar sits at the top and can turn into a sidebar. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), checked 2026-12-01)
  ```

- Start with the release that brought the change (`**iOS 26:**`, `**iOS 27:**`, `**iPadOS 18:**`; a deprecation only in a beta: `**iOS 27.3 (beta):**`), even a release before the book's: the label says when, the section says the book does not have it. A guideline change with no release gets the HIG's update month (`**HIG, 2026-03:**`); a HIG page "updated for Liquid Glass" is `**iOS 26:**`. Several releases or links in one bullet are fine.
- Other labels: `**Xcode 27:**` for a tool change; `**iPhone 17:**` for a hardware change (add the year only if a linked page states it); `**TN3156, 2024-04:**` for a dated technote or article with no release; `**Apple docs:**` when nothing dates the change.
- A HIG page with no update date is `**HIG:**`. HIG guidance that is older than the book and disagrees with it still gets a bullet (`**HIG:**`), unless the page already reports Apple's view and why the book departs from it.
- A bullet that only answers a gap the book leaves, with an API or behavior that existed in iOS 18 and has not changed since, starts `**Book gap:**`. It reports no change.
- Every API you name in a bullet you have looked up with `apple`. Spell it as Apple does. No code blocks: nobody compiles this wiki, and a snippet written from documentation is a guess. Inline names only.
- No book citations in the bullets: the body already cites the book. Refer to the page's rule in words if you need to ("the rule to avoid more than five tabs still holds").
- Keep it to what changed for this page's subject. A change that another page owns goes there; send it in `handoff` if that page is outside your cluster. A book rule that several pages state (no toolbar beside a tab bar) gets a short bullet on each page that states it, with the same wording and source.
- Don't hedge what the documentation states, and don't harden what it hedges. Apple's "consider" stays "consider".
- `## Since the book` and the `currency_checked` line do not count toward the page's 150 lines; it has its own limit of 20 lines. Never cut or compact the book's content to make room. If the bullets exceed 20 lines, merge related ones; if they still do not fit, keep the most important and put the rest in `handoff` with `slug` set to the page.

## Setting `currency`

| Value | When |
|---|---|
| `current` | Every claim `holds`, `not-on-page` or `unverified`, and every bullet you wrote (if any) is a `**Book gap:**` bullet |
| `updated` | At least one bullet reports a change, and the page's central advice (its summary) still applies |
| `superseded` | The page's central advice no longer applies: following its summary on current iOS builds the wrong thing |

Set `currency` and add `currency_checked: 2026-12-01` right after it in the frontmatter. For `superseded`, add the callout as the first line after the `# Title` line and its blank line: `> **Superseded.** <what no longer applies, in one sentence>. See [Since the book](#since-the-book).` `superseded` is rare: a deprecated API with a drop-in replacement, or a redesigned look, is `updated`.

A **hub** is checked like a topic: its Principles are its claims. A **playbook or checklist** is not checked in the first round; it takes the worst currency of the topic, api and tool pages it links (`uv run tools/currency.py rollup`) and gets bullets for the changes that affect its steps or items, linking the same Apple pages.

## Report

Write `meta/verify/currency/<cluster-id>.yaml`:

```yaml
cluster: design-navigation
checked: 2026-12-01
pages:
  - slug: tab-bars
    currency: updated                 # equal to the page's frontmatter
    claims:                           # every claim pages.md lists for the page
      - id: design-bars:V1
        verdict: changed              # holds | changed | outdated | not-on-page | unverified
        note: "iOS 26: tab bars float on Liquid Glass at the bottom; on iPad at the top, convertible to a sidebar."
        source: https://developer.apple.com/design/human-interface-guidelines/tab-bars
      - id: design-bars:V4
        verdict: holds
        note: "HIG still says to avoid overflow; the trailing tab becomes a More tab."
        source: https://developer.apple.com/design/human-interface-guidelines/tab-bars
    questions:                        # every question pages.md lists for the page
      - id: Q-1a2b3c
        verdict: not-currency
        note: "About the book's unprinted helper."
    extra: 1                          # bullets for the page's own APIs or gaps, beyond the claims and questions
handoff:                              # optional: changes for pages outside the cluster, or that did not fit;
  - slug: search                      # `slug: facts` for a cross-cutting change that facts.md lacks
    note: "iOS 26 search tab: …"
    source: https://developer.apple.com/…
```

Every `note` is one or two sentences in your words. `source` is the Apple URL you opened, without a fragment unless it points at a section.

## Finish

1. `uv run tools/currency.py check <cluster-id>`: 0 errors (report against pages, verdicts, sources, bullet format).
2. `uv run tools/currency.py links <slug> …` for your pages: every link resolves.
3. `uv run tools/wiki.py lint <cluster-id>`: 0 errors. Do not run `build`; the orchestrator does.
4. Edit only your cluster's pages and your report. Not `backlog.md`, `log.md`, `facts.md`, the manifest, `raw/`, `sources/` or another cluster's pages: send what they need in `handoff`.
5. Reply with: pages by currency, claims by verdict, questions by verdict, the handoffs, and anything in this rubric that did not fit a case you met.
