---
type: playbook
title: Surface app content across the system
summary: "Match each kind of content to a surface: Spotlight for things to find, App Shortcuts for actions, widgets for glanceable state, quick actions for frequent tasks."
aliases: [system integration, make app content discoverable, app content outside the app]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-spotlight pp.1325-1333, tech-siri-shortcuts pp.1291-1298, tech-widgetkit pp.1378-1382, tech-quick-actions pp.1338-1340, ux-handoff pp.913-916, tech-heart pp.1014-1016, tech-notifications p.1222]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Surface app content across the system

When this playbook is done, people meet the app's content and actions without opening it: in Spotlight, Siri and the Shortcuts app, on the Home Screen as widgets and quick actions, and on their other devices through Handoff. The book counts system frameworks like these among the reasons people come to iOS and stay; its example is WidgetKit, which carried the widget app Widgetsmith to the top of the download charts [@tech-heart pp.1014-1016].

## Before you start

Pick the surface by what the content is. One piece of content can use several surfaces; most of them reach the app through a user activity or an intent, and step 9 handles the activities in one place.

- If people should find the content by searching (a document, a chapter) → Spotlight: steps 1 to 3. The same indexing can also surface it in Safari search results, Siri, Handoff and Reminders. [@tech-spotlight p.1325]
- If it is a small, contained task that people run quickly or chain into automations → an App Shortcut: steps 4 and 5. Shortcuts are available from Siri's suggestions, the Shortcuts app, Spotlight and widgets as soon as the app is installed. [@tech-siri-shortcuts pp.1291-1292]
- If that task fits a SiriKit domain (media, messaging, payments, car commands, lists and notes, workouts, VoIP calls) → use SiriKit's predefined intents instead of steps 4 and 5; for some of them it is the only way. **Not in the book:** any SiriKit code; see [App Shortcuts](app-shortcuts.md). [@tech-siri-shortcuts p.1293]
- If it is timely information people glance at and act on, such as the weather → a widget: step 6. [@tech-widgetkit p.1381]
- If it is a meaningful task people start from the app icon, either always relevant (Messages' "New Message") or tied to what they just did (recent threads) → a quick action: step 7. [@tech-quick-actions pp.1338-1339]
- If people start a flow on one device and should finish it on another → Handoff: step 8. [@ux-handoff pp.913-914]
- **Not in the book:** Live Activities. The WidgetKit chapter lists them among the places widgets now appear, but no chapter teaches them. [@tech-widgetkit p.1379]
- If it is time-sensitive information, or an important event in the app that people should hear about while away from it → a notification, which no step here covers; never one for promotional sales or to pull people back in. See [Notifications](notifications.md). [@tech-notifications p.1222]

## Steps

1. **Index content with Core Spotlight.** For content that should be searchable whether or not the user has opened it, describe it in a `CSSearchableItemAttributeSet`, wrap that in a `CSSearchableItem` with a unique identifier and a domain identifier, and add it to `CSSearchableIndex.default()`. Set `displayName`, or the item may not show up at all. [@tech-spotlight pp.1327-1328; @tech-spotlight p.1331] See [Core Spotlight indexing](cssearchableindex.md) and [Spotlight search](spotlight.md).
2. **Make viewed screens searchable with a user activity.** When the user views content they may want to go back to, create an `NSUserActivity` with `isEligibleForSearch` set and the same kind of attribute set. Make it current: UIKit assigns it to the view controller's `userActivity`; where there is no view controller, as in SwiftUI, call `becomeCurrent()`. [@tech-spotlight pp.1329-1330] Link the two entries by setting the attribute set's `relatedUniqueIdentifier` to the item's identifier; with both in place the system boosts the content's search weight. [@tech-spotlight pp.1331-1332] See [Spotlight search](spotlight.md) and [NSUserActivity](nsuseractivity.md). **Not in the book:** a SwiftUI view that calls `becomeCurrent()`; see [Spotlight search](spotlight.md).
3. **Open the content when a result is tapped.** A tap on a Core Spotlight result reaches the app as a user activity of type `CSSearchableItemActionType`. UIKit handles it in the scene delegate's `scene(_:continue:)`; SwiftUI uses `.onContinueUserActivity(CSSearchableItemActionType)` near the root view. [@tech-spotlight pp.1328-1329] See [Core Spotlight indexing](cssearchableindex.md). **Not in the book:** how to read the item's identifier from the activity; see [Core Spotlight indexing](cssearchableindex.md).
4. **Write each action as an App Intent.** The book builds shortcuts with the App Intents framework, not SiriKit. A struct that adopts `AppIntent` gives a title and a description, declares its inputs with `@Parameter`, and does the work in `perform()`. [@tech-siri-shortcuts p.1292; @tech-siri-shortcuts pp.1293-1295] See [AppIntent](appintent.md) and [App Shortcuts](app-shortcuts.md).
5. **List the intents in one AppShortcutsProvider.** One struct adopts `AppShortcutsProvider` and returns an `AppShortcut` per intent, with its phrases, a short title and an SF Symbol; the book's phrase names the app through `.applicationName`. The system finds the struct without you creating it, and offers the shortcuts in Spotlight, the Shortcuts app, Siri and many other places. [@tech-siri-shortcuts pp.1295-1298] See [AppShortcutsProvider](appshortcutsprovider.md). How many to offer, and in which order, is on [App Shortcuts](app-shortcuts.md).
6. **Put timely information in a widget.** A widget lives in its own WidgetKit extension, is built with SwiftUI only, and updates from a timeline that spends from a budget the system controls; ask for the fewest updates that keep it useful. [@tech-widgetkit pp.1381-1382] Widgets can also run the actions from step 4. [@tech-siri-shortcuts p.1292] See [Widgets](widgets.md) and [App Shortcuts](app-shortcuts.md); the full route is [Add a widget](add-a-widget.md).
7. **Offer quick actions on the app icon.** Each action is a `UIApplicationShortcutItem`: a title, a subtitle, an icon, a type string you define, and a `userInfo` dictionary. Put always-relevant actions in `Info.plist` as static actions, and create the ones that follow from what the user did at runtime; plan for four at most, both kinds together. [@tech-quick-actions pp.1339-1340] See [Home Screen quick actions](quick-actions.md). Receiving them, in UIKit and in SwiftUI, is on [UIApplicationShortcutItem](uiapplicationshortcutitem.md).
8. **Publish a user activity for Handoff.** Represent each main flow with an `NSUserActivity` whose type is listed in `Info.plist` under `NSUserActivityTypes`. Carry identifiers or the least data needed to resume, never whole data graphs: past 3 KB an activity needs other APIs. [@ux-handoff p.916] Handoff needs the same developer Team ID on every app, and the same Apple ID with Bluetooth and Wi-Fi on every device. [@ux-handoff p.915] See [Handoff](handoff.md).
9. **Handle every arrival in one place.** A Spotlight tap is handled the way Handoff and other user activities are: the book's scene delegate opens the Spotlight result itself and passes every other activity to `openBookChapter(with:)`. [@tech-spotlight p.1329] User activities power Spotlight search, Siri Shortcuts, Universal Links, state restoration, Quick Notes and scene targeting as well as Handoff. [@ux-handoff p.916] See [Where launches and hand-ins arrive](scene-entry-points.md) and [Handoff](handoff.md); building the shared router is [Route every entry point through one function](route-user-activities.md).

## Done when

- A Spotlight search for an indexed item shows it, and tapping the result opens that item in the app. [@tech-spotlight pp.1327-1329]
- Typing a shortcut's phrase or the app's name into Spotlight shows its App Shortcuts. [@tech-siri-shortcuts p.1297]
- Touching and holding the app icon shows the quick actions above the system's own rows. [@tech-quick-actions p.1338]
- With the prerequisites met, the other device offers the Handoff prompt while the flow is open. [@ux-handoff pp.914-915]
- Any widget passes the [Widget checklist](widget-checklist.md).

## Related

- [Spotlight search](spotlight.md): Core Spotlight against user activities, and linking the two
- [Core Spotlight indexing](cssearchableindex.md): items, attribute sets, updating the index, opening a tapped result
- [NSUserActivity](nsuseractivity.md): the activity behind Spotlight, Handoff and state restoration
- [App Shortcuts](app-shortcuts.md): which actions to offer, how many, in which order, and how to advertise them
- [AppIntent](appintent.md): writing an intent, its parameters and return types
- [AppShortcutsProvider](appshortcutsprovider.md): phrases, short titles and symbols
- [Widgets](widgets.md): glanceable content on the Home Screen, Lock Screen and StandBy
- [Add a widget](add-a-widget.md): the steps from an empty extension to a shipped widget
- [Home Screen quick actions](quick-actions.md): static and dynamic actions on the app icon
- [Handoff](handoff.md): continuing a flow on another device
- [Notifications](notifications.md): reaching people while they are away from the app
- [Where launches and hand-ins arrive](scene-entry-points.md): every callback a surface reaches the app through
- [Route every entry point through one function](route-user-activities.md): one router behind all of them
