---
type: source
id: ux-state-restoration
title: "State Restoration"
book: ux
pages: [736, 752]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# State Restoration

Raw text: [raw/chapters/ux-state-restoration.md](../raw/chapters/ux-state-restoration.md) · Digest: [meta/digests/ux-state-restoration.json](../meta/digests/ux-state-restoration.json)

## Summary

State restoration lets an app reopen at the last task the user was in, using a small `NSUserActivity` that the system hands back at launch. The chapter builds it twice on the book's sample app: in UIKit with `NSUserActivityTypes`, the scene's `userActivity`, `stateRestorationActivity(for:)` and `scene(_:willConnectTo:options:)`, and in SwiftUI with the `userActivity` and `onContinueUserActivity` modifiers plus `@SceneStorage`. The tips cover how many activity types to define, what may go into `userInfo`, testing, restoration extensions, typed payloads and limits of scene storage. It assumes familiarity with scenes, scene delegates and `WindowGroup`, and only teaches the scene-based approach.

## Three Key Takeaways

1. Restore enough state that people can pick up what they were doing, and keep the implementation simple. [@ux-state-restoration p.752]
2. State restoration matters most on iPadOS, where several windows are part of everyday workflows. [@ux-state-restoration p.752]
3. An app still on the `UIStateRestoration` protocol should move to the modern approach now. [@ux-state-restoration p.752]

## Section map

| Section | Page |
|---|---|
| [UIKit](../raw/chapters/ux-state-restoration.md#p738) | 738 |
| [SwiftUI](../raw/chapters/ux-state-restoration.md#p743) | 743 |
| [Tips](../raw/chapters/ux-state-restoration.md#p747) | 747 |
| › [Determine Activity Types](../raw/chapters/ux-state-restoration.md#p747) | 747 |
| › [Simplify State Restoration](../raw/chapters/ux-state-restoration.md#p748) | 748 |
| › [How to Test State Restoration](../raw/chapters/ux-state-restoration.md#p749) | 749 |
| › [Request Restoration Extension](../raw/chapters/ux-state-restoration.md#p749) | 749 |
| › [Typed Activities in SwiftUI](../raw/chapters/ux-state-restoration.md#p750) | 750 |
| › [Scene Storage Considerations](../raw/chapters/ux-state-restoration.md#p750) | 750 |
| [Three Key Takeaways](../raw/chapters/ux-state-restoration.md#p752) | 752 |

## Notes

- The sample project is UIKit and scene-based, so the SwiftUI restoration code (`userActivity`, `onContinueUserActivity`) is written as if it ran in a SwiftUI app and cannot be run from the sample. [@ux-state-restoration p.744]
- The takeaways name the `UIStateRestoration` protocol, but the chapter body only describes the old view-controller-based approach (before iOS 12) without naming the protocol. [@ux-state-restoration pp.737-752]
- The "store no model objects" snippets use a `Book` enum and `book`, while the sample code elsewhere uses `BookChapter`; the same value is stored under the `SelectedChapter` key. [@ux-state-restoration pp.740-748]
- The chapter first says models do not belong in user activities (they crash), then makes an exception for `Codable` models through typed payloads in SwiftUI. [@ux-state-restoration pp.748-750]

## Derived pages

<!-- generated:derived -->
- [Handoff](../wiki/handoff.md) · topic · p.742
- [State restoration](../wiki/state-restoration.md) (updated) · topic · pp.736-745, pp.747-752
- [NSUserActivity](../wiki/nsuseractivity.md) (updated) · api · pp.737-740, p.748
- [State restoration in SwiftUI](../wiki/state-restoration-swiftui.md) · api · pp.743-747, pp.750-752
- [State restoration in UIKit](../wiki/state-restoration-uikit.md) (updated) · api · pp.737-743, pp.747-750
- [Where launches and hand-ins arrive](../wiki/scene-entry-points.md) (updated) · api · pp.741-745, pp.747-748
- [Route every entry point through one function](../wiki/route-user-activities.md) (updated) · playbook · pp.741-745, pp.747-748
<!-- /generated:derived -->
