---
type: topic
title: Limiting Dynamic Type sizes
summary: "If a view cannot grow without breaking, cap it. Prefer a content size range that still allows large sizes over a maximum point size."
aliases: [dynamicTypeSize, minimumContentSizeCategory, maximumContentSizeCategory, appliedContentSizeCategoryLimitsDescription, maximum point size, cap text size]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.218-222]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Limiting Dynamic Type sizes

Some designs need a ceiling, such as a headline that may not grow past 40 points [@a11y-dynamic-type p.218]. The book shows two ways: clamp the point size yourself, or give the view a range of content size categories, which keeps the text as dynamic as possible [@a11y-dynamic-type pp.219-220]. Scaling text in the first place is on [Dynamic Type](dynamic-type.md).

## Rules

- Support Dynamic Type without limits by default. Cap only where the design cannot grow, and keep those cases rarer than the unlimited ones. [@a11y-dynamic-type pp.218-219]
- Prefer a range ("no bigger than `.accessibility1`, no smaller than `.large`") over a point cap ("keep this at 40 points"); the range is better for accessibility. [@a11y-dynamic-type pp.219-220]
- Whatever the method, let the text reach the largest size you can. [@a11y-dynamic-type p.222]
- SwiftUI: apply the range with `.dynamicTypeSize(_:)`. The font follows from the range, so you can leave out the font definition. [@a11y-dynamic-type p.220]
- UIKit: give the control a text-style font and set `adjustsFontForContentSizeCategory` first; `minimumContentSizeCategory` and `maximumContentSizeCategory` then apply on top. [@a11y-dynamic-type pp.220-221]
- UIKit: if several views share a limit → set it once on their parent; the properties belong to `UIView`. A child's own range still takes precedence over the parent's. [@a11y-dynamic-type pp.221-222]
- If ranges are set at several levels and the result puzzles you → read `appliedContentSizeCategoryLimitsDescription` on the view. [@a11y-dynamic-type p.222]
- If you must cap a point size → compare the preferred font's `pointSize` with the cap and return a system font of the cap's size when it is larger. Re-apply it on every size change. [@a11y-dynamic-type p.219]

| Option | Use when | Cost | Page |
|---|---|---|---|
| Size category range | The view breaks above or below some setting | Users beyond the bound get the bound's size | [@a11y-dynamic-type pp.219-222] |
| Point cap | A spec sets a hard ceiling in points | You write the clamp and its update path yourself | [@a11y-dynamic-type p.219] |

## How it works

Where the bounds go, per framework [@a11y-dynamic-type pp.219-222]:

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Lower bound | `minimumContentSizeCategory = .large` | `.dynamicTypeSize(.large...)` | [@a11y-dynamic-type pp.220-221] |
| Upper bound | `maximumContentSizeCategory = .extraExtraLarge` | `.dynamicTypeSize(...DynamicTypeSize.xxLarge)` | [@a11y-dynamic-type pp.220-221] |
| Both | set both properties | two `.dynamicTypeSize` modifiers in a row | [@a11y-dynamic-type pp.220-221] |
| Whole subtree | the properties on a parent view | not shown | [@a11y-dynamic-type pp.221-222] |
| Point cap update | trait change in a view controller, or Combine in a custom text control | `.onReceive(_:perform:)` into `@State` | [@a11y-dynamic-type p.219] |

The debug string covers the label, its stack view and the view above them, each with its range; the book prints it for `label3` [@a11y-dynamic-type p.222]:

```text
 3. <UIView:0x13b112930>: L <= (none->)L <= XXL
 2. <UIStackView:0x138f20310>: L <= (L->)L <= XXL
 1. <UILabel:0x138f23540>: L <= (L->)L <= XXL
--> L
```

## Implementation

### SwiftUI

Three ranges [@a11y-dynamic-type p.220] ([full listing](../raw/chapters/a11y-dynamic-type.md#p220)):

```swift
VStack {
    Text("No smaller than accessibility1")
        .dynamicTypeSize(.accessibility1...)
    Text("No bigger than Large.")
        .dynamicTypeSize(...DynamicTypeSize.large)
    Text("No smaller than large but no bigger than xxLarge.")
        .dynamicTypeSize(.large...)
        .dynamicTypeSize(...DynamicTypeSize.xxLarge)
}
```

### UIKit

A lower bound on one label, then on the whole stack [@a11y-dynamic-type pp.221-222] ([full listing](../raw/chapters/a11y-dynamic-type.md#p220)):

```swift
// Adapted from [@a11y-dynamic-type pp.221-222]
let label1 = UILabel(frame: .zero)
label1.font = UIFont.preferredFont(forTextStyle: .callout)
label1.adjustsFontForContentSizeCategory = true
label1.text = "No smaller than accessibilityLarge"
label1.minimumContentSizeCategory = .accessibilityLarge
label1.numberOfLines = 0
// …
stack.minimumContentSizeCategory = .large
```

The point cap; p.219 offers it for either framework [@a11y-dynamic-type p.219]:

```swift
func adjustFontSize(withMax max:CGFloat, forTextStyle textStyle: UIFont.TextStyle) -> UIFont {
    let adjustedFont = UIFont.preferredFont(forTextStyle: textStyle)
    let realFontSize = adjustedFont.pointSize

    if realFontSize > max {
        return UIFont.systemFont(ofSize: max)
    } else {
        return adjustedFont
    }
}
```

## Pitfalls

- In the UIKit range listing, the headline font meant for `label3` is assigned to `label2`. `label3` never gets a font, and `label2` ends up with `.headline` instead of `.largeTitle`. [@a11y-dynamic-type p.221]
- **Not in the book:** p.219 describes the SwiftUI route for a point cap (`.onReceive(_:perform:)` and `@State`) but prints no code for it. [@a11y-dynamic-type p.219]
- **Not in the book:** above the cap the helper returns `UIFont.systemFont(ofSize: max)` with no weight. The pages do not say how to keep the text style's weight or a custom font at the cap. [@a11y-dynamic-type p.219]

## How to test

Test at a very small and at the largest size; if both work, the sizes between them do too [@a11y-dynamic-type p.222]. When ranges are set at several levels, print the debug string above to see them all [@a11y-dynamic-type p.222]. The ways to change the size are on [Testing Dynamic Type](dynamic-type-testing.md).

## Since the book

- **Book gap:** For a point cap in UIKit, `UIFontMetrics` has `scaledFont(for:maximumPointSize:)`: it scales the font you pass and constrains it to the maximum size. ([Apple: scaledFont(for:maximumPointSize:)](https://developer.apple.com/documentation/uikit/uifontmetrics/scaledfont(for:maximumpointsize:)), checked 2026-12-01)
- **Book gap:** Apple suggests that a view whose Dynamic Type size is limited with `dynamicTypeSize(_:)` may need the large content viewer: `accessibilityShowsLargeContentViewer()` in SwiftUI, `showsLargeContentViewer` with a `UILargeContentViewerInteraction` in UIKit. Use it only where items must stay small, never in place of Dynamic Type support. ([Apple: accessibilityShowsLargeContentViewer()](https://developer.apple.com/documentation/swiftui/view/accessibilityshowslargecontentviewer()), [Apple: UILargeContentViewerInteraction](https://developer.apple.com/documentation/uikit/uilargecontentviewerinteraction), [Apple: showsLargeContentViewer](https://developer.apple.com/documentation/uikit/uiview/showslargecontentviewer), checked 2026-12-01)

## Related

- [Dynamic Type](dynamic-type.md): text styles, which every limit builds on
- [Layouts that survive large text](dynamic-type-layout.md): flipping and scrolling, the fixes to try before a cap
- [Testing Dynamic Type](dynamic-type-testing.md): checking the smallest and largest sizes
- Playbooks and checklists that use this page: [Dynamic Type and text checklist](dynamic-type-checklist.md), [Support Dynamic Type on a screen](support-dynamic-type.md)
