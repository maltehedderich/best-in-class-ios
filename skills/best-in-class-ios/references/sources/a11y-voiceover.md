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

## Summary

VoiceOver support means exposing accurate accessibility elements and keeping the interface navigable for people who cannot see the screen. The chapter lists the VoiceOver gestures needed to test an app, then covers the layout-changed and screen-changed notifications, accessibility traits, Screen Curtain testing, and flattening a container into one element with a combined label. It closes with pitfalls: gesture-only modal dismissal (`accessibilityPerformEscape`, `accessibilityViewIsModal`), information overload, and gesture-driven controls that need `accessibilityActivate()`. It assumes the label, value and hint properties from the Basics chapter and shows UIKit and SwiftUI side by side.

## Three Key Takeaways

1. VoiceOver is normally the first stop on an iOS accessibility journey. [@a11y-voiceover p.50]
2. Covering "The Big Three" (label, value, hint) comes first. [@a11y-voiceover p.50]
3. After that, hunt for navigation problems and for information density that makes the app tedious with VoiceOver. [@a11y-voiceover p.50]

## Section map

| Section | Page |
|---|---|
| How it Works (not in this build) | 35 |
| Tips (not in this build) | 36 |
| › Navigation with VoiceOver (not in this build) | 36 |
| › Context Changes (not in this build) | 37 |
| › Accessibility Traits (not in this build) | 39 |
| › Screen Curtain (not in this build) | 41 |
| › The Big Three (not in this build) | 42 |
| › Flattening Hierarchy (not in this build) | 43 |
| › Common Pitfalls (not in this build) | 45 |
| › More to the Story (not in this build) | 49 |
| Three Key Takeaways (not in this build) | 50 |

## Notes

- The text under "Modality" says to override `accessibilityPerformEscape`, but the sentence is garbled by a stray word ("button"), and the sample omits the `override` keyword. [@a11y-voiceover p.46]

## Derived pages

<!-- generated:derived -->
- [Accessibility traits](../wiki/accessibility-traits.md) (updated) · topic · pp.39-41
- [Dismissing modals with VoiceOver](../wiki/accessible-modal-dismissal.md) (updated) · topic · pp.45-47
- [Flattening the accessibility hierarchy](../wiki/flattening-accessibility-hierarchy.md) · topic · pp.43-45
- [Gesture-driven controls and navigation](../wiki/accessible-gesture-controls.md) · topic · pp.47-49
- [Labels, hints and values](../wiki/accessibility-labels-hints-values.md) (updated) · topic · pp.42-43
- [Magic Tap](../wiki/magic-tap.md) · topic · p.36
- [Screen and layout change notifications](../wiki/screen-change-notifications.md) (updated) · topic · pp.37-39
- [VoiceOver](../wiki/voiceover.md) · topic · pp.34-39, pp.45-50
- [VoiceOver gestures](../wiki/voiceover-gestures.md) · topic · pp.36-37, p.46, p.48
- [What the book covers and what it leaves out](../wiki/book-scope.md) (updated) · topic · p.50
- [UIAccessibilityAction](../wiki/uiaccessibilityaction.md) · api · p.36, p.41, pp.48-49
- [Make a custom control accessible](../wiki/make-a-custom-control-accessible.md) (updated) · playbook · p.40, pp.47-49
- [Make a list cell accessible](../wiki/make-a-list-cell-accessible.md) (updated) · playbook · pp.43-45
- [Test a screen with assistive technologies](../wiki/test-accessibility.md) (updated) · playbook · pp.36-42
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.39-50
- [Screen Curtain](../wiki/screen-curtain.md) · tool · pp.41-42
<!-- /generated:derived -->
