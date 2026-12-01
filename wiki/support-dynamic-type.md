---
type: playbook
title: Support Dynamic Type on a screen
summary: "Steps from fixed fonts to a screen that works at every size: text styles, scaled custom fonts and values, wrapping, axis flips, scrolling, then test the extremes."
aliases: [adopt Dynamic Type, scalable text, large text support]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.191-227, ux-text pp.927-935]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Support Dynamic Type on a screen

When this playbook is done, every piece of text on a screen follows the user's text size, the layout still works at the smallest and the largest size, and nothing the user could read at a small size is lost at a large one [@a11y-dynamic-type pp.192-193; @a11y-dynamic-type p.222]. Use it for a new screen, or for an old one that still sets point sizes.

## Before you start

- If the screen is SwiftUI → text already scales unless it sets a point size. In step 1, replace each `.font(.system(size:))` whose text should scale; skip step 2. [@a11y-dynamic-type p.207] Step 4 prints UIKit code only.
- If the screen is UIKit → nothing scales by default: do step 2 for every `UILabel`, `UITextView` and `UITextField`. [@a11y-dynamic-type p.197]
- If the screen uses only the system font, at the weights its text styles bring → skip step 3. [@a11y-dynamic-type p.210; @ux-text p.934]
- If no design spec caps a text size → skip step 8. Caps should stay rarer than text without limits. [@a11y-dynamic-type pp.218-219]
- If the feature is new → design for it now: the font size is not guaranteed, static constraints become dynamic, and views that never scrolled may have to. Retrofitting a mature app is painful. [@a11y-dynamic-type pp.209-210]

## Steps

1. **Give text a text style.** Pick the style by the role the text plays ("a headline"), not by a point size. [@a11y-dynamic-type p.195; @ux-text p.928] SwiftUI: `Text` with no font is `.body` and scales; set another style with `.font(.headline)`, while a fixed `.font(.system(size:))` stays at its size and ignores Dynamic Type [@a11y-dynamic-type p.207]; typically, pass a style to `system(_:design:weight:)` [@ux-text p.927]. UIKit: `UIFont.preferredFont(forTextStyle:)`, in step 2. See [Dynamic Type](dynamic-type.md).
2. **Opt each text control in (UIKit).** Set `adjustsFontForContentSizeCategory = true` and assign `UIFont.preferredFont(forTextStyle:)`; with the font alone, the size is right when assigned and never changes after. [@a11y-dynamic-type p.197] Set `numberOfLines = 0` so the text can wrap. [@ux-text p.928] A small `UILabel` extension can do all three in one call. [@a11y-dynamic-type pp.208-209] See [Dynamic Type in UIKit text controls](dynamic-type-uikit.md).
3. **Scale custom fonts and weights.** Question a custom font first; if you keep one, consider limiting it to a few uses, such as only headers or titles, as the author suggests. [@ux-text p.934] SwiftUI scales one with `.custom(_:size:relativeTo:)` [@a11y-dynamic-type p.208]; UIKit passes it through `UIFontMetrics(forTextStyle:)` and `scaledFont(for:)`, then sets `adjustsFontForContentSizeCategory` [@a11y-dynamic-type pp.202-203; @ux-text pp.934-935]. For another weight, SwiftUI adds `fontWeight(_:)` to a style [@a11y-dynamic-type pp.213-214]; UIKit builds `UIFont.systemFont(ofSize:weight:)` from the style's `pointSize` and rebuilds it on every size change [@a11y-dynamic-type pp.211-212]. **Not in the book:** how the font file gets into the app, and a custom typeface with a custom weight in UIKit. [@a11y-dynamic-type p.208; @a11y-dynamic-type pp.211-212] See [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md) and [UIFontMetrics](uifontmetrics.md).
4. **Scale glyphs and controls with the text (UIKit).** Vector images scale with `adjustsImageSizeForAccessibilityContentSizeCategory`; for a control you built, scale its border width, corner radius, width and height with `UIFontMetrics` and `scaledValue(for:)`. [@a11y-dynamic-type pp.203-205] Apply the values again on every size change, through `registerForTraitChanges` or `UIContentSizeCategory.didChangeNotification`, or the control keeps its first size. [@a11y-dynamic-type pp.199-200; @a11y-dynamic-type pp.206-207] A SwiftUI view that only needs the current size reads `@Environment(\.dynamicTypeSize)`. [@a11y-dynamic-type p.201] **Not in the book:** which text style suits a border width or a corner radius; every sample uses `UIFontMetrics.default`. [@a11y-dynamic-type pp.204-205] See [UIFontMetrics](uifontmetrics.md) and [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md).
5. **Let text wrap instead of truncating.** Text that explains a feature must not clip at a larger size; a headline that leads to more content may truncate. [@a11y-dynamic-type p.193] Avoid cutting off text that is part of a larger body of information, and above all text that confirms an action; the book grants a few design reasons to clip. [@ux-text p.932] Give text a flexible height; if the height must stay fixed, set `minimumScaleFactor`, which still clips when even the floor does not fit. [@ux-text pp.932-934] **Not in the book:** code for a control whose height follows its label, and SwiftUI code for wrapping. [@ux-text pp.932-933] See [Wrap text instead of truncating it](text-truncation-and-wrapping.md).
6. **Flip stacks at accessibility sizes.** When the content size crosses into the accessibility sizes, switch a `UIStackView` to a vertical axis, or an `HStack` to a `VStack`. Decide on `isAccessibilityCategory`, not on text styles. [@a11y-dynamic-type pp.215-217] UIKit reads `UIApplication.shared.preferredContentSizeCategory.isAccessibilityCategory` on each `UIContentSizeCategory.didChangeNotification`; SwiftUI reads it from `@Environment(\.sizeCategory)`. [@a11y-dynamic-type pp.216-217] The book's `AdaptableStackView` probably needs two changes before use: its `else if` branch sets a vertical stack back to horizontal at an accessibility size, and nothing adjusts the axis at creation. [@a11y-dynamic-type p.216] See [Layouts that survive large text](dynamic-type-layout.md).
7. **Make the screen scroll.** Put the content in a `UIScrollView` or `ScrollView`, usually together with step 6, so text and other elements can't clip. [@a11y-dynamic-type p.215] Start every new screen as a scrolling view, and don't skip small static screens such as an "About" view. [@ux-text p.931; @a11y-dynamic-type p.218] **Not in the book:** code that embeds a UIKit screen in a scroll view; the best approach depends on the architecture. [@a11y-dynamic-type p.218] See [Layouts that survive large text](dynamic-type-layout.md).
8. **Cap a size only where the design can't grow.** Prefer a range of content size categories over a maximum point size, and let the text reach the largest size you can. [@a11y-dynamic-type pp.219-222] SwiftUI applies a range with `.dynamicTypeSize(_:)`; UIKit sets `minimumContentSizeCategory` and `maximumContentSizeCategory` after the opt-in, on the control or a parent view. [@a11y-dynamic-type pp.220-222] **Not in the book:** SwiftUI code for a point cap. [@a11y-dynamic-type p.219] See [Limiting Dynamic Type sizes](dynamic-type-size-limits.md).
9. **Test the smallest and the largest size.** If the screen handles both, the sizes between will do. [@a11y-dynamic-type p.222] Change the size while the app runs with Xcode's Environment Overrides, or with the Text Size control in Control Center: a change that shows only after the view reloads is a problem. [@a11y-dynamic-type pp.223-224] Preview a SwiftUI view at every `ContentSizeCategory` [@a11y-dynamic-type p.225], and on the smallest iPhone at the largest accessibility size [@ux-text pp.930-931]. **Not in the book:** a Dynamic Type preview written with the `#Preview` macro or `dynamicTypeSize`; other chapters print `#Preview`, but none sets a size. [@a11y-dynamic-type p.225] See [Testing Dynamic Type](dynamic-type-testing.md).

## Done when

- No text sets a fixed point size, except a cap the design needs (step 8), and every UIKit text control sets `adjustsFontForContentSizeCategory`. [@a11y-dynamic-type p.197; @a11y-dynamic-type p.207]
- At the largest size, no text that explains a feature or confirms an action is truncated or clipped. [@a11y-dynamic-type p.193; @ux-text p.932]
- At accessibility sizes, rows that no longer fit side by side stack vertically, and all content can be scrolled to. [@a11y-dynamic-type p.215]
- A size change made in Control Center shows on the open screen at once. [@a11y-dynamic-type p.224]
- The [Dynamic Type and text checklist](dynamic-type-checklist.md) passes.

## Related

- [Dynamic Type](dynamic-type.md): text styles, and why fixed sizes fail
- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): the opt-in and size-change observers
- [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md): keeping a typeface or weight while the size scales
- [UIFontMetrics](uifontmetrics.md): scaling custom fonts and plain values
- [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md): glyphs that grow with the text
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): flexible height and minimum scale factors
- [Layouts that survive large text](dynamic-type-layout.md): stack flips and scroll views, with code
- [Limiting Dynamic Type sizes](dynamic-type-size-limits.md): ranges and point caps
- [Testing Dynamic Type](dynamic-type-testing.md): Environment Overrides, Control Center and previews
- [Dynamic Type and text checklist](dynamic-type-checklist.md): reviewing the finished screen
- [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md): the other settings a screen must follow
