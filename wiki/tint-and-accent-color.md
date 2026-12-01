---
type: topic
title: Tint and accent color
summary: "iOS applies the app's tint in several places, such as the back button. The brand's primary color is likely a good fit; consider reusing it for primary buttons."
aliases: [tint color, accent color, brand color, primary button color]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-color pp.536-537]
currency: unchecked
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

## Related

- [Color starts with typography](color-hierarchy.md): the tint on rows that lead somewhere, so they read as tappable
- [Semantic colors](semantic-colors.md): one named color with light, dark and accessibility values
- [SFSafariViewController](sfsafariviewcontroller.md): matching the Safari view's bars to the app's tint
- [App themes](app-themes.md): what an app-wide theme costs and when to decide on one
- [SF Symbols rendering modes](sf-symbols-rendering-modes.md): the rendering modes, with SwiftUI and UIKit recipes
