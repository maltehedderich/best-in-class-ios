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
- The `NumberFormatter` example's output comments switch from the French "0,322 km" to "0.321868 km", with a decimal point and six digits after setting four minimum significant digits; treat that output as illustrative. Two other outputs only look wrong: "160,934 km" for 100 miles is French decimal notation for 160.934 km, and the Arabic result for 10 miles, which reads ٣٩٠٫٦١ (390.61) in the extracted text, is 16.093 with its digits reversed, probably by right-to-left extraction. [@ux-localization pp.784-786]

## Derived pages

<!-- generated:derived -->
- [Color meaning across cultures](../wiki/cultural-color-meaning.md) · topic · p.778, pp.789-790
- [Internationalization](../wiki/internationalization.md) (updated) · topic · pp.774-779, pp.790-791
- [Text direction and length across languages](../wiki/text-direction-and-length.md) (updated) · topic · pp.776-778, pp.779-780, pp.787-789
- [Measurement and MeasurementFormatter](../wiki/measurement.md) (updated) · api · pp.784-787
- [Speech attributes for attributed strings](../wiki/accessibility-speech-attributes.md) (updated) · api · p.787
- [Localize an app](../wiki/localize-an-app.md) (updated) · playbook · pp.774-791
- [Localization checklist](../wiki/localization-checklist.md) (updated) · checklist · pp.774-791
- [Launch arguments](../wiki/launch-arguments.md) (updated) · tool · pp.780-783
- [Testing other languages and regions](../wiki/testing-localization.md) (updated) · tool · pp.779-784
<!-- /generated:derived -->
