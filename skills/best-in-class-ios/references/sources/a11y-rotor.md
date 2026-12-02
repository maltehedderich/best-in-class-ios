---
type: source
id: a11y-rotor
title: "The Rotor Control"
book: a11y
pages: [50, 76]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# The Rotor Control

## Summary

The Rotor Control is VoiceOver's two-finger dial for restricting swipe navigation to one category of elements, such as headings, links or images. The chapter shows how to supply custom rotors in UIKit (`accessibilityCustomRotors`, `UIAccessibilityCustomRotor`, item results and the search predicate) and in SwiftUI (`accessibilityRotor`, `AccessibilityRotorEntry`, `accessibilityRotorEntry` with namespaces), including rotors over text ranges and rotors built from system types. The tips cover where to assign rotors, how results and predicates behave, attributed string keys for text, why a rotor may not show up, container traits and scrolling in SwiftUI. It assumes working knowledge of VoiceOver and accessibility traits.

## Three Key Takeaways

1. The Rotor Control lets VoiceOver users move through an interface efficiently. [@a11y-rotor p.76]
2. Apps can extend the system rotors with custom ones. [@a11y-rotor p.76]
3. Set the correct accessibility traits so the existing interface works with the system-provided rotors. [@a11y-rotor p.76]

## Section map

| Section | Page |
|---|---|
| How it Works (not in this build) | 53 |
| Tips (not in this build) | 68 |
| › Know Where to Assign Rotors (not in this build) | 68 |
| › Using the Correct Traits and System Types (not in this build) | 68 |
| › Returning Results (not in this build) | 71 |
| › Search Predicates (not in this build) | 71 |
| › Custom Attributed String Keys (not in this build) | 72 |
| › Avoiding Dead Rotors (not in this build) | 73 |
| › SwiftUI Views and Accessibility Container (not in this build) | 74 |
| › SwiftUI and Scrolling (not in this build) | 74 |
| Three Key Takeaways (not in this build) | 76 |

## Notes

- The SwiftUI namespace sample declares `customRotorNamespace` but its modifiers and entries use `customRotorNames` and `customRotor`; the scrolling sample on p.75 uses the declared name. [@a11y-rotor pp.63-75]
- The UIKit samples map `.next` to the lower index in the stack's arranged subviews and `.previous` to the higher one; the prose does not explain the choice. [@a11y-rotor pp.55-56]
- The `versionTextPosition(in:)` helper in the text rotor sample is not shown; the book points to its sample code. [@a11y-rotor pp.58-59]
- The Tips section says the heading trait point was made in "How it Works", but the point is made in the chapter introduction. [@a11y-rotor pp.52-68]
- The footnote about `UIAccessibilityCustomRotorItemResult` is worded loosely: earlier samples pass nil for the range, while the element must be an object. [@a11y-rotor p.58]
- "Avoiding Dead Rotors" says to check `isAccessibilityItem`; the property is `isAccessibilityElement`. [@a11y-rotor p.73]
- The aggregation one-liner calls `flatMap { $0 }` on an array of optional rotor arrays. That drops the nils without flattening, so as printed it should not type-check against `[UIAccessibilityCustomRotor]?` (not compiled here). [@a11y-rotor p.68]

## Derived pages

<!-- generated:derived -->
- [Accessibility traits](../wiki/accessibility-traits.md) (updated) · topic · pp.52-53
- [The VoiceOver rotor](../wiki/voiceover-rotor.md) · topic · pp.50-56, pp.59-60, pp.68-70, pp.73-74
- [VoiceOver gestures](../wiki/voiceover-gestures.md) · topic · pp.50-52
- [accessibilityElement(children:)](../wiki/accessibilityelement-children.md) · api · p.74
- [accessibilityRotor](../wiki/accessibilityrotor.md) · api · pp.59-67, pp.74-76
- [UIAccessibilityCustomRotor](../wiki/uiaccessibilitycustomrotor.md) · api · pp.53-58, pp.68-73
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.52-53
<!-- /generated:derived -->
