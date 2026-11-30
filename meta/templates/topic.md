---
type: topic
title: ""                      # from the manifest
summary: ""                    # one line, at most 200 characters, shown in index.md: the rule or the answer, never "this page covers"
aliases: []                    # search terms this page owns: API names as the book spells them, synonyms. From the manifest
domains: []                    # accessibility | design | ux | technologies | tooling | general
frameworks: []                 # [swiftui], [uikit], [swiftui, uikit], or [] when the page has no framework code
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
     Delete the section if the rules stand on their own. -->

## Examples
<!-- Design and UX pages: the apps and screens the book points to, one line each, with what they show.
     Delete the section on pages that have code. -->

## Implementation
<!-- Minimal code, at most about 15 lines per snippet. SwiftUI first, then UIKit, when the book shows both.
     The sentence before a snippet carries the citation and, for longer samples, a link to the full listing:
     [full listing](../raw/chapters/chapter-id.md#p0). A snippet you changed starts with
     `// Adapted from [@chapter-id p.0]`. Depth belongs on the api page; link it.
     Delete the section when `frameworks` is []. -->
### SwiftUI

### UIKit

## Pitfalls
<!-- What goes wrong: mistakes the book warns about, behavior that surprises, and errata from the source card's
     Notes when they change the advice. One per bullet, cited. Delete if the book names none. -->

## How to test
<!-- The tool, setting or gesture that shows the rule holds. Link the tool page. Delete if the book gives none. -->

## Related
<!-- Every link planned in the manifest, plus any other page mentioned above. Say why to go there. -->
- [Page title](slug.md): what you find there
