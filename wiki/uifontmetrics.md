---
type: api
title: UIFontMetrics
summary: Scales custom fonts and plain numbers, such as a border width or a control height, in step with a text style.
aliases: [UIFontMetrics, scaledFont, scaledValue, scale a custom font, scaled control size]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.201-207, ux-text pp.934-935]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIFontMetrics

`UIFontMetrics` is the UIKit type that vends a size, or a custom font, scaled for the user's content size preference relative to a text style [@a11y-dynamic-type p.201]. It covers what `preferredFont(forTextStyle:)` cannot: custom fonts, and icons, borders or controls that should grow with the text [@a11y-dynamic-type pp.201-203].

## When to use

- If you need a custom font to follow Dynamic Type → pass it to `scaledFont(for:)`. The book still recommends the system font for most apps. [@a11y-dynamic-type p.201; @ux-text p.934]
- If a control's border, corner radius, width or height should grow with the text → call `scaledValue(for:)` on a number. [@a11y-dynamic-type pp.203-205]
- If a plain system-font label is all you have → use [Dynamic Type in UIKit text controls](dynamic-type-uikit.md) instead; the system font scales without it. [@a11y-dynamic-type p.201]
- If the glyph is vector artwork → the `adjustsImageSizeForAccessibilityContentSizeCategory` route does it; see [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md). [@a11y-dynamic-type p.203]
- If the screen is SwiftUI → SwiftUI handles text styles itself and this type is not the route; custom fonts are on [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md). [@a11y-dynamic-type p.207]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIFontMetrics.default` | class property | Metrics for the `body` text style | [@a11y-dynamic-type p.203] |
| `UIFontMetrics(forTextStyle:)` | initializer | Metrics for the text style you pass, such as `.headline` for something larger than `body` | [@a11y-dynamic-type pp.202-203; @ux-text p.935] |
| `scaledFont(for:)` | method, `(UIFont) -> UIFont` | Returns the custom font scaled for the user's setting | [@a11y-dynamic-type p.202] |
| `scaledValue(for:)` | method | Returns the number scaled for the user's setting; the sample passes `2`, `8`, `120` and `52` and returns the results as `CGFloat` | [@a11y-dynamic-type p.204] |
| `UIFont.labelFontSize` | class property, `CGFloat` | A base size for a label, which the sample scales from | [@a11y-dynamic-type pp.201-202] |
| `UIFont.buttonFontSize`, `smallSystemFontSize`, `systemFontSize` | class properties, `CGFloat` | The other base sizes UIKit supplies | [@a11y-dynamic-type pp.201-202] |
| `adjustsFontForContentSizeCategory` | property of the text control | Set to true right after the scaled font in every sample; the ux-text sample's comment calls it the opt-in to Dynamic Type | [@a11y-dynamic-type pp.202-203; @ux-text p.935] |

## Example

The common form: a text style, a custom font, then the scaled font [@a11y-dynamic-type p.203]; [full listing](../raw/chapters/a11y-dynamic-type.md#p203). The same call on a single line, with `Futuro-Bold`, is on [@ux-text pp.934-935].

```swift
// Adapted from [@a11y-dynamic-type pp.202-203]
guard let customFont = UIFont(name: "alarmclock", size: UIFont.labelFontSize) else {
    fatalError("Couldn't find custom font alarmclock")
}
let customFontTextStyleLabel = UILabel(frame: .zero)
let metrics = UIFontMetrics(forTextStyle: .body)
customFontTextStyleLabel.font = metrics.scaledFont(for: customFont)
customFontTextStyleLabel.adjustsFontForContentSizeCategory = true
customFontTextStyleLabel.text = "Custom font from text style."
```

For a control that is not text, the book keeps the numbers in an `enum` and scales each with `scaledValue(for:)` [@a11y-dynamic-type pp.204-205]; [full listing](../raw/chapters/a11y-dynamic-type.md#p204).

```swift
// Adapted from [@a11y-dynamic-type pp.204-205]
enum ScaleElement {
    case borderWidth, cornerRadius, controlWidth, controlHeight

    func scaledElementSize() -> CGFloat {
        switch self {
        case .borderWidth:
            return UIFontMetrics.default.scaledValue(for: 2)
        case .cornerRadius:
            return UIFontMetrics.default.scaledValue(for: 8)
        // …
        }
    }
}
```

Use it in the initializer, then repeat the same assignments when the size changes. The book does that in the sink closure (the part from "Apply the new dynamic sizing" on) of the Combine pipeline from [Dynamic Type in UIKit text controls](dynamic-type-uikit.md), because a control that sizes itself once keeps the first size [@a11y-dynamic-type pp.205-207]:

```swift
// Adapted from [@a11y-dynamic-type pp.205-207]
// Dynamic corner radius and border width
layer.cornerRadius = ScaleElement.cornerRadius.scaledElementSize()
layer.borderWidth = ScaleElement.borderWidth.scaledElementSize()
// …
widthConstraint = widthAnchor.constraint(equalToConstant: ScaleElement.controlWidth.scaledElementSize())
// …
// Apply the new dynamic sizing
self.widthConstraint.constant = ScaleElement.controlWidth.scaledElementSize()
// …
self.layer.borderWidth = ScaleElement.borderWidth.scaledElementSize()
// …
```

## Gotchas

- Set `adjustsFontForContentSizeCategory` with the scaled font, as every sample does. The book makes the point on a preferred font: without the flag the size is right at load and stale after a change. It does not repeat it for a scaled font. [@a11y-dynamic-type pp.202-203; @a11y-dynamic-type p.206]
- The same is true of scaled numbers: `scaledValue(for:)` runs once, so repeat it in a size-change handler. [@a11y-dynamic-type pp.206-207]
- The two font samples are equivalent; the first scales with the `body` style through `UIFontMetrics.default`, the second names the style. [@a11y-dynamic-type p.203]
- p.203 says the metrics can "return a scaled font from any `CGFloat` value", but `scaledValue(for:)` as printed on p.204 returns a `CGFloat`, not a font. [@a11y-dynamic-type pp.203-204]
- The book says the control's font adapts too, but the printed `ScaledControl` code sets no font. [@a11y-dynamic-type pp.205-207]
- **Not in the book:** the control's declarations (`widthConstraint`, `heightConstraint`, `textLabel`, `subs`) are not printed. [@a11y-dynamic-type pp.205-207]
- **Not in the book:** how the font file `alarmclock` or `Futuro-Bold` gets into the app; no chapter explains it. [@a11y-dynamic-type p.202; @ux-text p.934] The sample project's Info.plist, converted to Swift on [plutil](plutil.md), lists `alarmclock.ttf` under `UIAppFonts` without comment.
- **Not in the book:** which text style suits a border width or a corner radius; every `scaledValue` sample uses `UIFontMetrics.default`. [@a11y-dynamic-type pp.204-205]

## Since the book

- **Book gap:** Apple's reference says `adjustsFontForContentSizeCategory` takes effect only on a font from `preferredFont(forTextStyle:)` or from a `UIFontMetrics` scaling method, so a scaled custom font with the flag set follows size changes like a preferred font. Pass `scaledFont(for:)` the custom font at the size that suits the default Large setting. ([Apple: adjustsFontForContentSizeCategory](https://developer.apple.com/documentation/uikit/uicontentsizecategoryadjusting/adjustsfontforcontentsizecategory), [Apple: Scaling fonts automatically](https://developer.apple.com/documentation/uikit/scaling-fonts-automatically), checked 2026-12-01)
- **Book gap:** `UIFontMetrics` also has `scaledFont(for:maximumPointSize:)`, which caps the scaled font at a point size, and `scaledFont(for:compatibleWith:)` and `scaledValue(for:compatibleWith:)`, which scale for a given trait collection. Apple describes `scaledValue(for:)` as a way to scale the height of visual elements that contain text, such as a button's background. ([Apple: UIFontMetrics](https://developer.apple.com/documentation/uikit/uifontmetrics), [Apple: scaledValue(for:)](https://developer.apple.com/documentation/uikit/uifontmetrics/scaledvalue(for:)), checked 2026-12-01)
- **Book gap:** In SwiftUI, the `ScaledMetric` property wrapper scales a number with Dynamic Type, with the default scaling or relative to the text style passed to `init(wrappedValue:relativeTo:)`; Apple's custom-font article scales padding relative to `body` with it. ([Apple: ScaledMetric](https://developer.apple.com/documentation/swiftui/scaledmetric), [Apple: Applying custom fonts to text](https://developer.apple.com/documentation/swiftui/applying-custom-fonts-to-text), checked 2026-12-01)

## Related

- [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md): when a custom font is worth it, and the SwiftUI route
- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): the opt-in and the size-change notification
- [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md): glyphs that grow with text, and arbitrary custom controls
- [Dynamic Type](dynamic-type.md): text styles instead of fixed point sizes
- Playbooks and checklists that use this page: [Dynamic Type and text checklist](dynamic-type-checklist.md), [Support Dynamic Type on a screen](support-dynamic-type.md)
