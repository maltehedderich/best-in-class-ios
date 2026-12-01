---
type: api
title: Measurement and MeasurementFormatter
summary: "Store values as Measurement and format them with MeasurementFormatter so units, conversion and unit names follow the user's locale."
aliases: [Measurement, MeasurementFormatter, "converted(to:)", NumberFormatter, Locale, unit conversion, metric versus imperial]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-localization pp.784-787]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Measurement and MeasurementFormatter

`Measurement` is Foundation's type for a value with its unit, and `MeasurementFormatter` turns one into a string for a locale: it converts the unit, translates the unit's name and writes the number the locale's way [@ux-localization pp.784-786]. The book reaches for the pair whenever an app shows a distance or another unit [@ux-localization p.784].

## When to use

- If the app shows a distance or any other unit → keep it as a `Measurement` and format it with `MeasurementFormatter`, rather than the tempting number followed by a fixed unit name; 100 miles are not 100 kilometers. [@ux-localization p.784]
- If you'd otherwise branch by country (kilometers for Canada; a translated unit for Chinese; translated unit, digits and direction for Arabic) → let the formatter do it. [@ux-localization p.785]
- If you need only the number in another unit → `converted(to:)`. [@ux-localization p.786]
- If you need control over the digits → give the formatter a `NumberFormatter`. [@ux-localization p.786]

Dates, numbers and plurals inside sentences are on [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md).

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `Measurement(value:unit:)` | initializer | A value with its unit | [@ux-localization p.784] |
| `UnitLength` | type | Units of length; the samples use `.miles` and `.kilometers` | [@ux-localization p.784; @ux-localization p.786] |
| `MeasurementFormatter` | class | Formats a measurement for a locale | [@ux-localization p.784] |
| `unitStyle` | property | How the unit is written; the sample sets `.medium` | [@ux-localization p.784] |
| `locale` | property | The locale to format for; the device's locale unless you set one | [@ux-localization pp.784-785] |
| `string(from:)` | method | Returns the formatted measurement | [@ux-localization p.784] |
| `Locale(identifier:)` | initializer | A locale such as `"fr_FR"`, `"fr"`, `"zh"` or `"ar"` | [@ux-localization pp.784-786] |
| `converted(to:)` | method of `Measurement` | Converts to another unit: `miles.converted(to: .kilometers)`. The book credits `NSUnitConverter` with the conversion | [@ux-localization p.786] |
| `NumberFormatter` | class | Formats the number; the sample sets `minimumSignificantDigits` to 4 | [@ux-localization p.786] |
| `numberFormatter` | property of `MeasurementFormatter` | The number formatter used for the value | [@ux-localization p.786] |

## Example

The cited pages print Foundation code only, with no view around it. A distance kept in miles and formatted for France [@ux-localization p.784]; [full listing](../raw/chapters/ux-localization.md#p784).

```swift
// Adapted from [@ux-localization p.784]
private let distanceInMiles = 100.0

func distanceLeftExample() -> String {
    let miles = Measurement(value: distanceInMiles, unit: UnitLength.miles)

    let formatter = MeasurementFormatter()
    formatter.unitStyle = .medium
    formatter.locale = Locale(identifier: "fr_FR")

    // Returns 160,934 km to go
    return "\(formatter.string(from: miles)) to go."
}
```

The same 10 miles, formatted by one formatter per locale, as the book prints the results [@ux-localization pp.785-786]; [full listing](../raw/chapters/ux-localization.md#p785):

| Locale | Printed output | Page |
|---|---|---|
| `"fr"` | 16,093 km | [@ux-localization p.786] |
| `"zh"` | 16.093公里 | [@ux-localization p.786] |
| `"ar"` | ٣٩٠٫٦١ ﻛﻢ | [@ux-localization p.786] |

The next form hands the formatter a `NumberFormatter` for more digits [@ux-localization pp.786-787]; [full listing](../raw/chapters/ux-localization.md#p786).

```swift
// Adapted from [@ux-localization pp.786-787]
let distance = Measurement(value:0.2, unit: UnitLength.miles)

let frenchDistance = MeasurementFormatter()
frenchDistance.locale = Locale(identifier: "fr")

// 🇫🇷 -> 0,322 km
print("🇫🇷 -> \(frenchDistance.string(from: distance))")

let digitFormat = NumberFormatter()
digitFormat.minimumSignificantDigits = 4

frenchDistance.numberFormatter = digitFormat

// 🇫🇷 -> 0.321868 km
print("🇫🇷 -> \(frenchDistance.string(from: distance))")
```

## Gotchas

- The formatter uses the device's locale by default, as other formatters do. Set `locale` only to force one: the book forces `fr_FR` to get metric, and says a US device would print "100 miles to go." without it. [@ux-localization p.785]
- The Arabic output for 10 miles reads ٣٩٠٫٦١ (390.61) in the extracted chapter, against 16.093 km in French and Chinese for the same distance. Those are the digits of 16.093 in reverse order, so the extraction probably flipped the right-to-left run; the result is 16.093 km. [@ux-localization p.786]
- Once the `NumberFormatter` is set, the printed output changes from `0,322 km` to `0.321868 km`: more digits, and a period where the French result had a comma. The book doesn't explain the separator. Not run here. [@ux-localization pp.786-787]
- p.786 prints the `converted(to:)` line with a stray backtick after the closing parenthesis. [@ux-localization p.786]
- **Not in the book:** any unit other than length. p.785 says nearly every unit and every locale is available, but every sample uses `UnitLength`. [@ux-localization p.785]

## Since the book

- **iOS 15:** `Measurement.FormatStyle`, used through `formatted(_:)`, formats a measurement for the locale with `width`, `usage` (such as `.road`) and a number format, as an alternative to `MeasurementFormatter`, which is not deprecated. ([Apple: Measurement.FormatStyle](https://developer.apple.com/documentation/foundation/measurement/formatstyle), [Apple: formatted(_:)](https://developer.apple.com/documentation/foundation/measurement/formatted(_:)), checked 2026-12-01)
- **Book gap:** Other units are subclasses of `Dimension`, among them `UnitMass`, `UnitTemperature`, `UnitSpeed`, `UnitVolume` and `UnitDuration`; they work with `Measurement` and the formatters the same way. ([Apple: Dimension](https://developer.apple.com/documentation/foundation/dimension), [Apple: UnitTemperature](https://developer.apple.com/documentation/foundation/unittemperature), checked 2026-12-01)

## Related

- [Internationalization](internationalization.md): why units are one of the touchpoints
- [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md): the formatting of dates, numbers and counts in copy
- [Testing other languages and regions](testing-localization.md): running the app in another locale to check the output
- Playbooks and checklists that use this page: [Localization checklist](localization-checklist.md), [Localize an app](localize-an-app.md)
