---
type: source
id: a11y-behaviors
title: "Behaviors Overview"
book: a11y
pages: [124, 125]
frameworks: [uikit]
ingested: 2026-11-30
---

# Behaviors Overview

Raw text: [raw/chapters/a11y-behaviors.md](../raw/chapters/a11y-behaviors.md) · Digest: [meta/digests/a11y-behaviors.json](../meta/digests/a11y-behaviors.json)

## Summary

Accessibility behaviors are three UIKit protocols and one struct that shape how assistive technologies such as VoiceOver focus elements, read content, interpret text and scale images. The chapter is a two-page introduction to the four chapters that follow, one per item: UIAccessibilityFocus, UIAccessibilityReadingContent, UIAccessibilityContentSizeCategoryImageAdjusting and UIAccessibilityTextualContext. It also frames accessibility as steady incremental work rather than something finished in one pass. It assumes the reader already knows the accessibility basics of UIKit and SwiftUI and what VoiceOver does.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- Accessibility is never perfect on the first attempt; improve it in small steps and keep it in mind throughout development. [@a11y-behaviors p.124]
- Users may combine swipe gestures, hardware keyboard shortcuts and the iPadOS pointer, so many interaction paths need to behave correctly. [@a11y-behaviors p.124]
- UIAccessibilityFocus (an informal protocol) lets VoiceOver learn whether an element is focused, can take focus or ought to; UIAccessibilityReadingContent marks long-form readable content such as articles or books. [@a11y-behaviors p.125]
- UIAccessibilityContentSizeCategoryImageAdjusting controls whether and how much an image resizes per content size category. [@a11y-behaviors p.125]
- UIAccessibilityTextualContext is a struct of static properties that label what kind of text is on screen (source code, a chat message), because each kind needs different assistive handling. [@a11y-behaviors p.125]

## Section map

The chapter has no sections in `raw/toc.yaml`.

## Derived pages

<!-- generated:derived -->
- [Accessibility](../wiki/accessibility.md) · hub · pp.124-125
<!-- /generated:derived -->
