---
type: source
id: ux-text
title: "Text that Works"
book: ux
pages: [924, 945]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Text that Works

Raw text: [raw/chapters/ux-text.md](../raw/chapters/ux-text.md) · Digest: [meta/digests/ux-text.json](../meta/digests/ux-text.json)

## Summary

Text handling in iOS apps: respect accessibility settings, wrap instead of clip, express hierarchy through size, weight and color, and use platform text features. The chapter opens with four principles and a SwiftUI/UIKit control mapping, then gives tips on Dynamic Type text styles, scroll views, `minimumScaleFactor`, custom fonts with `UIFontMetrics`, custom edit-menu actions, `textContentType`, `ViewThatFits`, font widths, safe areas and size-category previews. It assumes working knowledge of SwiftUI and UIKit and points to the Dynamic Type chapter for depth.

## Three Key Takeaways

1. Follow the foundational text rules (accessibility first, wrap over clip, hierarchy, platform features) so text works for everyone. [@ux-text p.945]
2. Text exists to carry information, so make it hold up under every way it can be displayed. [@ux-text p.945]
3. Build on platform text features so entering, exporting and handling text is fast and follows the user's own preferences. [@ux-text p.945]

## Section map

| Section | Page |
|---|---|
| [Tips](../raw/chapters/ux-text.md#p927) | 927 |
| › [Dynamic Type and Text Styles](../raw/chapters/ux-text.md#p927) | 927 |
| › [Scrolling Views](../raw/chapters/ux-text.md#p929) | 929 |
| › [Avoid Clipping or Truncation, Promote Wrapping Text](../raw/chapters/ux-text.md#p932) | 932 |
| › [Question Custom Fonts](../raw/chapters/ux-text.md#p934) | 934 |
| › [Editing Controller](../raw/chapters/ux-text.md#p935) | 935 |
| › [Text Content Types](../raw/chapters/ux-text.md#p937) | 937 |
| › [ViewThatFits](../raw/chapters/ux-text.md#p940) | 940 |
| › [Variable System Fonts](../raw/chapters/ux-text.md#p941) | 941 |
| › [Leverage Safe Areas](../raw/chapters/ux-text.md#p942) | 942 |
| › [Use Xcode Previews for Both UIKit and SwiftUI](../raw/chapters/ux-text.md#p943) | 943 |
| [Three Key Takeaways](../raw/chapters/ux-text.md#p945) | 945 |

## Notes

- The p.927 list names the SwiftUI counterpart of `UITextView` as `TextEntry`; no such type appears elsewhere in the chapter. [@ux-text p.927]
- The `system(_:design:weight:)` signature is introduced as a modifier but returns `Font`, so the chapter's own usage is as an argument to `.font(...)`. [@ux-text p.927]
- The advice is to avoid hardcoded sizes, yet the edit-menu sample applies a fixed 24 pt bold font and the `ViewThatFits` sample uses a fixed `.system(size:)`; both are demos, not recommended patterns. [@ux-text pp.936-940]
- The "random font colors" on the bad example are visible only in the p.925 screenshot; the transcription lists text only. [@ux-text p.925]

## Derived pages

<!-- generated:derived -->
- [Custom fonts and weights with Dynamic Type](../wiki/dynamic-type-custom-fonts.md) (updated) · topic · pp.934-935
- [Dynamic Type](../wiki/dynamic-type.md) · topic · pp.927-929
- [Layouts that survive large text](../wiki/dynamic-type-layout.md) (updated) · topic · pp.929-931
- [Safe areas](../wiki/safe-area.md) (updated) · topic · pp.942-943
- [Text content types](../wiki/text-content-types.md) (updated) · topic · pp.937-940
- [Text that works](../wiki/text-principles.md) (updated) · topic · pp.924-927, pp.941-942
- [Wrap text instead of truncating it](../wiki/text-truncation-and-wrapping.md) · topic · p.928, pp.932-934
- [Custom actions in the text edit menu](../wiki/edit-menu-custom-actions.md) (updated) · api · p.927, pp.935-937
- [UIFontMetrics](../wiki/uifontmetrics.md) · api · pp.934-935
- [ViewThatFits](../wiki/viewthatfits.md) (updated) · api · p.927, pp.940-941
- [Support Dynamic Type on a screen](../wiki/support-dynamic-type.md) (updated) · playbook · pp.927-935
- [Dynamic Type and text checklist](../wiki/dynamic-type-checklist.md) (updated) · checklist · pp.924-945
- [Testing Dynamic Type](../wiki/dynamic-type-testing.md) (updated) · tool · pp.943-945
<!-- /generated:derived -->
