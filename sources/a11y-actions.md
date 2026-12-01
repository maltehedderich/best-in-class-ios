---
type: source
id: a11y-actions
title: "Custom and System Actions"
book: a11y
pages: [76, 88]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Custom and System Actions

Raw text: [raw/chapters/a11y-actions.md](../raw/chapters/a11y-actions.md) · Digest: [meta/digests/a11y-actions.json](../meta/digests/a11y-actions.json)

## Summary

Custom actions and system actions expose shortcuts and gesture-only functionality to assistive technologies, so VoiceOver, Switch Control and the rotor offer the same affordances as touch. Custom actions are `UIAccessibilityCustomAction` objects assigned to `accessibilityCustomActions` (UIKit) or added with `accessibilityAction(named:)` (SwiftUI). System actions are the overrides of the `UIAccessibilityAction` informal protocol, such as `accessibilityActivate`, `accessibilityIncrement`, `accessibilityScroll`, `accessibilityPerformEscape` and `accessibilityPerformMagicTap`. The tips cover action images, auditing flattened cells and gesture recognizers, keeping action logic in one place, and when to choose Magic Tap. The chapter assumes the VoiceOver and rotor chapters.

## Three Key Takeaways

1. Custom and system actions give users of assistive technologies the same shortcuts and capabilities as everyone else. [@a11y-actions p.88]
2. Create custom actions to expose functionality that assistive-technology users would otherwise struggle to reach. [@a11y-actions p.88]
3. Implement `UIAccessibilityAction` overrides so common operations like scrolling or dismissing a view are easy for all users. [@a11y-actions p.88]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-actions.md#p78) | 78 |
| [Tips](../raw/chapters/a11y-actions.md#p83) | 83 |
| › [Provide Imagery](../raw/chapters/a11y-actions.md#p83) | 83 |
| › [Flattening Hierarchy: Round Two](../raw/chapters/a11y-actions.md#p83) | 83 |
| › [Audit Gesture Recognizers](../raw/chapters/a11y-actions.md#p84) | 84 |
| › [D.R.Y.](../raw/chapters/a11y-actions.md#p85) | 85 |
| › [When to use Magic Tap](../raw/chapters/a11y-actions.md#p87) | 87 |
| [Three Key Takeaways](../raw/chapters/a11y-actions.md#p88) | 88 |

## Notes

- The printed names of several APIs are misspelled: `UIAccessibilitySCrollDirection` (p.78), `UIAccessbilityCustomAction` (p.80), `UIAccessiblityAction` (p.81), and `accessibilityMagicTap` where the method is `accessibilityPerformMagicTap` (p.87). The footnote on p.79 writes `UISwipeConfiguration`. [@a11y-actions pp.78-87]
- The text says `accessibilityActivate` is triggered by a two-finger tap (p.85), while the magic tap is a two-finger double tap (p.82) that works anywhere (p.87). Both are described with two fingers, so the text does not separate the gestures clearly. [@a11y-actions pp.82-87]
- The SwiftUI sample on p.81 breaks one string literal across lines in `accessibilityLabel`, which would not compile as printed. [@a11y-actions p.81]
- The diagram on p.77 lists VoiceOver, Switch Control and Rotor Control as the places custom actions appear, while the prose also names Voice Control. [@a11y-actions pp.76-77]

## Derived pages

<!-- generated:derived -->
- [Custom accessibility actions](../wiki/custom-accessibility-actions.md) (updated) · topic · pp.76-85
- [Flattening the accessibility hierarchy](../wiki/flattening-accessibility-hierarchy.md) · topic · pp.83-84
- [Gesture-driven controls and navigation](../wiki/accessible-gesture-controls.md) · topic · pp.84-85
- [Magic Tap](../wiki/magic-tap.md) · topic · p.78, pp.81-83, pp.85-88
- [VoiceOver gestures](../wiki/voiceover-gestures.md) · topic · p.78, pp.81-82, pp.85-87
- [UIAccessibilityAction](../wiki/uiaccessibilityaction.md) · api · pp.77-78, pp.81-82, pp.85-87
- [Make a custom control accessible](../wiki/make-a-custom-control-accessible.md) (updated) · playbook · pp.77-78, p.85
- [Make a list cell accessible](../wiki/make-a-list-cell-accessible.md) (updated) · playbook · pp.78-84
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.83-87
<!-- /generated:derived -->
