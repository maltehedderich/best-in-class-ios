---
type: api
title: State restoration in UIKit
summary: "Register the activity type, set the scene's activity as the user navigates, return it from stateRestorationActivity(for:) and rebuild the screen in willConnectTo."
aliases: [stateRestorationActivity(for:), stateRestorationActivity, scene(_:restoreInteractionStateWith:), extendStateRestoration, restoration extension]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-state-restoration pp.737-743, ux-state-restoration pp.747-750]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# State restoration in UIKit

In a scene-based UIKit app, restoration takes four steps: register the activity type, keep the scene's `userActivity` current, opt in from the scene delegate, and read `session.stateRestorationActivity` when the scene connects [@ux-state-restoration pp.742-743]. The book covers only this activity-based approach [@ux-state-restoration p.737].

## When to use

- If the app is UIKit with scene delegates → use these four steps. [@ux-state-restoration pp.742-743]
- If each scene type has its own window → usually you correlate one activity type to each. [@ux-state-restoration p.742]
- If restoring takes more than a second or two → request an extension in `scene(_:restoreInteractionStateWith:)`. [@ux-state-restoration pp.749-750]
- If the app is SwiftUI → see [State restoration in SwiftUI](state-restoration-swiftui.md); the steps run in parallel. [@ux-state-restoration p.743]

## Setup

- Add the activity type string to the `NSUserActivityTypes` array in Info.plist; it follows the reverse-domain pattern and later matches the activity's `activityType`. [@ux-state-restoration pp.738-739]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `stateRestorationActivity(for:)` | scene delegate method | Return `scene.userActivity` to opt in to restoration | [@ux-state-restoration p.741] |
| `sceneDidBecomeActive(_:)` | scene delegate method | The sample calls `becomeCurrent()` on the scene's activity here | [@ux-state-restoration p.741] |
| `scene(_:willConnectTo:options:)` | scene delegate method | Read `session.stateRestorationActivity` and navigate | [@ux-state-restoration pp.741-743] |
| `session.stateRestorationActivity` | property of `UISceneSession` | The activity saved from the last run | [@ux-state-restoration p.743] |
| `scene(_:restoreInteractionStateWith:)` | scene delegate method | The hook for slow restoration | [@ux-state-restoration pp.749-750] |
| `scene.extendStateRestoration()` | method | Keeps the launch image up and the main run loop running | [@ux-state-restoration pp.749-750] |
| `scene.completeStateRestoration()` | method | Signals that the work is done | [@ux-state-restoration p.750] |

## Example

Opting in and activating the activity, in the scene delegate [@ux-state-restoration p.741] ([full listing](../raw/chapters/ux-state-restoration.md#p741)):

```swift
// Opt-in to state restoration
func stateRestorationActivity(for scene: UIScene) -> NSUserActivity? {
    return scene.userActivity
}

func sceneDidBecomeActive(_ scene: UIScene) {
    if let userActivity = window?.windowScene?.userActivity {
        userActivity.becomeCurrent()
    }
}
```

Restoring when the scene connects [@ux-state-restoration pp.741-742] ([full listing](../raw/chapters/ux-state-restoration.md#p742)). The `NSUserActivity` helper that fills `userInfo` is on [NSUserActivity](nsuseractivity.md):

```swift
// Adapted from [@ux-state-restoration pp.741-742]
func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
    guard let windowScene = (scene as? UIWindowScene) else { return }
    let rootController = GlossaryViewController()
    // …
    // Scene restoration
    if let previousActivity = session.stateRestorationActivity,
        let userInfo: [AnyHashable:Any] = previousActivity.userInfo,
        previousActivity.activityType == BookChapterActivityPListString,
        let chapter = BookChapter(rawValue: userInfo[MainActivityKeys.SelectedChapter.rawValue] as? String ?? ""),
        let interfaceChoice = InterfaceFramework(rawValue: userInfo[MainActivityKeys.SelectedInterface.rawValue] as? Int ?? 0) {
        // Open up back to the last viewed chapter
        rootController.pushBookChapter(chapter: chapter, with: interfaceChoice)
    }
}
```

For slow restoration, extend it and say when you finish [@ux-state-restoration pp.749-750]:

```swift
func scene(_ scene: UIScene, restoreInteractionStateWith stateRestorationActivity: NSUserActivity) {
    scene.extendStateRestoration()

    // Do work that might take a bit

    scene.completeStateRestoration()
}
```

## Gotchas

- With several scene delegates, a new scene type delivers its activity in `connectionOptions.userActivities`; a restored scene has it in `session.stateRestorationActivity`. The combined lookup is on [State restoration](state-restoration.md). [@ux-state-restoration pp.747-748]
- Do not force quit to test: the system deletes the preserved state. Trigger the activity and go to the Home Screen; if you are on the simulator, then stop debugging and run again. [@ux-state-restoration p.749]
- While the extension runs, the launch image stays visible and the main run loop still executes; call `completeStateRestoration()` when done. [@ux-state-restoration pp.749-750]
- **Not in the book:** the extension sample's work is only a comment. Also missing: how this callback is ordered against `scene(_:willConnectTo:options:)`, and what happens if the work never signals completion. [@ux-state-restoration pp.749-750]
- **Not in the book:** `GlossaryViewController`, `BookChapter`, `InterfaceFramework` and `pushBookChapter(chapter:with:)` come from the sample project and are not printed. [@ux-state-restoration pp.741-742]
- The activity itself is created and updated as the user opens an item: see the helper on [NSUserActivity](nsuseractivity.md). [@ux-state-restoration pp.740-741]

## Since the book

- **iOS 27:** Apps built with the latest SDK must use the UIKit scene-based life cycle or they fail to launch, so the scene delegate route above is the one left for UIKit apps built that way. ([Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: TN3187: Migrating to the UIKit scene-based life cycle](https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle), checked 2026-12-01)
- **Book gap:** The system encrypts the restoration data on disk. If it is unavailable when the scene connects, for example while the device is still locked, `session.stateRestorationActivity` starts out `nil`, and the system updates it once the data becomes available. ([Apple: UISceneSession.stateRestorationActivity](https://developer.apple.com/documentation/uikit/uiscenesession/staterestorationactivity), checked 2026-12-01)

## Related

- [State restoration](state-restoration.md): rules, the framework comparison and how to test
- [NSUserActivity](nsuseractivity.md): setting the scene's activity, Info.plist types and payload limits
- [Where launches and hand-ins arrive](scene-entry-points.md): `willConnectTo` next to every other entry point
- [Scenes in UIKit](multiple-windows-uikit.md): scene sessions and several windows
- [State restoration in SwiftUI](state-restoration-swiftui.md): the same flow with modifiers
- Playbooks that use this page: [Route every entry point through one function](route-user-activities.md)
