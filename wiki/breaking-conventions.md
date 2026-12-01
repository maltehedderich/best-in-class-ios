---
type: topic
title: Breaking conventions tactfully
summary: "An app can break iOS conventions and still feel at home, but not by being different only to feel different. Design sense, built on the three themes, tells them apart."
aliases: [custom versus platform controls, inline data on rows, paper cuts, break iOS conventions]
domains: [design, ux]
frameworks: []
platforms: [iphone, ipad]
sources: [design-home pp.594-597, ux-epilogue pp.1010-1011]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Breaking conventions tactfully

An app can break iOS design conventions and still feel at home, but the book draws a line between that and being different only to be different [@design-home p.594]. Good user experience sits in a balance: a usable, predictable app on one side, platform technologies with a touch of your own design opinions on the other [@ux-epilogue p.1010]. Use this page when a design calls for a custom control or an unusual flow instead of the standard one.

## Rules

- Build the foundation first: follow the three iOS themes, clarity, deference and depth. With practice you will know when leaving the beaten path feels right. [@design-home p.594]
- Don't be different only to feel different; the book draws the line there. [@design-home p.594]
- If you depart from a convention → aim for what the book praises in Things 3's custom drag and drop: it is understandable, feels great and makes sense in the app's context. [@design-home p.594]
- Develop the design sense to tell a justified departure from an unjustified one; the book holds that there is a correct and an incorrect way to be different. [@design-home p.594]
- If people skim a screen for quick shots of data → consider showing that data inline on taller list rows, instead of a list that leads to a detail view. [@design-home pp.594-595]
- If you take such a different route, execute it well; the idea alone does not carry it. [@design-home p.595]
- Don't expect a departure to work everywhere: the book says inline row data would probably be annoying if every app worked that way. [@design-home p.595]
- Know when a plain platform control will feel better than a customized one, and when a bit of flair is exactly what a part of the app needs. [@ux-epilogue p.1011]
- Look for "paper cut" issues: small things that are off here and there and spoil how the app feels. [@ux-epilogue p.1011]
- Develop your own design style, but keep the person using the app at the center of every decision. [@ux-epilogue p.1011]

## How it works

The book's argument for departures: being different is not bad in itself, or every app would use the standard controls and designs and nothing else [@design-home p.594]. What it asks for is judgment. User experience is subjective and opinionated, and the book measures it by how an app feels more than how it looks [@ux-epilogue p.1011]. You feel it when it is done right, and an app that gets it wrong makes people suffer [@ux-epilogue p.1011].

Two departures the book approves of [@design-home pp.594-595]:

| Convention | Departure | Why it works | Page |
|---|---|---|---|
| The standard iOS drag interactions | Things 3 drags whole sections of data around | Understandable, feels great, fits the app's context | [@design-home p.594] |
| List, tap a row, then a view with more data (typical on iPhone; inline data is more common on iPadOS) | Apple Health shows the data inline, on taller rows | People who skim the screen want quick shots of data right away, and the rows are executed well | [@design-home pp.594-595] |

The work is never finished: the book calls finding this balance a constant pursuit [@ux-epilogue p.1010].

## Examples

- **Things 3 by Cultured Code:** a custom drag and drop that does not follow all standard iOS drag interactions, yet feels at home. [@design-home p.594]
- **Apple Health Summary:** Favorites rows that show Activity rings, Caffeine, Cardio Fitness with a tiny range chart, and Dietary Energy, without a tap. [@design-home p.595]

## Pitfalls

- The text praises Apple Health's "details of sleep patterns", but the screenshot shows no sleep data, only Activity, Caffeine, Cardio Fitness and Dietary Energy. [@design-home p.595]
- **Not in the book:** a test for whether a departure is justified; the book shows what works in Things 3 and leaves the rest to design sense built with practice. [@design-home p.594]

## How to test

- Put yourself in the user's place, or talk to users: who are they, what are they after, what are they trying to do, why did they think the app could do it? Let their feedback guide the decision. [@ux-epilogue p.1011]

## Since the book

- **HIG, 2026-06:** The HIG's design principles are tools to weigh competing priorities. Its Design principles page names eight (purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight); clarity, deference and depth are not among them. Familiarity says to ground the experience in established patterns and apply them consistently; purpose says to find new ways to solve the problem and define what sets the product apart. For custom gestures, the HIG asks that they be necessary, discoverable, straightforward, distinct, and never the only way to perform an important action. ([Apple: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), [Apple: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures), checked 2026-12-01)

## Related

- [Clarity, deference and depth](ios-design-themes.md): the foundation to have in place before breaking a convention
- [Gesture design](gesture-design.md): why obscure or reinvented gestures frustrate people
- [Search tokens, scopes, suggestions and filters](search-refinements.md): ways to extend the standard search
- [Drag and drop](drag-and-drop.md): the standard drag interactions that Things 3 departs from
- [Playfulness](playfulness.md): small optional delights, the "splash of flair" done safely
- Checklists that use this page: [Design review checklist](design-review-checklist.md)
