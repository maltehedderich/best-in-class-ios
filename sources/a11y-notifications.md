---
type: source
id: a11y-notifications
title: "Posting and Consuming Accessibility Notifications"
book: a11y
pages: [246, 270]
frameworks: [uikit]
ingested: 2026-11-30
---

# Posting and Consuming Accessibility Notifications

Raw text: [raw/chapters/a11y-notifications.md](../raw/chapters/a11y-notifications.md) · Digest: [meta/digests/a11y-notifications.json](../meta/digests/a11y-notifications.json)

## Summary

UIAccessibility notifications let an app react to accessibility settings and assistive-technology state, and let it send hints to the accessibility engine. The chapter catalogs 25 of them in seven groups (interface changes, VoiceOver, text, colors, assistive technologies, audio and speech, motion), marking each as manually posted through `UIAccessibility.post(notification:argument:)` or consumed through `NotificationCenter` and paired with a `UIAccessibility` status property. It first compares selector, block and Combine observation, then uses Combine publishers from a small `AXPublisher` wrapper in every example. It assumes UIKit and `NotificationCenter` basics and leaves the SwiftUI environment equivalents to the next chapter.

## Three Key Takeaways

1. Accessibility notifications span the whole range of Apple's accessibility features. [@a11y-notifications p.270]
2. Knowing when to observe them or post them yourself is a core skill for accessibility work on iOS. [@a11y-notifications p.270]
3. Memorizing the list is unnecessary; a broad awareness tells you when to look for one. [@a11y-notifications p.270]

## Section map

| Section | Page |
|---|---|
| [A Note on Handling Notifications](../raw/chapters/a11y-notifications.md#p247) | 247 |
| [Posting Accessibility Notifications](../raw/chapters/a11y-notifications.md#p250) | 250 |
| [Interface Changes](../raw/chapters/a11y-notifications.md#p251) | 251 |
| [VoiceOver](../raw/chapters/a11y-notifications.md#p255) | 255 |
| [Text](../raw/chapters/a11y-notifications.md#p257) | 257 |
| [Colors](../raw/chapters/a11y-notifications.md#p259) | 259 |
| [Assistive Technologies](../raw/chapters/a11y-notifications.md#p261) | 261 |
| [Audio and Speech](../raw/chapters/a11y-notifications.md#p264) | 264 |
| [Motion](../raw/chapters/a11y-notifications.md#p267) | 267 |
| [Three Key Takeaways](../raw/chapters/a11y-notifications.md#p270) | 270 |

## Notes

- The `announcement` sample (p.256) says to focus an element with `elementFocusedNotification` when the work finishes, but that notification is typed as consumed (p.254), not posted. [@a11y-notifications p.256]
- The `shakeToUndoDidChangeNotification` sample exposes other undo and redo means when `isShakeToUndoEnabled` is true and relies on shaking when it is false, which reads inverted. The digest keeps the book's version. [@a11y-notifications pp.268-269]
- The AssistiveTouch paragraph says the notification is not posted unless Guided Access is enabled, then says AssistiveTouch can run without Guided Access. [@a11y-notifications p.263]
- The Speak Selection text calls the two features "Screen Selection" and "Screen Speak"; the headings and `isSpeakScreenEnabled` use "Speak Screen". [@a11y-notifications p.266]
- The blinking cursor sample reads `AccessibilitySettings.prefersNonBlinkingTextInsertionIndicator`, not a `UIAccessibility` property like every other sample. [@a11y-notifications p.259]
- The `announcementDidFinishNotification` sample has a `guard` without the opening brace after `else`. [@a11y-notifications p.257]

## Derived pages

<!-- generated:derived -->
- [Accessibility scrolling and page turns](../wiki/accessibility-scrolling.md) · topic · pp.252-253
- [Bold Text and Button Shapes](../wiki/bold-text-and-button-shapes.md) (updated) · topic · pp.257-258
- [Detecting assistive technologies](../wiki/assistive-technology-status.md) (updated) · topic · pp.253-255, pp.261-264
- [Differentiate Without Color, Invert Colors and Increase Contrast](../wiki/accessibility-color-settings.md) (updated) · topic · pp.259-261
- [Reacting to accessibility settings](../wiki/accessibility-preferences.md) (updated) · topic · pp.246-250
- [Reduce Motion](../wiki/reduce-motion.md) (updated) · topic · pp.267-268
- [Reduce Transparency](../wiki/reduce-transparency.md) (updated) · topic · pp.254-255
- [Screen and layout change notifications](../wiki/screen-change-notifications.md) (updated) · topic · pp.251-252
- [VoiceOver announcements](../wiki/voiceover-announcements.md) (updated) · topic · pp.254-257
- [AccessibilitySettings](../wiki/accessibilitysettings.md) (updated) · api · pp.258-259
- [AXMFiHearingDevice](../wiki/axmfihearingdevice.md) · api · p.267
- [UIAccessibility notifications](../wiki/uiaccessibility-notifications.md) (updated) · api · pp.246-270
<!-- /generated:derived -->
