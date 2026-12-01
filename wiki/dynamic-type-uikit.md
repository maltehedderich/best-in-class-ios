---
type: api
title: Dynamic Type in UIKit text controls
summary: Set a preferred font for a text style and adjustsFontForContentSizeCategory on labels, text fields and text views. Observe size changes for anything else.
aliases: [adjustsFontForContentSizeCategory, UIFont.preferredFont, UIContentSizeCategory.didChangeNotification, registerForTraitChanges, preferredContentSizeCategory, Dynamic Type extension]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.197-201, a11y-dynamic-type pp.208-209, a11y-inspector pp.368-369]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Dynamic Type in UIKit text controls

UIKit's three main text controls, `UILabel`, `UITextView` and `UITextField`, need two steps to follow the user's text size [@a11y-dynamic-type p.197]. Unlike SwiftUI, nothing is on by default. The text styles and the reasons are on [Dynamic Type](dynamic-type.md).

## When to use

- If a UIKit label, text view or text field shows text → opt in with both steps below. [@a11y-dynamic-type p.197]
- If you repeat the two steps on many controls → wrap them in a small extension. [@a11y-dynamic-type p.208]
- If you need to apply logic to things other than the text size when the size changes → observe the change; the trait route also hands you the previous trait collection. [@a11y-dynamic-type pp.199-201]
- If the font is custom, or a number or glyph should scale → use [UIFontMetrics](uifontmetrics.md). [@a11y-dynamic-type p.201]
- If the screen is SwiftUI and you only need the current size → read the `dynamicTypeSize` environment value. [@a11y-dynamic-type p.201]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `adjustsFontForContentSizeCategory` | property of the text control | When true, the control swaps in a font for the new size whenever the user changes the setting | [@a11y-dynamic-type p.197] |
| `UIFont.preferredFont(forTextStyle:)` | class method | Vends the font for a text style at the size set when it is called | [@a11y-dynamic-type p.197] |
| `registerForTraitChanges` | method | Calls your closure when a chosen trait changes, with the previous trait collection; the sample passes `UITraitPreferredContentSizeCategory.self` | [@a11y-dynamic-type pp.199-200] |
| `UIContentSizeCategory.didChangeNotification` | notification | Posts a size change; the new value is in `userInfo` under `UIContentSizeCategory.newValueUserInfoKey` | [@a11y-dynamic-type p.200] |
| `@Environment(\.dynamicTypeSize)` | SwiftUI environment value | The current Dynamic Type size, when you need nothing else | [@a11y-dynamic-type p.201] |

## Example

Both steps on one label, next to a label that does neither [@a11y-dynamic-type p.198] ([full listing](../raw/chapters/a11y-dynamic-type.md#p198)):

```swift
// Adapted from [@a11y-dynamic-type p.198]
let dynamicLabel = UILabel(frame: .zero)
dynamicLabel.numberOfLines = 0
dynamicLabel.text = "Responds to Dynamic Type"

// Dynamic Type support is here
dynamicLabel.adjustsFontForContentSizeCategory = true
dynamicLabel.font = UIFont.preferredFont(forTextStyle: .body)

let nonDynamicLabel = UILabel(frame: .zero)
nonDynamicLabel.numberOfLines = 0
nonDynamicLabel.text = "Doesn't respond to Dynamic Type"
```

To react to a change from a view controller, register for the trait [@a11y-dynamic-type p.200] ([full listing](../raw/chapters/a11y-dynamic-type.md#p200)):

```swift
// Adapted from [@a11y-dynamic-type p.200]
registerForTraitChanges([UITraitPreferredContentSizeCategory.self]) { (self: Self, previousTraitCollection) in
    print("Changed from \(String(describing: previousTraitCollection.preferredContentSizeCategory)) to \(self.traitCollection.preferredContentSizeCategory)")
}
```

Or subscribe to the notification with Combine, a route the book calls fine to use in SwiftUI too [@a11y-dynamic-type p.200]:

```swift
NotificationCenter.default
    .publisher(for: UIContentSizeCategory.didChangeNotification)
    .compactMap{ $0.userInfo?[UIContentSizeCategory.newValueUserInfoKey] }
    .sink { newValue in
        print("Changed content size to: \(newValue)")
    }
    .store(in: &subs)
```

A reusable extension that does the opt-in, with a text style defaulting to `.body` [@a11y-dynamic-type pp.208-209]:

```swift
func supportingDynamicType(withTextStyle textStyle:UIFont.TextStyle = .body) {
    self.numberOfLines = 0
    self.adjustsFontForContentSizeCategory = true
    self.font = UIFont.preferredFont(forTextStyle: textStyle)
}

// At the call site
let testLabel = UILabel(frame: .zero)
testLabel.supportingDynamicType()
```

The book then returns `self` and a `UILabel` from the same function, so calls chain. [@a11y-dynamic-type p.209]

## Gotchas

- With only the font step, the size is right when the font is assigned and never changes after. The second step makes it dynamic. [@a11y-dynamic-type p.197]
- Fonts are immutable. On a size change the control gets a new font instance. [@a11y-dynamic-type p.198]
- The trait route gives you the previous trait collection, the notification route does not; keep your own variable if you need the old value. [@a11y-dynamic-type pp.199-201]
- The trait route is of little use in SwiftUI unless the view sits in a `UIHostingController`. [@a11y-dynamic-type p.200]
- The book's own demo, in the Accessibility Inspector chapter, fixes UIKit labels with `label.textColor = .label` and `label.adjustsFontForContentSizeCategory = true`; it sets no font in those lines. [@a11y-inspector p.368]
- The extension is printed without its enclosing `extension UILabel` declaration, and the chaining version has the same name as the first, one returning nothing and one returning `UILabel`. Use one. The prose says "Of" for "Or". [@a11y-dynamic-type pp.208-209]
- The `registerForTraitChanges` sample is printed with a line break inside the closure's parameter list (`(self: Self,` then `previousTraitCollection`); the layout above joins it. [@a11y-dynamic-type p.200]
- **Not in the book:** the Combine samples use `subs` without declaring it; the pages do not show its type. [@a11y-dynamic-type p.200]
- **Not in the book:** the pages do not say which of the two observation routes runs first, or whether `adjustsFontForContentSizeCategory` has updated the font by the time your closure runs. [@a11y-dynamic-type pp.199-201]

## Since the book

- **iOS 18, iOS 26:** UIKit tracks the traits that supported update methods read, such as `layoutSubviews()` (iOS 18) and `updateProperties()` (iOS 26), so code there that reads the trait collection's `preferredContentSizeCategory` follows size changes without a manual `registerForTraitChanges` call. ([Apple: Automatic trait tracking](https://developer.apple.com/documentation/uikit/automatic-trait-tracking), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: updateProperties()](https://developer.apple.com/documentation/uikit/uiview/updateproperties()), checked 2026-12-01)

## Related

- [Dynamic Type](dynamic-type.md): why text styles, and the table of styles
- [UIFontMetrics](uifontmetrics.md): scaling custom fonts, glyphs and control sizes
- [Layouts that survive large text](dynamic-type-layout.md): using the size change to flip a stack's axis
- [Testing Dynamic Type](dynamic-type-testing.md): changing the size while the app runs
- [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md): running an Accessibility Inspector audit and reading what it lists
- Playbooks and checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md), [Dynamic Type and text checklist](dynamic-type-checklist.md), [Support Dynamic Type on a screen](support-dynamic-type.md)
