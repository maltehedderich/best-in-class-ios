---
type: api
title: Where launches and hand-ins arrive
summary: "Each way into the app and the callback that receives it: restored state, Handoff, URLs, AirDrop files, quick actions, Spotlight taps and CloudKit shares."
aliases: [UIWindowSceneDelegate, scene(_:willConnectTo:options:), scene(_:continue:), onContinueUserActivity, onOpenURL, openURLContexts, UIApplicationDelegateAdaptor, scene(_:willContinueUserActivityWithType:), userDidAcceptCloudKitShareWith, scene delegate, SceneDelegate]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-state-restoration pp.741-745, ux-state-restoration pp.747-748, ux-handoff pp.919-921, tech-airdrop pp.1049-1052, tech-url-schemes pp.1412-1414, tech-url-schemes p.1416, tech-quick-actions pp.1348-1352, tech-cloudkit pp.1071-1072, tech-spotlight pp.1328-1329, tech-app-clips pp.1024-1025]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Where launches and hand-ins arrive

In a UIKit scene-based app, the scene delegate is the plug-in point for everything that brings the app to life: restored state, Handoff, URLs, AirDrop files, quick actions and Spotlight taps [@ux-state-restoration pp.741-742; @ux-handoff pp.919-920; @tech-quick-actions p.1348]. SwiftUI reaches most of them through view modifiers on the scene's content, and a few only through an app delegate adaptor [@ux-state-restoration p.745; @tech-quick-actions p.1350].

## When to use

- If you need to know which callback receives a given entry → find the row in Symbols, then follow its link for the detail. [@ux-state-restoration pp.741-745]
- If several entries lead to the same screens → you might be able to reuse one routing function, as the sample app's `openBookChapter(with:)` serves state restoration and Handoff. [@ux-handoff p.920]
- If a quick action launched the app → keep the item in `willConnectTo` and run it in `sceneDidBecomeActive`, as the book's sample does. [@tech-quick-actions pp.1348-1349]

## Symbols

Every row is one entry point; the framework columns say where it arrives.

| Entry | UIKit (scene delegate) | SwiftUI | Detail | Page |
|---|---|---|---|---|
| Restored state | `scene(_:willConnectTo:options:)`, read `session.stateRestorationActivity` | `.onContinueUserActivity(_:perform:)` on the `WindowGroup` content | [State restoration in UIKit](state-restoration-uikit.md), [in SwiftUI](state-restoration-swiftui.md) | [@ux-state-restoration pp.741-745] |
| Handoff, about to arrive | `scene(_:willContinueUserActivityWithType:)`, optional | not shown | [Handoff](handoff.md) | [@ux-handoff p.919] |
| Handoff failed | `scene(_:didFailToContinueUserActivityWithType:error:)`, optional | not shown | [Handoff](handoff.md) | [@ux-handoff p.919] |
| Handoff arrived | `scene(_:continue:)` | `.onContinueUserActivity(_:perform:)` | [Handoff](handoff.md) | [@ux-handoff pp.919-921] |
| Spotlight result tapped | `scene(_:continue:)`, activity type `CSSearchableItemActionType` | `.onContinueUserActivity(CSSearchableItemActionType)` near the root view | [Spotlight search](spotlight.md) | [@tech-spotlight pp.1328-1329] |
| Custom URL scheme | `scene(_:openURLContexts:)`, `UIOpenURLContext` | "the `openURL` modifier" at the `App` level, named in prose with no call printed (see Gotchas) | [Handling incoming URLs](url-scheme-handling.md) | [@tech-url-schemes pp.1412-1414; @tech-url-schemes p.1416] |
| AirDrop file | `scene(_:openURLContexts:)` | `.onOpenURL` | [AirDrop](airdrop.md) | [@tech-airdrop pp.1049-1052] |
| Quick action, app launched by it | `connectionOptions.shortcutItem` in `willConnectTo` | needs the adapter below | [UIApplicationShortcutItem](uiapplicationshortcutitem.md) | [@tech-quick-actions pp.1348-1349] |
| Quick action, app running | `windowScene(_:performActionFor:completionHandler:)` | needs the adapter below | [UIApplicationShortcutItem](uiapplicationshortcutitem.md) | [@tech-quick-actions pp.1349-1350] |
| CloudKit share accepted | `windowScene(_:userDidAcceptCloudKitShareWith:)` with a `CKShare.Metadata` | `UIApplicationDelegateAdaptor`, per the author's best knowledge | [Sharing CloudKit data](cloudkit-sharing.md) | [@tech-cloudkit pp.1071-1072] |
| App Clip invocation | `scene(_:willContinueUserActivityWithType:)` | `.onContinueUserActivity(NSUserActivityTypeBrowsingWeb)` | [App Clips](app-clips.md) | [@tech-app-clips pp.1024-1025] |
| App delegate lifecycle | `application(_:continue:restorationHandler:)` | not shown | [App Clips](app-clips.md) | [@tech-app-clips p.1025] |

## Example

For a SwiftUI app, quick actions need both delegates: the app delegate wires up the scene delegate, which handles the action [@tech-quick-actions pp.1350-1352] ([full listing](../raw/chapters/tech-quick-actions.md#p1350)). The handlers are in the table row above; the book's sample ends with the declaration in the `App`:

```swift
// Adapted from [@tech-quick-actions pp.1350-1352]
class SomeAppDelegate: NSObject, UIApplicationDelegate {
    func application(_ application: UIApplication,
                     configurationForConnecting connectingSceneSession: UISceneSession,
                     options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let configuration = UISceneConfiguration(name: connectingSceneSession.configuration.name,
                                                 sessionRole: connectingSceneSession.role)
        configuration.delegateClass = SceneDelegate.self
        return configuration
    }
}

@main
struct EliteHoopsApp: App {
    @UIApplicationDelegateAdaptor(SomeAppDelegate.self) var appDelegate
}
```

In UIKit, one connect callback can serve two entries: restore the activity, and keep a quick action for later [@tech-quick-actions p.1348] ([full listing](../raw/chapters/tech-quick-actions.md#p1348)):

```swift
// Adapted from [@tech-quick-actions p.1348]
var window: UIWindow?
private var executedQuickAction: UIApplicationShortcutItem? = nil

func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
    guard let windowScene = (scene as? UIWindowScene) else { return }
    // …
    // Scene restoration
    if let previousActivity = session.stateRestorationActivity {
        openBookChapter(with: previousActivity)
    }

    // Quick Action?
    if let shortcutItem = connectionOptions.shortcutItem {
        executedQuickAction = shortcutItem
    }
}
```

Handoff, Spotlight and CloudKit receive code is on its own page: [Handoff](handoff.md) for `scene(_:continue:)`, [Sharing CloudKit data](cloudkit-sharing.md) for the share callback, and [NSUserActivity](nsuseractivity.md) for the activity they carry.

## Gotchas

- A new scene type brings its activity in `connectionOptions.userActivities`, a restored scene in `session.stateRestorationActivity`. The lookup is on [State restoration](state-restoration.md). [@ux-state-restoration pp.747-748]
- In the book's sample, state restoration, Handoff and the connect-time activity share one routing function. [@ux-handoff p.920]
- `scene(_:openURLContexts:)` serves custom URL schemes and AirDrop files at once. The book's version tries the custom URL scheme first, through a function that returns `Bool` for "handled", and falls through to AirDrop. [@tech-url-schemes pp.1412-1414]
- The book's AirDrop handlers read the file only after a `guard` on `startAccessingSecurityScopedResource()` returning `true`; the rule for file URLs in activities is on [Handoff](handoff.md). [@tech-airdrop p.1050; @tech-airdrop p.1052]
- The book names the SwiftUI modifier for incoming URLs two ways. The AirDrop pages print `.onOpenURL { url in … }`; the URL scheme chapter calls its handler "from the `openURL` modifier" and prints no call. The book does not say whether these are one modifier. [@tech-airdrop pp.1049-1050; @tech-url-schemes p.1416]
- `performActionFor` has a completion handler: call it with `true` or `false`, depending on whether the action was handled. [@tech-quick-actions p.1350]
- A quick action that launched the app must be kept and run once the scene is active; one that arrives in a running app is handed to the scene delegate directly. [@tech-quick-actions pp.1348-1349]
- Quick actions in SwiftUI need an app delegate and a scene delegate together; the book wishes it were different and calls it the only way. [@tech-quick-actions pp.1350-1352]
- The book's quick action prose says the app delegate must conform to `UIAppDelegateDelegate`; its sample uses `UIApplicationDelegate`. [@tech-quick-actions p.1350]
- The Spotlight sample's tap handler only prints the activity's description; opening the chapter is a comment. [@tech-spotlight pp.1328-1329]
- The SwiftUI samples for restoration and Handoff cannot run in the UIKit sample project; the book wrote them as if they did. [@ux-state-restoration p.744; @ux-handoff p.921]
- **Not in the book:** a SwiftUI route for the Handoff "about to continue" and "failed" callbacks, and a SwiftUI route for CloudKit shares beyond the author's "as far as I can tell". [@ux-handoff p.919; @tech-cloudkit p.1071]
- **Not in the book:** where a URL or a Handoff that launches the app arrives, and the order in which the callbacks fire when one launch carries several entries (an activity and a URL, say). The connect code on these pages reads the restored activity, a new scene type's activity and the quick action in `willConnectTo`, and no URL. The scenes chapter only hints that the connection options can carry user activities and `URLContexts`, with no sample; see [Scenes in UIKit](multiple-windows-uikit.md). [@tech-quick-actions p.1348; @ux-state-restoration pp.741-742; @ux-state-restoration pp.747-748]

## Since the book

- **iOS 26:** The app delegate's entry callbacks are deprecated in favor of their scene delegate counterparts: `application(_:continue:restorationHandler:)` (use `scene(_:continue:)`), `application(_:performActionFor:completionHandler:)` and `application(_:userDidAcceptCloudKitShareWith:)`. Since iOS 27, apps built with the latest SDK must use the scene-based life cycle or they fail to launch. ([Apple: application(_:continue:restorationHandler:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:continue:restorationhandler:)), [Apple: application(_:performActionFor:completionHandler:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:performactionfor:completionhandler:)), [Apple: application(_:userDidAcceptCloudKitShareWith:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:userdidacceptcloudkitsharewith:)), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **iOS 26:** App intents that open the app are a new entry point. In UIKit, adopt `UISceneAppIntent` in the intent and `AppIntentSceneDelegate` in the scene delegate, which receives it before `perform()` runs; a scene created by an intent also gets it in `connectionOptions.appIntent`. In SwiftUI, adopt `TargetContentProvidingIntent` and handle it with `onAppIntentExecution(_:perform:)`. ([Apple: AppIntentSceneDelegate](https://developer.apple.com/documentation/appintents/appintentscenedelegate), [Apple: UIScene.ConnectionOptions.appIntent](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions/appintent), [Apple: onAppIntentExecution(_:perform:)](https://developer.apple.com/documentation/swiftui/view/onappintentexecution(_:perform:)), checked 2026-12-01)
- **Book gap:** At a cold launch, `scene(_:willConnectTo:options:)` gets URLs in `connectionOptions.urlContexts`, a CloudKit share in `cloudKitShareMetadata` and other activities in `userActivities`. A Handoff arrives only as a type in `handoffUserActivityType`; UIKit delivers the activity itself later through the continue callbacks, and shows its own error if `scene(_:didFailToContinueUserActivityWithType:error:)` is not implemented. ([Apple: UIScene.ConnectionOptions](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions), [Apple: UIScene.ConnectionOptions.urlContexts](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions/urlcontexts), [Apple: handoffUserActivityType](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions/handoffuseractivitytype), [Apple: scene(_:didFailToContinueUserActivityWithType:error:)](https://developer.apple.com/documentation/uikit/uiscenedelegate/scene(_:didfailtocontinueuseractivitywithtype:error:)), checked 2026-12-01)
- **Book gap:** SwiftUI's modifier for incoming URLs is `onOpenURL(perform:)`; it also receives Universal Links, which `onContinueUserActivity(_:perform:)` does not, though Apple's App Clip article still reads the invocation with `onContinueUserActivity(_:perform:)`. `handlesExternalEvents(matching:)` decides which scene gets the event. To accept a CloudKit share, a SwiftUI app must add both a scene and an app delegate. ([Apple: onOpenURL(perform:)](https://developer.apple.com/documentation/swiftui/view/onopenurl(perform:)), [Apple: Responding to invocations](https://developer.apple.com/documentation/appclip/responding-to-invocations), [Apple: windowScene(_:userDidAcceptCloudKitShareWith:)](https://developer.apple.com/documentation/uikit/uiwindowscenedelegate/windowscene(_:userdidacceptcloudkitsharewith:)), checked 2026-12-01)

## Related

- [State restoration](state-restoration.md): the rules for what a restored activity should hold
- [NSUserActivity](nsuseractivity.md): the activity that several of these entries deliver
- [Route every entry point through one function](route-user-activities.md): one router for all of them
- [Handoff](handoff.md): the receive code for `scene(_:continue:)`
- [Handling incoming URLs](url-scheme-handling.md): parsing and validating the URL
- [Custom URL schemes](custom-url-schemes.md): registering the scheme whose URLs arrive here
- [UIApplicationShortcutItem](uiapplicationshortcutitem.md): defining quick actions
- [State restoration in UIKit](state-restoration-uikit.md): the connect-time restoration walkthrough
- [State restoration in SwiftUI](state-restoration-swiftui.md): the modifier route
- [Scenes in UIKit](multiple-windows-uikit.md): scene sessions and windows
- [Sharing CloudKit data](cloudkit-sharing.md): the share acceptance callback
- [AirDrop](airdrop.md): sending text, images and custom models over AirDrop
- [App Clips](app-clips.md): an App Clip that does one task from a URL
- [Core Spotlight indexing](cssearchableindex.md): indexing items in Core Spotlight and keeping the index current
- [Scenes in SwiftUI](multiple-windows-swiftui.md): `WindowGroup`, `Window` and `openWindow`
- [Showing onboarding once](onboarding-state.md): showing onboarding once, with the flag synced through iCloud
- [Home Screen quick actions](quick-actions.md): static and dynamic shortcuts on the app icon
- [Spotlight search](spotlight.md): what to index with Core Spotlight and what with user activities
- Playbooks that use this page: [Choose and build a deep-link strategy](deep-linking.md), [Surface app content across the system](surface-app-content.md)
