---
type: topic
title: ""                      # from the manifest
summary: ""                    # one line, at most 200 characters, shown in index.md: the rule or the answer, never "this page covers"
aliases: []                    # search terms this page owns: API names as the book spells them, synonyms. From the manifest
domains: []                    # accessibility | design | ux | technologies | tooling | general
frameworks: []                 # the frameworks the advice applies to: [swiftui], [uikit], [swiftui, uikit], or [] when the page is not about framework code
platforms: [iphone, ipad]      # [ipad] when the advice applies to iPad only
sources: []                    # from the manifest: the book pages this page may cite, e.g. [a11y-rotor pp.50-53]
currency: unchecked            # unchecked | current | updated | superseded (set by a currency check, with currency_checked: YYYY-MM-DD)
status: draft                  # stub | draft | reviewed (only the human sets reviewed)
last_reviewed: YYYY-MM-DD      # the day the page was last written or checked against the book
---

# Title

<!-- Two or three sentences: what this is and when an agent needs it. Cite them. No "this page". -->

## Rules
<!-- The core of the page, most important first. One rule per bullet, each ending with a citation.
     Start with a verb ("Set…", "Don't…") or write "If X → do Y." Numbers and limits are rules too.
     A choice between options goes in a table: Option | Use when | Cost. -->
- Do this. [@chapter-id p.0]
- If X → do Y. [@chapter-id p.0]

## How it works
<!-- Only what an agent needs to apply the rules: the mechanism, the parts and how they connect, a table of values.
     Tables carry their citations in a Page column, or in the sentence above them (AGENTS.md, "Writing a page").
     When both frameworks have a counterpart for the same thing, use one table: What | UIKit | SwiftUI | Page.
     No blank cells: write "not shown".
     Delete the section if the rules stand on their own. -->

## Examples
<!-- Design and UX pages: the apps and screens the book points to, one line each, with what they show.
     Delete the section on pages that have code. -->

## Implementation
<!-- Code from the cited pages of the raw chapter, about 15 lines per snippet; lint warns above 20 (AGENTS.md, "Code").
     SwiftUI first, then UIKit, when the book shows both. The sentence before a snippet carries the citation.
     If an api page exists for the symbol, the full example lives there: show only the lines that make a rule
     concrete and link it. No snippet another page already has, no API the cited pages do not print.
     A snippet with lines cut, samples joined or the layout changed starts with `// Adapted from [@chapter-id p.0]`
     and keeps the book's names. Mark each cut with `// …` and link the full listing:
     [full listing](../raw/chapters/chapter-id.md#p0).
     Code for one framework only: keep that heading and put a line above it that says what is missing, "The cited
     pages show no SwiftUI code for grouping." Delete the section when the page shows no code: the cited pages
     print none, or the api page holds the only sample. -->
### SwiftUI

### UIKit

## Pitfalls
<!-- What goes wrong: mistakes the book warns about, behavior that surprises, and errata from the source card's
     Notes when they change the advice. One per bullet, cited.
     Book code that looks wrong: keep its logic in the snippet, say here what does not match (code against prose,
     or two samples) and cite both (AGENTS.md, "Code").
     An API the book prints in two spellings: name the one the snippet does not use, once, with its page.
     A gap the implementer needs filled starts with **Not in the book:** (AGENTS.md, "What the book leaves out").
     Delete if there is nothing to say. -->

## How to test
<!-- The tool, setting or gesture that shows the rule holds. Link the tool page. Delete if the book gives none. -->

## Related
<!-- Every link planned in the manifest, plus the pages the body sends the reader to. Say why to go there. -->
- [Page title](slug.md): what you find there
