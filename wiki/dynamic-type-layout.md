---
type: topic
title: Layouts that survive large text
summary: "At accessibility sizes, flip horizontal stacks to vertical, let labels wrap, and put the content in a scroll view so nothing is cut off."
aliases: [isAccessibilityCategory, flip stack axis, adaptable stack, accessibility sizes, AX sizes, ScrollView for large text]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.191-194, a11y-dynamic-type pp.214-218, ux-text pp.929-931, a11y-inspector pp.369-372]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Layouts that survive large text

With Dynamic Type the font size is never fixed, so a design stretches in every direction and absolute layouts stop working [@a11y-dynamic-type p.192]. Sooner or later a row will not fit its text side by side; Apple's own apps then switch from a horizontal to a vertical layout, and screens scroll [@a11y-dynamic-type pp.193-194; @a11y-dynamic-type pp.214-215]. Text styles themselves are on [Dynamic Type](dynamic-type.md).

## Rules

- Keep every layout ready to switch from horizontal to vertical when the text gets large, the way stock Apple apps do. [@a11y-dynamic-type pp.193-194]
- At accessibility sizes, flip the stack: change the `UIStackView` axis in UIKit, swap `HStack` for `VStack` in SwiftUI. [@a11y-dynamic-type p.215]
- Decide on whether the content size has crossed into the accessibility sizes (`isAccessibilityCategory`), not on individual text styles. [@a11y-dynamic-type pp.215-217]
- Put the content in a scroll view (`UIScrollView`, `ScrollView`) so text and other elements don't clip. The two fixes usually go together. [@a11y-dynamic-type p.215]
- Start every new screen as a scrolling view; nearly every view should be one. [@ux-text p.931]
- Don't trust "it fits". Text that fits a typical iPhone with room to spare is cut off on the smallest iPhone at the largest accessibility size. [@ux-text pp.930-931]
- Watch small static screens, such as an "About" view with the icon, some metadata and a blurb: they often clip at large sizes. Embed them in a scroll view. [@a11y-dynamic-type p.218]
- UIKit: if labels truncate at large sizes → widen the container (the book uses the readable content guide), let its height grow, and set `numberOfLines = 0`. [@a11y-inspector p.371]
- In a view controller you can check the trait collection's content size instead. It may differ from `UIApplication`'s value, because trait collections can be overridden. [@a11y-dynamic-type p.217]

## How it works

The parts of an adaptable stack [@a11y-dynamic-type pp.215-218]:

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Is an accessibility size active? | `UIApplication.shared.preferredContentSizeCategory.isAccessibilityCategory` | `isAccessibilityCategory` on `@Environment(\.sizeCategory)` | [@a11y-dynamic-type pp.216-217] |
| Notice a change | `UIContentSizeCategory.didChangeNotification` through Combine; in a view controller, `registerForTraitChanges` on `UITraitPreferredContentSizeCategory` | the `@Environment` value | [@a11y-dynamic-type pp.216-217] |
| Vertical form | `axis = .vertical`, `alignment = .fill` | `VStack` | [@a11y-dynamic-type pp.216-217] |
| Horizontal form | `axis = .horizontal`, `alignment = .firstBaseline` | `HStack` | [@a11y-dynamic-type pp.216-218] |
| Scrolling | `UIScrollView` | `ScrollView` | [@a11y-dynamic-type p.215; @ux-text p.931] |

At the largest size the Settings app shows the pattern: titles wrap, and values such as "On" move below their row title instead of beside it. [@a11y-dynamic-type pp.214-215]

## Implementation

### SwiftUI

A stack that picks its axis from the size category [@a11y-dynamic-type pp.217-218] ([full listing](../raw/chapters/a11y-dynamic-type.md#p217)):

```swift
// Adapted from [@a11y-dynamic-type pp.217-218]
struct AdaptableStack<StackBody: View>: View {
    @Environment(\.sizeCategory) var contentSizeCategory
    let stackBody: StackBody

    init(@ViewBuilder stackBody: @escaping () -> StackBody) {
        self.stackBody = stackBody()
    }

    var body: some View {
        if contentSizeCategory.isAccessibilityCategory {
            VStack { self.stackBody }
        } else {
            HStack { self.stackBody }
        }
    }
}
// …
```

The scrolling fix for text that runs off the screen [@ux-text p.931]:

```swift
var body: some View {
    ScrollView {
        Text(markdown)
            .padding()
    }
}
```

### UIKit

The stack view subclass; its initializer subscribes to `UIContentSizeCategory.didChangeNotification` and calls `adjustAxisIfNeeded()` on each change [@a11y-dynamic-type pp.215-216] ([full listing](../raw/chapters/a11y-dynamic-type.md#p215)):

```swift
// Adapted from [@a11y-dynamic-type pp.215-216]
class AdaptableStackView: UIStackView {
    // …
    private func adjustAxisIfNeeded() {
        let isAccessibilitySize = UIApplication.shared.preferredContentSizeCategory.isAccessibilityCategory

        if isAccessibilitySize && axis != .vertical {
            axis = .vertical
            alignment = .fill
        } else if axis != .horizontal {
            axis = .horizontal
            alignment = .firstBaseline
        }
    }
}
```

The Inspector chapter's fix for labels cut off with an ellipsis [@a11y-inspector p.371] ([full listing](../raw/chapters/a11y-inspector.md#p371)):

```swift
// Adapted from [@a11y-inspector p.371]
// Fix 4 (abbreviated)
detailsContainerStackView.widthAnchor.constraint(equalTo: view.readableContentGuide.widthAnchor),
detailsContainerStackView.heightAnchor.constraint(greaterThanOrEqualToConstant: 100)

// Fix 4
label.numberOfLines = 0
```

## Pitfalls

- The `AdaptableStackView` listing guards only its first branch with the accessibility check. At an accessibility size with the axis already vertical, the `else if axis != .horizontal` branch runs and sets it back to horizontal. The prose says the stack stays vertical. [@a11y-dynamic-type p.216]
- The same listing calls `adjustAxisIfNeeded()` only from the change notification, never from `init`. A stack created while an accessibility size is already active probably keeps its first axis until the size changes again; the prose says it flips automatically. Not compiled. [@a11y-dynamic-type p.216]
- A trait-collection check can report another size than `UIApplication.shared.preferredContentSizeCategory`, since traits can be overridden. [@a11y-dynamic-type p.217]
- The Inspector's truncation demo is UIKit only: the book says SwiftUI's layout system avoids that issue. [@a11y-inspector p.370]
- **Not in the book:** code for embedding a UIKit screen in a scroll view. p.218 says the best approach depends on the architecture (a base view controller, a custom control that owns the scroll view) and prints none. [@a11y-dynamic-type p.218]

## How to test

- In Accessibility Inspector's Settings mode, drag the Dynamic type slider up and look for text that clips. [@a11y-inspector pp.369-370] See [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md).
- Preview the screen on the smallest iPhone at the largest accessibility size. [@ux-text pp.930-931]
- Compare with a stock Apple app: set the largest text size and see how its layout changes axis. [@a11y-dynamic-type pp.193-194]

The other ways to change the size are on [Testing Dynamic Type](dynamic-type-testing.md); the review items are on [Dynamic Type and text checklist](dynamic-type-checklist.md).

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks the `sizeCategory` environment value, `ContentSizeCategory` and its `isAccessibilityCategory` deprecated (iOS 27.3, in beta on the check date); in SwiftUI read `@Environment(\.dynamicTypeSize)` and check `isAccessibilitySize`. UIKit's `UIContentSizeCategory.isAccessibilityCategory` is unaffected. ([Apple: sizeCategory](https://developer.apple.com/documentation/swiftui/environmentvalues/sizecategory), [Apple: isAccessibilitySize](https://developer.apple.com/documentation/swiftui/dynamictypesize/isaccessibilitysize), [Apple: ContentSizeCategory](https://developer.apple.com/documentation/swiftui/contentsizecategory), [Apple: UIContentSizeCategory.isAccessibilityCategory](https://developer.apple.com/documentation/uikit/uicontentsizecategory/isaccessibilitycategory), checked 2026-12-01)
- **Book gap:** To make a UIKit screen scroll with Auto Layout, constrain its content to the scroll view's `contentLayoutGuide`, which stands for the scrollable content area, and use `frameLayoutGuide` for constraints that involve the scroll view's own frame. Both exist since iOS 11. ([Apple: contentLayoutGuide](https://developer.apple.com/documentation/uikit/uiscrollview/contentlayoutguide), [Apple: frameLayoutGuide](https://developer.apple.com/documentation/uikit/uiscrollview/framelayoutguide), checked 2026-12-01)

## Related

- [Dynamic Type](dynamic-type.md): text styles, the starting point for scaling text
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): flexible height or a minimum scale factor
- [ViewThatFits](viewthatfits.md): letting SwiftUI pick the first alternative that fits
- [Adapt with size classes, not device checks](size-classes.md): layout changes driven by width rather than text size
- [Dynamic Type and text checklist](dynamic-type-checklist.md): the review for text and large sizes
- [Testing Dynamic Type](dynamic-type-testing.md): changing sizes while the app runs
- [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md): the Inspector's Dynamic type slider
- [Limiting Dynamic Type sizes](dynamic-type-size-limits.md): capping the text size of views that cannot grow
- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): preferred fonts and size changes in UIKit text controls
- [Safe areas](safe-area.md): keeping content clear of the notch, Dynamic Island and home indicator
- [Text direction and length across languages](text-direction-and-length.md): natural alignment and room for longer translations
- Playbooks and checklists that use this page: [Stress-test a design against real data](design-robustness-checklist.md), [Support Dynamic Type on a screen](support-dynamic-type.md)
