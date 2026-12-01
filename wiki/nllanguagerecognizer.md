---
type: api
title: Language identification with Natural Language
summary: "Feed text to NLLanguageRecognizer and show the language it identifies under a readable Locale name."
aliases: [NLLanguageRecognizer, language identification, NLP, detect language]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-machine-learning pp.1171-1172, tech-machine-learning pp.1176-1179]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Language identification with Natural Language

`NLLanguageRecognizer` tells you which language a string is written in. The book's sample shows an English, an Italian and a Chinese sentence, each with the identified language below it once analysis finishes [@tech-machine-learning pp.1176-1177].

## When to use

- If you need the language of some text → create an `NLLanguageRecognizer` and feed it the string. [@tech-machine-learning p.1177]
- If you only care about a few languages → constrain the recognizer to them; it gets a bit quicker. [@tech-machine-learning p.1178]
- If you need other text analysis (tokens, entities, sentiment) → see the capability list in [Apple's machine learning frameworks](machine-learning-frameworks.md). The book prints no sample for them. [@tech-machine-learning p.1176]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `NLLanguageRecognizer()` | initializer | The recognizer | [@tech-machine-learning p.1177] |
| `processString(_:)` | method | Analyzes a string | [@tech-machine-learning pp.1177-1178] |
| `dominantLanguage` | property, optional `NLLanguage` | The identified language; `rawValue` is the identifier such as "en" | [@tech-machine-learning p.1178] |
| `reset()` | method | The sample calls it after each string | [@tech-machine-learning p.1178] |
| `languageConstraints` | property | The languages to look for, for example `[.korean, .polish]` | [@tech-machine-learning p.1178] |
| `Locale(identifier:)`, `localizedString(forIdentifier:)` | initializer, method | Turn "en" into a readable name such as "English" | [@tech-machine-learning pp.1177-1178] |

## Example

Run each test string through one recognizer and show a readable name instead of the identifier [@tech-machine-learning pp.1177-1178]; [full listing](../raw/chapters/tech-machine-learning.md#p1178). The view that shows the three results is plain SwiftUI: [full listing](../raw/chapters/tech-machine-learning.md#p1177).

```swift
// Adapted from [@tech-machine-learning p.1178]
private func performAnalysis() {
    let recognizer = NLLanguageRecognizer()

    for (idx, value) in [testOne, testTwo, testThree].enumerated() {
        recognizer.processString(value)
        let languageID = recognizer.dominantLanguage?.rawValue ?? ""

        let locale = Locale(identifier: languageID)
        let result = locale.localizedString(forIdentifier: languageID) ?? "N/A"

        // … switch idx: store result in resOne, resTwo or resThree

        recognizer.reset()
    }
}
```

Constrain the search when you know the candidates [@tech-machine-learning p.1178]:

```swift
recognizer.languageConstraints = [.korean, .polish]
```

## Gotchas

- `dominantLanguage` is optional; the sample falls back to an empty identifier and then to "N/A". [@tech-machine-learning p.1178]
- The prose says to constrain the `processString()` function, but the sample sets `languageConstraints` on the recognizer. The book does not say where in the loop it goes. [@tech-machine-learning p.1178]
- The book calls Natural Language small, with only what you need to identify a language, while its overview lists seven capabilities. See [Apple's machine learning frameworks](machine-learning-frameworks.md). [@tech-machine-learning pp.1171-1172; @tech-machine-learning p.1176]
- **Not in the book:** the declarations of `resOne`, `resTwo` and `resThree` are not printed. Neither is why `reset()` is needed between strings. [@tech-machine-learning pp.1177-1178]

## Since the book

- **Book gap:** `reset()` returns the recognizer to its initial state so you can reuse it for new text; `processString(_:)` updates `dominantLanguage` and the language hypotheses. For a single string, `dominantLanguage(for:)` needs no instance. Don't use one recognizer from more than one thread at a time. ([Apple: NLLanguageRecognizer](https://developer.apple.com/documentation/naturallanguage/nllanguagerecognizer), [Apple: reset()](https://developer.apple.com/documentation/naturallanguage/nllanguagerecognizer/reset()), checked 2026-12-01)
- **Book gap:** Identification is less reliable for short text; there, inspect `languageHypotheses(withMaximum:)` instead of relying on `dominantLanguage`. Bias the recognizer with `languageHints`, or limit it with `languageConstraints`. ([Apple: NLLanguageRecognizer](https://developer.apple.com/documentation/naturallanguage/nllanguagerecognizer), [Apple: languageHints](https://developer.apple.com/documentation/naturallanguage/nllanguagerecognizer/languagehints-7dwgv), checked 2026-12-01)

## Related

- [Apple's machine learning frameworks](machine-learning-frameworks.md): when Natural Language is the right framework
