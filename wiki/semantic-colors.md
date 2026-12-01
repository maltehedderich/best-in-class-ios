---
type: topic
title: Semantic colors
summary: "Name colors by role, not by value. Use the system's semantic colors and define your own in an asset catalog with light, dark and high-contrast values."
aliases: [labelColor, systemBackgroundColor, dynamicProvider, asset catalogs, color set, dynamic colors, system colors, named colors, custom colors for Dark Mode, colorSchemeContrast]
domains: [design, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-color pp.530-532, tech-dark-mode p.1104, tech-dark-mode pp.1106-1109]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Semantic colors

A semantic color says what it is for ("label", "secondaryLabel") instead of what it is ("red", "#FFFFFF", an HSL value); iOS has worked this way since iOS 13 [@design-color p.530]. Such colors adapt to Dark Mode by themselves, which is why an app built on them is practically done with Dark Mode [@tech-dark-mode p.1104; @tech-dark-mode p.1107]. Use this page whenever you pick a color for text, a background or a custom control, or define a brand color.

## Rules

- When you design, opt to keep colors in terms of semantic colors, named by role rather than by value. Even a specific gray you like can be packaged as a semantic color. [@design-color pp.530-531]
- Start from the semantic colors iOS ships; there are many, and they adapt to the color scheme and to accessibility settings without extra work. [@design-color p.530]
- Prefer the colors whose names begin with `system`, in `UIColor` and `Color` alike. They follow Dark Mode, basic ones such as `.systemRed` included. [@tech-dark-mode p.1107]
- On custom controls, you likely have to set semantic colors yourself, each chosen for its purpose. System controls always adapt to the interface style on their own. [@tech-dark-mode p.1107]
- Think of a text color less as black and more as the best color for typography, whether Dark Mode is on or off. [@tech-dark-mode p.1107]
- Define your own colors in Xcode's asset catalog, the preferred way: one name carries the semantic meaning, a light and a dark value, and values for accessibility settings. [@design-color pp.530-531; @tech-dark-mode p.1107]
- Don't make one color per mode (`labelLightMode`, `labelDarkMode`, `labelHighContrastLightMode`, `labelHighContrastDarkMode`); that does not scale and is hard to reason about. [@design-color p.531]
- If a color must be computed in code → in UIKit, create it with `UIColor.init(dynamicProvider:)`, which returns a color for each trait collection; in SwiftUI, branch on `colorScheme`, or pass a `UIColor` into `Color`. [@tech-dark-mode pp.1108-1109]
- Check custom color pairs for readability; the book's minimum and target contrast ratios are on [Color contrast](color-contrast.md#rules). [@tech-dark-mode p.1109]
- If `colorSchemeContrast` is `.increased` → take it into account in your color choices, so the colors stay easy to read. [@tech-dark-mode p.1106]

## How it works

The system colors, as Xcode's color picker lists them and as the chapter's code spells them [@design-color p.530; @tech-dark-mode p.1104; @tech-dark-mode p.1107]:

| Color picker | In code | Page |
|---|---|---|
| `labelColor` | `.label` | [@design-color p.530; @tech-dark-mode p.1104] |
| `secondaryLabelColor`, `tertiaryLabelColor`, `quaternaryLabelColor` | not shown | [@design-color p.530] |
| `systemBackgroundColor` | `.systemBackground` | [@design-color p.530; @tech-dark-mode p.1107] |
| `secondarySystemBackgroundColor`, `tertiarySystemBackgroundColor` | not shown | [@design-color p.530] |
| `systemRedColor` | `.systemRed` | [@design-color p.530; @tech-dark-mode p.1107] |
| `systemBlueColor`, `systemGreenColor` and the other basic colors | not shown | [@design-color p.530] |
| `separatorColor`, `placeholderTextColor`, `linkColor` | not shown | [@design-color p.530] |

One asset catalog color holds up to four values [@design-color pp.530-531; @tech-dark-mode p.1108]:

| Swatch | Used for | Page |
|---|---|---|
| Any Luminosity, Normal Contrast ("Any Appearance" in the Dark Mode chapter) | light mode | [@design-color p.531; @tech-dark-mode p.1108] |
| Dark, Normal Contrast | dark mode | [@design-color p.531; @tech-dark-mode p.1108] |
| Any Luminosity, High Contrast | light mode with higher contrast | [@design-color p.531] |
| Dark, High Contrast | dark mode with higher contrast | [@design-color p.531] |

Apple does the same for its own basic colors: system red comes in four variants, a light and a dark one by default and two more for accessibility. The book's table gives red as R255 G59 B48 in light and R255 G69 B58 in dark [@design-color pp.531-532].

## Implementation

### SwiftUI

Read the color scheme from the environment and choose the color from it [@tech-dark-mode p.1109]. The snippet is as printed; see Pitfalls.

```swift
@Environment(\.colorScheme) private var scheme

Text("Hey there!)
    .foregroundColor(scheme == .dark ? .white : .black)
```

### UIKit

A dynamic provider returns a color for each trait collection. The book's sample inverts the usual mapping on purpose, white in Dark Mode and black otherwise [@tech-dark-mode pp.1108-1109]; [full listing](../raw/chapters/tech-dark-mode.md#p1108).

```swift
// Adapted from [@tech-dark-mode pp.1108-1109]
view.backgroundColor = .adaptiveFill

extension UIColor {
    static var adaptiveFill: UIColor {
        UIColor.init { traitCollection in
            if traitCollection.userInterfaceStyle == .dark {
                return .white
            } else {
                return .black
            }
        }
    }
}
```

Reading the style itself, and reacting when it changes, is on [Reading the interface style](interface-style.md).

## Pitfalls

- The prose names `.systemLabel` as an adaptive color; the chapter's code uses `.label`, which this page follows. [@tech-dark-mode p.1104; @tech-dark-mode p.1107]
- The SwiftUI snippet's string literal, `"Hey there!)`, is not closed as printed. [@tech-dark-mode p.1109]
- The table of system colors shows only its Default tab, so the accessible variants of red are not visible. [@design-color pp.531-532]
- **Not in the book:** the line of code that loads an asset catalog color by name, in UIKit or SwiftUI. The pages show the color set only in Xcode. [@design-color p.531; @tech-dark-mode pp.1107-1108]
- **Not in the book:** how to add the high-contrast swatches. The Dark Mode chapter's screenshot shows a High Contrast option, unchecked, in the inspector; the text does not mention it. [@design-color p.531; @tech-dark-mode p.1108]
- **Not in the book:** what to change when `colorSchemeContrast` is `.increased`; no sample reads it. [@tech-dark-mode p.1106]

## How to test

Run the app and switch Dark Mode on and off while you watch the screen: backgrounds and label colors should flip at once [@tech-dark-mode p.1107]. The ways to switch it are on [Dark Mode](dark-mode.md#how-to-test).

## Since the book

- **HIG, 2025-06:** Apple updated the system color values in June 2025 and says not to hard-code them, because they may change from release to release. Apply system colors through the APIs (`Color`, `UIColor`) instead of copying the RGB values above; each system color still has default and increased-contrast values for light and dark. ([Apple: Color](https://developer.apple.com/design/human-interface-guidelines/color), checked 2026-12-01)
- **iOS 26:** The HIG asks for a light and a dark value for every custom color, even in an app that ships in one appearance, to support Liquid Glass adaptivity, and for an increased-contrast option of each that differs markedly. ([Apple: Color](https://developer.apple.com/design/human-interface-guidelines/color), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)`, which the SwiftUI snippet uses, deprecated; use `foregroundStyle(_:)`. ([Apple: foregroundColor](https://developer.apple.com/documentation/swiftui/view/foregroundcolor%28_:%29), checked 2026-12-01)
- **Book gap:** Load an asset catalog color by name with `Color(_:bundle:)` in SwiftUI or `UIColor(named:)` in UIKit. The color resolves to the matching variant when it is drawn, so you need not recreate it when the appearance changes. In Xcode, the Appearances field of the Attributes inspector adds the dark well, and the High Contrast checkbox adds the high-contrast wells. ([Apple: Color init(_:bundle:)](https://developer.apple.com/documentation/swiftui/color/init%28_:bundle:%29), [Apple: UIColor init(named:)](https://developer.apple.com/documentation/uikit/uicolor/init%28named:%29), [Apple: Specifying your app's color scheme](https://developer.apple.com/documentation/xcode/specifying-your-apps-color-scheme), [Apple: Supporting Dark Mode in your interface](https://developer.apple.com/documentation/uikit/supporting-dark-mode-in-your-interface), checked 2026-12-01)
- **Book gap:** `colorSchemeContrast` is read-only and follows the Increase Contrast setting. Apple says that if you only need different colors for higher contrast, supply them as the high-contrast variants in the asset catalog instead of reading the value. ([Apple: colorSchemeContrast](https://developer.apple.com/documentation/swiftui/environmentvalues/colorschemecontrast), checked 2026-12-01)

## Related

- [Dark Mode](dark-mode.md): designing the dark appearance, elevation and dark image variants
- [Color starts with typography](color-hierarchy.md): choosing the text and background colors you then name here
- [Reading the interface style](interface-style.md): `traitCollection`, `colorScheme` and style changes
- [Color contrast](color-contrast.md): checking each text and background pair
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): the accessibility settings these colors have to survive
- [Color meaning across cultures](cultural-color-meaning.md): colors whose meaning changes from region to region
- [Tint and accent color](tint-and-accent-color.md): the app's tint and where iOS applies it
- Checklists that use this page: [Dark Mode checklist](dark-mode-checklist.md)
