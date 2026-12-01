---
type: source
id: ux-onboarding
title: "Onboarding"
book: ux
pages: [612, 627]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Onboarding

Raw text: [raw/chapters/ux-onboarding.md](../raw/chapters/ux-onboarding.md) · Digest: [meta/digests/ux-onboarding.json](../meta/digests/ux-onboarding.json)

## Summary

First-run onboarding in an iOS app should show just enough, be quick, and feel pleasant, and users must be able to skip it and find it again later. The chapter compares three styles: Apple's rule of three (three features and one dismiss button), Craft Docs' demo content ("show, don't tell") and the interactive walkthrough with a tutorial project in Things 3 ("show and tell"). The tips cover skip buttons, re-entry from settings, remembering that onboarding was shown with `UserDefaults` (UIKit scene delegate) or `@AppStorage` (SwiftUI `App`), background loading of media, skipping onboarding on reinstall with `NSUbiquitousKeyValueStore`, discreet legal text and deferred login. It assumes basic knowledge of scene lifecycle in UIKit and the SwiftUI `App` entry point.

## Three Key Takeaways

1. Onboarding is often a user's first contact with the app, so it deserves care. [@ux-onboarding p.627]
2. Fit the onboarding to the app by checking it against the three goals: show just enough, be quick, be happy. [@ux-onboarding p.627]
3. Let users leave onboarding whenever they want, and keep it available to them afterwards. [@ux-onboarding p.627]

## Section map

| Section | Page |
|---|---|
| [Keys to Effective Onboarding](../raw/chapters/ux-onboarding.md#p613) | 613 |
| [Examples](../raw/chapters/ux-onboarding.md#p614) | 614 |
| [Harder Than It Looks](../raw/chapters/ux-onboarding.md#p618) | 618 |
| [Tips](../raw/chapters/ux-onboarding.md#p619) | 619 |
| › [Provide a Way Out](../raw/chapters/ux-onboarding.md#p619) | 619 |
| › [Make it Repeatable](../raw/chapters/ux-onboarding.md#p619) | 619 |
| › [Show It Correctly](../raw/chapters/ux-onboarding.md#p620) | 620 |
| › [Load Critical Assets in the Background](../raw/chapters/ux-onboarding.md#p622) | 622 |
| › [For Reinstalls — Skip Onboarding If Possible](../raw/chapters/ux-onboarding.md#p623) | 623 |
| › [Handling Legalities](../raw/chapters/ux-onboarding.md#p624) | 624 |
| › [Defer Logging In If You Can](../raw/chapters/ux-onboarding.md#p625) | 625 |
| [Three Key Takeaways](../raw/chapters/ux-onboarding.md#p627) | 627 |

## Notes

- The SwiftUI sample puts `@main` above `struct Store` instead of the `App` struct, and uses `Store` with `@StateObject` and `environmentObject` without declaring `ObservableObject`; as printed it would not compile. [@ux-onboarding p.622]
- The defaults key is spelled `hasViewedOnboarding` in the `UserDefaults` and `@AppStorage` samples but `HasViewedOnboarding` in the `NSUbiquitousKeyValueStore` sample. [@ux-onboarding pp.621-623]
- The layouts of the Translate, Craft Docs and Things 3 examples exist only in screenshots with transcriptions. [@ux-onboarding pp.615-617]

## Derived pages

<!-- generated:derived -->
- [Deferring sign-up and login](../wiki/deferred-login.md) · topic · p.625
- [Onboarding](../wiki/onboarding.md) · topic · pp.612-620, pp.624-625
- [Showing onboarding once](../wiki/onboarding-state.md) (updated) · topic · pp.620-624
- [Build the first-run experience](../wiki/first-run-experience.md) (superseded) · playbook · pp.612-627
- [Stress-test a design against real data](../wiki/design-robustness-checklist.md) (updated) · checklist · pp.618-619
<!-- /generated:derived -->
