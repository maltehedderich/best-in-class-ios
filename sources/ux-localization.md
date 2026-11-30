---
type: source
id: ux-localization
title: "Localization and Internationalizations"
book: ux
pages: [774, 791]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Localization and Internationalizations

Raw text: [raw/chapters/ux-localization.md](../raw/chapters/ux-localization.md) · Digest: [meta/digests/ux-localization.json](../meta/digests/ux-localization.json)

## Summary

Internationalization means designing an app for a global audience; localization, the translation of its interface, is its highest-impact part. The chapter walks through the touchpoints (text alignment and length, the meaning of colors, tone and spelling of copy, icons) and then through techniques: testing territories with SwiftUI layout-direction previews, Xcode launch arguments and region-specific schemes, locale-correct units with `Measurement` and `MeasurementFormatter`, per-language speech with `accessibilitySpeechLanguage`, natural alignment, text that grows and `readableContentGuide`, and locale-dependent semantic colors. It closes with advice to localize one area at a time. It assumes familiarity with Xcode schemes, Auto Layout, SwiftUI environment values and Dynamic Type.

## Three Key Takeaways

1. Apps can be used anywhere in the world, so avoid building architecture and design around a single demographic. [@ux-localization p.791]
2. Treat going global as real work; do not release in every territory merely because the App Store allows it. [@ux-localization p.791]
3. Plan localization and internationalization from the start, as with accessibility, and the process stays fairly smooth. [@ux-localization p.791]

## Section map

| Section | Page |
|---|---|
| [Internationalization Touchpoints](../raw/chapters/ux-localization.md#p776) | 776 |
| [Text](../raw/chapters/ux-localization.md#p776) | 776 |
| [Color](../raw/chapters/ux-localization.md#p778) | 778 |
| [Written Copy and Inconography](../raw/chapters/ux-localization.md#p778) | 778 |
| [Tips](../raw/chapters/ux-localization.md#p779) | 779 |
| › [Testing for Different Territories](../raw/chapters/ux-localization.md#p779) | 779 |
| › [Handling Measurements](../raw/chapters/ux-localization.md#p784) | 784 |
| › [Having Siri Speak Individual Languages](../raw/chapters/ux-localization.md#p787) | 787 |
| › [Handling Text Across Locales](../raw/chapters/ux-localization.md#p787) | 787 |
| › [Semantic Colors for Territories](../raw/chapters/ux-localization.md#p789) | 789 |
| › [Localize Piecemeal](../raw/chapters/ux-localization.md#p790) | 790 |
| [Three Key Takeaways](../raw/chapters/ux-localization.md#p791) | 791 |

## Notes

- The text gives `-AppleLocale (en-AU)` as the locale launch argument, but the screenshot of the scheme editor shows `-AppleLanguages (es)`. [@ux-localization p.781]
- The text tells the reader to edit "Application Region" under Run > Options; the screenshot labels that setting "App Region". [@ux-localization p.783]
- The printed output comments for the `Measurement` examples are inconsistent: 100 miles is shown as "160,934 km", the Arabic result for 10 miles reads 390.61 km, and the `NumberFormatter` example switches from "0,322 km" to "0.321868 km". Treat them as illustrative. [@ux-localization pp.784-786]

## Derived pages

<!-- generated:derived -->
_No wiki page cites this chapter yet._
<!-- /generated:derived -->
