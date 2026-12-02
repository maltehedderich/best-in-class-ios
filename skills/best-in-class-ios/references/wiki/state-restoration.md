---
type: topic
title: State restoration
summary: "Record a small user activity that says where the user is, and reopen there on the next launch. One activity type per scene is usually enough."
aliases: [scene restoration, restore state, reopen where the user left off, testing state restoration]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-state-restoration pp.736-745, ux-state-restoration pp.747-752, ux-launch-time p.637]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# State restoration

State restoration reopens the app the way the user left it: the app hands the system a little information, and gets it back at the next launch [@ux-state-restoration p.736]. iOS may eject an app when memory runs short (jetsam), and on iPad people also work in several windows at once, which makes restoration matter more there [@ux-state-restoration p.736; @ux-state-restoration p.752]. Both UIKit and SwiftUI build it on `NSUserActivity`, the object that also drives Spotlight, Handoff, Universal Links and Quick Notes [@ux-state-restoration p.737].

## Rules

- Restore the task, thinking high level: bring back the last selected item or the last screen; you don't have to go as deep as a scroll view's offset. If people can carry on with what they were doing, restoration does its job. [@ux-state-restoration p.737; @ux-state-restoration p.752]
- Store just enough to find the place again, such as an identifier, and update the activity as the user moves through the app (in a movie app, the most recently viewed movie). [@ux-state-restoration p.737]
- Use the activity-based approach in both frameworks. If the app still uses the view-controller-based restoration from before iOS 12 (the takeaways name the `UIStateRestoration` protocol) → move off it; Apple has deprecated that approach. [@ux-state-restoration p.737; @ux-state-restoration p.752]
- Register each activity type in Info.plist, in the `NSUserActivityTypes` array, as a reverse-DNS string, and use the same string as the activity's `activityType`. SwiftUI needs the entry too. [@ux-state-restoration pp.738-739; @ux-state-restoration pp.742-743]
- Start with one activity type per scene delegate, which is usually enough. Add a type for a drastically different flow only when the `userInfo` grows unwieldy. [@ux-state-restoration p.747]
- If the app has several scene types that open in their own windows → read the activity from `connectionOptions.userActivities.first`, and fall back to `session.stateRestorationActivity`. [@ux-state-restoration pp.747-748]
- Put only primitive types into `userInfo`, and rebuild model objects from an identifier or an enum's raw value; the allowed types and the crash are on [NSUserActivity](nsuseractivity.md#gotchas). [@ux-state-restoration p.748]
- If restoring may take more than a second or two → request an extension and signal when you are done; the code is on [State restoration in UIKit](state-restoration-uikit.md). [@ux-state-restoration pp.749-750]
- Count launch time among the reasons to preserve state: the launch-time chapter says it can help there too. [@ux-launch-time p.637]

## How it works

The steps in each framework, from the book's walkthroughs [@ux-state-restoration pp.742-745]:

| Step | UIKit | SwiftUI | Page |
|---|---|---|---|
| Register the type | `NSUserActivityTypes` in Info.plist | Same | [@ux-state-restoration pp.738-739; @ux-state-restoration p.743] |
| Record where the user is | Set the window scene's `userActivity` and fill `userInfo` when the user opens an item | The `.userActivity` modifier fills the activity | [@ux-state-restoration pp.740-741; @ux-state-restoration p.744] |
| Opt in | Return `scene.userActivity` from `stateRestorationActivity(for:)`; the sample also calls `becomeCurrent()` in `sceneDidBecomeActive` | not shown | [@ux-state-restoration p.741] |
| Restore | Read `session.stateRestorationActivity` in `scene(_:willConnectTo:options:)`, check `activityType`, unwrap `userInfo`, navigate | `.onContinueUserActivity` on the content of the `WindowGroup` | [@ux-state-restoration pp.741-745] |
| Small per-scene values | not shown | `@SceneStorage`, used like `@State` | [@ux-state-restoration p.745] |

Activities are per scene, which suits multiple windows: three windows showing three movies each restore their own movie [@ux-state-restoration p.743]. The book's sample restores two things, the last chapter viewed and the chosen framework [@ux-state-restoration pp.737-739].

## Implementation

The SwiftUI code (the two modifiers and `@SceneStorage`) is on [State restoration in SwiftUI](state-restoration-swiftui.md); the full UIKit walkthrough is on [State restoration in UIKit](state-restoration-uikit.md). The book prints no SwiftUI counterpart for the multi-scene lookup below.

### UIKit

With several scene delegates, a new scene type brings its activity in `connectionOptions.userActivities`; a restored scene has it in `session.stateRestorationActivity` [@ux-state-restoration pp.747-748]:

```swift
guard let userActivity = connectionOptions.userActivities.first ?? session.stateRestorationActivity else { return }
```

## Pitfalls

- The chapter contradicts itself on models. p.748 says a model in `userInfo` crashes the app; p.750 makes an exception for `Codable` models stored with typed payloads in SwiftUI, and recommends it. Typed payloads: [State restoration in SwiftUI](state-restoration-swiftui.md). [@ux-state-restoration p.748; @ux-state-restoration p.750]
- p.748 calls the chapter enum `Book`; the samples declare it as `BookChapter` (a `book` property of that type on p.744). [@ux-state-restoration p.744; @ux-state-restoration p.748]
- The UIKit sample project cannot run the SwiftUI restoration code; see [State restoration in SwiftUI](state-restoration-swiftui.md#gotchas). [@ux-state-restoration p.744]
- **Not in the book:** how to migrate from the view-controller-based restoration. p.737 leaves the old approach out, and p.752 only names `UIStateRestoration`. [@ux-state-restoration p.737; @ux-state-restoration p.752]

## How to test

- Don't force quit to test: the system deletes preserved state when an app is force quit, and on device when it crashes at launch, so a restoration bug cannot trap the app in a crash loop. [@ux-state-restoration p.749]
- Trigger the code that sets the activity (open an item) and go to the Home Screen. If you are on the simulator, then stop debugging and run again. The scene delegate code, or the SwiftUI modifier, should fire and reopen the item. [@ux-state-restoration p.749]

## Since the book

- **iOS 27:** Apps built with the latest SDK must use the UIKit scene-based life cycle or they fail to launch; UIKit has logged a warning for apps without it since iOS 18.4. Apple's sample calls scene-based restoration with `NSUserActivity` the recommended way and keeps the view-controller-based process for apps that do not support scenes, so a current build restores through the scene's activity. ([Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: TN3187: Migrating to the UIKit scene-based life cycle](https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle), [Apple: Restoring your app’s state](https://developer.apple.com/documentation/uikit/restoring-your-app-s-state), checked 2026-12-01)
- **Book gap:** To move off the view-controller-based process, adopt scenes (a `UIApplicationSceneManifest` entry in Info.plist, or `application(_:configurationForConnecting:options:)`, and a scene delegate) as TN3187 describes, then return the scene's activity from `stateRestorationActivity(for:)`. Apple's reference does not mark `UIStateRestoring` itself deprecated; it marks `application(_:shouldRestoreApplicationState:)` deprecated since iOS 13.2 in favor of `application(_:shouldRestoreSecureApplicationState:)`. ([Apple: TN3187: Migrating to the UIKit scene-based life cycle](https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle), [Apple: UIStateRestoring](https://developer.apple.com/documentation/uikit/uistaterestoring), [Apple: application(_:shouldRestoreApplicationState:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:shouldrestoreapplicationstate:)), [Apple: Restoring your app’s state](https://developer.apple.com/documentation/uikit/restoring-your-app-s-state), checked 2026-12-01)

## Related

- [State restoration in UIKit](state-restoration-uikit.md): the scene delegate steps, the activity helper and the restoration extension
- [State restoration in SwiftUI](state-restoration-swiftui.md): the activity modifiers, `@SceneStorage` and typed payloads
- [NSUserActivity](nsuseractivity.md): the activity object, its Info.plist types and what its payload may hold
- [Handoff](handoff.md): the same activity, continued on another device
- [Where launches and hand-ins arrive](scene-entry-points.md): every callback that can bring an activity into a scene
- [Route every entry point through one function](route-user-activities.md): one routing function for restoration, Handoff and links
- [Launch time](launch-time.md): what else keeps the first screen fast
- [Scenes in SwiftUI](multiple-windows-swiftui.md): `WindowGroup`, `Window` and `openWindow`
- Playbooks that use this page: [Build the first-run experience](first-run-experience.md)
