---
type: topic
title: Differentiate Without Color, Invert Colors and Increase Contrast
summary: "Add a non-color cue such as an icon, replace custom colors that invert badly with adaptive ones, and observe the contrast and grayscale settings in custom UI."
aliases: [accessibilityDifferentiateWithoutColor, accessibilityInvertColors, accessibilityIgnoresInvertColors, Smart Invert, Increase Contrast, darker system colors, grayscale, color blind]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-preferences pp.278-282, a11y-notifications pp.259-261, design-color pp.537-538]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Differentiate Without Color, Invert Colors and Increase Contrast

Four settings change how users see your colors: Differentiate Without Color, Invert Colors, Increase Contrast and Grayscale [@a11y-preferences p.278; @a11y-preferences p.280; @a11y-notifications pp.259-260]. Not everyone perceives a color the way you intended, and users can apply a color tint with the Color Filter option, so the colors you pick may not be the ones they see [@design-color pp.537-538].

## Rules

- Never let color alone carry meaning; pair it with an icon, such as a trash can on a delete action. Color meanings also differ by region: red signals danger in the West and something positive in China. [@a11y-preferences p.278; @design-color p.538]
- If Differentiate Without Color is on → give color-coded controls a cue beyond the color. The book adds a trash icon to a red "Remove from Order" button. [@a11y-preferences pp.278-280]
- If Invert Colors is on → look for custom colors and custom drawing that invert badly, and swap them for an adaptive color such as `.label`. [@a11y-preferences pp.280-281]
- Images should usually not be inverted; the book points to `UIView.accessibilityIgnoresInvertColors` for that. [@a11y-notifications p.261]
- If Increase Contrast is on (`UIAccessibility.isDarkerSystemColorsEnabled`) → raise the contrast of your interface elements. [@a11y-notifications pp.259-260]
- Check your palette with Increase Contrast and with Reduce Transparency on; where a color does not hold up, supply a different one for that case. [@design-color p.538]
- If Grayscale is on (`UIAccessibility.isGrayscaleEnabled`) → make the adjustments gray scale needs; the book leaves them open. [@a11y-notifications p.260]

## How it works

| Setting | UIKit property | UIKit notification | SwiftUI value | Page |
|---|---|---|---|---|
| Differentiate Without Color | not shown | not shown | `accessibilityDifferentiateWithoutColor` | [@a11y-preferences pp.278-279] |
| Invert Colors | `UIAccessibility.isInvertColorsEnabled` | `invertColorsStatusDidChangeNotification` | `accessibilityInvertColors` | [@a11y-notifications p.261; @a11y-preferences pp.280-281] |
| Increase Contrast | `UIAccessibility.isDarkerSystemColorsEnabled` | `darkerSystemColorsStatusDidChangeNotification` | not shown | [@a11y-notifications pp.259-260] |
| Grayscale | `UIAccessibility.isGrayscaleEnabled` | `grayscaleStatusDidChangeNotification` | not shown | [@a11y-notifications p.260] |

- The notification for Increase Contrast is named after darker system colors; the property is `isDarkerSystemColorsEnabled`. [@a11y-notifications pp.259-260]
- `accessibilityInvertColors` reports Smart Invert, which works like Classic Invert except that it leaves media and videos alone. [@a11y-preferences p.280]
- In UIKit, subscribe to the notification and read the property in the handler, as on [Reacting to accessibility settings](accessibility-preferences.md). [@a11y-notifications pp.259-261]

## Implementation

### SwiftUI

With Differentiate Without Color on, the red button gets a trash symbol [@a11y-preferences p.279]; [full listing](../raw/chapters/a11y-preferences.md#p279):

```swift
// Adapted from [@a11y-preferences p.279]
@Environment(\.accessibilityDifferentiateWithoutColor) var axDifferentiateWithoutColorOn
// …
Button(action: {}) {
    Label("Remove from Order", systemImage:axDifferentiateWithoutColorOn ? "trash" : "")
        .font(.system(size: 14, weight: .bold))
}
.tint(.red)
.buttonStyle(.borderedProminent)
```

With Invert Colors on, the gift card row drops its `.indigo` for the label color [@a11y-preferences pp.280-281]; [full listing](../raw/chapters/a11y-preferences.md#p281):

```swift
// Adapted from [@a11y-preferences p.281]
@Environment(\.accessibilityInvertColors) var axInvertColorsOn
private let labelColor: Color = Color(UIColor.label)
// …
Text("\(Image(systemName: "giftcard.fill")) Fruits and Veggies")
    .foregroundColor(axInvertColorsOn ? labelColor : .indigo)
    .fontWeight(.medium)
```

### UIKit

The book's UIKit code for these settings is the notification handler, with the work left as comments; the Invert Colors one [@a11y-notifications p.261]:

```swift
let invertedColorsChanged = axPublisher.invertedColorStatusChanged
    .sink { _ in
        if UIAccessibility.isInvertColorsEnabled {
            // Perform anything that might be effected by this,
            // For example images typically should ignore this
            // By using UIView.accessibilityIgnoresInvertColors
        } else {
            // Apply normal interface elements
        }
}
```

## Pitfalls

- **Not in the book:** `accessibilityIgnoresInvertColors` appears only in a code comment; no sample sets it, on a `UIView` or in SwiftUI. [@a11y-notifications p.261]
- **Not in the book:** the Increase Contrast and Grayscale samples only carry comments ("Increase the contrast of interface elements", "Perform any considerations for gray scale"); what to change is not shown. [@a11y-notifications p.260]
- **Not in the book:** the pages name no API to observe Differentiate Without Color in UIKit. [@a11y-preferences pp.278-279; @a11y-notifications pp.259-261]
- **Not in the book:** with the setting off, the trash sample passes an empty string as `systemImage`; the page does not say what `Label` shows for it. [@a11y-preferences p.279]

## Since the book

- **Book gap:** In UIKit, read Differentiate Without Color from `UIAccessibility.shouldDifferentiateWithoutColor` and observe `differentiateWithoutColorDidChangeNotification`. ([Apple: shouldDifferentiateWithoutColor](https://developer.apple.com/documentation/uikit/uiaccessibility/shoulddifferentiatewithoutcolor), [Apple: differentiateWithoutColorDidChangeNotification](https://developer.apple.com/documentation/uikit/uiaccessibility/differentiatewithoutcolordidchangenotification), checked 2026-12-01)
- **Book gap:** To keep a view out of Smart Invert, set `accessibilityIgnoresInvertColors` to `true` on a `UIView` (it covers the subviews too), or apply `accessibilityIgnoresInvertColors(_:)` in SwiftUI. ([Apple: UIView.accessibilityIgnoresInvertColors](https://developer.apple.com/documentation/uikit/uiview/accessibilityignoresinvertcolors), [Apple: accessibilityIgnoresInvertColors(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityignoresinvertcolors(_:)), checked 2026-12-01)
- **Book gap:** For Increase Contrast, the HIG says to prefer system colors, which adapt on their own, and to offer a higher-contrast color scheme where your colors miss the minimum contrast. Where only colors or images differ, put the increased-contrast variants in the asset catalog; for anything else, SwiftUI reports the setting as `colorSchemeContrast`, with the value `.increased`. Apple's pages give no guidance for Grayscale. ([Apple: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), [Apple: colorSchemeContrast](https://developer.apple.com/documentation/swiftui/environmentvalues/colorschemecontrast), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)` deprecated (iOS 27.3, in beta on the check date) in favor of `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), checked 2026-12-01)

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): the read-then-observe pattern behind each row of the table
- [Color contrast](color-contrast.md): the contrast ratio to aim for and how to check it
- [Semantic colors](semantic-colors.md): asset catalog colors with light, dark and high-contrast values
- [Bold Text and Button Shapes](bold-text-and-button-shapes.md): the other display settings that change custom controls
- [AXNameFromColor](axnamefromcolor.md): naming a color in words when the color itself carries information
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): every SwiftUI accessibility setting read through `@Environment`
- [Color meaning across cultures](cultural-color-meaning.md): how the meaning of a color changes across cultures
- [UIAccessibility notifications](uiaccessibility-notifications.md): every UIKit accessibility notification
- Playbooks that use this page: [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md)
