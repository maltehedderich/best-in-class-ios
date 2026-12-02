---
type: source
id: a11y-scenarios
title: "Contextual Scenarios"
book: a11y
pages: [302, 318]
frameworks: [uikit]
ingested: 2026-11-30
---

# Contextual Scenarios

## Summary

Accessibility for two UIKit scenarios that need specialized handling: custom focus-frame shapes through `accessibilityPath`, and VoiceOver-driven drag and drop through `UIAccessibilityDragging` and `UIAccessibilityLocationDescriptor`. The chapter shows how to build a `UIBezierPath` in screen coordinates, why to override the property instead of assigning it, how drag sources and drop points reach VoiceOver through the Actions rotor, and how to handle covering subviews, several drop zones in one view, and table or collection views. It assumes familiarity with UIKit views, `UIDragInteraction` and `UIDropInteraction`, and custom accessibility actions, and says the APIs are UIKit-only as of iOS 15.

## Three Key Takeaways

1. Give elements a custom accessibility path when the focus frame should follow their shape. [@a11y-scenarios p.318]
2. Drag and drop is accessible by default in many controls; location descriptors let you make it more descriptive. [@a11y-scenarios p.318]
3. Expose every drag and drop to the Actions rotor and test each area that uses a drag or drop interaction. [@a11y-scenarios p.318]

## Section map

| Section | Page |
|---|---|
| How it Works (not in this build) | 303 |
| › Accessibility Path (not in this build) | 303 |
| › Drag and Drop (not in this build) | 307 |
| Tips (not in this build) | 311 |
| › UIAccessibilityPath: Translate Custom Paths to Screen Coordinates (not in this build) | 311 |
| › UIAccessibilityPath: Override the Path, Don't Assign to It (not in this build) | 313 |
| › Drag and Drop: Flattening View Hierarchy (not in this build) | 314 |
| › Drag and Drop: Multiple Drop Points in One Element (not in this build) | 315 |
| › Drag and Drop: What about Table and Collection Views? (not in this build) | 316 |
| Three Key Takeaways (not in this build) | 318 |

## Notes

- The prose on p.314 names the property `accessibilityDragPointDescriptors`, but the protocol listing on p.308 and the code on p.310 use `accessibilityDragSourceDescriptors`. [@a11y-scenarios pp.308-314]
- The multi-drop sample on p.316 is not valid as printed: the second descriptor lacks a comma and uses `view:` where the first uses `in:` after `point:`. [@a11y-scenarios p.316]

## Derived pages

<!-- generated:derived -->
- [Accessible drag and drop](../wiki/accessible-drag-and-drop.md) (updated) · topic · p.303, pp.307-311, pp.314-318
- [accessibilityPath](../wiki/accessibilitypath.md) (updated) · api · pp.302-306, pp.311-314
- [Make a custom control accessible](../wiki/make-a-custom-control-accessible.md) (updated) · playbook · pp.303-306
<!-- /generated:derived -->
