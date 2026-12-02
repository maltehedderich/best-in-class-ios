---
type: topic
title: Learning design
summary: "Design can be learned like programming. The author learned it from the HIG and a journal of why apps he liked felt right; expect many small revisions."
aliases: [Human Interface Guidelines, HIG, design is learnable, design iteration, tiny improvements]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-learning pp.387-395, design-epilogue pp.603-605]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Learning design

Design is a skill like programming: it comes fast to some people and slowly to others, and the only difference is how long it takes before the work is good [@design-learning pp.389-390]. The book holds that anyone able to learn programming can learn good design, and that design decides whether an app sinks or swims [@design-learning p.389; @design-learning p.391]. Use this page when a developer treats design as optional, or asks how to get better at it.

## Rules

- Treat design as a deciding factor in the app's success; working features do not make up for it. [@design-learning p.389; @design-learning p.394]
- If you want a way in → the book tells, as the author's story rather than as steps, what he did after the first Spend Stack failed: he read Apple's Human Interface Guidelines, wrote down in his journal why he liked some apps and why they made him feel the way they did, and kept his favorite apps on his Home Screen, even rarely used ones, to look at them and stay inspired. [@design-learning pp.392-393]
- He repeated this process for a long time, and still does. [@design-learning p.393]
- Plan for revision after revision: early design choices often do not survive, and the finished design may look nothing like the first one. [@design-epilogue p.604]
- Improve in small steps, to your work or to how you think about it; do not wait for one big revelation. [@design-epilogue p.604]
- Learn design as a skill of its own. Being able to write and ship working code did not make the author's apps look good; they looked amateur until he learned design. [@design-epilogue pp.603-604]

## How it works

Why programming can feel easier: in the author's experience as a developer, by the time he gets involved the product is scoped, the wireframes exist and a high fidelity design is ready, so "what am I making?" has been answered for him [@design-learning p.390]. Designing means answering it yourself: what a tap does, whether a button sits at the top or the bottom, color, typography, hierarchy, navigation [@design-learning p.390]. The book calls programming the more prescriptive, rule-bound discipline and design the more free-form, abstract one [@design-learning p.390]. Its design process starts from that question: [App mission statement](app-mission-statement.md).

Design also moves differently. In code, the main choices made early usually hold; in design you revise until you step back and think "this might work", and sometimes the whole approach changes on the way [@design-epilogue p.604].

Where other pages pass on what the Human Interface Guidelines say: the text-style sizes on [SF Symbols](sf-symbols.md), the label colors on [Dark Mode](dark-mode.md), the advice against copying Safari on [In-app browsing with Safari](safari-view-controller.md), and, on [Navigation bars](navigation-bars.md), the author's doubt that they give firm advice on where Done goes.

## Examples

- **Spend Stack, 2011.** A hot-pink list screen under a purple navigation bar. It sold to the author's family on launch day and to almost nobody else; one user told the author that the idea was solid but the app was unpleasant to look at and to use. [@design-learning p.392]
- **Spend Stack, 2019.** The same mission and nearly the same features, in plain, light system styling. It was featured on the App Store, picked as App of the Day, used by Apple as a retail demo, and acquired a year after launch. The book's conclusion: design was the one major difference. [@design-learning pp.393-394]
- **Apple's feature-cluster keynote slide.** A grid of feature tiles around an iOS tile, shown as a design Apple made popular and the tech industry then copied. [@design-learning p.388]

## Pitfalls

- The book gives three reasons the first Spend Stack failed: operations that only gestures could perform, colors that were striking in a bad way, and no support for accessibility needs. [@design-learning p.392]
- Progress at design can feel slow. Do not read slow progress as proof that you cannot learn it. [@design-learning p.394]
- **Not in the book:** p.392 names the Human Interface Guidelines as reading, but the chapter says nothing about their content or where to start in them. [@design-learning p.392]

## How to test

- Ask whether the look serves the app's goal: does the finance app's design help people work with their money, does the sports app's design help them follow the scores? [@design-learning p.395]
- Let users judge. You may like your own design and feel good about it, but whether it is good is for users to decide. [@design-learning p.394]
- After each revision, step back and look at the whole. You are looking for the moment you think "this might work". [@design-epilogue p.604]

## Since the book

- **HIG, 2026-06:** The Human Interface Guidelines now open with Getting started: Design principles (reintroduced in June 2026: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight), then a page per platform, such as Designing for iOS and Designing for iPadOS. Foundations (accessibility, color, layout, materials, typography, writing and more), Patterns and Components follow. ([Apple: Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines), [Apple: Getting started](https://developer.apple.com/design/human-interface-guidelines/getting-started), [Apple: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), checked 2026-12-01)
- **iOS 26:** The HIG was updated for Liquid Glass. Designing for iOS points to two WWDC25 sessions as the introduction to the new look: Meet Liquid Glass and Get to know the new design system. ([Apple: Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios), [Apple: Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/), [Apple: Get to know the new design system](https://developer.apple.com/videos/play/wwdc2025/356/), checked 2026-12-01)

## Related

- [App mission statement](app-mission-statement.md): the first step of a design, answering what you are making
- [Start an app design from nothing](start-an-app-design.md): the order in which the book designs an app
- [Clarity, deference and depth](ios-design-themes.md): the three themes that make an app feel at home on iOS
- [Target audience and positioning](target-audience.md): North Star apps, the reference apps to keep within reach while designing
- [Design](design.md): every design page, and how the book separates design from user experience
