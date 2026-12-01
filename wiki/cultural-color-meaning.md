---
type: topic
title: Color meaning across cultures
summary: "A color does not mean the same thing everywhere. Check each meaningful color per territory, pair color with an icon, and pick a color such as success by locale where meanings differ."
aliases: [color meaning by region, locale-dependent color, success color, regional color]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-localization p.778, ux-localization pp.789-790, design-color pp.537-538]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Color meaning across cultures

What a color stands for depends on the territory. In Western cultures red usually signals danger; elsewhere it can feel calming or mark a good outcome, and in Chinese it usually means something happy [@design-color p.538; @ux-localization p.789]. Any color that carries a meaning, such as success or deletion, needs checking against every territory the app supports [@ux-localization p.778].

## Rules

- For each color that stands for a result (green for success, red for deletion), work out why you use it, then check that it means the same in each territory you support. [@ux-localization p.778]
- Don't let color carry a meaning on its own; pair it with an icon, such as a trash can on a delete action. [@design-color p.538]
- If a meaning maps to different colors by territory → you can name the meaning in code and return the territory's color from a computed property that checks the device's locale, as the book's `success` color does. [@ux-localization pp.789-790]

## How it works

The book borrows Apple's term "semantic colors" for a color picked by the feeling it should give, not by its value: a `success` color, say, that differs by locale [@ux-localization pp.789-790]. Apple's own semantic colors are on [Semantic colors](semantic-colors.md).

| Color | Usual meaning in the book's examples | Where it differs | Page |
|---|---|---|---|
| Red | Danger and deletion, in the United States and the West | Something happy in Chinese; calming or positive in other territories | [@ux-localization p.778; @ux-localization p.789; @design-color p.538] |
| Green | Success, usually | not shown | [@ux-localization p.778] |

## Implementation

The cited pages show no SwiftUI code for a locale-dependent color.

### UIKit

A `success` color that is red for the `zh_CN` locale and green for every other one [@ux-localization pp.789-790]; [full listing](../raw/chapters/ux-localization.md#p790).

```swift
extension UIColor {
    var success: UIColor {
        get {
            if Locale.current.identifier == "zh_CN" {
                return .red
            } else {
                return .green
            }
        }
    }
}
```

## Pitfalls

- Your colors may not be seen as you chose them anyway: color-blind users perceive them differently, and the Color Filter setting tints the screen. One more reason to pair color with an icon. [@design-color pp.537-538]
- **Not in the book:** the call site. As printed, `success` is an instance property (`var` in the extension, not `static var`), and p.790 doesn't show how a view reads it. [@ux-localization p.790]
- **Not in the book:** a list of color meanings by territory. p.778 leaves the research to you, and the sample checks a single identifier, `zh_CN`, sending every other locale to green. [@ux-localization p.778; @ux-localization p.790]

## How to test

Running the app in another region without changing the device is on [Testing other languages and regions](testing-localization.md).

## Related

- [Internationalization](internationalization.md): the other touchpoints, text, units, copy and icons
- [Semantic colors](semantic-colors.md): Apple's role-named colors and the asset catalog
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): non-color cues and the color settings users turn on
- [Testing other languages and regions](testing-localization.md): seeing the app in another territory
- Playbooks and checklists that use this page: [Localization checklist](localization-checklist.md), [Localize an app](localize-an-app.md)
