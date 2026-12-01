---
type: topic
title: Screen and layout change notifications
summary: "Post screenChanged when a new view takes over and layoutChanged when part of the screen changes, and pass the element VoiceOver should focus next."
aliases: [screenChanged, layoutChanged, UIAccessibilityScreenChangedNotification, UIAccessibilityLayoutChangedNotification, move VoiceOver focus, context change]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.37-39, a11y-navigation pp.186-188, a11y-notifications pp.251-252]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Screen and layout change notifications

When a modal closes or part of the interface changes, sighted users see it at once; VoiceOver users often don't notice [@a11y-voiceover p.37]. Two accessibility notifications tell VoiceOver about the change, and can say what changed or which element to focus next [@a11y-voiceover pp.37-39].

## Rules

- If part of the current screen changes (a control appears, an element is hidden or moved, content changes or goes away) → post `.layoutChanged`. [@a11y-voiceover pp.37-38; @a11y-notifications p.252]
- If a new view takes over nearly the whole screen → post `.screenChanged`, even when no view controller was dismissed, as when a browser switches tabs. [@a11y-voiceover p.39; @a11y-notifications p.251]
- Post them with `UIAccessibility.post(notification:argument:)`; the default `NotificationCenter` post cannot send accessibility notifications. [@a11y-voiceover p.38; @a11y-notifications p.251]
- Pass `nil`, a string that describes the change, or the element VoiceOver should focus. [@a11y-voiceover pp.38-39]
- Move focus to a particular element sparingly: only when it is nearly certain that most users would go there next. Choosing for users, above all in navigation, can be jarring. [@a11y-voiceover p.38]
- When a screen appears, ask whether the element VoiceOver focuses first (it may be the back button, depending on the screen) helps the user orient. If not → post `.screenChanged` in `viewDidAppear` with the element that helps most. [@a11y-navigation p.187]
- Don't pass a SwiftUI view as the argument. The parameter is typed `Any`, but the notification is not meant for SwiftUI, and the app will likely crash. [@a11y-navigation pp.187-188] For moving focus in SwiftUI, see [AccessibilityFocusState](accessibilityfocusstate.md).

## How it works

Your code posts both notifications; the book's catalog marks them "manually posted" [@a11y-notifications pp.251-252]:

| Notification | Name in the book's list | Post when | With `nil` | Page |
|---|---|---|---|---|
| `.layoutChanged` | `UIAccessibilityLayoutChangedNotification` | Something in the current interface changed; the user should reset focus and expectations | not shown | [@a11y-voiceover pp.37-38; @a11y-notifications p.252] |
| `.screenChanged` | `UIAccessibilityScreenChangedNotification` | The screen's context changed: a new view is the focus of nearly the whole screen | VoiceOver focuses the first element, the top-left-most one | [@a11y-voiceover pp.38-39; @a11y-notifications p.251] |

- A string argument gives the user context on what changed, such as "On tab 1 of 2". An element argument becomes the new focus. [@a11y-voiceover pp.38-39]
- Without a notification, VoiceOver focuses the first accessible element in left-to-right, top-to-bottom order after a new view appears. That works most of the time. [@a11y-navigation pp.186-187]

## Implementation

The cited pages show no working SwiftUI code for these notifications: their only SwiftUI notification sample crashes (see Pitfalls). For SwiftUI focus, see [AccessibilityFocusState](accessibilityfocusstate.md).

### UIKit

A sign-up form shows a birthday picker once the user switches on "I am 18+ years old". Post `.layoutChanged` with nothing, with a description, or with the picker to focus [@a11y-voiceover p.38]:

```swift
// Adapted from [@a11y-voiceover p.38]
UIAccessibility.post(notification: .layoutChanged, argument: nil)
UIAccessibility.post(notification: .layoutChanged, argument: "Select birthday toggle now showing.")
UIAccessibility.post(notification: .layoutChanged, argument: birthdayPicker)
```

A browser that switches tabs posts `.screenChanged` with an announcement, with the element to focus, or with `nil` [@a11y-voiceover p.39]:

```swift
// Adapted from [@a11y-voiceover p.39]
UIAccessibility.post(notification: .screenChanged, argument: "On tab 1 of 2")
UIAccessibility.post(notification: .screenChanged, argument: tab2)
UIAccessibility.post(notification: .screenChanged, argument: nil)
```

A documentation screen sends focus past the back button to its content view as soon as it appears [@a11y-navigation p.187]:

```swift
override func viewDidAppear(_ animated: Bool) {
    super.viewDidAppear(animated)
    UIAccessibility.post(notification: .screenChanged, argument: docView)
}
```

## Pitfalls

- Passing a SwiftUI view crashes, with a warning such as "This class 'SwiftValue' is not a known serializable element and returning it as an accessibility element may lead to crashes". The book's SwiftUI version of the documentation screen does it on purpose, passing `docDiscussion`, a `some View` property, from `onAppear` [@a11y-navigation pp.187-188] ([full listing](../raw/chapters/a11y-navigation.md#p188)):

```swift
// Adapted from [@a11y-navigation p.188]
.onAppear {
    // This will crash
    UIAccessibility.post(notification: .screenChanged, argument: docDiscussion)
}
```

- The book lists the two notifications under their constant names, `UIAccessibilityLayoutChangedNotification` and `UIAccessibilityScreenChangedNotification`, while its code posts `.layoutChanged` and `.screenChanged`. [@a11y-voiceover p.38]
- **Not in the book:** p.38 does not say what VoiceOver focuses when `.layoutChanged` is posted with `nil`; only for `.screenChanged` does p.39 say that `nil` focuses the first element. [@a11y-voiceover pp.38-39]

## How to test

With VoiceOver on, trigger each change and listen. After a layout change, the new control should be announced or focused. After a screen appears, the first element focused should help you orient and get the task done; if it doesn't, move focus as above [@a11y-voiceover p.38; @a11y-navigation p.187].

## Since the book

- **Book gap:** Since iOS 17 the Accessibility framework's `AccessibilityNotification` offers `ScreenChanged` and `LayoutChanged` as a multiplatform way to post the same two notifications; each takes an optional element for VoiceOver to move to. Apple's documentation does not say what happens when that element is a SwiftUI view. ([Apple: AccessibilityNotification](https://developer.apple.com/documentation/accessibility/accessibilitynotification), [Apple: AccessibilityNotification.ScreenChanged](https://developer.apple.com/documentation/accessibility/accessibilitynotification/screenchanged), checked 2026-12-01)
- **iOS 26:** In SwiftUI, `accessibilityDefaultFocus(_:_:)` with an `AccessibilityFocusState` binding names the element an assistive technology such as VoiceOver lands on first: when a scene appears, when a focus state update moves focus, and when the layout changes and focus must move to new content. Use it in SwiftUI where the rule above posts `.screenChanged` with the element to focus. ([Apple: accessibilityDefaultFocus(_:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilitydefaultfocus(_:_:)), checked 2026-12-01)

## Related

- [UIAccessibility notifications](uiaccessibility-notifications.md): every notification the book lists, posted and observed
- [Accessibility focus](accessibility-focus.md): which element has focus, and how an element learns it gained or lost it
- [VoiceOver announcements](voiceover-announcements.md): having VoiceOver speak a message
- [AccessibilityFocusState](accessibilityfocusstate.md): moving VoiceOver focus in SwiftUI
- [VoiceOver](voiceover.md): how the VoiceOver cursor moves through a screen
- [Accessible navigation](accessible-navigation.md): keeping users oriented as they move through the app
- [Accessibility scrolling and page turns](accessibility-scrolling.md): `.pageScrolled`, the notification for custom paging views
- Checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md)
