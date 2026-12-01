---
type: source
id: a11y-inspector
title: "Accessibility Inspector"
book: a11y
pages: [356, 378]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Accessibility Inspector

Raw text: [raw/chapters/a11y-inspector.md](../raw/chapters/a11y-inspector.md) · Digest: [meta/digests/a11y-inspector.json](../meta/digests/a11y-inspector.json)

## Summary

Accessibility Inspector is the stand-alone macOS developer tool that checks a running UIKit or SwiftUI app, on the Simulator or a device, for accessibility problems. The chapter walks through its three modes (Inspection, Audit and Settings) by fixing a mock ordering screen that has an unlabeled icon button, a missing header trait, low text contrast and text that does not scale. The fixes use `accessibilityLabel`, `accessibilityAddTraits`, `accessibilityTraits`, `adjustsFontForContentSizeCategory` and flexible layout, shown in both frameworks. Tips cover inspecting other apps, filtering audit results, the Color Contrast Calculator and a Shortcut that starts an accessibility session. It assumes the reader knows the basic accessibility properties and Dynamic Type.

## Three Key Takeaways

1. Accessibility Inspector is a central tool for accessibility work. [@a11y-inspector p.378]
2. It exposes almost every accessibility issue immediately, but the developer has to run audits and build it into the regular workflow. [@a11y-inspector p.378]
3. When a hard accessibility problem has no obvious answer, inspect other apps with it to see how they solve the same case. [@a11y-inspector p.378]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-inspector.md#p358) | 358 |
| [Inspection](../raw/chapters/a11y-inspector.md#p361) | 361 |
| [Audit](../raw/chapters/a11y-inspector.md#p365) | 365 |
| [Settings](../raw/chapters/a11y-inspector.md#p369) | 369 |
| [Tips](../raw/chapters/a11y-inspector.md#p373) | 373 |
| › [Test Other Processes](../raw/chapters/a11y-inspector.md#p373) | 373 |
| › [Activate Actions and More using the Inspection Tab](../raw/chapters/a11y-inspector.md#p373) | 373 |
| › [Narrow Options with Audit](../raw/chapters/a11y-inspector.md#p374) | 374 |
| › [Tackle Contrast with Contrast Calculator](../raw/chapters/a11y-inspector.md#p375) | 375 |
| › [Make It Routine](../raw/chapters/a11y-inspector.md#p376) | 376 |
| [Three Key Takeaways](../raw/chapters/a11y-inspector.md#p378) | 378 |

## Notes

- The list of toggles in Settings mode, the seven audit option categories and the Contrast Calculator fields appear only in screenshots, not in the prose. [@a11y-inspector pp.369-376]
- The prose says all fixes live in the Figure 2 sample files, but Fix 3 and Fix 4 are labeled as Figure 3 and 4 files. The SwiftUI Fix 3 listing is headed `AXInspectorFig4ViewController.swift`, a name that does not match the `...View.swift` pattern of the other SwiftUI files, and the UIKit Fix 4 path is cut off. [@a11y-inspector pp.363-371]
- The chapter says the Xcode Inspector panel version is SwiftUI-only and refers to "the last" chapter for it without naming that chapter. [@a11y-inspector p.357]
- Screenshots of the Inspection view show different field sets: Label, Title, Value and Type on p.358, but Label, Value, Traits, Identifier, Hint and User Input Labels on pp.364 and 374. [@a11y-inspector pp.358-374]

## Derived pages

<!-- generated:derived -->
- [Accessibility traits](../wiki/accessibility-traits.md) (updated) · topic · pp.363-365
- [Color contrast](../wiki/color-contrast.md) · topic · pp.367-369, pp.375-376
- [Dynamic Type](../wiki/dynamic-type.md) · topic · pp.365-368
- [Labels, hints and values](../wiki/accessibility-labels-hints-values.md) (updated) · topic · pp.361-363
- [Layouts that survive large text](../wiki/dynamic-type-layout.md) (updated) · topic · pp.369-372
- [Dynamic Type in UIKit text controls](../wiki/dynamic-type-uikit.md) (updated) · api · pp.368-369
- [Test a screen with assistive technologies](../wiki/test-accessibility.md) (updated) · playbook · pp.365-372, pp.376-377
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.365-369
- [Accessibility Inspector](../wiki/accessibility-inspector.md) (updated) · tool · pp.356-365, pp.372-374, pp.376-378
- [Auditing a screen with Accessibility Inspector](../wiki/accessibility-inspector-audit.md) · tool · p.359, pp.365-369, pp.374-375
- [Toggling accessibility settings from the Mac](../wiki/accessibility-inspector-settings.md) (updated) · tool · pp.369-373
<!-- /generated:derived -->
