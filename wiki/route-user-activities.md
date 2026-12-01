---
type: playbook
title: Route every entry point through one function
summary: "State restoration, Handoff, Spotlight, URLs and quick actions all end at the same screens. Validate each input, then navigate through shared routing code at scene connect and continue time."
aliases: [app router, entry point routing, central navigation router]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-state-restoration pp.741-745, ux-state-restoration pp.747-748, ux-handoff pp.919-923, tech-spotlight pp.1328-1329, tech-url-schemes pp.1412-1416, tech-quick-actions pp.1346-1352]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Route every entry point through one function

When this playbook is done, every way into the app (a restored scene, a Handoff, a tap on a Spotlight result, a URL, a Home Screen quick action) checks what it was handed and then opens the screen through the same navigation code. In the book's sample, state restoration, Handoff and the connect-time activity share one function, `openBookChapter(with:)`, and the URL and quick action handlers end in the same call, `pushBookChapter(chapter:with:)` [@ux-handoff p.920; @tech-url-schemes pp.1412-1413; @tech-quick-actions p.1347]. Which callback receives which entry is the lookup table on [Where launches and hand-ins arrive](scene-entry-points.md); this playbook gives the order.

## Before you start

- If the app is UIKit with scenes → every entry arrives in the scene delegate; do every step with its UIKit API. [@ux-handoff pp.919-920; @tech-url-schemes p.1413; @tech-quick-actions pp.1348-1350]
- If the app uses the SwiftUI life cycle → activities arrive in `.onContinueUserActivity` and URLs through the `openURL` modifier; steps 3, 6, 8 and 9 name them. [@ux-handoff p.921; @tech-url-schemes p.1416] Quick actions still go through a scene delegate that an app delegate wires in: do step 10 first, then the quick action parts of steps 6 and 7 in that scene delegate. [@tech-quick-actions pp.1350-1351] The book wrote its SwiftUI samples as if they ran; its sample project is UIKit. [@ux-handoff p.921]
- If the app has several scene types that open in their own windows → step 6 reads the activity from the connection options first. [@ux-state-restoration pp.747-748]
- If the app does not offer an entry (no URL scheme, no quick actions) → skip the steps for it.
- If you still have to choose between a custom URL scheme and Universal Links → settle that on [Choose and build a deep-link strategy](deep-linking.md) first, then come back for steps 4 and 9.

## Steps

1. **Plan the routes early.** Handoff is mostly navigation, sending people from one place in the app to another, and state restoration and push notifications need the same routing. The book asks you to think about routing early and often. [@ux-handoff p.922] See [Handoff](handoff.md).
2. **Carry just enough to route.** Put an identifier or a raw value in `userInfo`, never a whole model: it takes simple types only (numbers, strings, Booleans, arrays, data, dictionaries, sets or a URL), and a model object crashes the app. [@ux-state-restoration p.748] Send only what it takes to reach the right place; Messages hands off the thread, not the message being written. [@ux-handoff p.923] Consider a version number in `userInfo`, so an activity that lands on an older or newer build causes no crash or odd behavior. [@ux-handoff pp.922-923] **Not in the book:** the code that reads the version and branches on it; see [NSUserActivity](nsuseractivity.md). [@ux-handoff p.923] See [State restoration](state-restoration.md).
3. **Write one function that checks an activity and routes it.** It confirms `activityType`, unwraps `userInfo`, builds the model values from it, and returns early when the root view controller is not the one it expects; only then does it navigate. UIKit keeps it in the scene delegate (the book's `openBookChapter(with:)`). [@ux-handoff p.920] The samples disagree on that root: the connect code installs a navigation controller around `GlossaryViewController` [@tech-quick-actions p.1348], `openBookChapter(with:)` casts the root to `GlossaryViewController` itself [@ux-handoff p.920], and the URL and quick action handlers cast it to `CustomNavController` and take its first child [@tech-url-schemes p.1412; @tech-quick-actions p.1347]. As printed, the activity function's guard probably fails in that hierarchy (not run). In SwiftUI the same guard sits in the `.onContinueUserActivity` closure. [@ux-state-restoration p.745] **Not in the book:** the SwiftUI navigation itself; the book's closure only prints the chapter and framework it found. See [State restoration in SwiftUI](state-restoration-swiftui.md). [@ux-state-restoration p.745] See [Handoff](handoff.md).
4. **Write a URL handler that validates before it navigates.** Assume anyone can call your scheme, including URLs you never documented: reject malformed URLs, validate every parameter, and make sure no URL can do damage or reach user data. Don't offer a scheme that deletes an account. [@tech-url-schemes p.1414] The book's UIKit helper reads the URL's query items, builds a model from the `chapter` value, navigates and returns `true`, and returns `false` for anything else. [@tech-url-schemes pp.1412-1413] The SwiftUI version maps the query items to a destination in a `handle(_:)` function, or gets `nil`. [@tech-url-schemes p.1416] See [Handling incoming URLs](url-scheme-handling.md) and [Custom URL schemes](custom-url-schemes.md).
5. **Write one quick action handler that reports success.** Check the item's `type` against constants, perform the action, and return a `Bool` for whether you could. The same handler serves the launch and the running case. [@tech-quick-actions pp.1346-1347; @tech-quick-actions p.1350] See [UIApplicationShortcutItem](uiapplicationshortcutitem.md).
6. **At connect time, build the UI, then route what launched the scene.** In `scene(_:willConnectTo:options:)` the book first sets up the window and root controller, then passes `session.stateRestorationActivity` to the step 3 function, then keeps `connectionOptions.shortcutItem` for later. [@tech-quick-actions p.1348; @ux-handoff p.920] With several scene types → take `connectionOptions.userActivities.first` and fall back to `session.stateRestorationActivity`. [@ux-state-restoration pp.747-748] Restoration only has an activity to give if the scene delegate returns `scene.userActivity` from `stateRestorationActivity(for:)`. [@ux-state-restoration p.741] SwiftUI puts `.onContinueUserActivity` on the view inside the `WindowGroup`. [@ux-state-restoration pp.744-745] **Not in the book:** whether a URL or a Handoff that launches the app reaches the callbacks of steps 8 and 9 or the connection options; the book reads only the restored activity, a new scene's activity and the quick action here; see [Where launches and hand-ins arrive](scene-entry-points.md). [@ux-state-restoration pp.747-748; @tech-quick-actions p.1348] See [State restoration in UIKit](state-restoration-uikit.md) and [State restoration in SwiftUI](state-restoration-swiftui.md).
7. **When the scene becomes active, run what you kept.** In `sceneDidBecomeActive(_:)` the book's UIKit sample makes the scene's activity current with `becomeCurrent()`, then runs the stored quick action through the step 5 handler and ignores its result. [@ux-state-restoration p.741; @tech-quick-actions p.1349] The SwiftUI setup's scene delegate runs the stored action there too. [@tech-quick-actions p.1351] **Not in the book:** which entry wins when one launch carries several, such as a restored activity and a quick action; see [Where launches and hand-ins arrive](scene-entry-points.md). [@tech-quick-actions p.1348] See [UIApplicationShortcutItem](uiapplicationshortcutitem.md).
8. **Route Handoff and Spotlight taps when an activity continues.** Both arrive in `scene(_:continue:)`. Check first for `CSSearchableItemActionType`, the type of an activity that comes from a Core Spotlight result, and pass every other activity to the step 3 function. [@tech-spotlight pp.1328-1329] The callbacks for a Handoff that is about to arrive or that failed are optional. [@ux-handoff p.919] SwiftUI uses `.onContinueUserActivity(CSSearchableItemActionType)` near the root view [@tech-spotlight p.1329], and `.onContinueUserActivity` with your own activity type for Handoff [@ux-handoff p.921]. **Not in the book:** how to read the Spotlight item's identifier from the activity; the sample only prints the activity. See [Core Spotlight indexing](cssearchableindex.md). [@tech-spotlight p.1329] See [Handoff](handoff.md) and [Spotlight search](spotlight.md).
9. **Route URLs that open the app.** UIKit: `scene(_:openURLContexts:)` takes the first context and gives the step 4 handler the first try; when it returns `false`, the delegate tries the next kind of payload, an AirDrop file in the book. [@tech-url-schemes p.1413] SwiftUI calls `handle(_:)` from the `openURL` modifier at the `App` level. [@tech-url-schemes p.1416] **Not in the book:** the modifier's call site; see [Handling incoming URLs](url-scheme-handling.md). [@tech-url-schemes p.1416]
10. **Route quick actions in a running app, and in SwiftUI.** A running app gets the item in `windowScene(_:performActionFor:completionHandler:)`; pass the step 5 handler's result to `completionHandler`. [@tech-quick-actions pp.1349-1350] SwiftUI has no route of its own: an app delegate, attached with `@UIApplicationDelegateAdaptor`, sets a scene delegate class that handles the actions with the same callbacks. [@tech-quick-actions pp.1350-1352] That sample passes `true` to `completionHandler` whatever happened, unlike the UIKit sample; the prose asks for `true` or `false` by whether the action was handled. [@tech-quick-actions pp.1349-1351] **Not in the book:** how that scene delegate hands the action to the SwiftUI views; its handler body is a comment. [@tech-quick-actions pp.1351-1352] See [UIApplicationShortcutItem](uiapplicationshortcutitem.md).

## Done when

- Open an item, leave the app and run it again: it reopens on that item. [@ux-state-restoration p.742] How to relaunch without losing the state is on [State restoration](state-restoration.md#how-to-test).
- A Handoff from another device goes through the same function as restored state, and a tap on a Core Spotlight result reaches its own branch in `scene(_:continue:)`. [@ux-handoff p.920; @tech-spotlight pp.1328-1329]
- A URL with a missing or unknown parameter opens nothing, and the handler reports that it did not handle it. [@tech-url-schemes pp.1412-1413]
- A quick action works from a cold launch and in a running app, and `completionHandler` gets the handler's result. [@tech-quick-actions pp.1348-1350]
- No activity carries more than identifiers and a version number. [@ux-handoff pp.922-923]

## Related

- [Where launches and hand-ins arrive](scene-entry-points.md): every entry point and the UIKit and SwiftUI callback that receives it
- [NSUserActivity](nsuseractivity.md): the activity behind restoration, Handoff and Spotlight, its Info.plist types and payload rules
- [State restoration](state-restoration.md): what a restored activity should hold, and how to test it
- [State restoration in UIKit](state-restoration-uikit.md): the scene delegate walkthrough
- [State restoration in SwiftUI](state-restoration-swiftui.md): the activity modifiers and `@SceneStorage`
- [Handoff](handoff.md): the receiving side of Handoff and the book's routing function
- [Spotlight search](spotlight.md): when Spotlight hands the app an activity
- [Core Spotlight indexing](cssearchableindex.md): the `CSSearchableItemActionType` branch in code
- [Handling incoming URLs](url-scheme-handling.md): parsing and validating URLs in both frameworks
- [Custom URL schemes](custom-url-schemes.md): registering a scheme and the security rules for it
- [UIApplicationShortcutItem](uiapplicationshortcutitem.md): quick action handling at launch, while running and in SwiftUI
- [Choose and build a deep-link strategy](deep-linking.md): a custom scheme or Universal Links, and checking every URL before you navigate
- [Surface app content across the system](surface-app-content.md): which entry points to offer in the first place (Spotlight, App Shortcuts, widgets, quick actions)
