---
type: api
title: Accessibility environment values in SwiftUI
summary: "The nine accessibility settings the book reads through SwiftUI's @Environment, what each one reports and the page that says how to respond."
aliases: [EnvironmentValues, "@Environment", accessibilityEnabled, accessibilityVoiceOverEnabled, SwiftUI accessibility environment]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-preferences pp.270-286]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Accessibility environment values in SwiftUI

SwiftUI hands the user's accessibility settings to your views as values of the `EnvironmentValues` struct. A view reads one with the `@Environment` property wrapper and the value's key path [@a11y-preferences p.270]. They are SwiftUI's counterpart to UIKit's accessibility notifications: instead of reacting to an event, the view states up front how it looks with the setting on and off [@a11y-preferences pp.270-271].

## When to use

- If a SwiftUI view must adapt to an accessibility setting → read its value here and express both states in the modifiers. How to respond to each setting is on the page in the table. [@a11y-preferences pp.270-271]
- If you need to know which assistive technology is on → see [Detecting assistive technologies](assistive-technology-status.md); `accessibilityEnabled` only says that one is. [@a11y-preferences pp.272-273]
- If the same combination of values keeps coming back → consider wrapping it in a [custom environment key](environmentkey.md). [@a11y-preferences pp.285-286]
- If the code is UIKit → respond to notifications instead; see [UIAccessibility notifications](uiaccessibility-notifications.md). [@a11y-preferences p.270]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `EnvironmentValues` | struct | Carries the environment values, the accessibility ones among them | [@a11y-preferences p.270] |
| `@Environment(\.keyPath)` | property wrapper | Reads one value by key path | [@a11y-preferences p.270] |
| `accessibilityEnabled` | value | Some assistive technology is on, such as VoiceOver; not which one | [@a11y-preferences p.272] |
| `accessibilityVoiceOverEnabled` | value | VoiceOver is on. See [Detecting assistive technologies](assistive-technology-status.md) | [@a11y-preferences p.273] |
| `accessibilitySwitchControlEnabled` | value | Switch Control is on. See [Switch Control](switch-control.md) | [@a11y-preferences p.274] |
| `accessibilityReduceTransparency` | value | Reduce Transparency is on. See [Reduce Transparency](reduce-transparency.md) | [@a11y-preferences p.275] |
| `accessibilityReduceMotion` | value | Reduce Motion is on. See [Reduce Motion](reduce-motion.md) | [@a11y-preferences p.277] |
| `accessibilityDifferentiateWithoutColor` | value | Differentiate Without Color is on. See [Color settings](accessibility-color-settings.md) | [@a11y-preferences p.278] |
| `accessibilityInvertColors` | value | Invert Colors (Smart Invert) is on. See [Color settings](accessibility-color-settings.md) | [@a11y-preferences p.280] |
| `accessibilityShowButtonShapes` | value | Show Button Shapes is on. See [Bold Text and Button Shapes](bold-text-and-button-shapes.md) | [@a11y-preferences p.282] |
| `legibilityWeight` | value, compared with `.bold` | Bold Text is on. See [Bold Text and Button Shapes](bold-text-and-button-shapes.md) | [@a11y-preferences pp.283-284] |

These are the nine accessibility values the book covers; most are read-only, and their names follow `UIAccessibility.h` [@a11y-preferences pp.271-272].

## Example

`accessibilityEnabled` alone can't tell VoiceOver from other technologies, so the book pairs it with a UIKit check [@a11y-preferences pp.272-273]; [full listing](../raw/chapters/a11y-preferences.md#p272):

```swift
@Environment(\.accessibilityEnabled) var axEnabled

VStack(alignment: .leading, spacing: 8.0) {
    Text("AX Technology is \(axEnabled ? "Active" : "Inactive")")
        .fontWeight(.medium)
    if UIAccessibility.isVoiceOverRunning {
        Text("Voice Over is active")
    } else {
        Text("Voice Over is not active")
    }
}
```

Each setting's own sample is on the page linked in the table.

## Gotchas

- `accessibilityEnabled` on its own is of little use; which technology is on usually matters more than whether any is. [@a11y-preferences p.273]
- Several of the book's samples use a value as an inert argument: `nil` for `animation`, 0 for a stroke width, so the modifier chain stays the same. See [Conditional modifiers](swiftui-conditional-modifiers.md). [@a11y-preferences pp.274-275; @a11y-preferences p.283]
- `accessibilityInvertColors` reflects Smart Invert, which leaves media and videos alone, unlike Classic Invert. [@a11y-preferences p.280]
- **Not in the book:** the Example reads `UIAccessibility.isVoiceOverRunning` inside `body`. That is not an environment value, and the page does not say whether the view refreshes when VoiceOver is turned on or off. [@a11y-preferences pp.272-273]
- **Not in the book:** the list has no value for Increase Contrast or Grayscale. Their UIKit properties are on [Color settings](accessibility-color-settings.md). [@a11y-preferences pp.271-272]

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): when to read a setting, and how UIKit and SwiftUI differ
- [Custom environment keys](environmentkey.md): your own value built from several of these
- [UIAccessibility notifications](uiaccessibility-notifications.md): the UIKit side, setting by setting
- [Reduce Motion](reduce-motion.md), [Reduce Transparency](reduce-transparency.md), [Color settings](accessibility-color-settings.md): how to respond to the most common values
- [Detecting assistive technologies](assistive-technology-status.md): checking which assistive technology is running and observing the change
- [Custom accessibility actions](custom-accessibility-actions.md): named actions for swipes, hidden buttons and shortcuts
- [Conditional modifiers and view identity in SwiftUI](swiftui-conditional-modifiers.md): why an `if` around a modifier breaks view identity
- Playbooks that use this page: [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md)
