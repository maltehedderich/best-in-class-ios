---
type: source
id: a11y-preferences
title: "User Preferences in SwiftUI"
book: a11y
pages: [270, 289]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# User Preferences in SwiftUI

Raw text: [raw/chapters/a11y-preferences.md](../raw/chapters/a11y-preferences.md) · Digest: [meta/digests/a11y-preferences.json](../meta/digests/a11y-preferences.json)

## Summary

SwiftUI exposes the user's accessibility settings as read-only `EnvironmentValues`, which a view reads with `@Environment` and a key path, as the declarative counterpart to the notification-driven approach in UIKit. The chapter goes through each value (`accessibilityEnabled`, `accessibilityVoiceOverEnabled`, `accessibilitySwitchControlEnabled`, `accessibilityReduceTransparency`, `accessibilityReduceMotion`, `accessibilityDifferentiateWithoutColor`, `accessibilityInvertColors`, `accessibilityShowButtonShapes` and `legibilityWeight`) with a small view that adapts to it. A closing tip shows how to wrap a compound check in a custom `EnvironmentKey` and an `EnvironmentValues` extension. It assumes working SwiftUI knowledge (state, modifiers, property wrappers) and the UIKit accessibility notifications from the previous chapter.

## Three Key Takeaways

1. Adapting the interface to each user's accessibility needs is a requirement, not an extra. [@a11y-preferences p.289]
2. UIKit and SwiftUI both give you a way to react to every one of those needs. [@a11y-preferences p.289]
3. SwiftUI makes the work easier because its declarative style lets you state the adapted interface up front. [@a11y-preferences p.289]

## Section map

| Section | Page |
|---|---|
| [Tips](../raw/chapters/a11y-preferences.md#p285) | 285 |
| › [Creating Custom Environment Keys](../raw/chapters/a11y-preferences.md#p285) | 285 |
| [Three Key Takeaways](../raw/chapters/a11y-preferences.md#p289) | 289 |

## Notes

- The custom key's `defaultValue` is true only when neither Reduce Motion nor Reduce Transparency is on, yet the sample view passes `nil` to `animation` when the key is true, which disables the animation in exactly that case (the earlier Reduce Motion sample disables it when the setting is on). [@a11y-preferences pp.286-287]
- The Bold Text screenshot shows a row label wrapping onto a second line once the text is bolder; the prose never mentions the wrapping. [@a11y-preferences p.285]

## Derived pages

<!-- generated:derived -->
- [Bold Text and Button Shapes](../wiki/bold-text-and-button-shapes.md) (updated) · topic · pp.282-285
- [Custom accessibility actions](../wiki/custom-accessibility-actions.md) (updated) · topic · pp.273-274
- [Detecting assistive technologies](../wiki/assistive-technology-status.md) (updated) · topic · pp.272-274
- [Differentiate Without Color, Invert Colors and Increase Contrast](../wiki/accessibility-color-settings.md) (updated) · topic · pp.278-282
- [Reacting to accessibility settings](../wiki/accessibility-preferences.md) (updated) · topic · pp.270-272
- [Reduce Motion](../wiki/reduce-motion.md) (updated) · topic · pp.277-278
- [Reduce Transparency](../wiki/reduce-transparency.md) (updated) · topic · pp.275-277
- [Switch Control](../wiki/switch-control.md) (updated) · topic · pp.274-275
- [Accessibility environment values in SwiftUI](../wiki/accessibility-environment-values.md) (updated) · api · pp.270-286
- [Custom environment keys](../wiki/environmentkey.md) (updated) · api · pp.285-289
- [Adapt a screen to accessibility settings](../wiki/adapt-to-accessibility-settings.md) (updated) · playbook · pp.272-285
<!-- /generated:derived -->
