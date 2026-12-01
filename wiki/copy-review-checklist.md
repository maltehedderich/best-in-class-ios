---
type: checklist
title: Copy review checklist
summary: "Checks for interface text: audience fit, one voice, no developer-speak, verbs on controls, short explanations, correct dates, numbers and plurals."
aliases: [UX copy review, interface text review, UI strings review]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-copy pp.541-551, design-voice pp.447-449]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Copy review checklist

Run this against the strings of a screen or a flow (labels, buttons, alerts, error messages, explanations, formatted dates and amounts) before it ships, in code, in the string files or in the design file. The book treats copy as a design discipline whose mistakes people notice [@design-copy p.541].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app; if you have only the strings, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Audience and voice

- [ ] The wording fits the people the app is built for. [@design-copy pp.541-542] → [Interface copy](interface-copy.md)
- [ ] Where the audience is not clear, the text addresses a general audience: very direct, polite and simple. [@design-copy p.542] → [Interface copy](interface-copy.md)
- [ ] A failure or bug is reported in words for this app's audience; a grocery list app does not word it like a developer tool. [@design-copy pp.542-543] → [Interface copy](interface-copy.md)
- [ ] Every string speaks in the one voice the app chose, or the one a team decided on. [@design-voice p.448] → [App voice](app-voice.md)
- [ ] **Run:** No alert or message brings a second tone onto the screen it appears over, such as a silly error over a formal screen. [@design-voice p.448] → [App voice](app-voice.md)

### Developer-speak

- [ ] No label or control reads like a programmer wrote it ("Initiate Avatar Upload Request" on an avatar placeholder). [@design-copy pp.543-544] → [Interface copy](interface-copy.md)
- [ ] No alert lets the error do the talking: no raw error or exception text. [@design-copy p.544] → [Interface copy](interface-copy.md)
- [ ] The text holds no jargon, unless the audience is developers, and even then very little. [@design-copy p.544] → [Interface copy](interface-copy.md)

### Controls and length

- [ ] Every interactive element is labelled with a verb. [@design-copy p.545] → [Interface copy](interface-copy.md)
- [ ] Where the context is not crystal clear, the label pairs a verb with a noun: "Delete Message", not "Delete". [@design-copy p.545] → [Interface copy](interface-copy.md)
- [ ] Labels say what the control does and are still short enough to skim. [@design-copy p.545] → [Interface copy](interface-copy.md)
- [ ] An option that needs explaining, such as clearing a cache, gets one sentence, two at most, on why someone would use it. [@design-copy pp.545-546] → [Interface copy](interface-copy.md)
- [ ] Where a button has important consequences, the text says what they are in words the audience understands. [@design-copy p.546] → [Interface copy](interface-copy.md)

### Dates

- [ ] Each date is formatted for the context it appears in. [@design-copy p.547] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)
- [ ] **Consider:** Where people pick a date, words such as "Today", "Tomorrow" or "Yesterday" stand in for the date, which the book finds may be more useful. [@design-copy p.547] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)
- [ ] **Consider:** A date that belongs to creating an event shows the time too, as the author thinks it should. [@design-copy pp.547-548] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)
- [ ] **Consider:** A view that spans a long stretch of time puts the weekday and the day of the month first; there the time is not the issue, and they are probably more important. [@design-copy p.548] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)
- [ ] Time zones were considered for every date. **Not in the book:** how to handle them; see [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md). [@design-copy p.548]
- [ ] **Run:** Read each screen with dates as a user would: the dates are understandable and show neither too little nor too much. [@design-copy p.548] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)

### Numbers and currency

- [ ] **Consider:** Numbers and amounts start from the styles iOS has built in (decimal, currency, percent, spell out and others), which designers can rely on; the book leaves the final format to whoever knows the context. **Not in the book:** which API produces each style; see [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md). [@design-copy pp.548-549]
- [ ] For each amount, rounding, the currency symbol and the granularity were decided for its context. [@design-copy p.549] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)
- [ ] No amount can be misread by an order of magnitude, as $1.2 and $1.2k can. [@design-copy p.549] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)

### Plurals

- [ ] Every string that depends on a count has a singular and a plural form. [@design-copy pp.549-550] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)
- [ ] **Run:** With one, two and three items, the text adapts each time, as a browser's tab menu adds "Close Both Tabs" or "Close All 3 Tabs" next to "Close This Tab". [@design-copy pp.549-550] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)
- [ ] **Run:** Every countdown or timer, run down to its last unit, never reads "One Minutes Remaining". [@design-copy p.550] → [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md)

## Since the book

- **HIG:** For the voice items, Apple's Writing guidelines keep the voice consistent across the app but match the tone to the situation: straightforward and direct for an error, light and congratulatory when someone reaches a goal; see [App voice](app-voice.md). ([Apple: Writing](https://developer.apple.com/design/human-interface-guidelines/writing), checked 2026-12-01)
- **HIG:** For the developer-speak and label items, the same guidelines almost always want a verb on buttons and links, and no label too cute or clever ("Send" over "Let's do it!"). Error messages appear close to the problem, avoid blame, say what fixes it, and drop interjections such as "oops!"; robotic errors such as "Invalid name" are out too; see [Interface copy](interface-copy.md). ([Apple: Writing](https://developer.apple.com/design/human-interface-guidelines/writing), checked 2026-12-01)

## Related

- [Interface copy](interface-copy.md): writing for the audience, verbs on controls and short explanations
- [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md): date, number, currency and plural formats
- [App voice](app-voice.md): choosing the one tone all copy speaks in
- [Voice types](voice-types.md): example voices and the apps that use them
- [Localization checklist](localization-checklist.md): translated strings, text length and formats per locale
- [Design review checklist](design-review-checklist.md): the visual review of the same screens
- [Localize an app](localize-an-app.md): the order for localizing an app, from territory testing to formatting
