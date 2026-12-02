---
type: playbook
title: Start an app design from nothing
summary: "The order the book works in: mission statement, audience, version-one scope, flow sketches, a fidelity decision, then a voice."
aliases: [design an app from scratch, app design process, design kickoff]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-your-app pp.398-416, design-scattering pp.416-428, design-fidelity pp.428-438, design-voice pp.440-450]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Start an app design from nothing

When this playbook is done, you know what the app does, who it is for, what version one contains, how its screens flow, how you will work out its look, and what voice it speaks in. Use it for a new app, before any design tool or Xcode project is opened. The book asks for this order on purpose: skipping around leads, in the author's experience, to an unfocused design process [@design-voice p.442].

## Before you start

- If you work alone → you make every call yourself: choose the fidelity by your strengths in step 7, and pick the voice in step 8. [@design-fidelity p.429; @design-voice p.448]
- If you work in a team → expect a high fidelity design in step 7, which is far more common in teams, and keep to a voice that may already be set in step 8. At a larger company, some of the choices in step 6 may be made before design starts, and can still change. [@design-fidelity p.437; @design-voice p.448; @design-scattering p.425]
- If the app should run on iPad, as the book says it nearly always should → step 5 adds it to the plan, in version one or soon after. [@design-your-app p.414]
- If the app has already shipped and you are deciding what goes into a later release → this playbook is not the route; [Keep or cut](keep-or-cut.md) judges new work against the mission statement.

## Steps

1. **Answer three questions before you design anything.** What problem does the app solve, who is most likely to use it, and what is its smallest version? Answer them before Sketch, Figma or even paper, in thirty minutes to an hour, and leave details and edge cases for later. [@design-your-app pp.400-402] See [App mission statement](app-mission-statement.md).
2. **Write the mission statement.** One sentence that names the one thing the app sets out to do. If it holds two ideas, keep the one the other depends on and turn the other into a feature (the parent-child method). From now on, every feature is measured against it. [@design-your-app pp.403-406] See [App mission statement](app-mission-statement.md).
3. **Choose the audience.** Think through who will use the app, their habits and what matters to them, and prefer a focused group to "everyone". The statement stays; what changes per audience is how you carry it out. [@design-your-app pp.407-409] See [Target audience and positioning](target-audience.md).
4. **Scope version one.** Sort the features into now, later and never with the mission statement. "Now" is one major feature, a few supporting ones and one nice touch. Cut features, never accessibility, design or user experience quality. If you want to keep yourself to task, the author usually writes the one-liner, a timeline and the feature list into a short planning document. Settle open questions here; the book calls ambiguity the biggest enemy of good iOS design. [@design-your-app pp.410-413] See [Scoping version one](version-one-scope.md).
5. **Ask the bonus questions.** How will the app stand apart if the market is crowded? Will it ship on iPad? Which North Star apps will you keep on your Home Screen for reference? They supplement steps 1 to 4 and never replace them, and they stay open for the whole process. [@design-your-app pp.413-415] See [Target audience and positioning](target-audience.md); for iPad, [Designing for iPad](ipad-design.md).
6. **Sketch every screen of version one at low fidelity.** On paper or in a drawing app, aim for the flow, not the look. Sketch the navigation patterns you are weighing, and start at the splash screen (how much to say, sign-up, pricing). For MiniStocks the author picks what promotes the main value fastest: he defers sign-up, as he advises generally, keeps the splash minimal and monetizes later. Where a decision is open, draw several scenarios and keep the one that feels right; with a novice audience, the author opts to preselect MiniStocks's stocks, where the version-one plan had the user pick three. Walk through every main screen, and add nothing beyond version one. [@design-scattering pp.417-427; @design-your-app p.410] See [Sketching flows at low fidelity](flow-sketching.md). Choosing between hierarchical, flat and experience-driven navigation is on [Navigation structure](navigation-structure.md).
7. **Decide the fidelity.** Pay the time up front in a pixel-accurate design file, or along the way by working out the look in code; the author mixes the two, which works for some people and not for others. If you go high fidelity → plan a healthy chunk of time, and make the file account for real data, not just the golden path. If you design in code → set up a loose design system somewhere, and consider a design file for a flow buried deep in the app. [@design-fidelity pp.428-437] See [High or low fidelity](high-or-low-fidelity.md).
8. **Settle the voice.** Now that you know what the app does, who it is for and what version one holds, derive the voice from that: how should the app make those people feel, and how should they describe it to others? Keep one tone across the app, and settle it before colors, typography and copy, which the author sees as functions of the voice. [@design-voice p.440; @design-voice p.442; @design-voice pp.448-449] See [App voice](app-voice.md).

## Done when

- The mission statement is one sentence with one core responsibility. [@design-your-app p.404]
- The features are sorted into now, later and never, and "now" holds one major feature, a few supporting ones and one nice touch. [@design-your-app p.410]
- The sketch covers every main screen of version one and no feature beyond it. [@design-scattering p.427]
- You know whether the look comes from a design file, from code or from both; a rough draft is as fine a starting point as a polished file. [@design-fidelity pp.437-438]
- The voice is chosen, and you can say how it should make the audience feel. [@design-voice pp.448-450]
- A high fidelity file passes [Stress-test a design against real data](design-robustness-checklist.md). The next decision is [Choose navigation and bars for an app](choose-navigation-and-bars.md).

## Since the book

- **HIG, 2026-06:** For step 5's question on standing apart, the reintroduced design principles say under Purpose to investigate existing solutions, avoid re-creating them, and define what sets the product apart; see [Target audience and positioning](target-audience.md). ([Apple: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), checked 2026-12-01)
- **iPadOS 26:** Shipping on iPad (step 5) now means planning for resizable windows: opting out of iPad multitasking and resizing with `UIRequiresFullScreen` is deprecated, and an iPad app is expected to adapt to the window size people choose, with `UISceneSizeRestrictions` and `prefersInterfaceOrientationLocked` for the limits that remain; see [Designing for iPad](ipad-design.md). ([Apple: UIRequiresFullScreen](https://developer.apple.com/documentation/bundleresources/information-property-list/uirequiresfullscreen), checked 2026-12-01)
- **iOS 26:** The navigation patterns step 6 sketches look different now: the iPhone tab bar floats above the content at the bottom, on Liquid Glass, and search goes in a tab of the tab bar or in a toolbar at the bottom or top of the screen; see [Sketching flows at low fidelity](flow-sketching.md). ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)
- **iOS 26:** If step 7 lands on a high fidelity file, draw it from current components: standard bars, sheets and controls adopted Liquid Glass, and the HIG points to Apple Design Resources for templates; see [High or low fidelity](high-or-low-fidelity.md). ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), checked 2026-12-01)
- **HIG:** Apple's Writing guidelines separate the two words step 8 treats as one: keep the app's voice consistent, and match the tone to the situation, straightforward in an error, light and congratulatory when someone reaches a goal; see [App voice](app-voice.md). ([Apple: Writing](https://developer.apple.com/design/human-interface-guidelines/writing), checked 2026-12-01)

## Related

- [App mission statement](app-mission-statement.md): the three questions, the sentence shapes and the parent-child method
- [Target audience and positioning](target-audience.md): narrowing the audience, standing out, iPad and North Star apps
- [Scoping version one](version-one-scope.md): now, later and never, and the planning document
- [Sketching flows at low fidelity](flow-sketching.md): the sketching stages and what to leave out
- [High or low fidelity](high-or-low-fidelity.md): the trade-offs of a design file against designing in code
- [App voice](app-voice.md): where tone shows up and how to choose it
- [Navigation structure](navigation-structure.md): the navigation choice the sketches start
- [Keep or cut](keep-or-cut.md): deciding what goes into later releases
- [Stress-test a design against real data](design-robustness-checklist.md): checking a mockup before it is built
- [Choose navigation and bars for an app](choose-navigation-and-bars.md): the next step after the design basics
- [Learning design](learning-design.md): how a developer learns design
