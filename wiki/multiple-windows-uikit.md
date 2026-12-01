---
type: api
title: Scenes in UIKit
summary: "Declare the scene manifest, return a scene configuration, build the window in the scene delegate, and open more windows with an activation request and a user activity."
aliases: [UIApplicationSceneManifest, UISceneConfiguration, UISceneSessionActivationRequest, activateSceneSession, scene manifest, scene session]
domains: [technologies]
frameworks: [uikit]
platforms: [ipad]
sources: [tech-scenes pp.1210-1214]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Scenes in UIKit

UIKit manages windows as scene sessions (`UISceneSession`). A scene delegate vends each session, and a `UISceneConfiguration` describes the scene. The app delegate no longer owns most of the app's lifecycle; it manages scenes, and the scenes take over jobs such as opening URLs [@tech-scenes pp.1210-1211]. The rules for when and why to offer windows are on [Multiple windows](multiple-windows.md).

## When to use

- If the app is UIKit-based and should support more than one window → add the scene manifest, a scene configuration and a scene delegate that builds the window. [@tech-scenes pp.1210-1212]
- If the user or the app should open another window, for example from a context menu or a drag → send a scene activation request through `UIApplication` with a user activity. [@tech-scenes p.1213]
- If the new window should show something specific → put what it needs (such as a model identifier) in the user activity's user info and read it when the scene connects. [@tech-scenes pp.1213-1214]
- If the app is SwiftUI → use [Scenes in SwiftUI](multiple-windows-swiftui.md); the book says there is far less to manage there. [@tech-scenes p.1211; @tech-scenes p.1214]

## Setup

- Add `UIApplicationSceneManifest` to `Info.plist` with `UIApplicationSupportsMultipleScenes` set to true. Add it by hand if it is missing; modern apps should have it. [@tech-scenes p.1211]
- Register the user activity types that may open new scenes under `NSUserActivityTypes` in `Info.plist`. [@tech-scenes p.1214]
- The key list is on [Info.plist keys](info-plist-keys.md).

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIApplicationSceneManifest` | Info.plist key | Holds what the app's scenes support | [@tech-scenes p.1211] |
| `UIApplicationSupportsMultipleScenes` | Info.plist key (Boolean) | Lets the app run more than one scene | [@tech-scenes p.1211] |
| `application(_:configurationForConnecting:options:)` | app delegate method | Called when a new scene session is created; returns the configuration | [@tech-scenes p.1211] |
| `UISceneConfiguration(name:sessionRole:)` | initializer | The configuration; `connectingSceneSession.role` supplies the role | [@tech-scenes p.1211] |
| `delegateClass` | property of the configuration | The scene delegate class UIKit creates for the scene | [@tech-scenes pp.1211-1212] |
| `UIWindowSceneDelegate` | protocol | Adopted by the scene delegate; provides the `window` property | [@tech-scenes p.1212] |
| `scene(_:willConnectTo:options:)` | scene delegate method | Builds the window and root controller | [@tech-scenes p.1212] |
| `UIScene.ConnectionOptions` | type | Carries user activities and `URLContexts` for the new scene | [@tech-scenes p.1212; @tech-scenes p.1213] |
| `session.stateRestorationActivity` | property | The activity saved for scene restoration | [@tech-scenes p.1212] |
| `UISceneSessionActivationRequest(role:userActivity:options:)` | initializer | A request to open a scene, here with `.windowApplication` | [@tech-scenes pp.1213-1214] |
| `UIWindowScene.ActivationRequestOptions` | type | Options of the request; `placement = nil` lets UIKit decide | [@tech-scenes p.1213] |
| `UIApplication.shared.activateSceneSession(for:) { … }` | method with a trailing closure | Sends the request; the closure receives an error | [@tech-scenes p.1214] |
| `NSUserActivityTypes` | Info.plist key | Registers the activity types a scene may be opened with | [@tech-scenes p.1214] |

## Example

Return a configuration whose `delegateClass` is your scene delegate [@tech-scenes pp.1211-1212]; [full listing](../raw/chapters/tech-scenes.md#p1211).

```swift
// Adapted from [@tech-scenes pp.1211-1212]
func application(_ application: UIApplication, configurationForConnecting connectingSceneSession: UISceneSession, options: UIScene.ConnectionOptions) -> UISceneConfiguration {
    let config = UISceneConfiguration(name: "Default Configuration", sessionRole: connectingSceneSession.role)
    config.delegateClass = SceneDelegate.classForCoder()
    return config
}
```

The scene delegate creates the window from the window scene and restores a saved activity [@tech-scenes p.1212]; [full listing](../raw/chapters/tech-scenes.md#p1212).

```swift
class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        guard let windowScene = (scene as? UIWindowScene) else { return }
        let rootController = GlossaryViewController()
        let rootNavController = CustomNavController(rootViewController: rootController)
        window = UIWindow(windowScene: windowScene)
        window?.rootViewController = rootNavController
        window?.makeKeyAndVisible()
        // Scene restoration
        if let previousActivity = session.stateRestorationActivity {
            openBookChapter(with: previousActivity)
        }
    }
}
```

To open another window, send an activation request with a user activity [@tech-scenes pp.1213-1214]; [full listing](../raw/chapters/tech-scenes.md#p1213).

```swift
// Adapted from [@tech-scenes pp.1213-1214]
let openAc = UIAction { _ in
    let activity = NSUserActivity(activityType: "com.bic.demo.openWindow")
    activity.title = "Open Window"
    let options = UIWindowScene.ActivationRequestOptions()
    options.placement = nil // Let UIKit decide
    let req = UISceneSessionActivationRequest(role: .windowApplication,
                                              userActivity: activity,
                                              options: options)
    UIApplication.shared.activateSceneSession(for: req) { error in
        print(error)
    }
}
```

The matching `Info.plist` entry lists `com.bic.demo.openWindow` as a string inside the `NSUserActivityTypes` array [@tech-scenes p.1214].

## Gotchas

- The book's own wording: after all this setup the app shows one view, as before, but it now has the infrastructure for several windows and a plug-in point to open different kinds. [@tech-scenes p.1213]
- Use the `options` of `scene(_:willConnectTo:options:)` to check user activities, restore state or read `URLContexts`; the scene can be configured any way you want. [@tech-scenes p.1213]
- The prose names `UISceneConnectionOptions`, while the code prints `UIScene.ConnectionOptions`. The code form is the one in the samples. [@tech-scenes p.1213; @tech-scenes pp.1211-1212]
- Register every activity type you open scenes with in `NSUserActivityTypes`; the sample project does. [@tech-scenes p.1214]
- The activation request's error closure only prints in the book's sample. [@tech-scenes p.1214]
- **Not in the book:** the bodies of `GlossaryViewController`, `CustomNavController` and `openBookChapter(with:)`. [@tech-scenes p.1212]
- **Not in the book:** code that reads the opening activity in `scene(_:willConnectTo:options:)` to set the new scene up differently; the prose only says you could. [@tech-scenes p.1213]
- **Not in the book:** what `NSUserActivity` needs beyond `activityType` and `title` for a window that shows specific data, apart from the user info dictionary. [@tech-scenes pp.1213-1214]

## Since the book

- **iOS 27:** Apps built with the latest SDK must use the scene-based life cycle or they fail to launch (UIKit has logged a warning since iOS 18.4). A missing `UIApplicationSceneManifest`, or no `application(_:configurationForConnecting:options:)`, means the app must migrate. Only the life cycle is required; supporting multiple scenes is encouraged. ([Apple: TN3187](https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **Book gap:** To set up a new window from the activity that opened it, read `userActivities` (a `Set<NSUserActivity>`) from the `UIScene.ConnectionOptions` passed to `scene(_:willConnectTo:options:)`; the same object carries `urlContexts`, `shortcutItem` and `notificationResponse`. ([Apple: UIScene.ConnectionOptions](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions), [Apple: userActivities](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions/useractivities), checked 2026-12-01)

## Related

- [Multiple windows](multiple-windows.md): when to support windows, how to keep state per window, and ways to offer one
- [Scenes in SwiftUI](multiple-windows-swiftui.md): the SwiftUI side of the same feature
- [Where launches and hand-ins arrive](scene-entry-points.md): how a scene starts, and every other way into the app
- [NSUserActivity](nsuseractivity.md): the user activity that describes a window
- [State restoration in UIKit](state-restoration-uikit.md): the saved activity read in the scene delegate
- [Polish an app for iPad](polish-for-ipad.md): the whole iPad pass, of which windows are one step
