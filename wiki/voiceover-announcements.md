---
type: topic
title: VoiceOver announcements
summary: "Post an announcement for a change that updates the interface or the experience, and observe the finished notification when you must act once it is over."
aliases: [announcement, announcementDidFinishNotification, AccessibilityNotification, spoken announcement, announce a change]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-notifications pp.254-257, a11y-swiftui pp.339-340]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# VoiceOver announcements

An announcement is a string you hand to the accessibility engine so VoiceOver speaks it, for a change that updates the interface or affects the experience, such as a loading indicator during a sign-up request [@a11y-notifications p.256]. UIKit posts it with `UIAccessibility.post(notification: .announcement, argument:)`; SwiftUI posts an `AccessibilityNotification` announcement [@a11y-notifications p.256; @a11y-swiftui p.340].

## Rules

- If something updates the interface or changes the experience, such as a modal loading indicator during a network request → post an announcement whose argument is the text to speak. [@a11y-notifications p.256]
- When that work finishes → post another announcement, or move VoiceOver focus to an element. Moving focus is on [Screen and layout change notifications](screen-change-notifications.md). [@a11y-notifications p.256]
- If you must act once the announcement is over → observe `announcementDidFinishNotification`. UIKit posts it whether or not the announcement succeeded, so read the success flag before you act. [@a11y-notifications pp.256-257]
- In SwiftUI, when a zoom action zooms → post an `AccessibilityNotification` of the zoom quantity; the book calls this best practice even with the zoom action in place. Which level the sample speaks is under Pitfalls. [@a11y-swiftui p.340]

## How it works

`announcement` is a `UIAccessibility.Notification` that you post; `announcementDidFinishNotification` is an `NSNotification.Name` that UIKit posts and you observe [@a11y-notifications pp.255-256].

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Speak a string | `UIAccessibility.post(notification: .announcement, argument: "Signing up")` | `AccessibilityNotification.Announcement(zoomQuantity).post()` | [@a11y-notifications p.256; @a11y-swiftui p.340] |
| Learn it is over | observe `announcementDidFinishNotification` | not shown | [@a11y-notifications p.256] |
| What was spoken | `userInfo[UIAccessibility.announcementStringValueUserInfoKey]`, a `String` | not shown | [@a11y-notifications pp.256-257] |
| Whether it succeeded | `userInfo[UIAccessibility.announcementWasSuccessfulUserInfoKey]`, a `Bool` | not shown | [@a11y-notifications pp.256-257] |

## Implementation

### SwiftUI

The zoom sample posts the zoom level in both the zoom-in and the zoom-out case [@a11y-swiftui pp.339-340]. The whole zoom action is on [Supporting Zoom](zoom-support.md); [full listing](../raw/chapters/a11y-swiftui.md#p339).

```swift
// Adapted from [@a11y-swiftui pp.339-340]
let zoomQuantity = "\(Int(zoomValue)) x zoom"
// …
zoomValue += 1.0
AccessibilityNotification.Announcement(zoomQuantity).post()
```

### UIKit

Announce when the work starts [@a11y-notifications p.256]:

```swift
// When you have a modal loading indicator or something similar during a sign up network request...
UIAccessibility.post(notification: .announcement, argument: "Signing up")
```

Observe the end and read both keys; `axPublisher` is the book's wrapper around `NotificationCenter`, see [Reacting to accessibility settings](accessibility-preferences.md) [@a11y-notifications pp.256-257]; [full listing](../raw/chapters/a11y-notifications.md#p256).

```swift
let announcementFinished = axPublisher.announcementFinished
    .compactMap{ $0.userInfo }
    .sink { userInfo in
        guard let spokenText = userInfo[UIAccessibility.announcementStringValueUserInfoKey] as? String,
              let wasSuccessful = userInfo[UIAccessibility.announcementWasSuccessfulUserInfoKey] as? Bool else
            return
        }

        // Use spoken text, or more commonly perform
        // Some UI considerations when the announcement
        // Is finished and was successful
}
```

## Pitfalls

- p.256 says that when the work is done you can focus an element with `elementFocusedNotification`. p.254 lists that notification as one UIKit posts, with the element that received focus, for you to observe; it is not one you post. [@a11y-notifications p.254; @a11y-notifications p.256]
- The finish observer prints its `guard … else` without the opening brace after `else`, so it will not compile as printed. [@a11y-notifications p.257]
- The zoom sample builds `zoomQuantity` before it changes `zoomValue`, while the prose says to announce the zoom quantity. As printed, the announcement probably speaks the level from before the zoom; not run here. [@a11y-swiftui pp.339-340]
- The sample spells the type `AccessibilityNotificatio` (missing the final "n"); the prose on the same page spells `AccessibilityNotification`. [@a11y-swiftui p.340]
- **Not in the book:** pp.255-257 do not say whether an announcement interrupts what VoiceOver is speaking or waits for it, or how long one may be. Queueing speech for attributed strings is on [Speech attributes for attributed strings](accessibility-speech-attributes.md). [@a11y-notifications pp.255-257]
- **Not in the book:** p.340 shows no SwiftUI way to learn that an announcement finished or failed. [@a11y-swiftui p.340]

## Since the book

- **Book gap:** By default an announcement interrupts what is being spoken. To control that, post an attributed string whose `accessibilitySpeechAnnouncementPriority` is `UIAccessibilityPriority` `.high` (interrupts and cannot be interrupted once it starts), `.default` (interrupts, but a new utterance can interrupt it) or `.low` (queued until other speech is done); `AccessibilityNotification.Announcement` takes an `AttributedString` with the same attribute. The older `accessibilitySpeechQueueAnnouncement` key queues an announcement instead of interrupting. Apple's pages give no length limit. ([Apple: UIAccessibilityPriority](https://developer.apple.com/documentation/uikit/uiaccessibilitypriority), [Apple: AccessibilityNotification.Announcement](https://developer.apple.com/documentation/accessibility/accessibilitynotification/announcement), [Apple: accessibilitySpeechQueueAnnouncement](https://developer.apple.com/documentation/foundation/nsattributedstring/key/accessibilityspeechqueueannouncement), checked 2026-12-01)
- **Book gap:** Apple's reference describes `announcement` as the notification for events that don't update the app's UI, or update it only briefly. ([Apple: announcement](https://developer.apple.com/documentation/uikit/uiaccessibility/notification/announcement), checked 2026-12-01)
- **iOS 26:** `UIAccessibility.AnnouncementDidFinishMessage` is a typed form of `announcementDidFinishNotification`: its `announcement` and `wasSuccessful` properties stand in for the notification's two `userInfo` keys. Observe it with `NotificationCenter`'s `addObserver(of:for:using:)`. ([Apple: UIAccessibility.AnnouncementDidFinishMessage](https://developer.apple.com/documentation/uikit/uiaccessibility/announcementdidfinishmessage), [Apple: announcementDidFinishNotification](https://developer.apple.com/documentation/uikit/uiaccessibility/announcementdidfinishnotification), [Apple: Foundation updates](https://developer.apple.com/documentation/updates/foundation), checked 2026-12-01)

## Related

- [UIAccessibility notifications](uiaccessibility-notifications.md): every notification you can post or observe
- [Screen and layout change notifications](screen-change-notifications.md): moving VoiceOver focus after a change
- [Speech attributes for attributed strings](accessibility-speech-attributes.md): how VoiceOver speaks a range of text
- [Supporting Zoom](zoom-support.md): the zoom action that announces its level
- [Reacting to accessibility settings](accessibility-preferences.md): the `AXPublisher` wrapper the observer reads from
