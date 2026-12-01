---
type: source
id: a11y-adaptable
title: "Adaptable Interfaces"
book: a11y
pages: [227, 246]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Adaptable Interfaces

Raw text: [raw/chapters/a11y-adaptable.md](../raw/chapters/a11y-adaptable.md) · Digest: [meta/digests/a11y-adaptable.json](../meta/digests/a11y-adaptable.json)

## Summary

Adaptable interfaces respond to accessibility settings instead of only matching the design spec. The chapter audits a fictional "What's New" screen with a blurred background, a fade-in animation and fixed-size text, and fixes each in UIKit and SwiftUI. The fixes center on `isReduceTransparencyEnabled`, `isReduceMotionEnabled`, their SwiftUI environment values, Combine publishers for live updates, and Dynamic Type text styles. It also explains why conditional view modifiers in SwiftUI are risky. It assumes the reader knows the previous Dynamic Type chapter, Combine basics and the SwiftUI environment.

## Three Key Takeaways

1. An adaptable interface stays aware of every user's needs, and one fixed design is unlikely to suit all of them. [@a11y-adaptable p.246]
2. Paying the design and engineering cost up front is the best way to build such apps. [@a11y-adaptable p.246]
3. Reusable patterns and techniques make adaptable interfaces easier and realistic to build. [@a11y-adaptable p.246]

## Section map

| Section | Page |
|---|---|
| [Developing an Eye for Accessibility](../raw/chapters/a11y-adaptable.md#p228) | 228 |
| [Adapting to Accessibility Needs](../raw/chapters/a11y-adaptable.md#p231) | 231 |
| › [The Blurred Background](../raw/chapters/a11y-adaptable.md#p232) | 232 |
| › [The Animations](../raw/chapters/a11y-adaptable.md#p236) | 236 |
| › [The Font Size](../raw/chapters/a11y-adaptable.md#p242) | 242 |
| [It Takes Time](../raw/chapters/a11y-adaptable.md#p244) | 244 |
| [Three Key Takeaways](../raw/chapters/a11y-adaptable.md#p246) | 246 |

## Notes

- The UIKit font listing shows a 32 pt heavy `whatsNewLabel`, but the fix listing edits `textLabel` and the prose says the weight drops from semibold to regular, so listings and prose do not line up. [@a11y-adaptable pp.242-243]
- The `.if` extension on p.240 has no else parameter, yet the example on pp.240-241 passes an `else` branch; the sample also has an unterminated `Text("Test)` string literal. Treat the sample as pseudocode. [@a11y-adaptable pp.240-241]
- The SwiftUI animation samples switch between `hidden` (p.238) and `isHidden` (p.239) as the state name. [@a11y-adaptable pp.238-239]
- The Dynamic Type size table (Large default) exists only as an image; its transcription is the only text form. [@a11y-adaptable p.243]

## Derived pages

<!-- generated:derived -->
- [Conditional modifiers and view identity in SwiftUI](../wiki/swiftui-conditional-modifiers.md) (updated) · topic · pp.238-242
- [Dynamic Type](../wiki/dynamic-type.md) · topic · pp.242-244
- [Reacting to accessibility settings](../wiki/accessibility-preferences.md) (updated) · topic · pp.227-236, pp.244-246
- [Reduce Motion](../wiki/reduce-motion.md) (updated) · topic · pp.236-238
- [Reduce Transparency](../wiki/reduce-transparency.md) (updated) · topic · pp.232-236
- [Adapt a screen to accessibility settings](../wiki/adapt-to-accessibility-settings.md) (updated) · playbook · pp.227-246
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.228-230
<!-- /generated:derived -->
