---
type: playbook
title: Build the first-run experience
summary: "From icon tap to first value: a fast launch, onboarding that can be skipped, no forced login, no blocking downloads, and a paywall only after the app has shown its worth."
aliases: [first launch flow, new user experience, FTUE, time to first value]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-easy-flying pp.608-610, ux-launch-time pp.627-637, ux-onboarding pp.612-627, ux-purchases pp.693-704]
currency: superseded
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Build the first-run experience

> **Superseded.** Step 2's route through on-demand resources no longer applies: Apple deprecated them in iOS 27 in favor of Background Assets. See [Since the book](#since-the-book).

When this playbook is done, a new user gets from the tap on the icon to what the app is good at without friction: a fast launch, a short onboarding they can skip, no account demanded up front, no wait for downloads and no sales pitch before the app has proven itself. The book's first example of user experience is this moment: a splash screen should be snappy and informative without getting in the way, and a network request behind it must not hold people up [@ux-easy-flying p.608]. Use it when you build the first launch of an app, or review one.

## Before you start

- If the app needs a subscription to work at all (a SaaS product with no free option) → step 9 closes the onboarding with the offer, where the book places the paywall for such apps. If it has a free tier or freemium parts → step 9 can keep the paywall out of the first run. [@ux-purchases pp.694-697]
- Step 10 applies wherever people are about to sign up for or trial a subscription, most of all when the paywall is part of the onboarding. If the first run offers no subscription or trial → skip step 10. [@ux-purchases p.703]
- If the app is UIKit → step 6 keeps the flag in `UserDefaults` and picks the root in the scene delegate. If it is SwiftUI → step 6 uses `@AppStorage` in the `App` struct, and step 1 has no SwiftUI callbacks to name. [@ux-onboarding pp.620-622; @ux-launch-time p.632]
- If the onboarding needs no video, other media or network data → skip step 2. [@ux-onboarding pp.622-623]
- If the app does not use CloudKit → skip step 7; the book ties the synced flag to CloudKit apps. [@ux-onboarding p.623]
- If the app has no account or sign-in → skip step 8. [@ux-onboarding p.625]

## Steps

1. **Make the launch fast.** Aim for Apple's 400 ms from the tap on the icon to the first interactive view, judged on cold launches; a resume from the app switcher is not a launch. [@ux-launch-time pp.627-629] Do the bare minimum in the launch callbacks: in UIKit without scenes `UIApplicationWillFinishLaunching` and `UIApplicationDidFinishLaunching`, with scenes `willConnectToSession`, `sceneWillEnterForeground` and `sceneDidBecomeActive`. [@ux-launch-time p.632] **Not in the book:** where a SwiftUI `App` does its launch work; see [Launch time](launch-time.md). The book counts preserved state as a help for launch time too. [@ux-launch-time p.637] See [Launch time](launch-time.md) and [State restoration](state-restoration.md).
2. **Keep downloads off the first screens.** Don't make people wait for a video or other media: an app that opens to a loading indicator loses many potential customers right there. [@ux-onboarding pp.622-623] Fetch what the onboarding depends on in the background, or move the media to a screen people visit at their own pace, such as settings. [@ux-onboarding p.623] Apple's framework for this is on-demand resources; your own networking works too. [@ux-easy-flying p.610; @ux-onboarding p.623] **Not in the book:** a background fetch with your own networking; see [Showing onboarding once](onboarding-state.md). The tags are on [On-demand resources](on-demand-resources.md).
3. **Pick the onboarding style.** Hold it to three goals: show just enough, be quick, aim for a smile. Onboarding is not an ideal time for terms-and-conditions modals, pushes to sign up or big carousels of features. [@ux-onboarding p.613] Choose the rule of three for a broad audience, demo content for an app with many uses, or a guided walkthrough when people must learn critical actions in the real interface. [@ux-onboarding pp.614-618] If legal text must appear → put it near the bottom, in secondary colors. [@ux-onboarding p.624] See [Onboarding](onboarding.md).
4. **Build it for every size and setting.** The onboarding view must scroll and adapt to accessibility settings and view sizes: try a rotation, a launch in landscape and the largest Dynamic Type size. [@ux-onboarding pp.618-619] **Not in the book:** code for the onboarding screen; see [Onboarding](onboarding.md).
5. **Give it a way out and a way back.** Every onboarding gets a button to skip it, whatever the style. [@ux-onboarding p.619] Make it easy to reopen later, for example from a settings screen, as Things 3 can restore its demo project from its settings. [@ux-onboarding pp.619-620] **Not in the book:** code for the skip button or the settings entry; see [Onboarding](onboarding.md).
6. **Show it once.** Onboarding is for new users on fresh installs: record in user defaults that it was shown. [@ux-onboarding pp.620-621] UIKit reads the flag in the scene delegate's `scene(_:willConnectTo:options:)` and sets the window's root view controller from it [@ux-onboarding p.621]; SwiftUI branches inside `WindowGroup` in the `App` struct on an `@AppStorage` flag [@ux-onboarding p.622]. **Not in the book:** where the flag is set, when the onboarding ends or is skipped; see [Showing onboarding once](onboarding-state.md).
7. **Skip it on a reinstall or a second device (CloudKit apps).** Also write the flag to `NSUbiquitousKeyValueStore`, the syncing variant of user defaults. It may not have synced by the first launch, one more reason to keep the onboarding skippable. [@ux-onboarding pp.623-624] **Not in the book:** reading the synced flag back at launch; see [Showing onboarding once](onboarding-state.md).
8. **Let people in before you ask for an account.** If you can, let people use the app, or parts of it, before they have to create or sign in to an account. [@ux-onboarding p.625] **Not in the book:** how to build the guest mode, and where to ask for the account later; see [Deferring sign-up and login](deferred-login.md).
9. **Hold the paywall until the app has shown its worth.** Try to avoid a sales pitch right after launch, even when paying is the only option. [@ux-purchases pp.693-694] If a subscription is required → let the onboarding show the value first and put the offer last, with a read-only demo mode if you can [@ux-purchases pp.697-698]. Otherwise → consider showing paid features in place, or metering use and waiting for a threshold, so the paywall comes later [@ux-purchases pp.694-695; @ux-purchases p.699]. See [When to show the paywall](paywall-timing.md); the whole task is in [Add a paywall](add-a-paywall.md).
10. **State the trial terms.** When people are about to sign up for or trial a subscription, consider showing its timeline: today, the payment reminder date and the charge date. The book calls this especially critical when the paywall is part of the onboarding. [@ux-purchases pp.703-704] See [Refunds, subscription status and trial timelines](subscription-management.md).

## Done when

- A cold launch reaches the first interactive view in about 400 ms, measured on a Release build, ideally on an old, a common and a Pro device. [@ux-launch-time pp.627-628; @ux-launch-time p.635]
- No first screen waits for a download. [@ux-onboarding pp.622-623]
- The onboarding has a skip button and can be reopened from settings. [@ux-onboarding pp.619-620]
- The second launch goes straight into the app; in a CloudKit app, a reinstall often does too. [@ux-onboarding pp.620-624]
- People reach the app's value without creating an account and without a sales pitch at launch. [@ux-onboarding p.625; @ux-purchases pp.693-694]
- The [Launch and scrolling performance checklist](performance-checklist.md) passes for the launch, and the [Paywall checklist](paywall-checklist.md) for any paywall in the flow.

## Since the book

- **iOS 27:** Step 1: apps built with the latest SDK must use the UIKit scene-based life cycle or they fail to launch, so the callbacks "without scenes" no longer describe a current app; do the minimal launch work in the scene callbacks. See [Launch time](launch-time.md). ([Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: TN3187: Migrating to the UIKit scene-based life cycle](https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle), checked 2026-12-01)
- **iOS 27:** Step 2: On-Demand Resources are deprecated ("Use Background Assets instead"). For onboarding media, use managed asset packs: `essential` downloads before launch, `prefetch` continues in the background without blocking it. See [On-demand resources](on-demand-resources.md) and [Showing onboarding once](onboarding-state.md). ([Apple: Background Assets](https://developer.apple.com/documentation/backgroundassets), [Apple: NSBundleResourceRequest](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest), checked 2026-12-01)

## Related

- [Launch time](launch-time.md): the 400 ms goal, the launch callbacks, prewarming
- [Measuring launch time](measuring-launch-time.md): Release builds, three devices, XCTest, Organizer and the App Launch template
- [The phases of a cold launch](cold-launch-phases.md): where launch time goes, from dyld to the first frame
- [Onboarding](onboarding.md): the three goals, the three styles, skip and re-entry
- [Showing onboarding once](onboarding-state.md): the viewed flag in UIKit and SwiftUI, syncing it for reinstalls, background downloads
- [On-demand resources](on-demand-resources.md): tagging media that the first launch should not wait for
- [Deferring sign-up and login](deferred-login.md): letting people in before they make an account
- [When to show the paywall](paywall-timing.md): the time to paywall, and the paywall that closes an onboarding
- [Add a paywall](add-a-paywall.md): the purchase flow from placement to refunds
- [State restoration](state-restoration.md): reopening where people left off, on every launch after the first
- [Stress-test a design against real data](design-robustness-checklist.md): rotation, landscape and the largest text size, screen by screen
- [Launch and scrolling performance checklist](performance-checklist.md): the launch review
- [Paywall checklist](paywall-checklist.md): the checks for a purchase flow
