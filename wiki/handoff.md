---
type: topic
title: Handoff
summary: "Publish a user activity for the main flow and rebuild that flow on the receiving device; you may be able to reuse your state restoration routing code."
aliases: [continue on another device, hand off, Continuity, Handoff prerequisites, stopAccessingSecurityScopedResource, security-scoped file URL]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-handoff pp.913-924, ux-state-restoration p.742]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Handoff

Handoff lets a person start something on one Apple device and pick it up on another: a Messages conversation on the iPhone shows up as a prompt on the nearby iPad or Mac [@ux-handoff pp.913-914]. The system draws the prompt and runs the interaction; the app describes what the user is doing with an `NSUserActivity` and rebuilds that flow when the activity arrives [@ux-handoff p.914; @ux-handoff pp.916-917]. The book calls it a feature with few design choices, one that apps are always better off supporting [@ux-handoff p.914].

## Rules

- Support Handoff. There is little to design, the system handles the interaction, and the book says every app gains from it. [@ux-handoff pp.914-915]
- Represent each main flow with an `NSUserActivity`, and list its type in Info.plist under `NSUserActivityTypes` as a reverse-DNS string (`com.yourDomain.appName.activity`). [@ux-handoff pp.916-917]
- The book's sample reuses the activity type and helper it built for [state restoration](state-restoration.md); you can do the same when they describe the same flow. [@ux-handoff p.917]
- In UIKit, update the window scene's `userActivity` each time the user picks a new item. That alone makes the Handoff prompt appear on the user's other devices. [@ux-handoff pp.917-918]
- Send identifiers, or the minimum needed to resume, never whole data models. An activity carries at most 3 KB before you need other APIs. Messages hands off the thread, not the message being written. [@ux-handoff p.916; @ux-handoff p.923]
- On the receiving side, act in the scene delegate's `scene(_:continue:)`. The two callbacks for "about to continue" and "failed to continue" are optional. [@ux-handoff pp.919-920]
- You might be able to reuse your state restoration routing for Handoff. The book's sample does: one function checks `activityType`, unwraps `userInfo` and navigates, and runs for Handoff and when a scene connects with an activity to resume. [@ux-handoff p.920]
- Plan routing and navigation early; push notifications and state restoration need it as well as Handoff. [@ux-handoff p.922]
- If the app uses the SwiftUI lifecycle → advertise with `.userActivity` and handle with `.onContinueUserActivity`. [@ux-handoff p.921]
- Consider a version number in the payload, so an activity that reaches an older or newer build of the app can be handled without crashes or odd behavior. Code: [NSUserActivity](nsuseractivity.md). [@ux-handoff pp.922-923]
- Support only the activities that fit each platform; a mature Mac app may support more than its iPhone or iPad version. On watchOS an app can only send activities, never receive them. [@ux-handoff p.922]
- If the activity carries a file URL → call `startAccessingSecurityScopedResource()` and go ahead only when it returns `true`. Balance it with `stopAccessingSecurityScopedResource()` when you are done. [@ux-handoff p.923]

## How it works

Every app and device in the exchange has to meet these conditions [@ux-handoff p.915]:

| Prerequisite | Whose job |
|---|---|
| The same developer Team ID on every participating app (App Store builds, or the same signing credentials) | Developer |
| The same Apple ID signed in on every device | User |
| Bluetooth and Wi-Fi turned on | User |

The flow, end to end [@ux-handoff pp.916-917]:

1. Someone starts a main flow in the app.
2. The app creates an `NSUserActivity` for it, of a type listed in `NSUserActivityTypes`.
3. The other device offers the prompt: a banner at the bottom of the iOS app switcher, or a badged app icon in the macOS Dock [@ux-handoff p.914; @ux-handoff p.919].
4. When the user taps it, the app on that device rebuilds the flow from the activity.

The scene delegate callbacks on the receiving device [@ux-handoff pp.919-920]:

| Callback | When | Required |
|---|---|---|
| `scene(_:willContinueUserActivityWithType:)` | The Handoff is about to arrive; update any state | No |
| `scene(_:didFailToContinueUserActivityWithType:error:)` | The Handoff failed | No |
| `scene(_:continue:)` | The activity arrived; route from it | Yes, this is where you act |

User activities also drive Spotlight, Siri Shortcuts, Universal Links, state restoration, Quick Notes and scene targeting, so one well-built activity serves several features [@ux-handoff p.916; @ux-handoff p.924].

## Implementation

### SwiftUI

One view that both advertises an activity and handles it; the book notes that it does nothing in the UIKit sample app [@ux-handoff p.921] ([full listing](../raw/chapters/ux-handoff.md#p921)):

```swift
// Adapted from [@ux-handoff p.921]
@State private var text: String = "This View advertises a NSUserActivity for us."
private let mockActivityID: String = "com.test.example.activity"
private let payloadID: String = "SomeID"

Text("This View advertises a NSUserActivity for us.")
    .userActivity(mockActivityID) { activity in
        activity.addUserInfoEntries(from: [payloadID: UUID().uuidString])
    }
    .onContinueUserActivity(mockActivityID) { activity in
        guard let identifier = activity.userInfo?[payloadID] as? String else {
            return
        }
        text += "\nFound \(identifier) from user activity."
    }
```

### UIKit

The sending side reuses the state restoration helper: the row selection handler calls `setSceneUserActivityFor(bookChapter:interface:)` [@ux-handoff pp.917-918]. The receiving scene delegate hands the activity to the shared routing function [@ux-handoff pp.919-920] ([full listing](../raw/chapters/ux-handoff.md#p920)):

```swift
// Adapted from [@ux-handoff pp.919-920]
func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
    openBookChapter(with: userActivity)
}

private func openBookChapter(with activity:NSUserActivity) {
    if let userInfo: [AnyHashable:Any] = activity.userInfo,
       activity.activityType == BookChapterActivityPListString,
       let chapter = BookChapter(rawValue: userInfo[MainActivityKeys.SelectedChapter.rawValue] as? String ?? ""),
       let interfaceChoice = InterfaceFramework(rawValue: userInfo[MainActivityKeys.SelectedInterface.rawValue] as? Int ?? 0) {
        guard let rootController = window?.rootViewController as? GlossaryViewController else {
            return
        }
        rootController.pushBookChapter(chapter: chapter, with: interfaceChoice)
    }
}
```

## Pitfalls

- If Handoff does not appear after you implemented the APIs → check the prerequisites first: Team ID, Apple ID, Bluetooth and Wi-Fi. [@ux-handoff p.915]
- If a file URL from an activity can't be opened → look for the missing `startAccessingSecurityScopedResource()` call; Xcode's log or the file manager's `Error` shows it. [@ux-handoff p.923]
- The prose calls the routing function `openBookChapter(activity:)`; the listing declares `openBookChapter(with:)`. [@ux-handoff p.920]
- `openBookChapter(with:)` returns early unless the window's root view controller is a `GlossaryViewController` [@ux-handoff p.920]. The state restoration chapter's connect code, which p.920 says shares this logic, makes the root a `UINavigationController` that holds the `GlossaryViewController` [@ux-state-restoration p.742]. With that root, the guard would probably return before routing; the book does not reconcile the two, and nobody has compiled them.
- **Not in the book:** the UIKit samples rely on the sample project's `BookChapter`, `InterfaceFramework`, `GlossaryViewController` and `pushBookChapter(chapter:with:)`, which the chapter does not print. [@ux-handoff pp.917-920]
- **Not in the book:** p.914 says Handoff can also send users to the app's website or web app, and this chapter shows no setup for it. The website chapter only says the site association file and associated domains can aid it, with no Handoff steps; see [Universal Links and the site association file](universal-links.md). [@ux-handoff p.914]

## How to test

- With the prerequisites met, keep the app in the foreground on one device, on a screen that set an activity. On the other device, look for the prompt: a banner at the bottom of the app switcher on iOS, a badged app icon in the Dock on macOS. [@ux-handoff p.914; @ux-handoff pp.918-919]
- Tap the prompt: the app should open at the same item. [@ux-handoff p.917]

## Since the book

- **Book gap:** To continue on the web when the other device lacks the app, set the activity's `webpageURL` (an `http` or `https` URL); the system then loads that page in a browser. ([Apple: webpageURL](https://developer.apple.com/documentation/foundation/nsuseractivity/webpageurl), checked 2026-12-01)
- **Book gap:** Handoff is on by default in Settings; the sending device must be unlocked, near the other device and showing the task. On iPad the prompt is the app's Handoff icon in the Dock, while on iPhone it is the banner at the bottom of the App Switcher; on a Mac it is also at the start of the Command-Tab switcher. ([Apple: Use Handoff to continue tasks on your other Apple devices](https://support.apple.com/en-us/102426), checked 2026-12-01)

## Related

- [NSUserActivity](nsuseractivity.md): the activity object, its Info.plist types, payload limits and versioning
- [State restoration](state-restoration.md): the same activity and routing code, used at the next launch
- [Where launches and hand-ins arrive](scene-entry-points.md): `scene(_:continue:)` next to every other way into a scene
- [Route every entry point through one function](route-user-activities.md): the routing function shared by Handoff, restoration and links
- [Universal Links and the site association file](universal-links.md): opening the app from your website's links
- [Spotlight search](spotlight.md): what to index with Core Spotlight and what with user activities
- Playbooks that use this page: [Surface app content across the system](surface-app-content.md)
