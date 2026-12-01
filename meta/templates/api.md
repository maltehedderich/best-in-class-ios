---
type: api
title: ""                      # the symbol as the book spells it, or the family's name
summary: ""                    # one line, at most 200 characters: what you do with it
aliases: []                    # every symbol the page documents, spelled as in the book, plus search phrases. From the manifest
domains: []                    # accessibility | design | ux | technologies | tooling | general
frameworks: []                 # the frameworks the advice applies to: [swiftui], [uikit] or [swiftui, uikit]
platforms: [iphone, ipad]
sources: []                    # from the manifest
currency: unchecked            # unchecked | current | updated | superseded (set by a currency check, with currency_checked: YYYY-MM-DD)
status: draft                  # stub | draft | reviewed (only the human sets reviewed)
last_reviewed: YYYY-MM-DD
---

# Symbol

<!-- One or two sentences: what it is, which framework owns it, what it is for. Cite. -->

## When to use
<!-- "If X → use this." "If Y → use [other](other.md)." Two to five bullets, cited. -->

## Setup
<!-- Capabilities, entitlements, Info.plist keys, targets or permissions it needs. Delete if none. -->

## Symbols
<!-- Every type, method, property, modifier, case, key or flag the book teaches here. Spell each as the book does;
     where the book prints a typo, keep the correct name and note the printed form under Gotchas.
     No blank cells: write "not shown". -->
| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `name` | method | … | [@chapter-id p.0] |

## Example
<!-- The smallest sample that works: the symbol's full example, which topic pages link to. Take it from the cited
     pages of the raw chapter, about 15 lines; lint warns above 20 (AGENTS.md, "Code"). Introduce it with a sentence
     that carries the citation and a link to the full listing. Do not repeat the topic page's snippet: show the next
     form (the builder, the closure, the text-range variant). No API, argument label or spelling the cited pages do
     not print. A snippet with lines cut, samples joined or the layout changed starts with
     `// Adapted from [@chapter-id p.0]` and keeps the book's names; mark each cut with `// …`. A page for both
     frameworks uses ### SwiftUI and ### UIKit; when the cited pages show one only, keep that heading and put a line
     above it that says what is missing. Code that belongs to neither UI framework goes straight under ## Example. -->

## Gotchas
<!-- Order of calls, threading, return values, crashes, limits, behavior that differs between frameworks, book errata.
     One per bullet, cited. Book code that looks wrong: keep its logic in the Example and say here what looks wrong.
     An API the book prints in two spellings: name the one the Example does not use, once, with its page.
     A gap the implementer needs filled starts with **Not in the book:** (AGENTS.md, "What the book leaves out"). -->

## Related
<!-- The topic page that says when and why comes first. -->
- [Page title](slug.md): what you find there
