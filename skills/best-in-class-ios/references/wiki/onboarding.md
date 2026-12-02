---
type: topic
title: Onboarding
summary: "Show just enough, keep it quick and let people skip it and find it again. Pick the style that fits: three features, demo content or a guided walkthrough."
aliases: [first-run experience, welcome screen, walkthrough, rule of three, Rule of 3, What's New screen, skip onboarding, onboarding legal text]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-onboarding pp.612-620, ux-onboarding pp.624-625]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Onboarding

Onboarding is the screen or flow that greets people when they first open an app. Nearly every app has one, and the book wants it fast, informative and cheerful, where too many apps make it annoying and intrusive [@ux-onboarding p.612]. Use this page when you design a first-run screen or a What's New screen, or review one; storing whether it was shown is on [Showing onboarding once](onboarding-state.md).

## Rules

- Fit the onboarding to the app and what it is for: some apps need a little more, some a little less. [@ux-onboarding p.613]
- Show just enough: the app's value, or some critical information, and then get out of the way. [@ux-onboarding p.613]
- Onboarding is not an ideal time for a terms-and-conditions modal, a push to sign up or a big carousel of features; avoid them. [@ux-onboarding p.613]
- Keep it very quick. No loading indicator should sit there for more than a few seconds at most. [@ux-onboarding p.613]
- Aim for a smile. Fit the delight to the app's voice; jokes and cuteness are not required. [@ux-onboarding pp.613-614]
- Always give people a button to skip it, whichever style you choose. Forcing onboarding on people is as quick a route to a bad review as an early ratings prompt. [@ux-onboarding p.613; @ux-onboarding p.619]
- Make it easy to get back to later, for example from a settings or configuration screen. Many people install an app only to try it, and may want the tour after all. [@ux-onboarding pp.619-620]
- Show it to new users on fresh installs; the flag that tracks this is on [Showing onboarding once](onboarding-state.md). [@ux-onboarding p.620]
- If you use the rule of three → three main value adds, one or two sentences each, then a button near the bottom with an obvious call to action, usually to dismiss the screen. [@ux-onboarding p.614]
- Stop at three. With four or more features the list stops being memorable, and the features you name start to weaken each other. [@ux-onboarding p.615]
- Build the view so it scrolls and adapts to accessibility settings and to different view sizes. [@ux-onboarding p.619]
- If terms and conditions must appear → show them unobtrusively, out of the way but still reachable: in secondary colors, near the bottom. [@ux-onboarding p.624]

Pick the style that fits the app:

| Style | Use when | Cost | Page |
|---|---|---|---|
| Rule of three: three features and one obvious exit | The app serves a broad audience with mixed know-how; it fits many apps | The simplest style still has to survive rotation, landscape launch and the largest text size | [@ux-onboarding pp.614-615; @ux-onboarding pp.618-619] |
| Demo content, "show, don't tell" | The app has many features or use cases and a varied audience, who probably know how such apps work and want guides only when they ask for them | not shown | [@ux-onboarding pp.616-617] |
| Guided walkthrough, "show and tell" | People must learn critical actions in the real interface | It can annoy people right away; keep it short, informative and skippable, with a how-to project to revisit | [@ux-onboarding pp.617-618] |

## How it works

The book judges every onboarding by three goals: show just enough, be quick, be happy [@ux-onboarding p.613]. Its three examples take different routes, and each fits its app while meeting all three goals [@ux-onboarding p.618].

- **Why three.** People take in a list of three easily and remember it; past that the list loses its stickiness. Apple uses this layout for almost all of its apps, which makes it familiar. [@ux-onboarding p.615]
- **Why Apple uses it.** Its stock apps serve almost everyone, with very different skill levels, so they must make their point quickly and simply. [@ux-onboarding p.614]
- **Design and code both decide.** Whether the rule of three suits the app, and its typography and colors, are design calls; scrolling and adapting to settings and sizes is code. The book treats UX as that mix. [@ux-onboarding p.619]
- **Clear exit, few repeats.** Many people own several devices and don't want the same onboarding after every install, which is why the way out matters. [@ux-onboarding p.613]

## Examples

- **Translate's What's New screen:** three features (Conversation Views, Auto Translate, System-Wide Translation), each with one line of explanation, a small privacy link and one Continue button. [@ux-onboarding p.615]
- **The same screen, for legal text:** "About Translation & Privacy..." sits in small secondary-colored text near the bottom, above Continue. [@ux-onboarding p.624]
- **Craft Docs:** the home screen has two entry points into demo content, a "Welcome to Craft" document and a "Craft For... Creatives" card, so people learn at their own pace. [@ux-onboarding p.616]
- **Things 3:** popovers walk over the real interface (Inbox, the Today list, Projects), each with a button to go on; the last offers to keep a tutorial project. [@ux-onboarding p.617]
- **Things 3 again:** Settings → Help → Create Tutorial Project rebuilds the demo project whenever someone wants the flow again. [@ux-onboarding p.620]

## Pitfalls

- Even the rule of three is harder than it looks. Ask what happens when people rotate the phone, open the app in landscape, or use the largest Dynamic Type size. [@ux-onboarding p.618]
- A walkthrough that teaches by doing can annoy people from the first minute; the book thinks Things 3 avoids it because its tips are quick and informative and can be skipped. [@ux-onboarding pp.617-618]
- **Not in the book:** code for the onboarding screen, its skip button or the settings entry that reopens it. The chapter prints code only for the flag that records it was shown, on [Showing onboarding once](onboarding-state.md). [@ux-onboarding pp.619-620]

Downloads that hold up onboarding are on [Showing onboarding once](onboarding-state.md); a login wall is on [Deferring sign-up and login](deferred-login.md).

## How to test

- Rotate the device while the onboarding is up, launch the app in landscape, and turn on the largest Dynamic Type size. Each screen should still read and scroll. [@ux-onboarding pp.618-619]
- Check the finished design against the three goals: just enough, quick, a reason to smile. [@ux-onboarding p.613; @ux-onboarding p.618]
- Confirm that a skip button is there and that a settings or help screen brings the onboarding back. [@ux-onboarding pp.619-620]

## Since the book

- **Book gap:** The HIG suggests teaching through interactivity, and considering context-specific tips instead of a single onboarding flow, built with TipKit (`Tip`, `TipView`). TipKit's own documentation says to use tips sparingly and not to use them to guide people through the app. ([Apple: Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding), [Apple: TipKit](https://developer.apple.com/documentation/tipkit), checked 2026-12-01)

## Related

- [Showing onboarding once](onboarding-state.md): the viewed flag, the root view chosen at launch, syncing it for reinstalls, background downloads
- [Deferring sign-up and login](deferred-login.md): letting people in before they make an account
- [When to show the paywall](paywall-timing.md): why not at launch, and when a paywall may close the onboarding
- [Build the first-run experience](first-run-experience.md): onboarding in order with launch time, login and the paywall
- [Stress-test a design against real data](design-robustness-checklist.md): rotation, landscape and the largest text size, checked screen by screen
- [Sketching flows at low fidelity](flow-sketching.md): the rule of three applied to an early sketch
- Playbooks that use this page: [Add a paywall](add-a-paywall.md)
