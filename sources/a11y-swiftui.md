---
type: source
id: a11y-swiftui
title: "SwiftUI Techniques"
book: a11y
pages: [318, 344]
frameworks: [swiftui]
ingested: 2026-11-30
---

# SwiftUI Techniques

Raw text: [raw/chapters/a11y-swiftui.md](../raw/chapters/a11y-swiftui.md) · Digest: [meta/digests/a11y-swiftui.json](../meta/digests/a11y-swiftui.json)

## Summary

SwiftUI accessibility techniques that have no direct UIKit counterpart, or that work differently there. The chapter centers on `accessibilityElement(children:)` with its combine, contain and ignore behaviors, `accessibilityRepresentation` for custom and Canvas-drawn controls, `accessibilitySortPriority`, `accessibilityZoomAction`, the `isTabBar` trait for custom tab bars, and the `isEnabled` overload of `accessibilityLabel`. It also shows the Accessibility Inspector in Xcode Previews. It assumes the reader knows the earlier SwiftUI accessibility chapters (labels, values, traits, the Rotor, custom actions, custom content) and does not repeat them.

## Three Key Takeaways

1. SwiftUI and UIKit expose largely the same accessibility concepts and APIs. [@a11y-swiftui p.344]
2. Both frameworks make apps accessible by default, but nearly every app still needs extra work to finish the job. [@a11y-swiftui p.344]
3. Learn the SwiftUI-specific techniques and ways of thinking about accessibility code. [@a11y-swiftui p.344]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-swiftui.md#p321) | 321 |
| › [Accessibility Elements](../raw/chapters/a11y-swiftui.md#p324) | 324 |
| › [Accessibility Representation](../raw/chapters/a11y-swiftui.md#p329) | 329 |
| › [GUI Inspector](../raw/chapters/a11y-swiftui.md#p335) | 335 |
| › [Sort Priority](../raw/chapters/a11y-swiftui.md#p336) | 336 |
| › [Accessibility Zoom Action](../raw/chapters/a11y-swiftui.md#p339) | 339 |
| › [Custom Tab Bars](../raw/chapters/a11y-swiftui.md#p340) | 340 |
| › [Conditional Accessibility Labels](../raw/chapters/a11y-swiftui.md#p342) | 342 |
| [Three Key Takeaways](../raw/chapters/a11y-swiftui.md#p344) | 344 |

## Notes

- The second `accessibilityRepresentation` listing has an empty `// Xcode ->` file comment, reuses the name `SwiftUITechniquesFig5View`, and splits across pp.331-332; the prose after it calls the element a `VStack` although the code uses a `ZStack`. [@a11y-swiftui pp.331-332]
- The zoom-action sample spells `AccessibilityNotificatio.Announcement` (missing "n") and the prose spells the modifier `.accessibilityZoonAction`; the modifier in the code is `accessibilityZoomAction`. [@a11y-swiftui p.340]
- The graph sample names its data `caloricIntake` and `caloricCeiling` although the chart shows exercise minutes. [@a11y-swiftui pp.333-335]
- The "Contextual UI" and "Custom Graph" slides carry the visual setup for the Add to Order button and the bar chart; the code alone does not show what the custom views look like. [@a11y-swiftui pp.330-333]

## Derived pages

<!-- generated:derived -->
- [Accessibility](../wiki/accessibility.md) · hub · pp.318-323
- [Accessibility elements](../wiki/accessibility-elements.md) · topic · pp.321-324
- [Accessible custom tab bars](../wiki/custom-tab-bar-accessibility.md) (updated) · topic · pp.340-342
- [Flattening the accessibility hierarchy](../wiki/flattening-accessibility-hierarchy.md) · topic · pp.324-326
- [Labels, hints and values](../wiki/accessibility-labels-hints-values.md) (updated) · topic · pp.342-343
- [Supporting Zoom](../wiki/zoom-support.md) · topic · pp.339-340
- [VoiceOver announcements](../wiki/voiceover-announcements.md) (updated) · topic · pp.339-340
- [VoiceOver reading order and grouping](../wiki/voiceover-reading-order.md) (updated) · topic · pp.336-339
- [accessibilityElement(children:)](../wiki/accessibilityelement-children.md) · api · pp.324-329
- [accessibilityRepresentation](../wiki/accessibilityrepresentation.md) (updated) · api · pp.329-335
- [Make a custom control accessible](../wiki/make-a-custom-control-accessible.md) (updated) · playbook · pp.329-332
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.329-342
- [Accessibility Inspector](../wiki/accessibility-inspector.md) (updated) · tool · pp.335-336
<!-- /generated:derived -->
