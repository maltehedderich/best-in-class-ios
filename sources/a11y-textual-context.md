---
type: source
id: a11y-textual-context
title: "Textual Context"
book: a11y
pages: [162, 172]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Textual Context

Raw text: [raw/chapters/a11y-textual-context.md](../raw/chapters/a11y-textual-context.md) · Digest: [meta/digests/a11y-textual-context.json](../meta/digests/a11y-textual-context.json)

## Summary

Textual context tells VoiceOver and other assistive technologies what kind of text an element shows (source code, file paths, console commands, chat messages), so the text is spoken as users expect rather than read as plain prose. The chapter centers on `accessibilityTextualContext` and `UIAccessibilityTextualContext` in UIKit and the `accessibilityTextContentType` modifier with `AccessibilityTextContentType` in SwiftUI, plus the attributed-string route for marking only part of a string. It lists the seven context values (eight in SwiftUI, which adds `.plain`) and covers resetting the context with `nil` or `.plain` and setting it on containers. It assumes basic VoiceOver knowledge and familiarity with attributed strings in both frameworks.

## Three Key Takeaways

1. Textual contexts describe what type of text an element displays. [@a11y-textual-context p.172]
2. Some kinds of text are read poorly by default, so supplying the right context makes VoiceOver speak them correctly. [@a11y-textual-context p.172]
3. A context can also be applied to a substring within a longer string. [@a11y-textual-context p.172]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-textual-context.md#p166) | 166 |
| [Tips](../raw/chapters/a11y-textual-context.md#p168) | 168 |
| › [Substrings](../raw/chapters/a11y-textual-context.md#p168) | 168 |
| › [Nullability in UIKit](../raw/chapters/a11y-textual-context.md#p170) | 170 |
| › [Containers](../raw/chapters/a11y-textual-context.md#p170) | 170 |
| [Three Key Takeaways](../raw/chapters/a11y-textual-context.md#p172) | 172 |

## Notes

- The UIKit snippet for the attributed-string route has unbalanced brackets and parentheses as printed, and the substring sample in `TextualContextFig2ViewController.swift` is missing closing brackets; the intended code is clear from the surrounding text. [@a11y-textual-context pp.167-169]
- The chapter first says the property lives in `UIAccessibility` and later says it is an `NSObject` extension; the second description is the one the code relies on. [@a11y-textual-context pp.163-166]

## Derived pages

<!-- generated:derived -->
- [Textual context](../wiki/textual-context.md) · topic · pp.162-172
<!-- /generated:derived -->
