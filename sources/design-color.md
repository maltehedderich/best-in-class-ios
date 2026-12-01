---
type: source
id: design-color
title: "Color"
book: design
pages: [520, 541]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Color

Raw text: [raw/chapters/design-color.md](../raw/chapters/design-color.md) · Digest: [meta/digests/design-color.json](../meta/digests/design-color.json)

## Summary

Color on iOS comes down to three rules: get the text colors right, build hierarchy from color, and use few colors. The chapter starts from typography and the background behind it, then covers semantic colors defined in an asset catalog, dark mode (including elevated surfaces), app-wide themes versus a light/dark/system picker, the tint color, and accessibility and localization limits on color. It closes with SF Symbols and their monochrome, palette and hierarchical rendering styles. It names `UIUserInterfaceLevel` and the system color names (`labelColor`, `systemBackgroundColor`) but has no code, and assumes only basic familiarity with iOS interfaces.

## Three Key Takeaways

The chapter has no takeaways section; the points below come from its TL;DR.

- Decide the colors of heading, subheading, body and description text first, plus the background behind them; the rest of the palette follows. [@design-color pp.523-529]
- Make hierarchy with color: lighter shades for lower-ranked text, the tint for tappable items, soft grays to group content. [@design-color pp.524-527]
- Use fewer colors than on other platforms and do not overdo them. [@design-color pp.520-523]
- Define colors as semantic colors in the asset catalog with light, dark and high-contrast values, and design dark mode from the start. [@design-color pp.530-533]
- Use the brand color as the tint, never rely on color alone for meaning, check contrast, and color SF Symbols through their rendering styles. [@design-color pp.536-540]

## Section map

| Section | Page |
|---|---|
| [iOS is Unique](../raw/chapters/design-color.md#p522) | 522 |
| [Starting with Typography](../raw/chapters/design-color.md#p523) | 523 |
| [Semantic Colors](../raw/chapters/design-color.md#p530) | 530 |
| [Dark Mode](../raw/chapters/design-color.md#p532) | 532 |
| [Themes](../raw/chapters/design-color.md#p534) | 534 |
| [Tinting and Accent Colors](../raw/chapters/design-color.md#p536) | 536 |
| [Accessibility and Internationalization](../raw/chapters/design-color.md#p537) | 537 |
| [SF Symbols and Rendering Styles](../raw/chapters/design-color.md#p538) | 538 |

## Notes

- The text says system red has four variants (two default, two accessible), but the screenshot shows only the Default tab, so the accessible values are not visible. [@design-color pp.531-532]
- The elevation example (Mail compose sheet in dark mode) is hard to see in the screenshot; the text itself says so. [@design-color pp.533-534]
- A sentence in the accessibility list about the Color Filter setting is cut off at the page break and lacks end punctuation. [@design-color pp.537-538]

## Derived pages

<!-- generated:derived -->
- [App themes](../wiki/app-themes.md) (updated) · topic · pp.534-536
- [Color contrast](../wiki/color-contrast.md) · topic · p.533, pp.537-538
- [Color meaning across cultures](../wiki/cultural-color-meaning.md) · topic · pp.537-538
- [Color starts with typography](../wiki/color-hierarchy.md) · topic · pp.520-530
- [Dark Mode](../wiki/dark-mode.md) (updated) · topic · pp.532-534
- [Differentiate Without Color, Invert Colors and Increase Contrast](../wiki/accessibility-color-settings.md) (updated) · topic · pp.537-538
- [Semantic colors](../wiki/semantic-colors.md) (updated) · topic · pp.530-532
- [SF Symbols rendering modes](../wiki/sf-symbols-rendering-modes.md) (updated) · topic · pp.538-541
- [Tint and accent color](../wiki/tint-and-accent-color.md) (updated) · topic · pp.536-537
- [What the book covers and what it leaves out](../wiki/book-scope.md) (updated) · topic · p.541
- [Dark Mode checklist](../wiki/dark-mode-checklist.md) (updated) · checklist · pp.530-534
- [Design review checklist](../wiki/design-review-checklist.md) (updated) · checklist · pp.520-530, p.537
<!-- /generated:derived -->
