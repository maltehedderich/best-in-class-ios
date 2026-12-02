---
type: topic
title: Launch time
summary: "Aim for about 400 ms from icon tap to the first interactive view. Do the minimum in the app and scene delegates and defer everything else."
aliases: [app startup time, cold start, warm launch, resume, prewarming, time to first frame, applicationSupportDirectory, launch data]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-launch-time pp.627-629, ux-launch-time pp.632-635, ux-launch-time p.637]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Launch time

The book defines launch as the time from the tap on the app's icon to the first interactive part of the app, and makes speed the one goal that matters for it [@ux-launch-time p.627]. A slow launch is a poor first impression, and paired with a poor onboarding it may leave few chances to win people back [@ux-launch-time p.627]. Use this page when an app starts slowly, or when you add work that runs at launch.

## Rules

- Aim for Apple's standard of 400 milliseconds, about half a second, from icon tap to the first interactive view. [@ux-launch-time pp.627-628]
- Optimize the cold launch: that is the launch you improve. [@ux-launch-time p.629]
- Never time a resume from the app switcher as a launch; the number would not represent one. [@ux-launch-time p.629]
- In the launch callbacks, do the bare minimum: set up the critical objects and interface, then return as fast as you can. The book names application initialization, where these callbacks run, as the phase where you can most likely gain the most. [@ux-launch-time p.632]
- Prefer scenes over the app delegate's launch callbacks. In a scene-based app, share resources between scenes, since several windows may be created. [@ux-launch-time pp.632-633]
- For the first frame, flatten the view hierarchy, avoid complex layout calculations and create as few views as you can. [@ux-launch-time p.633]
- Between the first frame commit and the moment the app shows, stay responsive: load costly data off the main queue and don't let network loads block the user. [@ux-launch-time p.633]
- If launch installs files or writes other data → put it in subdirectories of the app's `~/Library`. [@ux-launch-time p.633]
- If that data is mission-critical and should be backed up → use the application support directory; subdirectories inside it are fine. [@ux-launch-time p.634]
- Get every location from `FileManager` and choose the search path directory on purpose: caches, temporary files and backed-up data each have their own. [@ux-launch-time p.634]
- If some launches get a little faster with no code change → suspect prewarming before you credit your work. [@ux-launch-time p.634]
- Preserve the app's state; the book counts it as a help for launch time as well ([State restoration](state-restoration.md)). [@ux-launch-time p.637]
- Measure on Release builds; if you can, on three devices (the oldest, the most common and a Pro model), and in Airplane Mode if possible. The tools are on [Measuring launch time](measuring-launch-time.md). [@ux-launch-time p.635]

## How it works

A tap on the icon starts one of three things [@ux-launch-time p.629]:

| Kind | What happens | Measure it as a launch? |
|---|---|---|
| Cold launch | The app is read from disk into memory, a full restart of the app | Yes: this is the launch to improve |
| Warm launch | The app is already spawned and in memory, so it comes up much faster | not shown |
| Resume | Returning to a recently used app from the app switcher; not a launch at all | No |

What happens in each phase of a cold launch, and what you control there, is on [The phases of a cold launch](cold-launch-phases.md). Your code starts to matter in the application initialization phase, in these callbacks [@ux-launch-time p.632]:

| App | Callbacks, as the book prints them |
|---|---|
| UIKit without scenes | `UIApplicationWillFinishLaunching`, `UIApplicationDidFinishLaunching` |
| With scenes (preferred) | `willConnectToSession`, `sceneWillEnterForeground`, `sceneDidBecomeActive` |

**Prewarming.** From iOS 15 the system may prewarm an app: it runs the launch sequence up to, but not including, `main()` of `UIApplicationMain(_:_:_:_:)`, and builds and caches what it can ahead of a full launch. You have no direct control over it. [@ux-launch-time p.634]

## Implementation

The cited pages print one sample, framework-neutral: the application support directory, from `FileManager` [@ux-launch-time p.634].

```swift
// Returns the app support directory
FileManager.default.urls(for:
      .applicationSupportDirectory, in: .userDomainMask)
```

## Pitfalls

- The callbacks are printed as bare names (`UIApplicationWillFinishLaunching`, `willConnectToSession`), not as delegate method signatures. [@ux-launch-time p.632]
- **Not in the book:** where a SwiftUI `App` should do its launch work. The callbacks the cited pages list are UIKit's app and scene delegate methods. [@ux-launch-time p.632]
- **Not in the book:** how state preservation makes a launch faster; p.637 only points to the state restoration chapter. [@ux-launch-time p.637]
- **Not in the book:** which search path directory to pick for caches and temporary files; p.634 says they exist and shows only `.applicationSupportDirectory`. [@ux-launch-time p.634]

## How to test

- Launch a few apps from your Home Screen and get a feel for which come close to half a second; some will feel snappy and some will not. [@ux-launch-time p.628]
- Time cold launches, never resumes, of a Release build, with the methods on [Measuring launch time](measuring-launch-time.md). [@ux-launch-time p.629; @ux-launch-time p.635]

## Since the book

- **iOS 27:** Apps built with the latest SDK must use the UIKit scene-based life cycle or they fail to launch; since iOS 18.4 UIKit logs a warning for apps without it. The preference for scenes above is now a requirement; TN3187 describes the migration. ([Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: TN3187: Migrating to the UIKit scene-based life cycle](https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle), checked 2026-12-01)
- **Book gap:** The callbacks run as `application(_:willFinishLaunchingWithOptions:)`, `application(_:didFinishLaunchingWithOptions:)`, then `scene(_:willConnectTo:options:)`. Apple puts UI work in the scene delegate (`scene(_:willConnectTo:options:)`, `sceneWillEnterForeground(_:)`, `sceneDidBecomeActive(_:)`) and app-wide services, such as a database layer, in the app delegate. ([Apple: About the app launch sequence](https://developer.apple.com/documentation/uikit/about-the-app-launch-sequence), checked 2026-12-01)
- **Book gap:** A SwiftUI `App` reaches app delegate callbacks through `UIApplicationDelegateAdaptor`, and follows life-cycle changes through `ScenePhase` (`@Environment(\.scenePhase)`) instead of the app delegate. ([Apple: Migrating to the SwiftUI life cycle](https://developer.apple.com/documentation/swiftui/migrating-to-the-swiftui-life-cycle), [Apple: UIApplicationDelegateAdaptor](https://developer.apple.com/documentation/swiftui/uiapplicationdelegateadaptor), checked 2026-12-01)
- **Book gap:** Retrieve only the data the initial view needs. If the app is restoring state, prepare the data for the restored view; if not, only for the default view. Initialize persistent storage, location services and similar on first use rather than at launch. ([Apple: Reducing your app’s launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time), checked 2026-12-01)
- **Book gap:** `.cachesDirectory` is for discardable cache files (`Library/Caches`) and `FileManager.default.temporaryDirectory` for temporary files; since iOS 16, `URL.applicationSupportDirectory` and `URL.cachesDirectory` return the same locations directly. ([Apple: cachesDirectory](https://developer.apple.com/documentation/foundation/filemanager/searchpathdirectory/cachesdirectory), [Apple: temporaryDirectory](https://developer.apple.com/documentation/foundation/filemanager/temporarydirectory), [Apple: URL.applicationSupportDirectory](https://developer.apple.com/documentation/foundation/url/applicationsupportdirectory), [Apple: URL.cachesDirectory](https://developer.apple.com/documentation/foundation/url/cachesdirectory), checked 2026-12-01)

## Related

- [The phases of a cold launch](cold-launch-phases.md): what happens from dyld to the first frame, and what you control in each phase
- [Measuring launch time](measuring-launch-time.md): devices, Release builds, XCTest, Organizer, Instruments and MetricKit
- [State restoration](state-restoration.md): reopening where the user left off
- [Build the first-run experience](first-run-experience.md): launch time in order with onboarding, login and the paywall
- [Launch and scrolling performance checklist](performance-checklist.md): the launch checks for a review
- [Showing onboarding once](onboarding-state.md): the launch-time choice between onboarding and the main interface
