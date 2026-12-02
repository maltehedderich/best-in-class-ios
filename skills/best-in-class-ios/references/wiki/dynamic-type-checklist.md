---
type: checklist
title: Dynamic Type and text checklist
summary: "Checks for text: styles instead of point sizes, no truncation, layouts that flip and scroll at accessibility sizes, scaled images, both extremes tested."
aliases: [Dynamic Type review, text size review, large text audit]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.191-227, ux-text pp.924-945, a11y-images pp.160-161]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Dynamic Type and text checklist

Run this against a screen, or a diff that touches its text, before it ships. The book's position is that text answers to accessibility needs before design preferences [@ux-text p.926]. The rest of a screen's accessibility review is the [Accessibility audit checklist](accessibility-audit-checklist.md).

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Text styles and fonts

- [ ] Fonts are picked by the role their text plays (headline, body, caption) rather than to hit a point size. [@a11y-dynamic-type p.195; @ux-text p.928] → [Dynamic Type](dynamic-type.md)
- [ ] SwiftUI text has no font, a text style such as `.font(.headline)`, or a style passed to `system(_:design:weight:)`, the book's typical route; any `.font(.system(size:))` is deliberate, because a fixed size ignores Dynamic Type. [@a11y-dynamic-type p.207; @ux-text p.927] → [Dynamic Type](dynamic-type.md)
- [ ] Every UIKit `UILabel`, `UITextView` and `UITextField` gets `UIFont.preferredFont(forTextStyle:)` and sets `adjustsFontForContentSizeCategory = true`. [@a11y-dynamic-type p.197] → [Dynamic Type in UIKit text controls](dynamic-type-uikit.md)
- [ ] **Consider:** A custom font, if there is one, was questioned and is limited to a few uses; only headers or titles is the author's example. [@ux-text p.934] → [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md)
- [ ] Every custom font scales: SwiftUI uses `.custom(_:size:relativeTo:)`, UIKit passes it through `UIFontMetrics` and `scaledFont(for:)` and sets `adjustsFontForContentSizeCategory`. [@a11y-dynamic-type p.208; @ux-text pp.934-935] → [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md), [UIFontMetrics](uifontmetrics.md)
- [ ] A custom weight keeps the size scaling: SwiftUI adds `fontWeight(_:)` to a text style; UIKit builds the system font from the style's `pointSize` and rebuilds it on every size change. [@a11y-dynamic-type pp.211-214] → [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md)
- [ ] Sizes a custom UIKit control takes from the text (border width, corner radius, width, height) come from `UIFontMetrics` `scaledValue(for:)`. [@a11y-dynamic-type pp.204-205] → [UIFontMetrics](uifontmetrics.md)

### Live size changes

- [ ] UIKit code that builds fonts or values by hand, or reads the size category, runs again on each change, through `registerForTraitChanges` or `UIContentSizeCategory.didChangeNotification`. [@a11y-dynamic-type pp.199-200; @a11y-dynamic-type pp.206-207] → [Dynamic Type in UIKit text controls](dynamic-type-uikit.md), [UIFontMetrics](uifontmetrics.md)
- [ ] **Run:** A text size change made in Control Center shows on the open screen at once, with no reload. [@a11y-dynamic-type p.224] → [Testing Dynamic Type](dynamic-type-testing.md)

### Truncation and wrapping

- [ ] UIKit labels whose text can grow set `numberOfLines = 0`. [@ux-text p.928] → [Wrap text instead of truncating it](text-truncation-and-wrapping.md)
- [ ] Text containers have a flexible height; one whose height must stay fixed sets a minimum scale factor. **Not in the book:** code for a control whose height follows its label, and SwiftUI code for wrapping. [@ux-text pp.932-933] → [Wrap text instead of truncating it](text-truncation-and-wrapping.md)
- [ ] **Run:** For the most part, text readable at a small size is still readable at the largest, and text that explains a feature never clips; a headline that hints at more content is the book's example of text that perhaps could truncate. [@a11y-dynamic-type p.193] → [Wrap text instead of truncating it](text-truncation-and-wrapping.md)
- [ ] **Run:** At the largest size, no text that confirms an action, such as a "Sign up with …" button title, is cut off. [@ux-text p.932] → [Wrap text instead of truncating it](text-truncation-and-wrapping.md)

### Layout at accessibility sizes

- [ ] Content laid out side by side switches to a vertical axis at accessibility sizes: the `UIStackView` axis in UIKit, `HStack` to `VStack` in SwiftUI. [@a11y-dynamic-type p.215] → [Layouts that survive large text](dynamic-type-layout.md)
- [ ] The switch tests `isAccessibilityCategory`, not individual text styles. [@a11y-dynamic-type pp.215-217] → [Layouts that survive large text](dynamic-type-layout.md)
- [ ] A copy of the book's `AdaptableStackView` was changed so that its `else if` branch can't turn a vertical stack back to horizontal at an accessibility size, and so that the axis is also set at creation; read as printed, the listing does neither (not compiled). [@a11y-dynamic-type p.216] → [Layouts that survive large text](dynamic-type-layout.md)
- [ ] The screen's content sits in a `UIScrollView` or `ScrollView`, small static screens such as an "About" view included. **Not in the book:** code that embeds a UIKit screen in a scroll view. [@a11y-dynamic-type p.215; @a11y-dynamic-type p.218; @ux-text p.931] → [Layouts that survive large text](dynamic-type-layout.md)
- [ ] SwiftUI text that has a shorter version offers both inside `ViewThatFits`, longest first. [@ux-text p.940] → [ViewThatFits](viewthatfits.md)
- [ ] **Run:** On the smallest iPhone at the largest accessibility size, no text is cut off and every element can be scrolled to. [@ux-text pp.930-931; @a11y-dynamic-type p.215] → [Layouts that survive large text](dynamic-type-layout.md)

### Size limits

- [ ] Every size limit sits on a view whose design cannot grow, and limited views are rarer than unlimited ones. [@a11y-dynamic-type pp.218-219] → [Limiting Dynamic Type sizes](dynamic-type-size-limits.md)
- [ ] **Consider:** Limits are ranges of size categories rather than point caps, which the book calls much more ideal for accessibility: `.dynamicTypeSize(_:)` in SwiftUI, `minimumContentSizeCategory` and `maximumContentSizeCategory` in UIKit. [@a11y-dynamic-type pp.219-221] → [Limiting Dynamic Type sizes](dynamic-type-size-limits.md)
- [ ] Every limit still allows the largest font size the design can take. [@a11y-dynamic-type p.222] → [Limiting Dynamic Type sizes](dynamic-type-size-limits.md)
- [ ] UIKit limits sit on controls that already have a text-style font and `adjustsFontForContentSizeCategory`. [@a11y-dynamic-type pp.220-221] → [Limiting Dynamic Type sizes](dynamic-type-size-limits.md)
- [ ] A point cap, where a spec demands one, is applied again on every size change. **Not in the book:** SwiftUI code for a point cap. [@a11y-dynamic-type p.219] → [Limiting Dynamic Type sizes](dynamic-type-size-limits.md)

### Glyphs and images

- [ ] **Consider:** A glyph that shows how something is done or where a tap leads, and that users could not see well unscaled, grows at accessibility sizes; so does one like those Apple scales in its own apps. These are the author's two tests, each a "probably"; the book has no hard rule. [@a11y-images pp.160-161] → [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md)
- [ ] UIKit vector images that should grow set `adjustsImageSizeForAccessibilityContentSizeCategory`. [@a11y-dynamic-type p.203] → [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md)
- [ ] Their image views are sized with `greaterThanOrEqualToConstant`, not `equalToConstant`. [@a11y-images p.160] → [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md)
- [ ] **Run:** At an accessibility size, those glyphs have grown along with the text. [@a11y-images p.160] → [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md)

### Other text features

- [ ] Size, weight and color give the text a hierarchy; the book faults its bad example for a header smaller than the text below it. [@ux-text pp.925-926] → [Text that works](text-principles.md)
- [ ] Text inputs whose content has a known type (a name, an address, a one-time code, a password) set `textContentType`. [@ux-text pp.938-939] → [Text content types](text-content-types.md)
- [ ] UIKit text views and the containers around them are constrained to the safe area layout guide. [@ux-text pp.942-943] → [Safe areas](safe-area.md)
- [ ] Custom edit menu actions are added to the `suggestedActions`, not in place of them. [@ux-text pp.936-937] → [Custom actions in the text edit menu](edit-menu-custom-actions.md)

### Testing

- [ ] SwiftUI views, and UIKit views wrapped for Xcode Previews, have previews at the smallest and the largest size category, or one per `ContentSizeCategory`. **Not in the book:** a Dynamic Type preview written with the `#Preview` macro; other chapters print `#Preview`, but none sets a size category. [@a11y-dynamic-type p.225; @ux-text pp.943-944] → [Testing Dynamic Type](dynamic-type-testing.md)
- [ ] **Run:** The screen was checked at the smallest and at the largest text size. [@a11y-dynamic-type p.222] → [Testing Dynamic Type](dynamic-type-testing.md)

## Since the book

- **iOS 18, iOS 26:** The UIKit live-size-change item: UIKit tracks the traits that supported update methods read, such as `layoutSubviews()` (iOS 18) and `updateProperties()` (iOS 26), so code there that reads the size category follows changes without a manual registration. See [Dynamic Type in UIKit text controls](dynamic-type-uikit.md). ([Apple: Automatic trait tracking](https://developer.apple.com/documentation/uikit/automatic-trait-tracking), [Apple: layoutSubviews()](https://developer.apple.com/documentation/uikit/uiview/layoutsubviews()), [Apple: updateProperties()](https://developer.apple.com/documentation/uikit/uiview/updateproperties()), checked 2026-12-01)
- **Book gap:** The flexible-height item in SwiftUI: text wraps by default, since the `lineLimit` environment value defaults to `nil`. See [Wrap text instead of truncating it](text-truncation-and-wrapping.md). ([Apple: lineLimit](https://developer.apple.com/documentation/swiftui/environmentvalues/linelimit), checked 2026-12-01)
- **iOS 27.3 (beta):** The `isAccessibilityCategory` item and the previews item: Apple's documentation marks SwiftUI's `sizeCategory` environment value and `ContentSizeCategory` deprecated (iOS 27.3, in beta on the check date). In SwiftUI, check `dynamicTypeSize` and its `isAccessibilitySize`; UIKit's `isAccessibilityCategory` is unaffected. See [Layouts that survive large text](dynamic-type-layout.md). ([Apple: sizeCategory](https://developer.apple.com/documentation/swiftui/environmentvalues/sizecategory), [Apple: ContentSizeCategory](https://developer.apple.com/documentation/swiftui/contentsizecategory), [Apple: isAccessibilitySize](https://developer.apple.com/documentation/swiftui/dynamictypesize/isaccessibilitysize), [Apple: UIContentSizeCategory.isAccessibilityCategory](https://developer.apple.com/documentation/uikit/uicontentsizecategory/isaccessibilitycategory), checked 2026-12-01)
- **Book gap:** The scroll view item in UIKit: constrain the content to the scroll view's `contentLayoutGuide`, and use `frameLayoutGuide` for constraints on the scroll view's own frame. See [Layouts that survive large text](dynamic-type-layout.md). ([Apple: contentLayoutGuide](https://developer.apple.com/documentation/uikit/uiscrollview/contentlayoutguide), [Apple: frameLayoutGuide](https://developer.apple.com/documentation/uikit/uiscrollview/framelayoutguide), checked 2026-12-01)
- **iOS 16:** The `ViewThatFits` item: Apple's documentation says `ViewThatFits` constrains both axes by default and shows the first child whose ideal size fits on them; the order is usually largest to smallest, but not always. See [ViewThatFits](viewthatfits.md). ([Apple: ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits), checked 2026-12-01)
- **iOS 27:** The previews item: Apple's documentation marks `PreviewProvider` and `previewLayout(_:)` deprecated; write previews with the `#Preview` macro (`Preview(_:body:)`). See [Testing Dynamic Type](dynamic-type-testing.md). ([Apple: PreviewProvider](https://developer.apple.com/documentation/swiftui/previewprovider), [Apple: previewLayout(_:)](https://developer.apple.com/documentation/swiftui/view/previewlayout(_:)), checked 2026-12-01)
- **iOS 27:** The edit menu item: Apple deprecates `textView(_:editMenuForTextIn:suggestedActions:)` on iOS and iPadOS; implement `textView(_:editMenuForTextInRanges:suggestedActions:)` (iOS 26), which receives the selected ranges and the same `suggestedActions`. See [Custom actions in the text edit menu](edit-menu-custom-actions.md). ([Apple: textView(_:editMenuForTextIn:suggestedActions:)](https://developer.apple.com/documentation/uikit/uitextviewdelegate/textview(_:editmenufortextin:suggestedactions:)), [Apple: textView(_:editMenuForTextInRanges:suggestedActions:)](https://developer.apple.com/documentation/uikit/uitextviewdelegate/textview(_:editmenufortextinranges:suggestedactions:)), checked 2026-12-01)

## Related

- [Dynamic Type](dynamic-type.md): text styles, and why fixed sizes fail
- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): the opt-in and the size-change observers
- [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md): a typeface or weight that still scales
- [UIFontMetrics](uifontmetrics.md): scaled fonts and scaled values
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): what may truncate, flexible height, minimum scale factor
- [Layouts that survive large text](dynamic-type-layout.md): axis flips, scroll views and the `AdaptableStackView` listing
- [Limiting Dynamic Type sizes](dynamic-type-size-limits.md): ranges and point caps
- [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md): glyphs that grow with the text
- [Testing Dynamic Type](dynamic-type-testing.md): Control Center, Environment Overrides and previews
- [Text that works](text-principles.md): the book's principles for text
- [Support Dynamic Type on a screen](support-dynamic-type.md): the steps that make these checks pass
- [Test a screen with assistive technologies](test-accessibility.md): the full test pass, text sizes included
- [Accessibility audit checklist](accessibility-audit-checklist.md): the rest of the accessibility review
- [Stress-test a design against real data](design-robustness-checklist.md): checks of a design against long text, no data, large text and other real conditions
