---
type: topic
title: Showing onboarding once
summary: "Store a viewed flag, pick the root interface from it at launch, in CloudKit apps sync it with NSUbiquitousKeyValueStore so reinstalls can skip onboarding, and don't block on downloads."
aliases: [UserDefaults, "@AppStorage", NSUbiquitousKeyValueStore, UIWindow, onboarding flag, skip onboarding on reinstall, didViewOnboarding]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-onboarding pp.620-624]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Showing onboarding once

Onboarding is for new users on a fresh install, so the app has to remember that it was shown and choose its first screen from that [@ux-onboarding p.620]. The book stores a Bool in user defaults, reads it where the window or scene is built, and, if the app uses CloudKit, syncs it with `NSUbiquitousKeyValueStore` so a reinstall or a second device can skip the tour [@ux-onboarding pp.620-623]. What the onboarding itself should show is on [Onboarding](onboarding.md).

## Rules

- Show onboarding to new users on fresh installs; time it by that. [@ux-onboarding p.620]
- Cache a Bool in `UserDefaults` that records whether onboarding has been shown. [@ux-onboarding pp.620-621]
- UIKit: a great place to decide is the scene delegate. In `scene(_:willConnectTo:options:)`, create the `UIWindow`, set its root view controller to the main or the onboarding controller from the flag, then make it key and visible. [@ux-onboarding p.621]
- SwiftUI: look at the `App` struct. Branch inside `WindowGroup` on an `@AppStorage` flag, which user defaults back. [@ux-onboarding p.622]
- Don't make people wait for onboarding videos or media to download. An app that opens to a loading indicator before anything else loses many potential customers right there. [@ux-onboarding pp.622-623]
- Consider moving such media out of onboarding to a place people visit at their own pace, such as a settings or configuration screen. [@ux-onboarding p.623]
- Fetch material that onboarding depends on in the background, where people never notice it. Apple's [on-demand resources](on-demand-resources.md) are built for this, and your own networking works too. [@ux-onboarding p.623]
- If the app uses CloudKit → also write the flag to `NSUbiquitousKeyValueStore`, the syncing variant of user defaults, so a reinstall or a second device (an iPad next to an iPhone, a new iPhone) can skip onboarding: `NSUbiquitousKeyValueStore.default.set(true, forKey: "HasViewedOnboarding")`. [@ux-onboarding p.623]
- Treat the synced flag as a best effort. The store may not have synced by the time the app launches, so the onboarding must stay skippable. [@ux-onboarding pp.623-624]
- If the onboarding is hands-on → you can track which parts of it the person has already done, the same way. [@ux-onboarding p.623]

## How it works

The book's two routes side by side [@ux-onboarding pp.620-623]:

| What | UIKit | SwiftUI |
|---|---|---|
| Where the flag lives | `UserDefaults`, behind a `Store` struct | `@AppStorage("hasViewedOnboarding")`, a property wrapper over user defaults |
| Reading it | `store.didViewOnboarding` | `store.hasViewedOnboarding` |
| Setting it | `markOnboardingViewed()` | not shown |
| Where the root is chosen | `scene(_:willConnectTo:options:)` of the scene delegate | `body` of the `App` struct, inside `WindowGroup` |
| Onboarding root | `OnboardingViewController()` | `OnboardingView()` |
| Main root | `MainViewController()` | `ContentView()` |
| Synced across devices | `NSUbiquitousKeyValueStore.default` | `NSUbiquitousKeyValueStore.default` |

The other scene and app callbacks that run when the app opens are on [Where launches and hand-ins arrive](scene-entry-points.md).

## Implementation

### SwiftUI

The `App` struct shows `ContentView` or `OnboardingView` from an `@AppStorage` flag held by a store it passes down as an environment object [@ux-onboarding p.622]. As printed, `@main` sits above `Store`; see Pitfalls.

```swift
// Adapted from [@ux-onboarding p.622]
@main
struct Store {
    @AppStorage("hasViewedOnboarding") var hasViewedOnboarding: Bool = false
}
struct MyAmazingApp: App {
    @StateObject private var store: Store = Store()
    var body: some Scene {
        WindowGroup {
            if store.hasViewedOnboarding {
                ContentView()
                    .environmentObject(store)
            } else {
                OnboardingView()
                    .environmentObject(store)
            }
        }
    }
}
```

### UIKit

A small store wraps the defaults key [@ux-onboarding pp.620-621]:

```swift
struct Store {
    static let OnboardingDefaultsKey: String = "hasViewedOnboarding"

    var didViewOnboarding: Bool {
        get {
            let defaults = UserDefaults()
            return defaults.bool(forKey: Store.OnboardingDefaultsKey)
        }
    }

    func markOnboardingViewed() {
        let defaults = UserDefaults()
        defaults.set(true, forKey: Store.OnboardingDefaultsKey)
    }
}
```

The scene delegate reads it when the scene connects and picks the window's root [@ux-onboarding pp.621-622]:

```swift
func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
    guard let windowScene = (scene as? UIWindowScene) else { return }

    window = UIWindow(windowScene: windowScene)
    let store = Store()

    if store.didViewOnboarding {
        window?.rootViewController = MainViewController()
    } else {
        window?.rootViewController = OnboardingViewController()
    }

    window?.makeKeyAndVisible()
}
```

## Pitfalls

- The SwiftUI sample probably does not compile as printed. `@main` stands above `struct Store`, while the prose says to work in the `App` struct; and `Store` is used with `@StateObject` and `.environmentObject` but is not declared an `ObservableObject`. The snippet keeps the book's code. Not compiled here. [@ux-onboarding p.622]
- The key is spelled `hasViewedOnboarding` in the `UserDefaults` and `@AppStorage` samples and `HasViewedOnboarding` in the `NSUbiquitousKeyValueStore` line. The book does not say whether the two stores should share one key. [@ux-onboarding pp.621-623]
- **Not in the book:** where `markOnboardingViewed()` is called (when onboarding ends, or when it is skipped), and how `OnboardingView` sets `hasViewedOnboarding`. Neither call is printed. [@ux-onboarding pp.621-622]
- **Not in the book:** reading the synced flag back from `NSUbiquitousKeyValueStore` at launch, and combining it with the local flag. Only the write is printed. [@ux-onboarding p.623]
- **Not in the book:** how to fetch onboarding media in the background with your own networking; the chapter only points to on-demand resources. [@ux-onboarding p.623]

## Related

- [Onboarding](onboarding.md): what to show, the three styles, skip and re-entry
- [On-demand resources](on-demand-resources.md): downloading onboarding media after install, and the tag type for one-time assets
- [Where launches and hand-ins arrive](scene-entry-points.md): the scene and app callbacks that run at launch
- [Launch time](launch-time.md): keeping the work in `scene(_:willConnectTo:options:)` small
- Playbooks that use this page: [Build the first-run experience](first-run-experience.md)
