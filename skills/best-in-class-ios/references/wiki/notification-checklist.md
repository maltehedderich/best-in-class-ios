---
type: checklist
title: Notification checklist
summary: "Checks for notifications: permission asked in context, taps routed from the payload, the banner allowed in willPresent, correct interruption level, a settings link, payloads tested."
aliases: [notification review, push notification QA, notification audit]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-notifications pp.1222-1239]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Notification checklist

Run this against the code that asks for permission, schedules and handles notifications, and against the payloads your server sends, before a release. The stakes, as the book puts them: iOS makes it trivial to silence an app's notifications, so people turn off the ones that abuse them [@tech-notifications pp.1222-1223].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app on a device or in the Simulator; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### What gets sent

- [ ] No notification advertises a sale or tries to pull people back into the app with a dark pattern. [@tech-notifications p.1222] → [Notifications](notifications.md)
- [ ] Each notification carries timely information or news of something important in the app, the kind people would come to rely on. [@tech-notifications pp.1222-1223] → [Notifications](notifications.md)
- [ ] A notification that only tells the app that data changed is a background notification, not an alert. [@tech-notifications p.1224] → [Notifications](notifications.md)

### Permission

- [ ] The app requests authorization before it shows any alert notification, local or remote. [@tech-notifications p.1224; @tech-notifications pp.1225-1226] → [Notifications](notifications.md) · [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] The request does not fire the moment onboarding starts; the app first says what the user gains. [@tech-notifications p.1233] → [Notifications](notifications.md)
- [ ] **Consider:** The reason follows the author's "Allow notifications so (benefit)" pattern, which the book calls a starting point for copy, not a hard rule. [@tech-notifications p.1233] → [Notifications](notifications.md)
- [ ] **Consider:** The requested options include `.alert`, which the book says you will likely want each time you request permission. [@tech-notifications p.1227] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] If the app has its own notification settings, the request includes `.providesAppNotificationSettings`, and the delegate presents those settings from `userNotificationCenter(_:openSettingsFor:)`. [@tech-notifications pp.1235-1237] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] **Run:** In the Settings app, the app's notification page shows a button that opens the app's own settings. [@tech-notifications pp.1235-1236] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)

### Delegate and handling

- [ ] The `UNUserNotificationCenter` delegate is set at launch: in `didFinishLaunchingWithOptions` in UIKit; in SwiftUI through `@UIApplicationDelegateAdaptor` or an object that does the setup when the app launches. [@tech-notifications p.1225] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] An app that uses remote notifications calls `registerForRemoteNotifications()` at launch. **Not in the book:** the capability and `Info.plist` settings remote notifications need, and the server side of APNS; see [UNUserNotificationCenter and its delegate](unusernotificationcenter.md). [@tech-notifications p.1225] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] Payloads keep Apple's keys (`alert`, `sound`, `badge`) inside `aps`, and the app's own metadata outside it. [@tech-notifications pp.1227-1228] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] `didReceive` reads the app's keys from `userInfo` and opens the content they name; the book's routing sample is on pp.1231-1232. **Not in the book:** the controllers that sample uses; see [Local notifications and triggers](local-notifications.md). [@tech-notifications pp.1228-1229; @tech-notifications pp.1231-1232] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md) · [Local notifications and triggers](local-notifications.md)
- [ ] `didReceive` calls `completionHandler()` on every path, including when the payload can't be parsed. [@tech-notifications p.1229] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] `willPresent` is implemented and passes the presentation options the app wants; the book says without it nothing shows. **Not in the book:** whether that holds in the foreground, the background or both; see [UNUserNotificationCenter and its delegate](unusernotificationcenter.md). [@tech-notifications pp.1228-1229] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)

### Local notifications

- [ ] Each local notification is built from content, a trigger, and a request that holds both and is added to the current notification center. [@tech-notifications pp.1229-1231] → [Local notifications and triggers](local-notifications.md)
- [ ] The trigger fits the need: a time interval for a delay, a calendar trigger for a time or day, a location trigger for arriving at or leaving a place. **Not in the book:** code for the calendar and location triggers; see [Local notifications and triggers](local-notifications.md). [@tech-notifications pp.1232-1233] → [Local notifications and triggers](local-notifications.md)
- [ ] A location trigger has "When In Use" authorization from Core Location. [@tech-notifications p.1233] → [Local notifications and triggers](local-notifications.md)
- [ ] The keys the content puts in `userInfo` are the keys the tap handler reads. [@tech-notifications pp.1230-1231] → [Local notifications and triggers](local-notifications.md)

### Interruption levels and Focus

- [ ] Every local notification gets an interruption level that matches its urgency. **Not in the book:** the Swift spelling of the levels other than `.passive`, and how a server sets the level of a remote notification; see [Notifications](notifications.md). [@tech-notifications p.1234] → [Notifications](notifications.md)
- [ ] A Time Sensitive notification affects the person directly and needs action right away, as a package delivery does. [@tech-notifications p.1234] → [Notifications](notifications.md)
- [ ] Critical is reserved for information that is absolutely critical, such as health and safety or alerts from governmental and public agencies. [@tech-notifications p.1234] → [Notifications](notifications.md)
- [ ] **Run:** With a Focus on, each notification is still delivered, and where it shows up matches its interruption level in the table on [Notifications](notifications.md). [@tech-notifications pp.1234-1235] → [Notifications](notifications.md)

### Testing

- [ ] **Run:** A sample payload sent with `xcrun simctl push booted`, the bundle identifier and the JSON file shows its banner in the Simulator. [@tech-notifications p.1237] → [simctl](simctl.md)
- [ ] **Run:** The same payload with a `Simulator Target Bundle` key, saved with the `.apns` extension and dropped on the Simulator, shows its banner. [@tech-notifications pp.1237-1238] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md) · [simctl](simctl.md)
- [ ] **Run:** Tapping a delivered notification opens the content its metadata names. [@tech-notifications p.1231] → [Local notifications and triggers](local-notifications.md)
- [ ] **Run:** With permission granted, a notification that fires shows its banner, with the options the app passes in `willPresent`. [@tech-notifications pp.1228-1229; @tech-notifications p.1231] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)

## Since the book

- **HIG:** The first item under What gets sent: the HIG does not ban marketing notifications outright. Send them only to people who explicitly opted in through an interface that says what you will send, offer an in-app setting to change that choice, and never send them as Time Sensitive. See [Notifications](notifications.md). ([Apple: Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications), checked 2026-12-01)
- **Apple docs:** The `willPresent` items: iOS calls `userNotificationCenter(_:willPresent:withCompletionHandler:)` only for a notification that arrives while the app is in the foreground. A delegate without it gets no presentation then, as if it passed no options; with no delegate at all, the system uses the notification's own options. See [UNUserNotificationCenter and its delegate](unusernotificationcenter.md). ([Apple: userNotificationCenter(_:willPresent:withCompletionHandler:)](https://developer.apple.com/documentation/usernotifications/unusernotificationcenterdelegate/usernotificationcenter(_:willpresent:withcompletionhandler:)), checked 2026-12-01)

## Related

- [Notifications](notifications.md): what to send, when to ask, interruption levels and Focus
- [UNUserNotificationCenter and its delegate](unusernotificationcenter.md): delegate setup, the permission request, payloads, taps, the banner `willPresent` allows, the settings link
- [Local notifications and triggers](local-notifications.md): content, triggers and requests
- [simctl](simctl.md): sending payloads to the Simulator
- [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md): background notifications that signal changed data
- [Privacy principles and permissions](privacy-principles.md): asking for any permission in context
- [Privacy and security checklist](privacy-and-security-checklist.md): the privacy and security checks
