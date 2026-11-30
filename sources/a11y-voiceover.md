---
type: source
id: a11y-voiceover
title: "VoiceOver"
book: a11y
pages: [34, 50]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# VoiceOver

Raw text: [raw/chapters/a11y-voiceover.md](../raw/chapters/a11y-voiceover.md) · Digest: [meta/digests/a11y-voiceover.json](../meta/digests/a11y-voiceover.json)

## Summary

VoiceOver support means exposing accurate accessibility elements and keeping the interface navigable for people who cannot see the screen. The chapter lists the VoiceOver gestures needed to test an app, then covers the layout-changed and screen-changed notifications, accessibility traits, Screen Curtain testing, and flattening a container into one element with a combined label. It closes with pitfalls: gesture-only modal dismissal (`accessibilityPerformEscape`, `accessibilityViewIsModal`), information overload, and gesture-driven controls that need `accessibilityActivate()`. It assumes the label, value and hint properties from the Basics chapter and shows UIKit and SwiftUI side by side.

## Three Key Takeaways

1. VoiceOver is normally the first stop on an iOS accessibility journey. [@a11y-voiceover p.50]
2. Covering "The Big Three" (label, value, hint) comes first. [@a11y-voiceover p.50]
3. After that, hunt for navigation problems and for information density that makes the app tedious with VoiceOver. [@a11y-voiceover p.50]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-voiceover.md#p35) | 35 |
| [Tips](../raw/chapters/a11y-voiceover.md#p36) | 36 |
| › [Navigation with VoiceOver](../raw/chapters/a11y-voiceover.md#p36) | 36 |
| › [Context Changes](../raw/chapters/a11y-voiceover.md#p37) | 37 |
| › [Accessibility Traits](../raw/chapters/a11y-voiceover.md#p39) | 39 |
| › [Screen Curtain](../raw/chapters/a11y-voiceover.md#p41) | 41 |
| › [The Big Three](../raw/chapters/a11y-voiceover.md#p42) | 42 |
| › [Flattening Hierarchy](../raw/chapters/a11y-voiceover.md#p43) | 43 |
| › [Common Pitfalls](../raw/chapters/a11y-voiceover.md#p45) | 45 |
| › [More to the Story](../raw/chapters/a11y-voiceover.md#p49) | 49 |
| [Three Key Takeaways](../raw/chapters/a11y-voiceover.md#p50) | 50 |

## Notes

- The text under "Modality" says to override `accessibilityPerformEscape`, but the sentence is garbled by a stray word ("button"), and the sample omits the `override` keyword. [@a11y-voiceover p.46]

## Derived pages

<!-- generated:derived -->
_No wiki page cites this chapter yet._
<!-- /generated:derived -->
