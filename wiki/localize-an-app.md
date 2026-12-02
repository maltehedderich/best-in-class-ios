---
type: playbook
title: Localize an app
summary: "In a mature app, start with one area. Set up territory testing, then localize strings, fix text direction and length, format units, dates and numbers, check colors and copy, ship deliberately."
aliases: [translate the app, add a new language, localization workflow]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-localization pp.774-791, design-copy pp.547-551, ux-sf-symbols p.947]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Localize an app

When this playbook is done, the app reads right in another territory: its strings are translated, text runs in the language's direction and has room to grow, units and numbers follow the locale, and its colors and copy mean what you intended there. The book calls translation the most common part of internationalization and perhaps the highest-impact one, but not the whole of it [@ux-localization p.776]. Use it when you add a language or a territory, or before an app goes global.

## Before you start

- If the project is mature → localize piecemeal: pick one self-contained experience, or one spot in the code, and do steps 2 to 9 there first. Once that architecture works, scale it to the rest of the app in step 10. [@ux-localization p.790]
- If the app is new → plan for other territories from the start, as with accessibility; the book says the process then stays fairly smooth. [@ux-localization p.791]
- If the UI is SwiftUI → step 3 has no alignment to set, and step 1 can preview both reading directions. If it is UIKit → step 3 sets the alignment on each label, and the book prints no preview route for both directions. [@ux-localization pp.779-780; @ux-localization pp.787-788]
- The book's reasons, territory by territory, are on [Internationalization](internationalization.md).

## Steps

1. **Set up testing for other territories first.** Test early and often, all through the work. [@ux-localization p.779] SwiftUI previews take a layout direction from the environment, so preview each view in both. [@ux-localization pp.779-780] In either framework, add `-AppleLocale` or `-AppleLanguages` to the scheme's launch arguments, and give a region you test often its own scheme with Application Region set. [@ux-localization pp.780-783] See [Testing other languages and regions](testing-localization.md) and [Launch arguments](launch-arguments.md).
2. **Localize the strings.** It is the biggest single step toward users in other territories. [@ux-localization p.777] Run with `-NSShowNonLocalizedStrings` to find the strings you missed; see [Launch arguments](launch-arguments.md). [@ux-localization p.782] **Not in the book:** how to localize them; the chapter shows no strings file and no localization API. See [Internationalization](internationalization.md). [@ux-localization p.777]
3. **Make text follow the reading direction.** UIKit sets `textAlignment = .natural`; the book sees almost no reason ever to use `.left`. SwiftUI text follows the language direction on its own. [@ux-localization p.777; @ux-localization pp.787-788] Symbols such as `chevron.backward` adapt their direction for right-to-left languages out of the box. [@ux-sf-symbols p.947] The book's SwiftUI preview sample also picks an `arrow.uturn` glyph from the environment's `layoutDirection` [@ux-localization pp.779-780]; the book does not say whether that symbol flips on its own, so a manual swap may flip it twice: see [Text direction and length across languages](text-direction-and-length.md). Place icons next to text with the system's alignment APIs and SF Symbols, which handle most script differences but not what an icon means. [@ux-localization pp.778-779] Check with `-NSForceRightToLeftWritingDirection`. [@ux-localization p.782] **Not in the book:** a UIKit way to read the layout direction or flip a glyph; see [Text direction and length across languages](text-direction-and-length.md). [@ux-localization pp.779-780]
4. **Let text grow, and keep lines readable.** Give text room to grow so it doesn't truncate: "Tap here to complete your purchase" could lose its last word in Indonesian, and the largest accessibility text size can make a label's point size four times larger. Use scroll views, Auto Layout and the trait collection, or `ViewThatFits` and an `HStack` that becomes a `VStack` in SwiftUI. [@ux-localization p.788] Cap the line width with `readableContentGuide` in UIKit; in SwiftUI, the book suggests about 70% of the container's width. [@ux-localization pp.788-789] Check with `-NSDoubleLocalizedString`. [@ux-localization p.782] **Not in the book:** SwiftUI code for the 70% width; see [Text direction and length across languages](text-direction-and-length.md). [@ux-localization p.789]
5. **Format units with `Measurement`.** Don't put a number in front of a fixed unit name ("miles remain."); the book marks that wrong everywhere but the US. [@ux-localization p.775] Keep the value as a `Measurement` and format it with `MeasurementFormatter`, which uses the device's locale unless you set `locale` to force one. [@ux-localization pp.784-785] For the number alone in another unit, use `converted(to:)`. [@ux-localization p.786] **Not in the book:** any unit but length; every sample uses `UnitLength`. See [Measurement and MeasurementFormatter](measurement.md). [@ux-localization p.785]
6. **Format dates, numbers and counts for their context.** Pick the date format by context: where people select a date, try "Today", "Tomorrow" or "Yesterday"; for an event, include the time; over a long span, the weekday and the date within the month probably matter more than the time. [@design-copy pp.547-548] Start numbers and money from the styles iOS has built in; the currency style is localized. Decide how to round and how much detail money needs, since $1.2 and $1.2k are far apart. [@design-copy pp.548-549] Make the wording agree with the count. [@design-copy pp.549-550] **Not in the book:** the API behind each style, how to handle time zones, and plural forms in languages other than English; see [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md). [@design-copy pp.548-550]
7. **Check every color that carries a meaning.** Work out why you use it (green for success, red for deletion) and check that it means the same in each territory you support. [@ux-localization p.778] If a meaning needs another color somewhere → consider naming the meaning in code and picking the color by locale; the book's UIKit sample returns red for `zh_CN` and green elsewhere. [@ux-localization pp.789-790] The cited pages show no SwiftUI code for this. **Not in the book:** a list of color meanings by territory; see [Color meaning across cultures](cultural-color-meaning.md). [@ux-localization p.778]
8. **Review the copy for each territory.** Slang can stay if it is tactful, but a clever slogan can turn into nonsense when it isn't localized. Spell words the territory's way ("colour" or "color"). [@ux-localization p.778] See [Internationalization](internationalization.md).
9. **Have phrases in another language spoken in that language.** Optional: give the attributed string the `.accessibilitySpeechLanguage` key, so Siri reads a French phrase in French whatever the device's localization. [@ux-localization p.787] See [Speech attributes for attributed strings](accessibility-speech-attributes.md).
10. **Scale it, then ship deliberately.** Once the approach works in one area, carry it to the rest of the app. [@ux-localization p.790] Release in a territory because you did the work, not because the App Store lets you. [@ux-localization p.791] See [Internationalization](internationalization.md).

## Done when

- Run with `-NSShowNonLocalizedStrings`: no string stands out as unlocalized. [@ux-localization p.782]
- Run with `-NSDoubleLocalizedString`: no title, label or button is cut off. [@ux-localization p.782]
- In a right-to-left language, text aligns to the right and directional glyphs point the other way. [@ux-localization pp.779-780; @ux-localization p.788]
- With the region set to a metric territory, distances show in kilometers. [@ux-localization pp.784-785]
- The [Localization checklist](localization-checklist.md) passes for each language you ship.

## Since the book

- **iOS 27:** Step 1: `PreviewProvider` is deprecated; preview with the `#Preview` macro (`Preview(_:body:)`) and set `layoutDirection` (and `locale`, to preview a language) with `environment(_:_:)`. The scheme's menus are named App Language and App Region. See [Testing other languages and regions](testing-localization.md). ([Apple: PreviewProvider](https://developer.apple.com/documentation/swiftui/previewprovider), [Apple: Previewing localizations](https://developer.apple.com/documentation/xcode/previewing-localizations), [Apple: Testing localizations when running your app](https://developer.apple.com/documentation/xcode/testing-localizations-when-running-your-app), checked 2026-12-01)
- **Book gap:** Step 2: localize strings with a string catalog (`Localizable.xcstrings`), which Xcode fills from your code at each build; most SwiftUI strings inside views are localizable as they stand; elsewhere use a localizable API. See [Internationalization](internationalization.md). ([Apple: Localizing and varying text with a string catalog](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog), checked 2026-12-01)
- **HIG:** Step 3: align a paragraph (three or more lines) to match its own language, not the interface direction; one- and two-line text follows the current context. See [Text direction and length across languages](text-direction-and-length.md). ([Apple: Right to left](https://developer.apple.com/design/human-interface-guidelines/right-to-left), checked 2026-12-01)
- **iOS 15:** Step 5: `Measurement.FormatStyle`, through `formatted(_:)`, also formats a measurement for the locale; `MeasurementFormatter` is not deprecated. See [Measurement and MeasurementFormatter](measurement.md). ([Apple: Measurement.FormatStyle](https://developer.apple.com/documentation/foundation/measurement/formatstyle), [Apple: MeasurementFormatter](https://developer.apple.com/documentation/foundation/measurementformatter), checked 2026-12-01)
- **iOS 27:** Step 9: an SSML fragment (`accessibilitySpeechSSML`, or the `AXSpeechAttributeSSML` key) can set a range's language, pronunciation and pacing, and when present it takes precedence over the language attribute. See [Speech attributes for attributed strings](accessibility-speech-attributes.md). ([Apple: SpeechSSMLAttribute](https://developer.apple.com/documentation/foundation/attributescopes/accessibilityattributes/speechssmlattribute), [Apple: accessibilitySpeechSSML](https://developer.apple.com/documentation/foundation/attributescopes/accessibilityattributes/accessibilityspeechssml), [Apple: AXSpeechAttributeSSML](https://developer.apple.com/documentation/foundation/nsattributedstring/key/axspeechattributessml), checked 2026-12-01)

## Related

- [Internationalization](internationalization.md): what changes from one territory to the next, and why
- [Testing other languages and regions](testing-localization.md): previews in both directions, launch arguments and a scheme per region
- [Launch arguments](launch-arguments.md): every localization argument and what it shows
- [Text direction and length across languages](text-direction-and-length.md): natural alignment, text that grows, a readable width
- [Measurement and MeasurementFormatter](measurement.md): units, conversion and unit names by locale
- [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md): dates by context, number styles and plurals
- [Color meaning across cultures](cultural-color-meaning.md): a color chosen by locale
- [Speech attributes for attributed strings](accessibility-speech-attributes.md): speaking a phrase in its own language
- [Layouts that survive large text](dynamic-type-layout.md): stacks that flip, labels that wrap and scroll views when text grows
- [Localization checklist](localization-checklist.md): the review before you ship a language
- [Copy review checklist](copy-review-checklist.md): the review of the strings themselves
