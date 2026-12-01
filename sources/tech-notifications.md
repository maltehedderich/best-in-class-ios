---
type: source
id: tech-notifications
title: "Notifications"
book: tech
pages: [1222, 1239]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Notifications

Raw text: [raw/chapters/tech-notifications.md](../raw/chapters/tech-notifications.md) · Digest: [meta/digests/tech-notifications.json](../meta/digests/tech-notifications.json)

## Summary

Alert push notifications built on UserNotifications: requesting permission, setting up `UNUserNotificationCenterDelegate`, reading the payload, handling taps and scheduling local notifications with time, calendar or location triggers. The tips cover when to ask for permission, interruption levels and Focus Modes, linking from the system Settings app to the app's own notification settings, and testing payloads in the simulator with `simctl` or `.apns` files. The book frames notifications as a channel that has to earn trust, because users can mute or disable it in one tap. Remote delivery through APNS is only sketched, since the book has no server. The reader is assumed to know UIKit app delegates and basic SwiftUI.

## Three Key Takeaways

1. Notifications keep people engaged and informed while they are away from the app. [@tech-notifications p.1239]
2. Do not abuse notifications, since people will likely switch them off entirely. [@tech-notifications p.1239]
3. Notifications can be delivered remotely or scheduled locally. [@tech-notifications p.1239]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-notifications.md#p1223) | 1223 |
| [Tips](../raw/chapters/tech-notifications.md#p1232) | 1232 |
| › [Trigger Types](../raw/chapters/tech-notifications.md#p1232) | 1232 |
| › [Thoughtfully Request Permission for Pushes](../raw/chapters/tech-notifications.md#p1233) | 1233 |
| › [Integrating with Focus Modes](../raw/chapters/tech-notifications.md#p1234) | 1234 |
| › [Linking to Your Own Notification Settings](../raw/chapters/tech-notifications.md#p1235) | 1235 |
| › [Testing Push Notifications Locally](../raw/chapters/tech-notifications.md#p1237) | 1237 |
| [Three Key Takeaways](../raw/chapters/tech-notifications.md#p1239) | 1239 |

## Notes

- The prose names the content class `UNNMutableNotificationContent`; the code on the same page uses `UNMutableNotificationContent`. [@tech-notifications p.1230]
- The first `didReceive` sample stops at a placeholder comment where the chapter would be shown; the second sample on pp.1231-1232 routes the chapter through a custom navigation controller and glossary controller from the book's sample project, which the chapter does not show. [@tech-notifications pp.1229-1232]
- The `Simulator Target Bundle` key is shown in a `swift` code fence but is a JSON key-value pair for the `.apns` file. [@tech-notifications p.1238]

## Derived pages

<!-- generated:derived -->
- [Notifications](../wiki/notifications.md) (updated) · topic · pp.1222-1225, pp.1233-1235
- [Local notifications and triggers](../wiki/local-notifications.md) (updated) · api · pp.1229-1233
- [UNUserNotificationCenter and its delegate](../wiki/unusernotificationcenter.md) (updated) · api · pp.1225-1229, pp.1235-1239
- [Surface app content across the system](../wiki/surface-app-content.md) (updated) · playbook · p.1222
- [Notification checklist](../wiki/notification-checklist.md) (updated) · checklist · pp.1222-1239
- [simctl](../wiki/simctl.md) (updated) · tool · pp.1237-1238
<!-- /generated:derived -->
