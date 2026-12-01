---
type: checklist
title: Localization checklist
summary: "Checks before shipping a language: strings localized, natural alignment, text that grows, readable width, locale-aware units, colors and copy checked per territory, launch-argument tests run."
aliases: [localization review, l10n QA, translation review]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-localization pp.774-791]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Localization checklist

Run this against the app, or the one area you localized first, before you ship it in a new language or territory. Dates, number styles and plurals in the copy are reviewed in the [Copy review checklist](copy-review-checklist.md); the order of the work is in [Localize an app](localize-an-app.md).

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app with a launch argument, a scheme or a preview; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation.

## Checks

### Strings and copy

- [ ] Every string the interface shows is localized. **Not in the book:** how to localize strings; the chapter shows no strings file and no API. [@ux-localization p.777] → [Internationalization](internationalization.md)
- [ ] **Run:** With `-NSShowNonLocalizedStrings`, no string shows up as unlocalized. [@ux-localization p.782] → [Launch arguments](launch-arguments.md)
- [ ] Slogans and clever lines are localized, so none ends up as nonsense in another language. [@ux-localization p.778] → [Internationalization](internationalization.md)
- [ ] Any slang or territory-specific phrasing is a deliberate choice and used with tact. [@ux-localization p.778] → [Internationalization](internationalization.md)
- [ ] Words are spelled the territory's way ("colour" or "color"). [@ux-localization p.778] → [Internationalization](internationalization.md)

### Text direction and length

- [ ] No UIKit label sets `textAlignment = .left`; text that should follow the language uses `.natural`. [@ux-localization p.777; @ux-localization pp.787-788] → [Text direction and length across languages](text-direction-and-length.md)
- [ ] A view that picks a directional glyph itself (a back arrow) chooses it from the layout direction; in SwiftUI it reads `layoutDirection` from the environment. **Not in the book:** a UIKit way to read the direction. [@ux-localization pp.779-780] → [Text direction and length across languages](text-direction-and-length.md)
- [ ] Icons next to text use the system's alignment APIs and SF Symbols wherever possible. [@ux-localization pp.778-779] → [Text direction and length across languages](text-direction-and-length.md)
- [ ] What each icon means was checked for the territories you ship to; alignment APIs and SF Symbols do not settle that. **Not in the book:** which icons need another version. [@ux-localization pp.778-779] → [Internationalization](internationalization.md)
- [ ] Text can grow instead of truncating: scroll views, Auto Layout and the trait collection in UIKit; `ViewThatFits` or an `HStack` that becomes a `VStack` in SwiftUI. [@ux-localization p.788] → [Text direction and length across languages](text-direction-and-length.md)
- [ ] Long text is held to a readable width: `readableContentGuide` in UIKit, about 70% of the container's width in SwiftUI. **Not in the book:** SwiftUI code for the 70%. [@ux-localization pp.788-789] → [Text direction and length across languages](text-direction-and-length.md)
- [ ] **Run:** With `-NSDoubleLocalizedString`, no title, label or button is cut off. [@ux-localization p.782] → [Launch arguments](launch-arguments.md), [Text direction and length across languages](text-direction-and-length.md)
- [ ] **Run:** With `-NSForceRightToLeftWritingDirection`, text reads right to left and lines up on the right. [@ux-localization p.782; @ux-localization p.788] → [Launch arguments](launch-arguments.md), [Text direction and length across languages](text-direction-and-length.md)
- [ ] **Run:** SwiftUI previews show each view in both layout directions, and directional glyphs flip. **Not in the book:** a UIKit preview for both directions. [@ux-localization pp.779-780] → [Testing other languages and regions](testing-localization.md)
- [ ] **Run:** At the largest accessibility text size, no translated string truncates. [@ux-localization p.788] → [Text direction and length across languages](text-direction-and-length.md)

### Units

- [ ] Distances and other measured values are kept as `Measurement` and formatted with `MeasurementFormatter`, never as a number in front of a fixed unit name ("miles remain."). **Not in the book:** units other than length. [@ux-localization p.775; @ux-localization pp.784-785] → [Measurement and MeasurementFormatter](measurement.md)
- [ ] The formatter's `locale` stays at its default, the device's locale, unless a screen must show one locale on purpose. [@ux-localization p.785] → [Measurement and MeasurementFormatter](measurement.md)
- [ ] Where only the number in another unit is needed, the code calls `converted(to:)`. [@ux-localization p.786] → [Measurement and MeasurementFormatter](measurement.md)
- [ ] **Run:** With a metric region (`-AppleLocale` or a scheme's Application Region), distances show in kilometers. [@ux-localization pp.781-785] → [Measurement and MeasurementFormatter](measurement.md), [Testing other languages and regions](testing-localization.md)

### Color

- [ ] Every color that stands for a result (green for success, red for deletion) was checked for what it means in each territory you ship to. **Not in the book:** a list of color meanings by territory. [@ux-localization p.778] → [Color meaning across cultures](cultural-color-meaning.md)
- [ ] A color whose meaning changes by territory is named for that meaning in code and chosen by locale in one place, as the book's `success` color is. [@ux-localization pp.789-790] → [Color meaning across cultures](cultural-color-meaning.md)

### Speech

- [ ] A phrase in a language other than the text around it carries the `.accessibilitySpeechLanguage` key, so Siri speaks it in that language. [@ux-localization p.787] → [Speech attributes for attributed strings](accessibility-speech-attributes.md)

### Testing and release

- [ ] The project can run in each territory you ship to: launch arguments such as `-AppleLocale` and `-AppleLanguages`, or a dedicated scheme with Application Region set for a region you test often. [@ux-localization pp.780-783] → [Testing other languages and regions](testing-localization.md), [Launch arguments](launch-arguments.md)
- [ ] **Run:** The app was run in each territory you ship to, early and throughout the work rather than once at the end. [@ux-localization pp.779-783] → [Testing other languages and regions](testing-localization.md)
- [ ] Each territory you ship to was prepared on purpose, not added because the App Store offers it. [@ux-localization p.791] → [Internationalization](internationalization.md)

## Related

- [Localize an app](localize-an-app.md): the order of the work this checklist reviews
- [Internationalization](internationalization.md): what changes from one territory to the next, and why
- [Text direction and length across languages](text-direction-and-length.md): natural alignment, text that grows, a readable width
- [Measurement and MeasurementFormatter](measurement.md): units, conversion and unit names by locale
- [Color meaning across cultures](cultural-color-meaning.md): a color chosen by locale
- [Testing other languages and regions](testing-localization.md): previews in both directions and a scheme per region
- [Launch arguments](launch-arguments.md): the localization arguments and the values they take
- [Speech attributes for attributed strings](accessibility-speech-attributes.md): speaking a phrase in its own language
- [Copy review checklist](copy-review-checklist.md): dates, number styles and plurals in the copy
