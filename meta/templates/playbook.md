---
type: playbook
title: ""                      # an imperative: "Make a custom control accessible"
summary: ""                    # one line, at most 200 characters: the steps in brief
aliases: []                    # 2 to 5: the task as an agent would phrase it ("make a slider accessible"). From the manifest
domains: []                    # accessibility | design | ux | technologies | tooling | general
frameworks: []                 # the frameworks the steps apply to
platforms: [iphone, ipad]
sources: []                    # from the manifest
currency: unchecked            # unchecked | current | updated | superseded (the worst value among the linked pages)
status: draft                  # stub | draft | reviewed (only the human sets reviewed)
last_reviewed: YYYY-MM-DD
---

# Do the task

<!-- One or two sentences: what is true when the playbook is finished, and when to reach for it. -->

## Before you start
<!-- Decisions and preconditions to settle first, as "If X → …" bullets. The decision that changes the route comes
     first: often the framework, sometimes the approach (a stock control as a stand-in, or modifiers on the view).
     Each bullet names the steps it adds, replaces or skips: "If the control is SwiftUI → do step 1, then go
     to step 6." Delete if there are none. -->

## Steps
<!-- Numbered, in the order to do them. Each step: the action in bold, the rule behind it in a sentence or two with a
     citation, then the API for each framework, and a link to a topic, api or tool page whose `sources` include the
     cited pages (AGENTS.md, "Page types"). No code here; detail and code stay on the linked pages.
     A step for one framework says so in the bold action: **Make it an element (UIKit).** Where both frameworks
     have an API for the step, name both, each with its citation; one citation covers both when one book page
     prints both.
     A branch inside one step is written into it: "If the control is drawn in a Canvas → …; otherwise → …".
     There is no Pitfalls section: a step that runs into a gap says so with **Not in the book:** and what is
     missing, and links the page that carries the bullet. -->
1. **Do the first thing.** The rule, in a sentence or two. UIKit sets `x`; SwiftUI uses `.x(_:)`. [@chapter-id p.0] See [Page title](slug.md).
2. **Do the UIKit-only thing (UIKit).** The rule, in a sentence or two. [@chapter-id p.0] See [Page title](slug.md).

## Done when
<!-- Three to six statements you can check. Link the checklist that covers the result, if one exists. -->

## Related
- [Page title](slug.md): what you find there
