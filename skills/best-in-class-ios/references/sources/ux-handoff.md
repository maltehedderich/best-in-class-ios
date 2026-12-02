---
type: source
id: ux-handoff
title: "Handoff"
book: ux
pages: [913, 924]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Handoff

## Summary

Handoff lets a person start an activity on one Apple device and resume it on another, and it is built on `NSUserActivity`. The chapter lists the prerequisites (same Team ID, same Apple ID, Bluetooth and Wi-Fi on), then walks through the UIKit implementation: declaring activity types in Info.plist, publishing a scene user activity, and handling it in the receiving scene delegate. A short SwiftUI section shows the `userActivity` and `onContinueUserActivity` modifiers, and the tips cover routing code, cross-platform activity support, payload versioning, minimal payloads and security-scoped file URLs. It assumes the reader already knows the sample project's state restoration code, which the Handoff code reuses.

## Three Key Takeaways

1. Handoff lets people move between devices mid-activity while using the app. [@ux-handoff p.924]
2. Implementation rests on user activities, which many other iOS features also use, so build them with that reuse in mind. [@ux-handoff p.924]
3. Handoff leaves little room for technical or design choices, but the app should be set up to route people to specific places easily. [@ux-handoff p.924]

## Section map

| Section | Page |
|---|---|
| Handoff Prerequisites (not in this build) | 915 |
| How Handoff Works (not in this build) | 916 |
| Implementation (not in this build) | 917 |
| SwiftUI (not in this build) | 921 |
| Tips (not in this build) | 922 |
| › Have Sensible Routing Code (not in this build) | 922 |
| › Mix and Match Activities Across Platforms (not in this build) | 922 |
| › Version Payloads (not in this build) | 922 |
| › Don't Send Entire Data Models (not in this build) | 923 |
| › Handling File URLs (not in this build) | 923 |
| Three Key Takeaways (not in this build) | 924 |

## Notes

- The prose calls the routing function `openBookChapter(activity:)`, but the listing declares it as `openBookChapter(with:)`; the code is the one that compiles. [@ux-handoff p.920]
- The UIKit samples assume the sample project's `BookChapter`, `InterfaceFramework` and `GlossaryViewController` types and its scene delegate, which are not shown in the chapter. [@ux-handoff pp.917-920]

## Derived pages

<!-- generated:derived -->
- [Handoff](../wiki/handoff.md) · topic · pp.913-924
- [NSUserActivity](../wiki/nsuseractivity.md) (updated) · api · pp.916-918, pp.922-923
- [Where launches and hand-ins arrive](../wiki/scene-entry-points.md) (updated) · api · pp.919-921
- [Route every entry point through one function](../wiki/route-user-activities.md) (updated) · playbook · pp.919-923
- [Surface app content across the system](../wiki/surface-app-content.md) (updated) · playbook · pp.913-916
<!-- /generated:derived -->
