---
type: source
id: a11y-dynamic-type
title: "Dynamic Type"
book: a11y
pages: [191, 227]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Dynamic Type

Raw text: [raw/chapters/a11y-dynamic-type.md](../raw/chapters/a11y-dynamic-type.md) · Digest: [meta/digests/a11y-dynamic-type.json](../meta/digests/a11y-dynamic-type.json)

## Summary

Dynamic Type lets users choose their text size, and the chapter shows how to make UIKit and SwiftUI interfaces follow that choice. It centers on text styles, `UIFontMetrics`, `adjustsFontForContentSizeCategory`, the `UIContentSizeCategory` change notification, SwiftUI's default text scaling and the `dynamicTypeSize` modifier. The layout consequences get equal weight: avoiding truncation, flipping stacks from horizontal to vertical at accessibility sizes, adding scrolling, keeping custom font weights and capping sizes with ranges. Testing closes the chapter with Xcode's Environment Overrides, the Control Center text size control and Xcode Previews over every size category. It assumes familiarity with `UILabel`, stack views, Combine and SwiftUI environment values.

## Three Key Takeaways

1. Dynamic Type is among the most important accessibility APIs on iOS, and supporting it is critical. [@a11y-dynamic-type p.227]
2. Support takes effort from the whole team, and planning for it up front makes that easier. [@a11y-dynamic-type p.227]
3. Several APIs make support practical, and there are about as many ways to test it. [@a11y-dynamic-type p.227]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-dynamic-type.md#p197) | 197 |
| [Tips](../raw/chapters/a11y-dynamic-type.md#p208) | 208 |
| › [Use Simulator Overrides](../raw/chapters/a11y-dynamic-type.md#p223) | 223 |
| › [Add Text Preferences to Control Center](../raw/chapters/a11y-dynamic-type.md#p224) | 224 |
| › [Xcode Previews](../raw/chapters/a11y-dynamic-type.md#p225) | 225 |
| [Three Key Takeaways](../raw/chapters/a11y-dynamic-type.md#p227) | 227 |

## Notes

- The `AdaptableStackView` listing guards only its first branch with the accessibility-size check, so its `else if axis != .horizontal` branch also runs at an accessibility size when the axis is already vertical and resets it to horizontal. The prose says the stack stays vertical at accessibility sizes. [@a11y-dynamic-type p.216]
- The prose under the Xcode Previews screenshot says the stack turns horizontal at an accessibility size. The `AdaptableStack` code and the preview image show a vertical stack there. [@a11y-dynamic-type pp.225-226]
- In the min/max range sample, the headline font is assigned to `label2` where `label3` was meant, so `label3` never receives a font and `label2` ends up with `.headline` instead of `.largeTitle`. [@a11y-dynamic-type p.221]

## Derived pages

<!-- generated:derived -->
- [Custom fonts and weights with Dynamic Type](../wiki/dynamic-type-custom-fonts.md) (updated) · topic · pp.207-208, pp.210-214
- [Dynamic Type](../wiki/dynamic-type.md) · topic · pp.191-197, pp.207-210
- [Layouts that survive large text](../wiki/dynamic-type-layout.md) (updated) · topic · pp.191-194, pp.214-218
- [Limiting Dynamic Type sizes](../wiki/dynamic-type-size-limits.md) · topic · pp.218-222
- [Scaling images at accessibility sizes](../wiki/image-scaling-for-accessibility-sizes.md) · topic · p.203
- [Wrap text instead of truncating it](../wiki/text-truncation-and-wrapping.md) · topic · pp.192-193
- [Dynamic Type in UIKit text controls](../wiki/dynamic-type-uikit.md) (updated) · api · pp.197-201, pp.208-209
- [UIFontMetrics](../wiki/uifontmetrics.md) · api · pp.201-207
- [Support Dynamic Type on a screen](../wiki/support-dynamic-type.md) (updated) · playbook · pp.191-227
- [Dynamic Type and text checklist](../wiki/dynamic-type-checklist.md) (updated) · checklist · pp.191-227
- [Stress-test a design against real data](../wiki/design-robustness-checklist.md) (updated) · checklist · pp.192-194
- [Testing Dynamic Type](../wiki/dynamic-type-testing.md) (updated) · tool · p.197, p.207, pp.222-227
<!-- /generated:derived -->
