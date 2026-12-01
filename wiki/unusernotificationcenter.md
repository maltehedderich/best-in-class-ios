---
type: api
title: UNUserNotificationCenter and its delegate
summary: "Set the delegate at launch, request authorization, read the payload when a notification is tapped, and implement willPresent: without it, the book says, nothing shows."
aliases: [UNUserNotificationCenter, UNUserNotificationCenterDelegate, requestAuthorization, aps, didReceive, willPresent, providesAppNotificationSettings, openSettingsFor, notification payload, .apns file]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-notifications pp.1225-1229, tech-notifications pp.1235-1239]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UNUserNotificationCenter and its delegate

`UNUserNotificationCenter.current()` is where an app asks for permission and, through its delegate, handles notifications that arrive [@tech-notifications pp.1225-1226]. Scheduling a local notification with it is on [Local notifications and triggers](local-notifications.md). The book has no server, so its remote-push samples cover only the app side [@tech-notifications p.1225]. When and what to send is on [Notifications](notifications.md).

## When to use

- If the app handles any notification → conform to `UNUserNotificationCenterDelegate` and assign it as the delegate at launch. [@tech-notifications p.1225]
- If the app shows alerts, local or remote → call `requestAuthorization(options:)` first. [@tech-notifications pp.1225-1226]
- If a tap should open content → read `userInfo` in `didReceive`. [@tech-notifications pp.1228-1229]
- If the app shows banners → implement `willPresent` and pass the presentation options; the book says it lets the banner show at all, and without it nothing shows once the notification fires. [@tech-notifications pp.1228-1229]
- If the app has its own notification settings → add `.providesAppNotificationSettings` and implement `openSettingsFor`. [@tech-notifications p.1235]
- If you only need to test a payload → use [simctl](simctl.md) or an `.apns` file. [@tech-notifications pp.1237-1238]

## Setup

- UIKit: assign the delegate in `didFinishLaunchingWithOptions`. Call `registerForRemoteNotifications()` there too if you use remote notifications. [@tech-notifications p.1225]
- SwiftUI: use `@UIApplicationDelegateAdaptor(AppDelegate.self) var applicationDelegate` for an app delegate, or an object that conforms to the delegate and does this work at launch. [@tech-notifications p.1225]
- The system alert is the standard one; the result shows in the device settings under Push Notifications. [@tech-notifications pp.1226-1227]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UNUserNotificationCenter.current()` | class method | The center for permission requests and, with `delegate`, handling | [@tech-notifications p.1226] |
| `requestAuthorization(options:)` | method | Shows the permission alert; the trailing closure reports success or an error | [@tech-notifications p.1226] |
| `.alert`, `.sound` | options | The alert itself, which you will likely want on each request, and a sound; the book's sample requests these two | [@tech-notifications p.1226; @tech-notifications p.1227] |
| Badge, Critical Alert, Provisional | permission types | The red badge number; the rare alerts users must see; a non-interrupting alert that goes to Notification Center. Swift spelling not shown | [@tech-notifications p.1227] |
| `.providesAppNotificationSettings` | option | Adds a button in Settings that leads to the app's own notification settings | [@tech-notifications p.1235] |
| `didReceive response:withCompletionHandler:` | delegate method | Runs on a tap; read `response.notification.request.content.userInfo` | [@tech-notifications pp.1228-1229] |
| `willPresent notification:withCompletionHandler:` | delegate method | Lets the banner show at all; the sample passes `[.banner, .badge, .sound]` | [@tech-notifications pp.1228-1229] |
| `openSettingsFor notification:` | delegate method | Show your own settings view | [@tech-notifications p.1235; @tech-notifications p.1237] |
| `aps` | payload key | Apple's format: `alert` (`title`, `subtitle`, `body`), `sound`, `badge` | [@tech-notifications pp.1227-1228] |

## Example

Delegate setup and the permission request; the request lives in a SwiftUI view in the book's sample [@tech-notifications pp.1225-1226] ([full listing](../raw/chapters/tech-notifications.md#p1225)):

```swift
// Adapted from [@tech-notifications pp.1225-1226]
func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    UIApplication.shared.registerForRemoteNotifications()
    UNUserNotificationCenter.current().delegate = self
    return true
}

private func promptNotificationPermissions() {
    let userNotifications = UNUserNotificationCenter.current()
    userNotifications.requestAuthorization(options: [.alert, .sound]) { (success, error) in
        if let e = error {
            result = "No access: \(e.localizedDescription)"
        } else {
            result = "Push Notification access granted."
        }
    }
}
```

The payload the book sends to APNS. Keys inside `aps` follow Apple's format; keys outside it are your own metadata [@tech-notifications pp.1227-1228]:

```json
{
    "aps" : {
       "alert" : {
            "title" : "New chapter available!",
            "subtitle" : "Learn about push notifications.",
            "body" : "The best-in-class book series has been updated."
        },
        "sound" : "default",
        "badge" : 1,
   },
    "chapter" : "push_notifications",
    "releasedAt" : "August 21st"
}
```

Handle the tap, and allow the banner to show [@tech-notifications pp.1228-1229] ([full listing](../raw/chapters/tech-notifications.md#p1228)):

```swift
// Adapted from [@tech-notifications pp.1228-1229]
func userNotificationCenter(_ center: UNUserNotificationCenter,
                            didReceive response: UNNotificationResponse,
                            withCompletionHandler completionHandler: @escaping () -> Void) {
    let userInfo = response.notification.request.content.userInfo
    guard let chapter = userInfo["chapter"] as? String else {
        completionHandler()
        return
    }
    // Show book chapter
    completionHandler()
}

func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification, withCompletionHandler completionHandler: @escaping (UNNotificationPresentationOptions) -> Void) {
    completionHandler( [.banner, .badge, .sound])
}
```

The link from Settings to the app's own settings; the cut lines find the key window of the foreground scene [@tech-notifications pp.1236-1237] ([full listing](../raw/chapters/tech-notifications.md#p1236)):

```swift
// Adapted from [@tech-notifications pp.1236-1237]
func userNotificationCenter(_ center: UNUserNotificationCenter, openSettingsFor notification: UNNotification?) {
    let settingsView = MockPushSettingsView()
    let hostingController = UIHostingController(rootView: settingsView)
    // …
    // Present our custom settings
    keyWindow.rootViewController?.present(hostingController,
                                          animated: true)
}
```

## Gotchas

- Call `completionHandler()` in `didReceive` whether or not you could parse the data; it tells iOS you are done. [@tech-notifications p.1229]
- **Not in the book:** when iOS calls `willPresent`. p.1228 says only that without it nothing shows once the notification fires; it does not say whether that holds while the app is in the foreground, in the background, or both. [@tech-notifications p.1228]
- Usually you need the metadata, not the push body: the keys outside `aps` carry whatever your app needs to act on. [@tech-notifications p.1229]
- The settings link is for settings you build inside your app, not the system's Push Notifications options. [@tech-notifications p.1235]
- The book prints the option with a space after the dot, `. providesAppNotificationSettings`; the name has none. [@tech-notifications p.1235]
- **Not in the book:** the Swift spellings of the badge, critical alert and provisional options; p.1227 lists them by name only. [@tech-notifications p.1227]
- For the `.apns` file, add the key `"Simulator Target Bundle"` with your bundle identifier to the JSON, name the file with the `.apns` extension and drop it on the Simulator. The book prints that key in a `swift` fence, but it is a JSON pair. [@tech-notifications pp.1237-1238]
- **Not in the book:** the body of `didReceive` beyond reading `userInfo`; the sample leaves a "Show book chapter" comment, and the full routing code on pp.1231-1232 uses controllers the book does not show. [@tech-notifications pp.1228-1229]
- **Not in the book:** how to send through APNS, including the server, certificates or tokens; the book has no server. [@tech-notifications p.1225]
- **Not in the book:** the `Info.plist` and capability settings that remote notifications need. [@tech-notifications p.1225]

## Since the book

- **Apple docs:** iOS calls `userNotificationCenter(_:willPresent:withCompletionHandler:)` only for a notification that arrives while the app is in the foreground. A delegate without it gets no presentation then (as if it passed no options); with no delegate at all, the system uses the notification's own options. Outside the foreground the system presents the notification without asking. ([Apple: userNotificationCenter(_:willPresent:withCompletionHandler:)](https://developer.apple.com/documentation/usernotifications/unusernotificationcenterdelegate/usernotificationcenter(_:willpresent:withcompletionhandler:)), checked 2026-12-01)
- **Book gap:** The other `UNAuthorizationOptions` are `.badge`, `.criticalAlert` (critical alerts need an entitlement Apple issues) and `.provisional` (quiet delivery to Notification Center). For remote notifications, enable the Push Notifications capability (the APS Environment entitlement) and push for the App ID, call `registerForRemoteNotifications()` at each launch, and send the token from `application(_:didRegisterForRemoteNotificationsWithDeviceToken:)` to your server; handle `application(_:didFailToRegisterForRemoteNotificationsWithError:)`. ([Apple: UNAuthorizationOptions](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions), [Apple: criticalAlert](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions/criticalalert), [Apple: provisional](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions/provisional), [Apple: Registering your app with APNs](https://developer.apple.com/documentation/usernotifications/registering-your-app-with-apns), checked 2026-12-01)
- **Book gap:** To send real pushes to a device without your own server, the web-based Push Notification Console sends test notifications to a device token, keeps a delivery log, and generates the matching cURL command. ([Apple: Testing notifications using the Push Notification Console](https://developer.apple.com/documentation/usernotifications/testing-notifications-using-the-push-notification-console), checked 2026-12-01)

## Related

- [Notifications](notifications.md): when to ask, what to send, interruption levels
- [Local notifications and triggers](local-notifications.md): scheduling a notification from the device
- [simctl](simctl.md): `simctl push` and the commands for sending a payload to the Simulator
- Checklists that use this page: [Notification checklist](notification-checklist.md)
