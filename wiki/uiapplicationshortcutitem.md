---
type: api
title: UIApplicationShortcutItem
summary: "Handle a quick action in the scene delegate twice: from the connection options at launch and from the perform-action callback while running. SwiftUI needs an adaptor."
aliases: [UIApplicationShortcutItem, UIApplication.shared.shortcutItems, connectionOptions.shortcutItem, windowScene(_:performActionFor:completionHandler:), shortcut item handler]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-quick-actions pp.1343-1352]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# UIApplicationShortcutItem

`UIApplicationShortcutItem` is the UIKit type for one Home Screen quick action. You create dynamic ones in code and assign them to `UIApplication.shared.shortcutItems`; the system hands the item you chose back to the scene delegate, at launch or while the app runs [@tech-quick-actions pp.1343-1344; @tech-quick-actions pp.1348-1350]. What actions are and when to use them is on [Home Screen quick actions](quick-actions.md).

## When to use

- If an action comes from what the user did → create a `UIApplicationShortcutItem` and add it to `shortcutItems` when the event happens. [@tech-quick-actions p.1343; @tech-quick-actions p.1344]
- If the app can be launched by an action → keep `connectionOptions.shortcutItem` and run it once the scene is active. [@tech-quick-actions p.1348; @tech-quick-actions p.1349]
- If the app is already in the foreground → the item arrives in `windowScene(_:performActionFor:completionHandler:)`, and you must call the completion handler. [@tech-quick-actions p.1349; @tech-quick-actions p.1350]
- If the app is SwiftUI → add an app delegate that wires up a scene delegate, and reference it with an adaptor. [@tech-quick-actions p.1350; @tech-quick-actions p.1352]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIApplicationShortcutItem(type:localizedTitle:localizedSubtitle:icon:userInfo:)` | initializer | Builds a dynamic action from a type string, title, subtitle, icon and data | [@tech-quick-actions p.1344] |
| `UIApplication.shared.shortcutItems` | property, `[UIApplicationShortcutItem]?` | The actions the system shows; the vendor reads it, appends, and assigns it back | [@tech-quick-actions p.1344] |
| `UIApplicationShortcutIcon(systemImageName:)` | initializer | An SF Symbol icon, such as `"keyboard.fill"` | [@tech-quick-actions pp.1343-1344] |
| `shortcutItem.type` | property | The type string you use to tell actions apart; the book keeps the strings as constants | [@tech-quick-actions p.1347] |
| `shortcutItem.localizedTitle`, `shortcutItem.userInfo` | properties | The sample reads the chapter back from the title and the interface framework from `userInfo` | [@tech-quick-actions p.1347] |
| `connectionOptions.shortcutItem` | property of `UIScene.ConnectionOptions` | Set when the action launched the app | [@tech-quick-actions p.1349] |
| `windowScene(_:performActionFor:completionHandler:)` | `UIWindowSceneDelegate` method | Delivers the action to a running app; call `completionHandler` with whether you handled it | [@tech-quick-actions pp.1349-1350] |
| `@UIApplicationDelegateAdaptor` | property wrapper | Attaches the app delegate to a SwiftUI `App` | [@tech-quick-actions p.1352] |

## Example

The vendor adds one action for each chapter viewed, with the chapter as title and the interface choice in `userInfo` [@tech-quick-actions pp.1343-1344]; [full listing](../raw/chapters/tech-quick-actions.md#p1343).

```swift
// Adapted from [@tech-quick-actions pp.1343-1344]
struct ChapterQuickActionVendor {
    static let homeAction = "ShowAllSamplesQuickActionType"
    static let showSampleType = "ShowSampleQuickActionType"
    static func setQuickActionFor(bookChapter: BookChapter, interface: InterfaceFramework) {
        let application = UIApplication.shared
        let action = createAction(with: bookChapter, interface: interface)
        var items: [UIApplicationShortcutItem] = application.shortcutItems ?? []
        items.append(action)
        application.shortcutItems = items
    }
    private static func createAction(with chapter: BookChapter, interface: InterfaceFramework) -> UIApplicationShortcutItem {
        UIApplicationShortcutItem(type: ChapterQuickActionVendor.showSampleType,
                                  localizedTitle: chapter.rawValue,
                                  localizedSubtitle: "View Code Samples",
                                  icon: UIApplicationShortcutIcon(systemImageName: "keyboard.fill"),
                                  userInfo: ["interface": interface.rawValue as NSSecureCoding])
    }
}
```

Call `setQuickActionFor(bookChapter:interface:)` where the user selects a chapter; the book does it in `tableView(_:didSelectRowAt:)` next to updating the scene's user activity [@tech-quick-actions pp.1344-1345].

### SwiftUI

The app needs an app delegate that points the scene configuration at a scene delegate, and a reference to it in the `App` through `@UIApplicationDelegateAdaptor` [@tech-quick-actions pp.1350-1352]. That sample is on [Scene entry points](scene-entry-points.md#example).

The scene delegate in that setup repeats the UIKit callbacks below and calls a `handleShortcutItem(_:)` whose body the book leaves as a comment; it passes `true` to the completion handler whatever happened [@tech-quick-actions p.1351].

### UIKit

The handler takes an item, acts on its `type` and returns whether it could [@tech-quick-actions pp.1346-1347]; [full listing](../raw/chapters/tech-quick-actions.md#p1347).

```swift
// Adapted from [@tech-quick-actions p.1347]
private func handleQuickAction(shortcutItem: UIApplicationShortcutItem) -> Bool {
    guard let rootNav = window?.rootViewController as? CustomNavController else { return false }
    if shortcutItem.type == ChapterQuickActionVendor.homeAction {
        rootNav.popViewController(animated: false)
        return false
    } else if shortcutItem.type == ChapterQuickActionVendor.showSampleType {
        let chapter = BookChapter(rawValue: shortcutItem.localizedTitle) ?? .AirDrop
        let interface = InterfaceFramework(rawValue: shortcutItem.userInfo?["interface"] as? Int ?? 0) ?? .SwiftUISample
        // …
        glossaryVC.pushBookChapter(chapter: chapter, with: interface)
    }
    return true
}
```

Launch and running cases, with the scene delegate's own `window` and the rest of `willConnectTo` cut [@tech-quick-actions pp.1348-1350]; [full listing](../raw/chapters/tech-quick-actions.md#p1348).

```swift
// Adapted from [@tech-quick-actions pp.1348-1350]
private var executedQuickAction: UIApplicationShortcutItem? = nil
func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
    // …
    if let shortcutItem = connectionOptions.shortcutItem {
        executedQuickAction = shortcutItem
    }
}
func sceneDidBecomeActive(_ scene: UIScene) {
    // …
    if let shortcut = executedQuickAction {
        let _ = handleQuickAction(shortcutItem: shortcut)
    }
}
func windowScene(_ windowScene: UIWindowScene, performActionFor shortcutItem: UIApplicationShortcutItem,
                 completionHandler: @escaping (Bool) -> Void) {
    completionHandler(handleQuickAction(shortcutItem: shortcutItem))
}
```

## Gotchas

- Handle the action in one function that returns a `Bool`: the same code serves the launch case (return value ignored) and the running case (passed to `completionHandler`). [@tech-quick-actions p.1346; @tech-quick-actions pp.1349-1350]
- The book does not act inside `scene(_:willConnectTo:options:)`: it keeps the item and runs it from `sceneDidBecomeActive(_:)`, the way it treats user activities. [@tech-quick-actions p.1349]
- The prose says `handleQuickAction` reports whether it could do the action, yet the sample returns `false` for the home action after popping the navigation controller. [@tech-quick-actions p.1346; @tech-quick-actions p.1347]
- The SwiftUI section says the object must conform to `UIAppDelegateDelegate`; its sample is declared as `UIApplicationDelegate`. [@tech-quick-actions p.1350; @tech-quick-actions p.1350]
- The SwiftUI scene delegate prints the `willConnectTo` signature with `options` and `connectionOptions:` on separate lines, which does not read as a valid argument label. The book's UIKit sample has `options connectionOptions:`. Not compiled. [@tech-quick-actions p.1351; @tech-quick-actions p.1348]
- **Not in the book:** the body of `handleShortcutItem(_:)` in the SwiftUI setup, and how that scene delegate reaches the SwiftUI views. [@tech-quick-actions p.1351]
- **Not in the book:** how a SwiftUI `App` hands the shortcut item to its state; the book calls the adaptor the only way "until there is a SwiftUI-first way". [@tech-quick-actions p.1352]

## Since the book

- **iOS 26:** The app delegate's `application(_:performActionFor:completionHandler:)` is deprecated; use the scene delegate's `windowScene(_:performActionFor:completionHandler:)`, as this page does. That method also has an async variant that returns the `Bool`. Since iOS 27, apps built with the latest SDK must use the scene-based life cycle or they fail to launch. ([Apple: application(_:performActionFor:completionHandler:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:performactionfor:completionhandler:)), [Apple: windowScene(_:performActionFor:completionHandler:)](https://developer.apple.com/documentation/uikit/uiwindowscenedelegate/windowscene(_:performactionfor:completionhandler:)), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)

## Related

- [Home Screen quick actions](quick-actions.md): static and dynamic actions, icons, titles and counts
- [Where launches and hand-ins arrive](scene-entry-points.md): this callback next to the other entry points
- [Route every entry point through one function](route-user-activities.md): one handler for launch and running cases across entry points
