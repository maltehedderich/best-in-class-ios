---
type: api
title: UIAccessibility notifications
summary: "The notifications UIKit posts or accepts for accessibility, grouped by purpose: whether you post or observe each one, and the status property an observed one pairs with."
aliases: [UIAccessibility.post, accessibility notification catalog, elementFocusedNotification, closed captioning, Speak Screen, Speak Selection, mono audio, Shake to Undo status]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-notifications pp.246-270]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIAccessibility notifications

UIKit's accessibility notifications run in two directions. You post some yourself, through `UIAccessibility.post(notification:argument:)`, to tell assistive technologies what changed. The system posts the others through `NotificationCenter` when a setting or a technology changes, and you observe them [@a11y-notifications p.247; @a11y-notifications pp.250-251]. The book sorts them into seven groups, and the table below lists all 25 it covers [@a11y-notifications pp.246-247].

## When to use

- If assistive technologies should learn about a change in your interface → post the matching notification with `UIAccessibility.post`. `NotificationCenter`'s own `post` cannot send these. [@a11y-notifications pp.250-251]
- If your interface adapts to a setting or to a running technology → observe its notification, then read the paired status property in the handler to decide whether to apply or undo the change. [@a11y-notifications pp.249-250]
- If you work in SwiftUI → several of these settings reach you as environment values instead. [@a11y-notifications p.246]
- Don't learn the list by heart. Know that a notification exists for most settings, and look it up here when you need one. [@a11y-notifications p.251; @a11y-notifications p.270]

How to observe a notification (selector, block or Combine) and the book's `AXPublisher` wrapper are on [Reacting to accessibility settings](accessibility-preferences.md). The SwiftUI values are on [Accessibility environment values in SwiftUI](accessibility-environment-values.md).

## Symbols

You post the ones of kind "post", typed `UIAccessibility.Notification`; UIKit posts the ones of kind "observe", typed `NSNotification.Name` [@a11y-notifications pp.250-251; @a11y-notifications p.253].

| Group | Symbol | Kind | What it does | Page |
|---|---|---|---|---|
| All | `UIAccessibility.post(notification:argument:)` | function | The only way to post an accessibility notification; `argument` is `Any?` | [@a11y-notifications pp.250-251] |
| Interface | `screenChanged` | post | A major change, such as a new view over much of the screen or a new browser tab. Optional argument: the element to focus. See [Screen and layout change notifications](screen-change-notifications.md) | [@a11y-notifications pp.251-252] |
| Interface | `layoutChanged` | post | The current view's layout changed: an element was hidden, shown or moved. The sample's argument is the view that appeared | [@a11y-notifications p.252] |
| Interface | `pageScrolled` | post | After your `accessibilityScroll:` finished. Argument: the position, such as "Page 1 of 2"; repeating the same string signals the end | [@a11y-notifications pp.252-253] |
| Interface | `switchControlStatusDidChangeNotification` | observe | Switch Control started or stopped. Read `UIAccessibility.isSwitchControlRunning` | [@a11y-notifications p.253] |
| Interface | `elementFocusedNotification` | observe | An assistive technology focused an element; `UIAccessibility.focusedElementUserInfoKey` in `userInfo` holds it | [@a11y-notifications pp.253-254] |
| Interface | `reduceTransparencyStatusDidChangeNotification` | observe | Reduce Transparency toggled. Read `UIAccessibility.isReduceTransparencyEnabled` | [@a11y-notifications p.254] |
| VoiceOver | `voiceOverStatusDidChangeNotification` | observe | VoiceOver started or stopped. Read `UIAccessibility.isVoiceOverRunning` | [@a11y-notifications p.255] |
| VoiceOver | `announcement` | post | Argument: the string VoiceOver should speak | [@a11y-notifications pp.255-256] |
| VoiceOver | `announcementDidFinishNotification` | observe | An announcement ended, spoken or not; `userInfo` holds the text and a success flag | [@a11y-notifications pp.256-257] |
| Text | `boldTextStatusDidChangeNotification` | observe | Bold Text changed. Read `UIAccessibility.isBoldTextEnabled` | [@a11y-notifications p.257] |
| Text | `closedCaptioningStatusDidChangeNotification` | observe | Closed Captioning turned on or set up. Read `UIAccessibility.isClosedCaptioningEnabled` | [@a11y-notifications p.258] |
| Text | `prefersNonBlinkingTextInsertionIndicatorDidChangeNotification` | observe | The blinking-cursor setting changed. Read `AccessibilitySettings.prefersNonBlinkingTextInsertionIndicator` | [@a11y-notifications pp.258-259] |
| Colors | `darkerSystemColorsStatusDidChangeNotification` | observe | Increase Contrast turned on or set up. Read `UIAccessibility.isDarkerSystemColorsEnabled` | [@a11y-notifications pp.259-260] |
| Colors | `grayscaleStatusDidChangeNotification` | observe | Grayscale changed. Read `UIAccessibility.isGrayscaleEnabled` | [@a11y-notifications p.260] |
| Colors | `invertColorsStatusDidChangeNotification` | observe | Invert Colors changed. Read `UIAccessibility.isInvertColorsEnabled`; images usually opt out with `accessibilityIgnoresInvertColors` | [@a11y-notifications p.261] |
| Assistive tech | `pauseAssistiveTechnology` | post | Pauses an assistive technology; for now that is only Switch Control. Argument: `UIAccessibility.AssistiveTechnologyIdentifier.notificationSwitchControl` | [@a11y-notifications pp.261-262] |
| Assistive tech | `resumeAssistiveTechnology` | post | Ends that pause; every pause needs one. Same argument | [@a11y-notifications pp.262-263] |
| Assistive tech | `assistiveTouchStatusDidChangeNotification` | observe | AssistiveTouch started or stopped. Read `UIAccessibility.isAssistiveTouchRunning`. The Guided Access condition is contradictory: see [Detecting assistive technologies](assistive-technology-status.md#pitfalls) | [@a11y-notifications p.263] |
| Assistive tech | `guidedAccessStatusDidChangeNotification` | observe | Guided Access started or stopped. Read `UIAccessibility.isGuidedAccessEnabled` | [@a11y-notifications p.264] |
| Audio and speech | `monoAudioStatusDidChangeNotification` | observe | System audio changed from stereo to mono. Read `UIAccessibility.isMonoAudioEnabled` | [@a11y-notifications pp.264-265] |
| Audio and speech | `speakScreenStatusDidChangeNotification` | observe | Speak Screen toggled. Read `UIAccessibility.isSpeakScreenEnabled` | [@a11y-notifications p.265] |
| Audio and speech | `speakSelectionStatusDidChangeNotification` | observe | Speak Selection toggled. Read `UIAccessibility.isSpeakSelectionEnabled` | [@a11y-notifications p.266] |
| Audio and speech | `hearingDevicePairedEarDidChangeNotification` | observe | A hearing device connected or disconnected. Compare `UIAccessibility.hearingDevicePairedEar` with `UIAccessibility.HearingDeviceEar`, such as `.both` | [@a11y-notifications p.267] |
| Motion | `reduceMotionStatusDidChangeNotification` | observe | Reduce Motion toggled. Read `UIAccessibility.isReduceMotionEnabled` | [@a11y-notifications pp.267-268] |
| Motion | `shakeToUndoDidChangeNotification` | observe | Shake to Undo toggled. Read `UIAccessibility.isShakeToUndoEnabled` | [@a11y-notifications pp.268-269] |

## Example

Posting goes through one function, whatever the notification [@a11y-notifications p.250]:

```swift
public static func post(notification: UIAccessibility.Notification, argument: Any?)
```

Each posted notification is shown in use on the page that explains it: [VoiceOver announcements](voiceover-announcements.md), [Screen and layout change notifications](screen-change-notifications.md), [Detecting assistive technologies](assistive-technology-status.md) and [Accessibility scrolling and page turns](accessibility-scrolling.md).

An observed notification may carry data in `userInfo`. `elementFocusedNotification` carries the element that just received focus; `axPublisher` is the book's wrapper around `NotificationCenter` (see Gotchas) [@a11y-notifications p.254]:

```swift
let focusedChanged = axPublisher.elementFocused
    .compactMap { $0.userInfo?[UIAccessibility.focusedElementUserInfoKey] as? UIView}
    .sink { focusedView in
    // Handle focused view
}
```

Most handlers ignore the notification itself (`.sink { _ in`), read the status property and switch the adaptation on or off. Closed Captioning, for an app with its own captions [@a11y-notifications p.258]:

```swift
let closedCaptioningChanged = axPublisher.closedCaptioningStatusChanged
    .sink { _ in
        if UIAccessibility.isClosedCaptioningEnabled {
            // If you've got any places where you have custom
            // Captioning capabilities, turn them on here
        } else {
            // Or, disable them
        }
}
```

## Gotchas

- `UIAccessibility.post` takes only `UIAccessibility.Notification` values, which are all listed in `UIAccessibilityConstants.h`. `NotificationCenter`'s default `post` cannot send them, because it works with names typed `NSNotification`. [@a11y-notifications pp.250-251]
- **Not in the book:** p.249 prints `AXPublisher` with a single publisher, `switchControlStatusChanged`, and a comment for the rest. The publishers the later samples read (`elementFocused`, `closedCaptioningStatusChanged`, `announcementFinished` and the others) are not printed. [@a11y-notifications pp.249-250; @a11y-notifications p.254; @a11y-notifications p.258]
- The `AXPublisher` sample on p.250 and every sample after it assign the subscription to a local `let`; the Combine sample on p.249 keeps its subscription with `.store(in: &subs)`. [@a11y-notifications pp.249-250]
- p.256 says that after an announcement you can focus an element with `elementFocusedNotification`, but p.254 lists that notification as one UIKit posts and you observe. To move focus from code, see [Screen and layout change notifications](screen-change-notifications.md). [@a11y-notifications p.254; @a11y-notifications p.256]
- The Shake to Undo sample offers other undo and redo controls when `isShakeToUndoEnabled` is true, and relies on shaking when it is false. That reads inverted; the book does not comment on it. [@a11y-notifications pp.268-269]
- Speak Screen and Speak Selection differ from VoiceOver: each has a control panel for speed and playback, and they suit users with low vision who still find their way by sight. Speak Selection reads only the highlighted text. The sample comments add that, unlike VoiceOver, they typically need no interface elements hidden or shown. [@a11y-notifications pp.265-266]
- The Speak Selection text calls the two features "Screen Selection" and "Screen Speak"; the headings and the properties say Speak Screen and Speak Selection. [@a11y-notifications p.266]
- Two samples keep a variable name from the sample before them: the grayscale sample's `darkerSystemColorsChanged` (p.260) and the cursor sample's `closedCaptioningChanged` (p.259). The publishers they read are the right ones. [@a11y-notifications pp.259-260]
- The cursor sample reads `AccessibilitySettings`, not `UIAccessibility` like the other samples. See [AccessibilitySettings](accessibilitysettings.md). [@a11y-notifications p.259]

## Since the book

- **iOS 26:** Most notifications the table marks "observe" now have a typed message on `UIAccessibility`, such as `UIAccessibility.VoiceOverStatusDidChangeMessage`, `UIAccessibility.ElementFocusedMessage` (the focused element is its `element` property) and `UIAccessibility.AnnouncementDidFinishMessage`. Observe a message with `NotificationCenter`'s `addObserver(of:for:using:)`, which delivers it on the main actor; the Combine route through `publisher(for:object:)` is not deprecated. ([Apple: Foundation updates](https://developer.apple.com/documentation/updates/foundation), [Apple: UIAccessibility](https://developer.apple.com/documentation/uikit/uiaccessibility), [Apple: UIAccessibility.ElementFocusedMessage](https://developer.apple.com/documentation/uikit/uiaccessibility/elementfocusedmessage), [Apple: addObserver(of:for:using:)](https://developer.apple.com/documentation/foundation/notificationcenter/addobserver(of:for:using:)-56bn4), checked 2026-12-01)
- **iOS 17:** `UIAccessibility.post` is no longer the only way to post: the Accessibility framework's `AccessibilityNotification` posts announcements, layout changes, screen changes and page scrolls as a multiplatform Swift type, with `post()`. ([Apple: AccessibilityNotification](https://developer.apple.com/documentation/accessibility/accessibilitynotification), [Apple: Accessibility updates](https://developer.apple.com/documentation/updates/accessibility), checked 2026-12-01)

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): observing these notifications with Combine, and the `AXPublisher` wrapper
- [VoiceOver announcements](voiceover-announcements.md): posting `announcement` and reading the finished notification
- [Screen and layout change notifications](screen-change-notifications.md): `screenChanged` and `layoutChanged`, and moving VoiceOver focus
- [Detecting assistive technologies](assistive-technology-status.md): VoiceOver, Switch Control, AssistiveTouch and Guided Access status, and pausing Switch Control
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): the SwiftUI counterparts of these settings
- [AXMFiHearingDevice](axmfihearingdevice.md): hearing devices beyond the paired-ear notification
- [Accessibility scrolling and page turns](accessibility-scrolling.md): posting `pageScrolled` after a custom scroll
- [Reduce Motion](reduce-motion.md), [Reduce Transparency](reduce-transparency.md), [Bold Text and Button Shapes](bold-text-and-button-shapes.md), [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): how to respond to those settings
- [AccessibilitySettings](accessibilitysettings.md): the newer struct behind the cursor and animated-image settings
