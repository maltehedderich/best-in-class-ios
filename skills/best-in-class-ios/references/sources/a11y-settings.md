---
type: source
id: a11y-settings
title: "Accessibility Settings"
book: a11y
pages: [344, 355]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Accessibility Settings

## Summary

`AccessibilitySettings` is a struct that exposes read-only system accessibility preferences: animated image playback, horizontal text layout, a non-blinking text insertion indicator, whether Assistive Access is running, and a visionOS head-anchor option. It also offers one async call that deep links into two Settings screens. The chapter shows how to gate GIF playback on `animatedImagesEnabled`, open Settings with `openSettings(for:)`, detect Assistive Access in UIKit and SwiftUI, and react to preference changes through notifications. It assumes the reader knows the accessibility notification pattern from the earlier notifications chapter and basic SwiftUI and ImageIO.

## Three Key Takeaways

1. `AccessibilitySettings` is the entry point for current and future system accessibility settings. [@a11y-settings p.355]
2. Read its properties to decide when to enable or disable experiences, for example GIF playback. [@a11y-settings p.355]
3. Use it to deep link straight into accessibility settings, since more features are expected to be supported. [@a11y-settings p.355]

## Section map

| Section | Page |
|---|---|
| Animated GIF Playback (not in this build) | 345 |
| Deep Linking to Accessibility Settings (not in this build) | 347 |
| Text Preferences (not in this build) | 350 |
| Assistive Access (not in this build) | 351 |
| Live Checks (not in this build) | 353 |
| Three Key Takeaways (not in this build) | 355 |

## Notes

- The chapter dates `AccessibilitySettings` inconsistently: iOS 17 with a backport in the opening, iOS 18 in the first section. [@a11y-settings pp.344-345]
- The Info.plist key is printed as `UISupportsFullScreenInAssisstiveAccess` (double "s" in "Assisstive"); the digest keeps it as printed. [@a11y-settings p.352]
- The prose says to subscribe to notifications for live updates, but the live-check sample passes the notification-name constant to `onChange(of:)` and the text sample (Fig3) only reads properties. The book's version is kept. [@a11y-settings pp.350-353]

## Derived pages

<!-- generated:derived -->
- [Animated images preference](../wiki/animated-images-preference.md) · topic · pp.345-347, pp.353-354
- [Assistive Access](../wiki/assistive-access.md) (updated) · topic · pp.351-353
- [Reacting to accessibility settings](../wiki/accessibility-preferences.md) (updated) · topic · pp.353-355
- [AccessibilitySettings](../wiki/accessibilitysettings.md) (updated) · api · pp.344-345, pp.347-353, p.355
<!-- /generated:derived -->
