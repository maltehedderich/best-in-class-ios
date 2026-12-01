---
type: topic
title: Home Screen quick actions
summary: "Offer up to four shortcuts on the app icon: static ones in Info.plist, dynamic ones built from what the user did. Keep titles short and the list current."
aliases: [Home Screen Quick Actions, app icon shortcuts, UIApplicationShortcutItems, UIApplicationShortcutItemType, UIApplicationShortcutItemIconType, UIApplicationShortcutItemIconSymbolName, UIApplicationShortcutIcon, static quick actions, dynamic quick actions]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-quick-actions pp.1338-1346, tech-quick-actions pp.1352-1356]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Home Screen quick actions

Home Screen quick actions are the shortcuts that appear when someone touches and holds the app's icon. They sit above the system's own rows, such as "Edit Home Screen" and "Remove App", and let people start a meaningful task straight from the Home Screen [@tech-quick-actions p.1338]. They are shortcuts in the plain sense of the word, not the Shortcuts APIs [@tech-quick-actions p.1338].

## Rules

- Offer quick actions for the app's high-value tasks. [@tech-quick-actions p.1356]
- Plan for four actions at most, static and dynamic together, and mix the two kinds. [@tech-quick-actions p.1340; @tech-quick-actions p.1356]
- If the task is always relevant and needs no runtime data (Messages' "New Message") → make it a static action in `Info.plist`. [@tech-quick-actions p.1339; @tech-quick-actions p.1340]
- If the action comes from what the user did (recent conversations, the chapter just viewed) → create it at runtime as a dynamic action. [@tech-quick-actions p.1339; @tech-quick-actions p.1343]
- Update dynamic actions as the data changes, for example to the recipes viewed last. [@tech-quick-actions p.1354; @tech-quick-actions p.1356]
- Don't trim dynamic actions to the slots that are left. Assign them all: iOS shows the most recent ones that fit, and extra ones cause no crash or odd behavior. [@tech-quick-actions pp.1352-1353]
- Give every action a type string of your own; the handler uses it to tell the actions apart. The demo keeps the types as static constants. [@tech-quick-actions p.1343]
- Check the app's state before acting. Actions can be there right after install, so a static "view feed" action may arrive before the user has signed in. [@tech-quick-actions p.1353]
- Keep titles short enough not to truncate, leave room for localization, and make the result obvious before the tap: "Find Nearest Store", not "Find". [@tech-quick-actions pp.1353-1354]
- Add a subtitle only when it carries essential context, such as an inbox's unread count. The book finds it more to read otherwise. [@tech-quick-actions p.1354]
- Handle every action in one function that performs it and returns whether it could; actions come in at more than one place. [@tech-quick-actions p.1346]
- In SwiftUI → receive actions through an app delegate adaptor and a scene delegate. The API routes through a scene delegate, and the book knows no SwiftUI-first way. The wiring is on [UIApplicationShortcutItem](uiapplicationshortcutitem.md). [@tech-quick-actions p.1346]

## How it works

Each action is a `UIApplicationShortcutItem`, a container for a title, a subtitle, an icon, a type you define to tell actions apart, and a `userInfo` dictionary with your own data [@tech-quick-actions p.1340].

| Kind | Use for | Defined in | Page |
|---|---|---|---|
| Static | Tasks that are always relevant and need no runtime data | `Info.plist`, under `UIApplicationShortcutItems` | [@tech-quick-actions p.1340] |
| Dynamic | Tasks that follow from the user's choices | Code: a `UIApplicationShortcutItem` assigned to `UIApplication.shared.shortcutItems` | [@tech-quick-actions pp.1343-1344] |

The parts of an action, in `Info.plist` and in code:

| Part | `Info.plist` key | In code | Page |
|---|---|---|---|
| Built-in icon | `UIApplicationShortcutItemIconType`, value `UIApplicationShortcutIconType` plus the icon's name without spaces | `UIApplicationShortcutIcon(type: .favorite)` | [@tech-quick-actions pp.1341-1342] |
| SF Symbol icon | `UIApplicationShortcutItemIconSymbolName`, value the symbol's name | `UIApplicationShortcutIcon(systemImageName: "rays")` | [@tech-quick-actions pp.1342-1343] |
| Title | `UIApplicationShortcutItemTitle` | `localizedTitle:` | [@tech-quick-actions p.1343; @tech-quick-actions p.1344] |
| Subtitle | not shown | `localizedSubtitle:` | [@tech-quick-actions p.1344] |
| Type | `UIApplicationShortcutItemType` | `type:` | [@tech-quick-actions p.1343; @tech-quick-actions p.1344] |
| Your data | not shown | `userInfo:` | [@tech-quick-actions p.1344] |

The built-in icons, as the book names them: `Compose`, `Play`, `Pause`, `Add`, `Location`, `Share`, `Search`, `Prohibit`, `Contact`, `Home`, `Mark Location`, `Favorite`, `Love`, `Cloud`, `Invitation`, `Confirmation`, `Mail`, `Message`, `Date`, `Time`, `Capture Photo`, `Capture Video`, `Task`, `Task Completed`, `Alarm`, `Bookmark`, `Shuffle`, `Audio`, `Update`. "Capture Photo" becomes `UIApplicationShortcutIconTypeCapturePhoto` [@tech-quick-actions pp.1341-1342].

There are two ways an action reaches the app, which is why one handler returning a `Bool` pays off [@tech-quick-actions p.1346]. Both callbacks are on [UIApplicationShortcutItem](uiapplicationshortcutitem.md).

## Implementation

The demo's static action opens all code samples and uses the built-in search icon [@tech-quick-actions pp.1340-1341]:

```xml
<key>UIApplicationShortcutItems</key>
<array>
    <dict>
        <key>UIApplicationShortcutItemIconType</key>
        <string>UIApplicationShortcutIconTypeSearch</string>
        <key>UIApplicationShortcutItemTitle</key>
        <string>View All Code Samples</string>
        <key>UIApplicationShortcutItemType</key>
        <string>ShowAllSamplesQuickActionType</string>
    </dict>
</array>
```

For an SF Symbol, replace the icon key with `UIApplicationShortcutItemIconSymbolName` and give the symbol's name, `rays` in the book, as the string [@tech-quick-actions pp.1342-1343].

The dynamic action (a vendor that builds a `UIApplicationShortcutItem` for each chapter viewed and appends it to `shortcutItems`), the handler and the SwiftUI wiring are on [UIApplicationShortcutItem](uiapplicationshortcutitem.md).

## Pitfalls

- The prose says the built-in icons come from `UIApplicationShortcutItemType`; the key the sample uses to pick one is `UIApplicationShortcutItemIconType`. `UIApplicationShortcutItemType` is the key for the action's own type string. [@tech-quick-actions p.1341; @tech-quick-actions p.1343]
- The book first calls Messages' "New Message" a safe static action because an Apple ID is always signed in, then corrects itself: you can sign out, and Messages then asks you to sign in. Even "always relevant" actions need a state check. [@tech-quick-actions p.1340; @tech-quick-actions p.1353]
- Trimming the recent items yourself, as in `Array(recentlyViewedCodeSamples.prefix(3))`, is unnecessary. [@tech-quick-actions p.1352]
- **Not in the book:** the static samples use only the icon, title and type keys; no `Info.plist` key for a subtitle or for `userInfo` is printed. [@tech-quick-actions pp.1340-1343]
- **Not in the book:** the samples only append dynamic actions. No code removes or replaces an action whose content was deleted or changed, although p.1354 asks you to keep the actions current. [@tech-quick-actions p.1344; @tech-quick-actions p.1354]

## How to test

- Touch and hold the app icon. A static action is there from install; a dynamic one appears as soon as the event that sets it has happened (in the demo, viewing a chapter). [@tech-quick-actions pp.1345-1346; @tech-quick-actions p.1353]
- Compare the menu before and after using the app. Dynamic actions should follow recent activity, as Messages' do after you view a few conversations. [@tech-quick-actions p.1354]
- To debug an action that launches the app, set the scheme's Run action to wait for the executable to be launched, and break in `scene(_:willConnectTo:options:)`. [@tech-quick-actions pp.1354-1355]

The scheme setting is on [Xcode schemes](xcode-schemes.md).

## Since the book

- **Apple docs:** Apple says the system fills the menu with static actions first, then dynamic ones in the order of the `shortcutItems` array, while positions remain up to a system limit. It does not say that the most recent dynamic actions are the ones shown, as the book does. ([Apple: shortcutItems](https://developer.apple.com/documentation/uikit/uiapplication/shortcutitems), checked 2026-12-01)
- **Book gap:** `Info.plist` has keys for a static subtitle (`UIApplicationShortcutItemSubtitle`), custom data (`UIApplicationShortcutItemUserInfo`) and a custom icon file (`UIApplicationShortcutItemIconFile`). Assigning `shortcutItems` registers the new array, which is how you drop stale dynamic actions. Apple's sample rebuilds the whole array in `sceneWillResignActive(_:)`. ([Apple: UIApplicationShortcutItems](https://developer.apple.com/documentation/bundleresources/information-property-list/uiapplicationshortcutitems), [Apple: Add Home Screen quick actions](https://developer.apple.com/documentation/uikit/add-home-screen-quick-actions), checked 2026-12-01)
- **HIG:** Prefer SF Symbols for quick action icons, and don't use an emoji in place of a symbol. ([Apple: Home Screen quick actions](https://developer.apple.com/design/human-interface-guidelines/home-screen-quick-actions), checked 2026-12-01)

## Related

- [UIApplicationShortcutItem](uiapplicationshortcutitem.md): dynamic actions in code, handling at launch and while running, the SwiftUI adaptor
- [Where launches and hand-ins arrive](scene-entry-points.md): the quick action callbacks next to the other entry points
- [Xcode schemes](xcode-schemes.md): "Wait for the executable to be launched" for launch debugging
- [Surface app content across the system](surface-app-content.md): when a quick action fits and when another surface does
- [Info.plist keys](info-plist-keys.md): the Journal's other `Info.plist` keys
