---
type: topic
title: Notifications
summary: "Notifications have to earn trust, because one tap mutes them. Explain the benefit before the system prompt and choose the interruption level honestly."
aliases: [push notifications, alert push, interruptionLevel, Focus Modes, time sensitive, critical alert, notification permission prompt, alert versus background notifications]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-notifications pp.1222-1225, tech-notifications pp.1233-1235]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Notifications

A notification brings timely information to people, or tells them that something important happened in the app [@tech-notifications p.1222]. iOS makes it trivial to silence an app's notifications (Mute for 1 Hour, Mute for Today, Turn Off), so an app that abuses them loses the channel [@tech-notifications pp.1222-1223]. Notifications come from the device (local) or from a server through APNS (remote), and reach the user whether or not the app is in the foreground [@tech-notifications pp.1223-1224].

## Rules

- Don't send notifications for promotional sales, or to pull people back into the app with dark patterns and similar cheap tactics. [@tech-notifications p.1222]
- Send only what people would want to rely on. Status updates sent with empathy build trust; notifications that don't matter get muted. [@tech-notifications pp.1222-1223]
- Get the user's permission before you show alert notifications, local or remote. [@tech-notifications p.1224]
- Don't show the system permission prompt the moment onboarding starts. First give the reason, in terms of what the user gains. [@tech-notifications p.1233]
- Write that reason as "Allow notifications so (benefit)", for example so the app can say when a timer is up. The book calls it a starting point for copy, not a hard rule. [@tech-notifications p.1233]
- If the app only needs to learn that data changed → use a background notification: it isn't shown, and usually needs no permission. CloudKit change notifications work this way. [@tech-notifications p.1224]
- Give every local notification you schedule an interruption level that matches its urgency; for remote notifications you can set it on the server. [@tech-notifications p.1234]
- Reserve the critical level for information that is absolutely critical, such as health and safety; governmental and public agencies send these too. Critical notifications are rare. [@tech-notifications p.1234]
- Set up the notification center delegate when the app launches: in UIKit in `didFinishLaunchingWithOptions`, in SwiftUI through an app delegate adaptor or an object created at launch. The code is on [UNUserNotificationCenter and its delegate](unusernotificationcenter.md). [@tech-notifications p.1225]
- If the app has its own notification settings → add `.providesAppNotificationSettings` to the options you request; Settings then shows a button that leads to them. [@tech-notifications p.1235]

## How it works

The two kinds of notification [@tech-notifications pp.1223-1224]:

| Kind | Seen by the user | Permission | Used for |
|---|---|---|---|
| Alert | Yes: banners and Notification Center; can offer a few action buttons | Required | Timely information, front and center |
| Background | No | Usually not needed | Delivering data, such as a signal to fetch changes |

Focus Modes change where and how a notification is presented, never whether it is delivered: it is available at once whatever Focus is on [@tech-notifications p.1234]. The interruption level decides how it behaves [@tech-notifications pp.1234-1235]:

| Level | Use for | Overrides scheduled delivery | Breaks through Focus | Overrides the Ring/Silent switch |
|---|---|---|---|---|
| `.passive` | Information people read at leisure | No | No | No |
| Active (the default) | Information people want soon, such as sports scores | No | No | No |
| Time Sensitive | Something that needs action now, such as a package delivery | Yes | Yes | No |
| Critical | Health and safety, including alerts from public agencies | Yes | Yes | Yes |

## Implementation

The book sets the level on the content of its local notification [@tech-notifications p.1234]; building that content is on [Local notifications and triggers](local-notifications.md):

```swift
localPushContents.interruptionLevel = .passive
```

## Pitfalls

- Under a Focus Mode a notification may not show up where you expect; only time-sensitive and critical notifications break through. [@tech-notifications pp.1234-1235]
- **Not in the book:** the cited pages print only the `.passive` case. They name the other levels but not their Swift spelling, and don't show how a server sets the level on a remote notification. [@tech-notifications p.1234]
- **Not in the book:** p.1234 says critical notifications are rare and may come from government agencies, but not whether an app needs Apple's approval or an entitlement to send time-sensitive or critical ones. [@tech-notifications p.1234]
- **Not in the book:** p.1224 says notifications can offer action buttons, but the cited pages print no code for them. [@tech-notifications p.1224]

## How to test

To try a payload without a server, send it to the Simulator with [simctl](simctl.md) or drop a `.apns` file on it, as [UNUserNotificationCenter and its delegate](unusernotificationcenter.md) describes.

## Since the book

- **HIG:** The HIG does not ban marketing notifications outright: send them only to people who explicitly opted in, through an interface that says what you will send, offer an in-app setting to change that choice, and never send them as Time Sensitive. Keep Time Sensitive for events happening now or within an hour; the system lets people turn it off. ([Apple: Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications), checked 2026-12-01)
- **Book gap:** The levels are `UNNotificationInterruptionLevel` cases `.passive`, `.active`, `.timeSensitive` and `.critical`; a remote payload sets them with the `interruption-level` key inside `aps` (`"passive"`, `"active"`, `"time-sensitive"`, `"critical"`). Critical needs an entitlement Apple approves (Critical Alerts); for Time Sensitive, the deprecated `timeSensitive` authorization option points to a time-sensitive entitlement instead. ([Apple: UNNotificationInterruptionLevel](https://developer.apple.com/documentation/usernotifications/unnotificationinterruptionlevel), [Apple: Generating a remote notification](https://developer.apple.com/documentation/usernotifications/generating-a-remote-notification), [Apple: critical](https://developer.apple.com/documentation/usernotifications/unnotificationinterruptionlevel/critical), [Apple: timeSensitive](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions/timesensitive), checked 2026-12-01)
- **Book gap:** Action buttons come from categories registered at launch: build `UNNotificationAction` objects (`init(identifier:title:options:)`, or with `icon:`), group them in a `UNNotificationCategory`, register it with `setNotificationCategories(_:)`, and put the category's identifier in the content or payload; `didReceive` gets the chosen action's identifier. The HIG allows up to four buttons and advises against an action that only opens the app. ([Apple: Declaring your actionable notification types](https://developer.apple.com/documentation/usernotifications/declaring-your-actionable-notification-types), [Apple: UNNotificationAction](https://developer.apple.com/documentation/usernotifications/unnotificationaction), [Apple: Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications), checked 2026-12-01)

## Related

- [UNUserNotificationCenter and its delegate](unusernotificationcenter.md): delegate setup, the permission request, handling a tap, the banner `willPresent` allows, the link from Settings
- [Local notifications and triggers](local-notifications.md): content, time, calendar and location triggers, and the request
- [Notification checklist](notification-checklist.md): what to verify before you ship
- [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md): background notifications that signal data changes
- [Privacy principles and permissions](privacy-principles.md): asking for permissions in context, and checking them again
- [simctl](simctl.md): sending push payloads to the Simulator
- Playbooks that use this page: [Surface app content across the system](surface-app-content.md)
