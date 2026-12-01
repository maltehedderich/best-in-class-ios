---
type: topic
title: Internationalization
summary: "Design for a global audience from the start: text direction and length, the meaning of colors, tone and spelling, icons. In a mature app, localize one area at a time."
aliases: [i18n, localization, l10n, territories, localize piecemeal, iconography]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-localization pp.774-779, ux-localization pp.790-791]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Internationalization

Internationalizing an app means designing it for a global audience. Localizing it, translating the interface for each place it ships in, is the most common part of that work and, the book says, may be the highest-impact one, but it is not all of it [@ux-localization p.776]. The book's reason to care: the App Store reaches over 175 countries in 40 languages, so every app takes part in a global market, even one that does not ship worldwide yet [@ux-localization p.775].

## Rules

- Don't fit the design or the architecture to one demographic. Assumptions that hold in the United States (red means danger, imperial units will do, a greeting needs little horizontal space) fail elsewhere. [@ux-localization pp.774-775; @ux-localization p.791]
- Plan for other territories from the start, as with accessibility; the book says the process then stays fairly smooth. [@ux-localization p.791]
- Localize the strings. Of all the steps, it does the most to win users in other territories. [@ux-localization p.777]
- Don't stop at translation: cover text alignment and length, the meaning of colors, units, the tone and spelling of copy, and icons too. [@ux-localization pp.775-779]
- Expect alignment and length to change by territory, and don't pin text to the left; the book sees almost no reason to. Detail: [Text direction and length across languages](text-direction-and-length.md). [@ux-localization p.777]
- Find out what each color stands for in every territory you support. Detail: [Color meaning across cultures](cultural-color-meaning.md). [@ux-localization p.778]
- Show units the locale's way. The book marks a number plus a fixed unit name ("miles remain.") wrong except in the United States, one of the last countries on the imperial system. Detail: [Measurement and MeasurementFormatter](measurement.md). [@ux-localization p.775]
- Slang and local idioms can stay. The book disagrees with the usual advice against them because they give an app personality, but asks for tact. [@ux-localization p.778]
- Spell words the territory's way ("color" or "colour"). The book's reasoning: users who see the small details done right trust the app with the big ones. [@ux-localization p.778]
- Rely on the system's alignment APIs and SF Symbols for icons next to text. They take care of most script differences, but not of what an icon means in a given context. [@ux-localization pp.778-779]
- Test early and often, all through the work. [@ux-localization p.779]
- If the project is mature → localize piecemeal: pick one self-contained experience, or one spot in the code, and build the approach there first. Once that architecture works, scale it to the rest of the app. [@ux-localization p.790]
- Don't release in every territory just because the App Store lets you; going global is real work. [@ux-localization p.791]

## How it works

The book's touchpoints, what changes from one territory to the next, and where each is covered:

| Touchpoint | What changes by territory | Page | Detail |
|---|---|---|---|
| Text | Reading direction (Arabic reads right to left) and string length (English against Russian) | [@ux-localization p.777] | [Text direction and length](text-direction-and-length.md) |
| Color | What a color means: deletion and danger in the West, often luck or joy in China for red | [@ux-localization p.775; @ux-localization p.778] | [Color meaning across cultures](cultural-color-meaning.md) |
| Units | Imperial in the United States, metric nearly everywhere else | [@ux-localization p.775] | [Measurement](measurement.md) |
| Written copy | Tone, slang, slogans, spelling | [@ux-localization p.778] | [Interface copy](interface-copy.md) |
| Icons | Alignment next to scripts such as Arabic, which is cursive and has no upper and lower case | [@ux-localization pp.778-779] | [SF Symbols](sf-symbols.md) |

## Examples

- One greeting, "Hi, I'm Jordan!", in English, Simplified Chinese, Indonesian, Japanese and Russian: the book's table of how the same short string changes from language to language. [@ux-localization p.775]
- A distance string that interpolates the number of miles left into "miles remain." is right only in the United States. [@ux-localization p.775]
- A red icon reads as deletion or a destructive outcome in the West; in China, red often stands for luck or joy. [@ux-localization p.775]

## Pitfalls

- Treating translation as the whole job, much as many developers treat VoiceOver support as the whole of accessibility. [@ux-localization p.776]
- A clever, edgy slogan that lands in your home territory can end up as nonsense elsewhere if it isn't localized. [@ux-localization p.778]
- **Not in the book:** how to localize the strings. p.777 calls it the biggest step, but the chapter shows no strings file and no localization API. [@ux-localization p.777]
- **Not in the book:** which icons need a different version for a territory; pp.778-779 leave the meaning of an icon in context to you. [@ux-localization pp.778-779]

Localized input labels, with `NSLocalizedString` and `LocalizedStringKey`, are on [Accessibility input labels](accessibility-input-labels.md).

## How to test

Previews in both reading directions, locale launch arguments and a scheme per region are on [Testing other languages and regions](testing-localization.md).

## Related

- [Text direction and length across languages](text-direction-and-length.md): natural alignment, text that grows, a readable width
- [Color meaning across cultures](cultural-color-meaning.md): a success color chosen by locale
- [Measurement and MeasurementFormatter](measurement.md): units, conversion and unit names that follow the locale
- [Testing other languages and regions](testing-localization.md): seeing the app in another territory without changing the device
- [Localize an app](localize-an-app.md): the order of work, step by step
- [Localization checklist](localization-checklist.md): the review before shipping a language
- [Interface copy](interface-copy.md): writing copy for the audience
- [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md): other values that follow the locale
- [Speech attributes for attributed strings](accessibility-speech-attributes.md): having a phrase spoken in its own language
- [Accessibility input labels](accessibility-input-labels.md): localizing the names Voice Control listens for
