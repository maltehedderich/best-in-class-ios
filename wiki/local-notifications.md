---
type: api
title: Local notifications and triggers
summary: "Build content, pick a time-interval, calendar or location trigger, wrap both in a request and add it to the notification center."
aliases: [UNMutableNotificationContent, UNNotificationRequest, UNTimeIntervalNotificationTrigger, UNCalendarNotificationTrigger, UNLocationNotificationTrigger, local push, notification trigger]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-notifications pp.1229-1233]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Local notifications and triggers

A local notification is scheduled on the device with three parts: content, a trigger that says when it fires, and a request that holds both and goes to the current `UNUserNotificationCenter` [@tech-notifications pp.1229-1230]. It uses the same alert payload and handling as a remote push [@tech-notifications p.1229]. The delegate and permission request are on [UNUserNotificationCenter and its delegate](unusernotificationcenter.md).

## When to use

- If the notification comes from the device, not a server → schedule it locally. [@tech-notifications p.1229]
- If it should fire after a set delay → `UNTimeIntervalNotificationTrigger`. [@tech-notifications p.1233]
- If it should fire at a specific time or day → `UNCalendarNotificationTrigger`, given a `Date` structure. [@tech-notifications p.1233]
- If it should fire when the user arrives at or leaves a place → `UNLocationNotificationTrigger` with a region. [@tech-notifications p.1233]

## Setup

- The user must have granted notification permission, or no banner shows. [@tech-notifications p.1231]
- A location trigger needs "When In Use" authorization from Core Location. [@tech-notifications p.1233]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UNMutableNotificationContent` | class | The content: `title`, `body`, `userInfo`, `categoryIdentifier` and `sound` | [@tech-notifications p.1230] |
| `UNNotificationTrigger` | type | The book introduces the three triggers below as the ways to use it | [@tech-notifications p.1232] |
| `UNTimeIntervalNotificationTrigger(timeInterval:repeats:)` | initializer | Fires after a set amount of time | [@tech-notifications p.1230; @tech-notifications p.1233] |
| `UNCalendarNotificationTrigger` | class | Fires at a time or day given as `Date` structures | [@tech-notifications p.1233] |
| `UNLocationNotificationTrigger` | class | A geofence: it takes a `CLRegion` and fires on entering or leaving it | [@tech-notifications p.1233] |
| `UNNotificationRequest(identifier:content:trigger:)` | initializer | Bundles content and trigger under an identifier | [@tech-notifications p.1230] |
| `add(_:)` | method of the center | Schedules the request; the trailing closure reports an error | [@tech-notifications p.1231] |
| `removeAllPendingNotificationRequests()` | method of the center | Clears scheduled requests; the sample calls it before `add` | [@tech-notifications p.1231] |

## Example

The book's sample builds the content, a two-second trigger and the request, then schedules it [@tech-notifications pp.1230-1231] ([full listing](../raw/chapters/tech-notifications.md#p1230)):

```swift
// Adapted from [@tech-notifications pp.1230-1231]
private func sendLocalPush() {
    let localPushContents = UNMutableNotificationContent()
    localPushContents.title = "The Accessibility Chapter"
    localPushContents.body = "Learn about AX Notifications"
    localPushContents.userInfo = ["chapter": BookChapter.AXNotifications.rawValue]
    localPushContents.categoryIdentifier = "book_push"
    localPushContents.sound = UNNotificationSound.default
    let trigger = UNTimeIntervalNotificationTrigger(timeInterval: 2.0, repeats: false)
    let pushIdentifer = UUID().uuidString
    let localRequest = UNNotificationRequest(identifier: pushIdentifer,
                                             content: localPushContents,
                                             trigger: trigger)
    let notificationCenter = UNUserNotificationCenter.current()
    notificationCenter.removeAllPendingNotificationRequests()
    notificationCenter.add(localRequest) { (error) in
        // … sets `result` to an error or to "Scheduled!"
    }
}
```

When the notification is tapped, the app delegate reads `userInfo["chapter"]`, builds the chapter enum and pushes the chapter onto the navigation stack. The sample finds the foreground window and its root controller to do this [@tech-notifications pp.1231-1232]; [full listing](../raw/chapters/tech-notifications.md#p1231).

## Gotchas

- The prose names the content class `UNNMutableNotificationContent`; the code on the same page uses `UNMutableNotificationContent`, which is the name to use. [@tech-notifications p.1230]
- The sample calls `removeAllPendingNotificationRequests()` before adding, so scheduling it again replaces any pending request. [@tech-notifications p.1231]
- Run it with permission granted and, after two seconds, a banner shows; tapping it opens the chapter. [@tech-notifications p.1231]
- The key in `userInfo` is the book's own (`chapter`); the tap handler reads the same key. [@tech-notifications pp.1230-1231]
- **Not in the book:** code for the calendar and location triggers; the pages describe them in a sentence each. [@tech-notifications p.1233]
- **Not in the book:** the controllers the tap sample uses, `CustomNavController` and `GlossaryViewController`, and its `pushBookChapter(chapter:with:)`. [@tech-notifications pp.1231-1232]

## Since the book

- **Book gap:** A calendar trigger takes `DateComponents`, not a `Date`: `UNCalendarNotificationTrigger(dateMatching:repeats:)` matches only the fields you set (hour 8 and minute 30 with `repeats: true` fires every morning). A location trigger is `UNLocationNotificationTrigger(region:repeats:)`; Apple's example passes a `CLCircularRegion` and sets `notifyOnEntry` and `notifyOnExit`. The app needs when-in-use location permission, not always, and the system limits how many location triggers it schedules at once. ([Apple: UNCalendarNotificationTrigger](https://developer.apple.com/documentation/usernotifications/uncalendarnotificationtrigger), [Apple: UNLocationNotificationTrigger](https://developer.apple.com/documentation/usernotifications/unlocationnotificationtrigger), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `CLCircularRegion` deprecated in favor of `CLCircularGeographicCondition`. `UNLocationNotificationTrigger(region:repeats:)` still takes a `CLRegion` and is not marked deprecated, and its page still builds the region from `CLCircularRegion`. ([Apple: CLCircularRegion](https://developer.apple.com/documentation/corelocation/clcircularregion), [Apple: init(region:repeats:)](https://developer.apple.com/documentation/usernotifications/unlocationnotificationtrigger/init(region:repeats:)), checked 2026-12-01)

## Related

- [Notifications](notifications.md): when to ask permission, what to send, interruption levels
- [UNUserNotificationCenter and its delegate](unusernotificationcenter.md): the delegate, the permission request and the `didReceive` handler
- [Privacy principles and permissions](privacy-principles.md): giving each permission prompt its context, and checking a permission before every use
- Checklists that use this page: [Notification checklist](notification-checklist.md)
