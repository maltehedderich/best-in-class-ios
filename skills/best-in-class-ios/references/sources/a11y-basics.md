---
type: source
id: a11y-basics
title: "The 10,000 Foot View: Basics"
book: a11y
pages: [21, 34]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# The 10,000 Foot View: Basics

## Summary

The `UIAccessibility` informal protocol and its six core properties (`isAccessibilityElement`, `accessibilityTraits`, `accessibilityFrame`, `accessibilityLabel`, `accessibilityValue`, `accessibilityHint`) are the foundation of accessibility on iOS. Standard controls in UIKit and SwiftUI are mostly accessible by default, so the work is to fill gaps: custom views, grouped content and non-view drawings. The chapter shows `UIAccessibilityElement` for grouping or exposing custom items, and explains when to set the label, hint and value, with short UIKit and SwiftUI samples. It assumes working knowledge of UIKit views and SwiftUI and the ability to turn on VoiceOver to test.

## Three Key Takeaways

1. `UIAccessibility` is central to iOS accessibility, and standard controls already do most of the work. [@a11y-basics p.34]
2. Knowing the basics tells you when to go custom, for example with `UIAccessibilityContainer` or your own `UIAccessibilityElement`. [@a11y-basics p.34]
3. Knowing the label, hint and value properties ("The Big Three") gets an app a large share of the way to accessible right away. [@a11y-basics p.34]

## Section map

| Section | Page |
|---|---|
| UIAccessibility (not in this build) | 22 |
| UIAccessibilityElement (not in this build) | 24 |
| The Big Three: Labels, Hints and Values (not in this build) | 28 |
| › UIAccessibilityLabel (not in this build) | 28 |
| › UIAccessibilityHint (not in this build) | 30 |
| › UIAccessibilityValue (not in this build) | 32 |
| Three Key Takeaways (not in this build) | 34 |

## Notes

- Takeaway 2 names `UIAccessibilityContainer`, which the chapter never explains; its grouping sample sets `accessibilityElements` on the view instead. [@a11y-basics p.27; @a11y-basics p.34]
- The three section headings and prose call the big three `UIAccessibilityLabel`, `UIAccessibilityHint` and `UIAccessibilityValue`; the code uses the properties `accessibilityLabel`, `accessibilityHint` and `accessibilityValue`. [@a11y-basics pp.28-32]
- The scoreboard code builds the quarter element's label from the time label's text ("Third quarter, ... minutes left"), but the image output reads "3rd quarter, 4:25 minutes left" and shows the time label as "3rd - 4:25". [@a11y-basics pp.26-27]
- The SwiftUI play-icon sample sets no button trait, while the UIKit twin sets `.button` and enables user interaction. [@a11y-basics p.31]

## Derived pages

<!-- generated:derived -->
- [Accessibility elements](../wiki/accessibility-elements.md) · topic · pp.21-30
- [Accessibility mindset](../wiki/accessibility-mindset.md) (updated) · topic · p.21
- [Labels, hints and values](../wiki/accessibility-labels-hints-values.md) (updated) · topic · pp.23-34
- [Make a custom control accessible](../wiki/make-a-custom-control-accessible.md) (updated) · playbook · pp.24-33
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.28-34
<!-- /generated:derived -->
