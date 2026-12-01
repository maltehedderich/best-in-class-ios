---
type: topic
title: Scoping version one
summary: "Sort features into now, later and never against the mission statement. Version one leaves out features, never design, accessibility or UX quality."
aliases: [MVP, smallest shippable version, 1.0 scope, now later never, MVP planning document, lean 1.0]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-your-app pp.409-413, design-scattering pp.426-428]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Scoping version one

The third question before design asks what the smallest version of the app looks like. The book skips formal MVP and lean-startup methods and keeps it simple: find the most shippable version in terms of features [@design-your-app pp.409-410]. Use this page when planning a 1.0, or when a first release keeps growing.

## Rules

- Sort the features with the mission statement into three groups: what to do now, what you might do later, and what you will not do at all. [@design-your-app p.410]
- Make "now" one major feature, a few supporting ones and one nice-to-have touch of polish. [@design-your-app p.410]
- Cut features, never design: a 1.0 leaves features for later releases, not design considerations. [@design-your-app p.411]
- Make version one solid in accessibility, design and user experience. [@design-your-app pp.412-413]
- Do a few things well rather than many things passably. Fewer tasks per release leave time to design each one properly. [@design-your-app p.412]
- If you want to keep yourself to task and out of "development hell" → the author usually keeps a short planning document: a one-liner, a timeline checklist from mission statement to shipping, and the MVP feature list. [@design-your-app p.412]
- Settle open questions now. The book calls ambiguity the biggest enemy of great iOS design, and this step the last chance to stop it. [@design-your-app p.413]
- While sketching, keep to the screens of version one, and remind yourself that everything else comes later. [@design-scattering pp.426-427]
- Keep moving: ambiguity and indecision kill a product's momentum, so work fast and iteratively. [@design-scattering pp.427-428]

## How it works

The MiniStocks version one, in the three tiers the book uses [@design-your-app pp.410-411]:

| Tier | MiniStocks |
|---|---|
| Main feature | Three stocks, shown fast |
| Supporting | A few detailed figures for one stock |
| Just for fun | A custom transition from the overview into a stock's data |

Why features go before quality: people quickly delete apps whose design they do not enjoy, but stay with one that lacks some features its rivals have, and in the author's experience the reverse does not hold. An app full of features that are slow, obviously built on web views or look wrong is deleted, unless it has a near-monopoly in its genre [@design-your-app pp.411-412].

What makes a 1.0 late, by the book's account, is shipping many features up front, not building it with care for accessibility, design and UX [@design-your-app pp.412-413].

The planning document's timeline runs: define the mission statement, define the MVP, draw wireframe flows, develop the MVP, test, market, ship [@design-your-app p.412].

## Examples

- **MiniStocks version one:** a main view of three stocks the user picked, shown at every launch; a tap leads to some details (the book's placeholders A, B and C), with more (D, E and F) later; one custom transition into the details for polish. [@design-your-app p.410]
- **The "Super tiny MVP exercise" document:** a one-liner, the timeline with its first two steps checked off, and the start of the MVP list (pick three stocks, always show them at launch). [@design-your-app p.412]
- **The finished MiniStocks sketch:** six screens (splash, main, details, choose a stock, share, settings), and nothing beyond the version-one plan. [@design-scattering p.427]

## Pitfalls

- Reading "lean 1.0" as "1.0 with less design". Version one drops features, not design considerations. [@design-your-app p.411]
- Scope creeps in while sketching: the medium has little friction and the pace is fast, so you do not feel the weight of each added screen or feature. [@design-scattering p.426]
- **Not in the book:** how to tell "later" from "never" for a given feature; the chapter only says the mission statement decides. [@design-your-app p.410]

## How to test

- After release, ask people who used the app what it is for. If version one was scoped well, their answer is close to your mission statement. [@design-your-app p.411]
- Review the finished sketch for what it leaves out: it should have no features beyond the ones you planned. [@design-scattering p.427]

## Related

- [App mission statement](app-mission-statement.md): the yardstick that sorts features into now, later and never
- [Keep or cut](keep-or-cut.md): the same decisions for later releases, with reasons to keep and to cut
- [Sketching flows at low fidelity](flow-sketching.md): the next step, drawing every screen of version one
- [Focus for side projects](focus-for-side-projects.md): habits for actually finishing a project next to a job
- [Start an app design from nothing](start-an-app-design.md): where scoping fits in the design process
- [Target audience and positioning](target-audience.md): who the app is for, and how that shapes its features
