---
type: api
title: AXNameFromColor
summary: Turns a CGColor into a readable color name, for accessibility labels on swatches and for any interface that lists colors.
aliases: [AXNameFromColor, color name for VoiceOver, describe a color]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-convenience pp.289-292]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# AXNameFromColor

A global function that returns a human-readable name for a `CGColor` [@a11y-convenience p.290]. Both `UIColor` and SwiftUI's `Color` expose a `cgColor`, so it serves both frameworks [@a11y-convenience p.290].

## When to use

- If a VoiceOver user needs to know a color (a swatch, a color picker's current color) → set the element's label or value from this function. [@a11y-convenience p.290]
- If a text control shows the color's name → use the same call. [@a11y-convenience p.290]
- If an app lists, draws or sketches with colors → use it to label them in plain language; this is not only for accessibility. [@a11y-convenience pp.290-292]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `AXNameFromColor(_:)` | function, `(CGColor) -> String` | Returns the color's name | [@a11y-convenience p.290] |
| `.cgColor` | property of `UIColor` and `Color` | Supplies the argument | [@a11y-convenience p.290] |

## Example

Get the color reference from either framework's color type and pass it on [@a11y-convenience p.290]; [full listing](../raw/chapters/a11y-convenience.md#p290). The book's demo shows a label that follows a color picker: it read "Dark Blue" for the starting blue and "Purple" for a light purple [@a11y-convenience p.291].

```swift
// UIKit
let blue: UIColor = .blue

// SwiftUI
let blue: Color = .blue

// CGColorRef access looks identical for both types
let blueColorRef = blue.cgColor

// Finally, pass it off to the function
let colorName: String = AXNameFromColor(blueColorRef)
```

## Gotchas

- `.cgColor` can return `nil`, often for dynamic colors that change at run time. Handle that case and supply a sensible value. [@a11y-convenience p.292]
- The book's own sample passes `.cgColor` straight in without such a check. [@a11y-convenience pp.290-292]
- The function takes a `CGColorRef`, which the book names for the `CGColor` parameter. [@a11y-convenience p.290]
- **Not in the book:** which framework to import, whether the name follows the device language, and how fine the names are beyond the examples (Blue, Dark Magenta, Vibrant Cyan). [@a11y-convenience pp.290-292]

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks SwiftUI's `Color.cgColor` deprecated (iOS 27.3, in beta on the check date). It is `nil` for dynamic colors such as asset-catalog colors; to evaluate all kinds of colors, Apple points to `resolve(in:)` (iOS 17), whose resolved color has a non-optional `cgColor`. `UIColor.cgColor` is not optional. ([Apple: Color.cgColor](https://developer.apple.com/documentation/swiftui/color/cgcolor), [Apple: resolve(in:)](https://developer.apple.com/documentation/swiftui/color/resolve(in:)), [Apple: Color.Resolved.cgColor](https://developer.apple.com/documentation/swiftui/color/resolved/cgcolor), [Apple: UIColor.cgColor](https://developer.apple.com/documentation/uikit/uicolor/cgcolor), checked 2026-12-01)
- **Book gap:** `AXNameFromColor(_:)` is part of the Accessibility framework (iOS 14) and returns a localized description of the color. `UIColor` offers the same kind of description as `accessibilityName` (iOS 14), and in SwiftUI the interpolation `"\(accessibilityName: color)"` (iOS 18) puts one into a string for any accessibility modifier. ([Apple: AXNameFromColor(_:)](https://developer.apple.com/documentation/accessibility/axnamefromcolor(_:)), [Apple: UIColor.accessibilityName](https://developer.apple.com/documentation/uikit/uicolor/accessibilityname), [Apple: appendInterpolation(accessibilityName:)](https://developer.apple.com/documentation/swiftui/localizedstringkey/stringinterpolation/appendinterpolation(accessibilityname:)), [Apple: Accessibility updates](https://developer.apple.com/documentation/updates/accessibility), checked 2026-12-01)

## Related

- [Labels, hints and values](accessibility-labels-hints-values.md): where the returned name goes on an element
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): other color-related accessibility concerns
