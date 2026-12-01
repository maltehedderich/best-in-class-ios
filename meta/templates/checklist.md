---
type: checklist
title: ""                      # "… checklist"
summary: ""                    # one line, at most 200 characters: what the checks cover
aliases: []                    # 2 to 5: the review as an agent would phrase it ("VoiceOver review"). From the manifest
domains: []                    # accessibility | design | ux | technologies | tooling | general
frameworks: []
platforms: [iphone, ipad]
sources: []                    # from the manifest
currency: unchecked            # unchecked | current | updated | superseded (the worst value among the linked pages)
status: draft                  # stub | draft | reviewed (only the human sets reviewed)
last_reviewed: YYYY-MM-DD
---

# Title

<!-- One or two sentences: what to run this against (a screen, a diff, a design file) and when. -->

## How to use
<!-- Fixed text, adjust the nouns: Go through the items in order. Mark each one pass, fail, not applicable or not
     verified. Items that start with **Run:** need the running app (and items that start with **Mockup:** need the
     design file or a mockup); if you have only the code, mark them not verified, never pass. For a fail, follow the
     link to the page with the fix. Report failed and not verified items with their citation.
     If the checklist has **Consider:** items, add: Items that start with **Consider:** are advice the book hedges;
     report a miss as a suggestion, never as a fail. -->

## Checks
<!-- Group items under ### headings. Each item is one statement, phrased so that "yes" passes. An item that can only
     be verified in the running app (with VoiceOver, a device setting or a tool) starts with **Run:**; on a design
     review, an item that can only be verified in the design file or a mockup starts with **Mockup:**; an item without
     either marker can be verified from the code. Split an item that is part code, part running app into two.
     Advice the book hedges ("consider", "prefer", "can", "probably", the author's preference) starts with
     **Consider:**, after **Run:** or **Mockup:** where one applies. Keep the book's hedge in the item's words too.
     Each item ends with the citation and a link to the page with the fix: a topic, api or tool page whose `sources`
     include the cited pages, never another checklist or playbook (those go under Related). If that page only gives
     an overview and the fix is on another page, link both (AGENTS.md, "Page types").
     No item without a citation: a check the book does not support goes to backlog.md. An item that runs into a gap
     says so with **Not in the book:** and what is missing, and links the page that carries the bullet.
     Aim for 15 to 40 items. -->
### Group

- [ ] Every image-only button has an accessibility label. [@chapter-id p.0] → [Page title](slug.md)
- [ ] **Run:** With VoiceOver on, every element is read in an order that matches the layout. [@chapter-id p.0] → [Page title](slug.md)
- [ ] **Consider:** A custom font is limited to a few places such as headers. [@chapter-id p.0] → [Page title](slug.md)

## Related
- [Page title](slug.md): what you find there
