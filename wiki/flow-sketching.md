---
type: topic
title: Sketching flows at low fidelity
summary: "Sketch every screen of version one on paper, quickly, to find the app's flow. Compare navigation options, start at the first screen and add no features."
aliases: [wireframing, low-fidelity sketch, sketching flows, splash screen sketch, annotated wireframes]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-scattering pp.416-427]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Sketching flows at low fidelity

Once the problem, the audience and the smallest version are clear, the book sketches the app quickly, on paper or in a drawing app on iPad, to find its flow: how the app guides people through everything it does [@design-scattering pp.416-417]. The list of screens comes out along the way, and nothing has to look good yet [@design-scattering pp.416-417].

## Rules

- Draw on a sheet of paper or in any iPad app that lets you draw; keep everything low fidelity. [@design-scattering p.417]
- Aim at the flow, not the look: how people move through the app's functions, and which screens that takes. [@design-scattering p.417]
- If more than one navigation pattern could fit (a tab bar, a navigation stack, something else) → sketch them out before you choose, to get a feel for where each might lead. The author cannot tell which one works until he thinks them through that way. [@design-scattering pp.417-418]
- Start at the splash page and decide three things: how much to tell people up front, whether there is a sign-up flow, and whether to show subscription pricing. [@design-scattering pp.419-420]
- Quickly jot down each option to see how it feels; the low-effort medium is what makes that possible. [@design-scattering p.420]
- Stay shallow. If a flow will exist (a subscription), note that it is part of the flow; do not write out all of its copy or designs here. [@design-scattering p.420]
- For MiniStocks, the author makes the next choices to promote the main value proposition as quickly as possible. [@design-scattering pp.421-422]
- If the app has any sign-up → defer it so people can use the app without one ([Deferring sign-up and login](deferred-login.md)). [@design-scattering p.422]
- Keep the splash page minimal and bring in monetization only after the app has proven its value; the book makes both choices for MiniStocks to get people into the app fast ([When to show the paywall](paywall-timing.md)). [@design-scattering p.422]
- Don't worry about copy yet: a few scribbled lines mark where text will go. Don't try to line up components perfectly either. [@design-scattering p.423]
- Then walk through the rest of the app, every place people could go, until all main screens are sketched. [@design-scattering p.424; @design-scattering p.426]
- If a decision is open (pick stocks during onboarding, or show some right away) → draw several scenarios, keep the one that feels right and drop the rest. That costs no time. [@design-scattering pp.425-426]
- For MiniStocks, the author settles this one by the audience: for novices he opts to preselect high-impact stocks, sparing them a stressful first choice that might keep them from using the app. The version-one plan had the user pick the three stocks. [@design-scattering p.424; @design-scattering p.426]
- Time-box decisions about data access and API providers: take a good compromise between value and utility and move on, instead of comparing prices for days. [@design-scattering p.426]
- Add no screens or features beyond version one; the low-friction medium makes it tempting ([Scoping version one](version-one-scope.md)). [@design-scattering pp.426-427]

## How it works

The stages the book goes through for MiniStocks:

| Stage | What gets sketched | Page |
|---|---|---|
| Navigation | A tab bar, a navigation bar with a search field, or something else; the tab bar explored as a three-screen flow | [@design-scattering pp.417-419] |
| Opening flow | Splash, sign-up and subscription options side by side | [@design-scattering pp.419-421] |
| First screen | The chosen splash, with notes on the features it names | [@design-scattering p.423] |
| Main screens | Each main screen with notes on open questions, then where it leads | [@design-scattering pp.424-426] |

Pen and paper or a drawing app make options cheap, which is why the book insists on being nimble at this stage [@design-scattering p.420]. The author tends to write as many notes in his sketches as components, a caption says; the main-screen sketch notes open questions on Dynamic Type and graph accessibility [@design-scattering p.423; @design-scattering p.425]. The book counts momentum among the most important parts of app development; sketching an option and leaving it behind costs nothing [@design-scattering pp.425-426]. At larger companies many of these choices are made before design starts, though they can still change; for indie developers they come up everywhere [@design-scattering p.425].

## Examples

- **Three blank iPhones** labeled Tab Bar, Nav Bar and Something Else: the navigation options to weigh. [@design-scattering p.418]
- **"Exploring Tab Bar":** Main Feed, Drill Down and View Stocks in sequence, a different tab circled on each. [@design-scattering p.419]
- **Splash, Sign Up and Subs** drawn side by side, each part labeled (App Icon and Continue; Email, Apple Sign in and Submit; Header, Features and CTA). [@design-scattering p.421]
- **The splash under the heading "Follow Rule of 3":** a first view with three stock rows, and notes naming three features: three quick stocks, drill down into stock data, fast with no sign-up. [@design-scattering p.423]
- **The main screen:** Apple, Tesla and Microsoft rows with line graphs, a note to drag for details, and notes asking how Dynamic Type will work and how to make the graph accessible. [@design-scattering p.425]

## Pitfalls

- Onboarding is the tempting detour: the book says not to dig into what makes a great onboarding page at this stage. [@design-scattering p.423]
- This chapter shows the "Rule of 3" only as a heading in the p.423 sketch and never states it in the text. [@design-scattering p.423] The rule of three for first screens is on [Onboarding](onboarding.md).
- **Not in the book:** a sketch note says an iOS 15 API exists for making graphs accessible, but the page does not name it. [@design-scattering p.425]
- **Not in the book:** how long the time-box for data-provider decisions should be. [@design-scattering p.426]

## How to test

- Picture each sketched option in high fidelity, as if you opened the running app with it. Ask how it feels and whether one works better than the others. [@design-scattering p.421]

## Since the book

- **iOS 26:** The two patterns the book sketches look different now. The iPhone tab bar floats above the content at the bottom, on Liquid Glass. Search goes in a tab of the tab bar, in a toolbar (at the bottom if there is room, else at the top, where it shows as a button) or inline with content, rather than as a field under the navigation bar's title. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)
- **Book gap:** Apple's iOS 15 API for chart accessibility is the audio graph: adopt `AXChart` and set `accessibilityChartDescriptor` to an `AXChartDescriptor` in UIKit, or use `accessibilityChartDescriptor(_:)` with an `AXChartDescriptorRepresentable` in SwiftUI. Swift Charts (iOS 16) supports accessibility features on its own. The book does not say that this is the API its sketch note means. ([Apple: Representing chart data as an audio graph](https://developer.apple.com/documentation/accessibility/representing-chart-data-as-an-audio-graph), [Apple: accessibilityChartDescriptor(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilitychartdescriptor(_:)), [Apple: Swift Charts](https://developer.apple.com/documentation/charts), checked 2026-12-01)

## Related

- [Scoping version one](version-one-scope.md): the features the sketch may contain, and nothing more
- [High or low fidelity](high-or-low-fidelity.md): the next decision, a design file or the look worked out in code
- [Navigation structure](navigation-structure.md): choosing hierarchical, flat or experience-driven navigation
- [Deferring sign-up and login](deferred-login.md): letting people in before asking for an account
- [When to show the paywall](paywall-timing.md): when monetization should appear
- [Onboarding](onboarding.md): the rule of three and the other styles of first screen, designed after the sketch
- [Start an app design from nothing](start-an-app-design.md): where sketching fits in the design process
