---
type: checklist
title: Notification checklist
summary: "Checks for notifications: permission asked in context, taps routed from the payload, foreground behavior chosen, correct interruption level, a settings link, payloads tested."
aliases: [notification review, push notification QA, notification audit]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-notifications pp.1222-1239]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Notification checklist

Run this against the code that asks for permission, schedules and handles notifications, and against the payloads your server sends, before a release. The stakes, as the book puts them: iOS makes it trivial to silence an app's notifications, so people turn off the ones that abuse them [@tech-notifications pp.1222-1223].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app on a device or in the Simulator; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation.

## Checks

### What gets sent

- [ ] No notification advertises a sale or tries to pull people back into the app with a dark pattern. [@tech-notifications p.1222] → [Notifications](notifications.md)
- [ ] Each notification carries timely information or news of something important in the app, the kind people would come to rely on. [@tech-notifications pp.1222-1223] → [Notifications](notifications.md)
- [ ] A notification that only tells the app that data changed is a background notification, not an alert. [@tech-notifications p.1224] → [Notifications](notifications.md)

### Permission

- [ ] The app requests authorization before it shows any alert notification, local or remote. [@tech-notifications p.1224; @tech-notifications pp.1225-1226] → [Notifications](notifications.md) · [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] The request does not fire the moment onboarding starts; the app first says what the user gains, in the book's pattern "Allow notifications so (benefit)". [@tech-notifications p.1233] → [Notifications](notifications.md)
- [ ] The requested options include `.alert`, which the book expects you to want on every request. [@tech-notifications p.1227] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] If the app has its own notification settings, the request includes `.providesAppNotificationSettings`, and the delegate presents those settings from `userNotificationCenter(_:openSettingsFor:)`. [@tech-notifications pp.1235-1237] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] **Run:** In the Settings app, the app's notification page shows a button that opens the app's own settings. [@tech-notifications pp.1235-1236] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)

### Delegate and handling

- [ ] The `UNUserNotificationCenter` delegate is set at launch: in `didFinishLaunchingWithOptions` in UIKit; in SwiftUI through `@UIApplicationDelegateAdaptor` or an object that does the setup when the app launches. [@tech-notifications p.1225] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] An app that uses remote notifications calls `registerForRemoteNotifications()` at launch. **Not in the book:** the capability and `Info.plist` settings remote notifications need, and the server side of APNS; see [UNUserNotificationCenter and its delegate](unusernotificationcenter.md). [@tech-notifications p.1225] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] Payloads keep Apple's keys (`alert`, `sound`, `badge`) inside `aps`, and the app's own metadata outside it. [@tech-notifications pp.1227-1228] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] `didReceive` reads the app's keys from `userInfo` and opens the content they name. **Not in the book:** the routing past reading `userInfo`; see [UNUserNotificationCenter and its delegate](unusernotificationcenter.md). [@tech-notifications pp.1228-1229] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] `didReceive` calls `completionHandler()` on every path, including when the payload can't be parsed. [@tech-notifications p.1229] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)
- [ ] `willPresent` is implemented and passes the presentation options the app wants while it is in the foreground; without it, no banner shows. [@tech-notifications pp.1228-1229] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)

### Local notifications

- [ ] Each local notification is built from content, a trigger, and a request that holds both and is added to the current notification center. [@tech-notifications pp.1229-1231] → [Local notifications and triggers](local-notifications.md)
- [ ] The trigger fits the need: a time interval for a delay, a calendar trigger for a time or day, a location trigger for arriving at or leaving a place. **Not in the book:** code for the calendar and location triggers; see [Local notifications and triggers](local-notifications.md). [@tech-notifications pp.1232-1233] → [Local notifications and triggers](local-notifications.md)
- [ ] A location trigger has "When In Use" authorization from Core Location. [@tech-notifications p.1233] → [Local notifications and triggers](local-notifications.md)
- [ ] The keys the content puts in `userInfo` are the keys the tap handler reads. [@tech-notifications pp.1230-1231] → [Local notifications and triggers](local-notifications.md)

### Interruption levels and Focus

- [ ] Every local notification gets an interruption level that matches its urgency. **Not in the book:** the Swift spelling of the levels other than `.passive`, and how a server sets the level of a remote notification; see [Notifications](notifications.md). [@tech-notifications p.1234] → [Notifications](notifications.md)
- [ ] A Time Sensitive notification affects the person directly and needs action right away, as a package delivery does. [@tech-notifications p.1234] → [Notifications](notifications.md)
- [ ] Critical is used only for health and safety information. [@tech-notifications p.1234] → [Notifications](notifications.md)
- [ ] **Run:** With a Focus on, each notification is still delivered, and where it shows up matches its interruption level in the table on [Notifications](notifications.md). [@tech-notifications pp.1234-1235] → [Notifications](notifications.md)

### Testing

- [ ] **Run:** A sample payload sent with `xcrun simctl push booted`, the bundle identifier and the JSON file shows its banner in the Simulator. [@tech-notifications p.1237] → [simctl](simctl.md)
- [ ] **Run:** The same payload with a `Simulator Target Bundle` key, saved with the `.apns` extension and dropped on the Simulator, shows its banner. [@tech-notifications pp.1237-1238] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md) · [simctl](simctl.md)
- [ ] **Run:** Tapping a delivered notification opens the content its metadata names. [@tech-notifications p.1231] → [Local notifications and triggers](local-notifications.md)
- [ ] **Run:** With the app in the foreground, an arriving notification shows the banner, badge and sound the app chose in `willPresent`. [@tech-notifications pp.1228-1229] → [UNUserNotificationCenter and its delegate](unusernotificationcenter.md)

## Related

- [Notifications](notifications.md): what to send, when to ask, interruption levels and Focus
- [UNUserNotificationCenter and its delegate](unusernotificationcenter.md): delegate setup, the permission request, payloads, taps, foreground banners, the settings link
- [Local notifications and triggers](local-notifications.md): content, triggers and requests
- [simctl](simctl.md): sending payloads to the Simulator
- [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md): background notifications that signal changed data
- [Privacy principles and permissions](privacy-principles.md): asking for any permission in context
- [Privacy and security checklist](privacy-and-security-checklist.md): the privacy and security checks
