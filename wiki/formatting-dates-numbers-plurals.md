---
type: topic
title: Dates, numbers and plurals in copy
summary: "Choose relative or full dates by context, start from the system's number and currency styles, and make the wording agree with the count."
aliases: [date formatting, currency formatting, pluralization, plural forms, relative dates, human-readable counts]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-copy pp.547-551, ux-loading-states pp.732-733]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Dates, numbers and plurals in copy

Apps are full of data, and the book calls formatting it correctly paramount [@design-copy p.547]. Three cases come up: dates, money and other numbers, and counts whose wording must be singular or plural [@design-copy pp.547-550]. Use this page whenever a label shows a date, an amount, a size or a count.

## Rules

- Format a date for the context it appears in. [@design-copy p.547]
- Where people select a date → consider words such as "Today", "Tomorrow" or "Yesterday" instead of the date itself. [@design-copy p.547]
- If the date belongs to creating an event → show the time as well, as Calendar's New Event sheet does. [@design-copy pp.547-548]
- If the view spans a long stretch of time → the time itself is not the issue; the weekday and the day of the month are probably more important. [@design-copy p.548]
- Watch time zones: the book says they make dates especially tricky to get right. [@design-copy p.548]
- For numbers and currency, start from the styles iOS has built in; designers can rely on them. [@design-copy p.548]
- Decide per context whether to round up or down, whether to show the currency symbol, and how much granularity the amount needs. [@design-copy p.549]
- Stop and think before you display money. A wrong format can hurt users badly: $1.2 and $1.2k are very different amounts. [@design-copy p.549]
- Use units and words people understand: "860 kilobytes fetched of 23,434 kilobytes" is lingo to many people. [@ux-loading-states pp.732-733]
- If a long load cannot show determinate progress → a count in the user's terms, such as "2 of 6 Workouts", still helps ([Loading states](loading-states.md)). [@ux-loading-states p.732]
- Adapt the copy to the count: when you show a plural set of items, include a pluralized version of the copy, as the browser's tab menu under Examples does. [@design-copy pp.549-550]
- Make singular items singular and plural items plural: never "One Minutes Remaining" or "1 items left". [@design-copy p.550; @ux-loading-states p.733]
- Let iOS APIs and Foundation's formatters produce the wording, so that labels read "1 item left" or "3 mb". [@ux-loading-states p.733]

## How it works

Out of the box, iOS formats the number 12.21 in ten styles. The book gives them as labels, not as API names [@design-copy pp.548-549]:

| Style | 12.21 shown as |
|---|---|
| No Style | 12 |
| Decimal | 12.21 |
| Currency | $12.21 (localized) |
| Percent | 1,221% |
| Scientific | 1.221E1 |
| Spell Out | twelve point two one |
| Ordinal | 12th |
| ISO Code | USD 12.21 |
| Plural | 12.21 US dollars |
| Accounting | $12.21 |

Which style to use, and how to round, is a question the book leaves to the designer, who knows the context best [@design-copy p.549]. Wrong plurals are a small thing, but the author calls getting them right a bit of polish that too many apps skip [@design-copy p.550]. A label that still reads "1 items left" at the end of a download does not inspire confidence [@ux-loading-states p.733].

## Examples

- **Calendar's New Event sheet:** Starts and Ends each show a date and a time (Mar 2, 2022, 8:00 AM to 9:00 AM). [@design-copy p.548]
- **A browser's tab menu with one, two and three tabs open:** with one tab the menu offers "Close This Tab"; with two or three it adds "Close Both Tabs" or "Close All 3 Tabs" above it. [@design-copy p.550]
- **A countdown that reaches its last minute** and reads "One Minutes Remaining". [@design-copy p.550]
- **A workout app downloading new content** that says "2 of 6 Workouts" where it cannot show determinate progress. [@ux-loading-states p.732]

## Pitfalls

- **Not in the book:** which API produces each of the ten styles; the chapter lists labels only. [@design-copy pp.548-549] Units with `MeasurementFormatter` are on [Measurement and MeasurementFormatter](measurement.md).
- **Not in the book:** which formatters to use for counts and sizes. The page points to "iOS APIs and Foundation's many formatters" and names none. [@ux-loading-states p.733]
- **Not in the book:** how to handle time zones. The chapter calls them tricky and stops there. [@design-copy p.548]
- **Not in the book:** relative wording beyond Today, Tomorrow and Yesterday in a date picker, or an API that produces it. [@design-copy p.547]
- **Not in the book:** plural forms of languages other than English. The tab menu shows English forms for one, two and many. [@design-copy p.550]

## How to test

- Ask how you yourself would feel about the dates as they are formatted. Are they understandable? Do they show enough, or not enough? [@design-copy p.548]
- Run every counted label through one, two and three items, and every countdown down to its last unit. The tab menu and the countdown are the book's cases. [@design-copy pp.549-550]

## Since the book

- **Book gap:** The ten styles are the cases of `NumberFormatter.Style`, set through `numberStyle`: `none`, `decimal`, `currency`, `percent`, `scientific`, `spellOut`, `ordinal`, `currencyISOCode`, `currencyPlural` and `currencyAccounting`. In Swift, the `FormatStyle` types (iOS 15: `IntegerFormatStyle`, `FloatingPointFormatStyle`, `Decimal.FormatStyle`, with currency and percent variants and rounding modifiers) do the same through `formatted(_:)`; since iOS 18 a currency format style takes a `notation(_:)` such as `compactName`. ([Apple: NumberFormatter.Style](https://developer.apple.com/documentation/foundation/numberformatter/style), [Apple: FormatStyle](https://developer.apple.com/documentation/foundation/formatstyle), [Apple: notation(_:)](https://developer.apple.com/documentation/foundation/decimal/formatstyle/currency/notation(_:)), [Apple: Foundation updates](https://developer.apple.com/documentation/updates/foundation), checked 2026-12-01)
- **Book gap:** For sizes, `ByteCountFormatter` turns a byte count into a localized "KB" or "MB" string; in Swift Apple suggests `ByteCountFormatStyle` instead. ([Apple: ByteCountFormatter](https://developer.apple.com/documentation/foundation/bytecountformatter), [Apple: ByteCountFormatStyle](https://developer.apple.com/documentation/foundation/bytecountformatstyle), checked 2026-12-01)
- **Book gap:** `doesRelativeDateFormatting` on `DateFormatter` replaces the date with a phrase such as "today" or "tomorrow", and the phrases available depend on the locale. `RelativeDateTimeFormatter` and `Date.RelativeFormatStyle` produce "1 hour ago" or "in 2 weeks"; Apple says to use those strings on their own, because embedding them in other strings may not be grammatical. `Date.FormatStyle` formats for the user's locale and current time zone; set its `timeZone` to show another. ([Apple: doesRelativeDateFormatting](https://developer.apple.com/documentation/foundation/dateformatter/doesrelativedateformatting), [Apple: RelativeDateTimeFormatter](https://developer.apple.com/documentation/foundation/relativedatetimeformatter), [Apple: Date.RelativeFormatStyle](https://developer.apple.com/documentation/foundation/date/relativeformatstyle), [Apple: Date.FormatStyle](https://developer.apple.com/documentation/foundation/date/formatstyle), checked 2026-12-01)
- **Book gap:** Languages have different plural rules. Since Xcode 15, string catalogs are Apple's recommended way to localize strings with plurals: Xcode adds plural variants for each language to strings with interpolated counts; before that, `stringsdict` files. ([Apple: Localizing strings that contain plurals](https://developer.apple.com/documentation/xcode/localizing-strings-that-contain-plurals), [Apple: Localizing and varying text with a string catalog](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog), checked 2026-12-01)

## Related

- [Interface copy](interface-copy.md): the wording around the data
- [Measurement and MeasurementFormatter](measurement.md): units that follow the user's locale
- [Loading states](loading-states.md): progress labels, and when to add text to a long load
- [Copy review checklist](copy-review-checklist.md): checks for dates, numbers and plurals in a review
- [Internationalization](internationalization.md): designing for a global audience from the start
- Playbooks that use this page: [Localize an app](localize-an-app.md)
