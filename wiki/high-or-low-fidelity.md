---
type: topic
title: High or low fidelity
summary: "A pixel-accurate design file costs time up front and speeds up coding; designing in code does the reverse. Choose by when you can afford the cost."
aliases: [high fidelity design, low fidelity design, hi-fi, lo-fi, atomic design, golden path, design in code, design file, hybrid fidelity]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-fidelity pp.428-438]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# High or low fidelity

After the flow sketches comes a fork: invest in a pixel-accurate design in Sketch, Figma or a similar tool, or carry on from the sketch and work out the look in code [@design-fidelity p.428]. Either way you pay in time; the choice is when you pay, and neither path is wrong [@design-fidelity pp.428-429]. Use this page when deciding how far to take a design before building it, or when you are handed a polished mockup.

## Rules

- Decide when to pay the time cost: up front in a design file, or along the way as questions come up in code. [@design-fidelity p.428]
- Choose by your strengths. Developers tend to dive into code; designers like to build a high fidelity vision of the app before Xcode is ever opened. [@design-fidelity p.429]
- If you work in a team → expect high fidelity; it is far more common in teams. Working alone, you are free to choose. [@design-fidelity p.437]
- If you use a design tool but want to keep moving → make a low fidelity version of the wireframe there that settles just enough, such as colors and font sizes. [@design-fidelity p.428]
- If you go high fidelity → budget plenty of time. A good one should take a while, because it settles colors, active and inactive states, flows and more. [@design-fidelity p.433]
- If you go high fidelity → define components once (buttons and their subtypes, colors, font weights) and build new screens from them. [@design-fidelity pp.432-433]
- Check a high fidelity design against real data before you build it; if someone else made it, challenge them to cover the gaps. [@design-fidelity pp.433-434]
- If you design mostly in code → set up a loose design system somewhere, so you need not run the app to learn what color a section header is. [@design-fidelity p.436]
- If a screen sits deep in the app (several taps away, with no shortcut you can add) → consider a high fidelity design for that flow even if you otherwise work in code. [@design-fidelity p.436]
- If you want a middle path → the author mixes both methods: a half-finished design file serves as a guideline while he finds the final look during development. It works for some people and not for others (see Pitfalls). [@design-fidelity p.437]
- Consider designing directly in SwiftUI; the book argues it can be nearly as fast as a design tool, or faster, depending on your skill. [@design-fidelity p.437]
- Try the approach you expect not to suit you. Even if you drop it, you take lessons back to your own design flow. [@design-fidelity p.437]

## How it works

High fidelity, as the book defines it, is a document in which every flow, screen, button, color and piece of copy is designed [@design-fidelity p.430]. Low fidelity, the author's usual "find it in code" method, starts from the wireframe sketch and tweaks from there [@design-fidelity p.428].

The trade-offs as the author has seen them; he notes that your list may be the other way round [@design-fidelity p.429]:

| Approach | Pros | Cons | Page |
|---|---|---|---|
| High fidelity | Less guessing: flows, button placement and text fit are settled. Faster implementation: the file is a blueprint. Predefined components | Takes a lot of time. Golden path: mockups assume ideal data | [@design-fidelity pp.430-434] |
| Low fidelity | Instant gratification: the app is on a device early. Design and implementation happen together | Time is a gamble: every change needs a simulator or device. No reference: you look up your design system in code | [@design-fidelity pp.434-436] |

Decisions are faster in a program built for design than in code, whether SwiftUI or UIKit. The book's bar chart shows the cost of a decision much higher while coding; it has no numbers [@design-fidelity pp.430-431].

Atomic design builds up from atoms (a button) to molecules (a table row) to organisms (a grouped table). With those predefined, a new screen such as settings is mostly assembly [@design-fidelity pp.432-433].

SwiftUI suits low fidelity: it gives visual feedback while you code, and the book says it aims to end the storyboard-or-code debate. The author has long preferred designing UIKit interfaces in code as well [@design-fidelity p.435].

## Examples

- **A Sketch file for an online learning app:** artboards for Home, Search, search results, filters, a teacher list and an empty Saved screen, side by side. [@design-fidelity p.430]
- **Atomic design** shown as a blue button, a table row with a chevron, and a grouped table. [@design-fidelity p.432]
- **Dribbble search results for iOS designs:** polished mockups whose text always fits, the book's picture of golden path design. [@design-fidelity pp.433-434]
- **Spend Stack:** a half-finished Sketch file served as a guideline; the shipped app ended up quite different from it. [@design-fidelity p.437]

## Pitfalls

- Golden path mockups show perfect input, text that fits exactly and conveniently matched font sizes. Real data hardly ever behaves like that. [@design-fidelity pp.433-434]
- Low fidelity gets Xcode open sooner, but it can take more time in total: every change goes through the compiler and a simulator or device, and deep flows make that worse. [@design-fidelity p.428; @design-fidelity p.436]
- Without a reference, you end up reading code files to find out what your own design system is. [@design-fidelity p.436]
- The hybrid works well for some people and is a disaster for others. [@design-fidelity p.437]
- **Not in the book:** what a loose design system contains beyond colors, or what form it takes; the chapter only says to keep one somewhere. [@design-fidelity p.436]

## How to test

Fill the high fidelity design with real-world input: Dynamic Type, longer and shorter names, right-to-left text, dark mode, accessibility. Look for images that clip, layouts that have to stack and interface axes that change [@design-fidelity pp.433-434]. The full check is [Stress-test a design against real data](design-robustness-checklist.md).

## Since the book

- **iOS 26:** Standard bars, sheets and controls changed their look with Liquid Glass, so a high fidelity file drawn from older components no longer matches what the app will show. Build the file from Apple's current templates, which the HIG points to as Apple Design Resources. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), checked 2026-12-01)

## Related

- [Sketching flows at low fidelity](flow-sketching.md): the wireframe sketch both paths start from
- [Stress-test a design against real data](design-robustness-checklist.md): the checks that catch a golden path design
- [App voice](app-voice.md): the next step in the book's order, a consistent tone for the design
- [Start an app design from nothing](start-an-app-design.md): where the fidelity decision fits in the design process
