---
type: topic
title: Tint and accent color
summary: "iOS applies the app's tint in several places, such as the back button. The brand's primary color is likely a good fit; consider reusing it for primary buttons."
aliases: [tint color, accent color, brand color, primary button color]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-color pp.536-537]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Tint and accent color

iOS apps have a tint color, and the system applies it in several places; the back button in the navigation bar is one of them [@design-color p.536]. The tint is where the book brings the brand into an app's colors [@design-color p.536]. Use this page when you choose the app's tint or style its primary buttons.

## Rules

- The book calls the tint a great place for your brand: the brand's primary color, whatever it is, likely suits it. [@design-color p.536]
- If the tint gets separate values for light and dark mode → keep the two close; they should not drift apart too far. [@design-color p.536]
- If accessibility settings or dark mode need other values → give the tint separate values, as for any [semantic color](semantic-colors.md). [@design-color p.536]
- If the tint is your brand color → consider reusing it as the fill or the text color of primary buttons; the author likes to. [@design-color pp.536-537]

## Examples

- **Shortcuts:** the back button in the system's default blue. [@design-color p.536]
- **Fitness:** a green back button, and the same green on the share icon. [@design-color p.536]
- **Fitness+ workout screen:** the neon green tint fills the primary "Let's Go" button and colors the text of other actions, such as Preview and Listen in Music. [@design-color pp.536-537]

## Pitfalls

- **Not in the book:** how the tint is set, in UIKit or SwiftUI; these pages show only screenshots. [@design-color pp.536-537]
- **Not in the book:** how "tint" and "accent color" differ. The section title names both; the text uses only the tint. [@design-color p.536]
- **Not in the book:** how far the light and dark values may differ before they drift too far. [@design-color p.536]

## Since the book

- **iOS 26:** On Liquid Glass toolbars and tab bars, symbols and text follow a monochromatic scheme by default, darker over light content and lighter over dark; the navigation bar, where the book shows the tinted back button, is such a toolbar. The HIG asks you to apply color sparingly on Liquid Glass and to emphasize a primary action by coloring its background, as the system does with the accent color behind prominent buttons such as Done. ([Apple: Color](https://developer.apple.com/design/human-interface-guidelines/color), [Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), checked 2026-12-01)
- **HIG, 2026-09:** Apply the accent color judiciously: minimize it on controls, use it for primary actions or status indicators such as badges and the selected tab, and consider moving the brand color into the content layer beneath Liquid Glass controls. In an app with colorful content, prefer monochromatic bars or an accent color that differs clearly; with mostly monochromatic content, the brand color as accent color can work well. ([Apple: Branding](https://developer.apple.com/design/human-interface-guidelines/branding), [Apple: Color](https://developer.apple.com/design/human-interface-guidelines/color), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks the SwiftUI `accentColor(_:)` modifier deprecated; use the asset catalog's accent color or `tint(_:)`. ([Apple: accentColor(_:)](https://developer.apple.com/documentation/swiftui/view/accentcolor%28_:%29), checked 2026-12-01)
- **Book gap:** Set the app's tint as the `AccentColor` color set in the asset catalog (named in the Global Accent Color Name build setting), with light, dark and high-contrast values if needed. Override it for part of the interface with `tint(_:)` in SwiftUI or `tintColor` on a `UIView`; read it as `Color.accentColor` or `UIColor.tintColor`. ([Apple: Specifying your app's color scheme](https://developer.apple.com/documentation/xcode/specifying-your-apps-color-scheme), [Apple: tint(_:)](https://developer.apple.com/documentation/swiftui/view/tint%28_:%29-93mfq), [Apple: UIView.tintColor](https://developer.apple.com/documentation/uikit/uiview/tintcolor), checked 2026-12-01)

## Related

- [Color starts with typography](color-hierarchy.md): the tint on rows that lead somewhere, so they read as tappable
- [Semantic colors](semantic-colors.md): one named color with light, dark and accessibility values
- [SFSafariViewController](sfsafariviewcontroller.md): matching the Safari view's bars to the app's tint
- [App themes](app-themes.md): what an app-wide theme costs and when to decide on one
- [SF Symbols rendering modes](sf-symbols-rendering-modes.md): the rendering modes, with SwiftUI and UIKit recipes
