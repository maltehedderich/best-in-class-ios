---
type: api
title: Speech attributes for attributed strings
summary: "Attributed-string keys that set how VoiceOver speaks a range: language, punctuation, pitch, queueing, IPA pronunciation and spelling out."
aliases: [accessibilityAttributedPageContent, accessibilityAttributedContent(forLineNumber:), accessibilitySpeechLanguage, accessibilitySpeechPunctuation, accessibilitySpeechPitch, accessibilitySpeechQueueAnnouncement, accessibilitySpeechIPANotation, accessibilitySpeechSpellOut, speech attributes, speak in another language]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-reading pp.147-149, ux-localization p.787]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Speech attributes for attributed strings

Predefined `NSAttributedString` keys, listed under `UIAccessibilityConstants`, that change how VoiceOver speaks a range of text. Combined with ranges of a string, they control language, punctuation, pitch, queueing, pronunciation and spelling [@a11y-reading p.148; @a11y-reading p.149].

## When to use

- If a string holds words in another language (a Spanish name in an English novel) → set `.accessibilitySpeechLanguage` on that range. [@a11y-reading p.148]
- If the text is code and punctuation should be read literally → set `.accessibilitySpeechPunctuation`. [@a11y-reading p.148]
- If a reading view's text needs more specific speech (foreign words, code) → implement the optional attributed variants of the content functions, which supersede the plain ones when implemented. [@a11y-reading pp.147-148]
- If Siri should speak a phrase in the right language whatever the device's locale → use the language key. [@ux-localization p.787]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityAttributedPageContent()` | optional method of `UIAccessibilityReadingContent`, returns `NSAttributedString?` | An attributed string for the whole page | [@a11y-reading p.147] |
| `accessibilityAttributedContent(forLineNumber:)` | optional method of `UIAccessibilityReadingContent`, returns `NSAttributedString?` | An attributed string for one line | [@a11y-reading pp.147-148] |
| `.accessibilitySpeechLanguage` | attribute key | A language tag such as `"es-MX"` or `"fr-FR"` | [@a11y-reading p.148; @ux-localization p.787] |
| `.accessibilitySpeechPunctuation` | attribute key | An `NSNumber`; the sample passes 1 to read punctuation literally | [@a11y-reading p.148] |
| `.accessibilitySpeechPitch` | attribute key | An `NSNumber` from 0 to 2; default 1.0 | [@a11y-reading p.148] |
| `.accessibilitySpeechQueueAnnouncement` | attribute key | An `NSNumber` boolean that decides between queueing and interrupting | [@a11y-reading pp.148-149] |
| `.accessibilitySpeechIPANotation` | attribute key | For a word or phrase with International Phonetic Alphabet symbols | [@a11y-reading p.149] |
| `.accessibilitySpeechSpellOut` | attribute key | An `NSNumber` boolean; true makes VoiceOver read each letter | [@a11y-reading p.149] |

## Example

The French phrase for an eBook, as a function that returns the attributed string [@ux-localization p.787]; [full listing](../raw/chapters/ux-localization.md#p787).

```swift
func haveSiriSpeakFrench() -> NSAttributedString {
    return NSAttributedString(string: "joie de vivre", attributes: [.accessibilitySpeechLanguage:"fr-FR"])
}
```

The reading chapter prints the other forms inline: a Spanish name with `"es-MX"`, and code with literal punctuation [@a11y-reading p.148].

```swift
NSAttributedString(string: "Pedro Almodóvar", attributes: [.accessibilitySpeechLanguage:"es-MX"])
NSAttributedString(string: "let var = Baz()", attributes: [.accessibilitySpeechPunctuation:NSNumber(integerLiteral: 1)])
```

## Gotchas

- Implementing an attributed function supersedes your plain-string version of the same function. [@a11y-reading p.148]
- Pitch, queueing and spell-out values are `NSNumber`s, not plain Swift values; the book builds the boolean with `NSNumber(booleanLiteral: true)`. [@a11y-reading pp.148-149]
- The book describes queueing in one sentence: an announcement queues until VoiceOver finishes, and a true value interrupts. The key's name suggests the opposite for true, and the book does not settle it. [@a11y-reading pp.148-149]
- The book says of the IPA key that "the key is the string which contains the symbols". Where the symbols go is not shown. [@a11y-reading p.149]
- The reading chapter says the language key makes VoiceOver speak accurately, and the localization chapter says it guarantees Siri speaks the phrase correctly. Both samples use the same key. [@a11y-reading p.148; @ux-localization p.787]
- **Not in the book:** the body of either attributed content function, and what values `accessibilitySpeechPunctuation` accepts besides the 1 in the sample. [@a11y-reading pp.147-148]
- **Not in the book:** a sample for pitch, queueing, IPA or spell-out; the book only names them. [@a11y-reading pp.148-149]

## Since the book

- **iOS 27:** An SSML fragment can describe how a range is spoken (pronunciation, language, pacing, emphasis): `accessibilitySpeechSSML` on an `AttributedString`, or the `AXSpeechAttributeSSML` key. When present, it takes precedence over the older single-purpose attributes for IPA notation, spell-out, pitch, punctuation and language. ([Apple: SpeechSSMLAttribute](https://developer.apple.com/documentation/foundation/attributescopes/accessibilityattributes/speechssmlattribute), [Apple: AXSpeechAttributeSSML](https://developer.apple.com/documentation/foundation/nsattributedstring/key/axspeechattributessml), checked 2026-12-01)
- **Book gap:** The values: `accessibilitySpeechLanguage` takes a BCP 47 language code; `accessibilitySpeechPunctuation` an `NSNumber` read as a Boolean, where true speaks all punctuation; `accessibilitySpeechIPANotation` a string of International Phonetic Alphabet symbols; `accessibilitySpeechPitch` a value from 0.0 to 2.0, default 1.0. ([Apple: accessibilitySpeechLanguage](https://developer.apple.com/documentation/foundation/nsattributedstring/key/accessibilityspeechlanguage), [Apple: accessibilitySpeechPunctuation](https://developer.apple.com/documentation/foundation/nsattributedstring/key/accessibilityspeechpunctuation), [Apple: accessibilitySpeechIPANotation](https://developer.apple.com/documentation/foundation/nsattributedstring/key/accessibilityspeechipanotation), [Apple: accessibilitySpeechPitch](https://developer.apple.com/documentation/foundation/nsattributedstring/key/accessibilityspeechpitch), checked 2026-12-01)
- **Book gap:** Apple settles the queueing question: with `accessibilitySpeechQueueAnnouncement` set to true, the announcement waits behind existing speech; with false it interrupts, and interrupting is the default. ([Apple: accessibilitySpeechQueueAnnouncement](https://developer.apple.com/documentation/foundation/nsattributedstring/key/accessibilityspeechqueueannouncement), checked 2026-12-01)
- **Book gap:** `accessibilitySpeechAnnouncementPriority` (iOS 17) gives an announcement a `UIAccessibilityPriority`: `high`, `default` or `low`. ([Apple: UIAccessibilityPriority](https://developer.apple.com/documentation/uikit/uiaccessibilitypriority), [Apple: accessibilitySpeechAnnouncementPriority](https://developer.apple.com/documentation/foundation/nsattributedstring/key/accessibilityspeechannouncementpriority), checked 2026-12-01)
- **Book gap:** A Swift `AttributedString`, as SwiftUI's `Text` shows it, carries the same settings in its accessibility scope (iOS 15): `accessibilitySpeechIncludesPunctuation`, `accessibilitySpeechPhoneticNotation`, `accessibilitySpeechSpellsOutCharacters` and `accessibilitySpeechAdjustedPitch`. ([Apple: AttributeScopes.AccessibilityAttributes](https://developer.apple.com/documentation/foundation/attributescopes/accessibilityattributes), [Apple: accessibilitySpeechIncludesPunctuation](https://developer.apple.com/documentation/foundation/attributescopes/accessibilityattributes/accessibilityspeechincludespunctuation), [Apple: accessibilitySpeechPhoneticNotation](https://developer.apple.com/documentation/foundation/attributescopes/accessibilityattributes/accessibilityspeechphoneticnotation), checked 2026-12-01)

## Related

- [UIAccessibilityReadingContent](uiaccessibilityreadingcontent.md): the protocol whose optional functions return these strings
- [Textual context](textual-context.md): a way to set a kind of text for a whole element
- [VoiceOver announcements](voiceover-announcements.md): announcements, where the queue key applies
- [Internationalization](internationalization.md): language and locale handling around the localization sample
- Playbooks and checklists that use this page: [Localization checklist](localization-checklist.md), [Localize an app](localize-an-app.md)
