---
type: topic
title: Custom fonts and weights with Dynamic Type
summary: "Prefer system fonts. If you need a custom font or a different weight, keep the text style's scaled size and apply your font or weight to it."
aliases: [custom font weight, fontWeight, custom font relative to text style, question custom fonts]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.207-208, a11y-dynamic-type pp.210-214, ux-text pp.934-935]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Custom fonts and weights with Dynamic Type

Text styles fix both a size and a weight: a headline is heavier than a caption [@a11y-dynamic-type p.210]. When a design wants another weight, the trick is to keep the size the text style vends for the user's setting and change only the weight [@a11y-dynamic-type p.212]; another typeface is scaled against a text style [@a11y-dynamic-type p.208]. Before that, ask whether the custom font is worth it [@ux-text p.934].

## Rules

- Question every custom font. The system fonts bring many accessibility sizes, many weights and a match with SF Symbols, and they are built for every accessibility feature iOS has. [@ux-text p.934]
- If you do consider a custom font → the author suggests saving it for limited uses, perhaps only headers or titles, so it adds personality with less risk. [@ux-text p.934]
- SwiftUI: scale a custom font with `.custom(_:size:relativeTo:)`, giving the font name, a base size and the text style it grows with. [@a11y-dynamic-type p.208]
- UIKit: pass the custom font through `UIFontMetrics(forTextStyle:)` and its `scaledFont(for:)`, then set `adjustsFontForContentSizeCategory` to true. The API is on [UIFontMetrics](uifontmetrics.md). [@ux-text pp.934-935]
- SwiftUI: for another weight, set a text style and add `fontWeight(_:)`; don't give a point size. The text keeps scaling. [@a11y-dynamic-type pp.213-214]
- UIKit: for another weight, read the `pointSize` of `UIFont.preferredFont(forTextStyle:)` and build `UIFont.systemFont(ofSize:weight:)` with it. The size stays the user's, the weight is yours. [@a11y-dynamic-type pp.211-212]
- UIKit: rebuild that font on every content size change, or it stops following the setting. The book's label listens with Combine. [@a11y-dynamic-type p.212]

## How it works

- The UIKit `CustomWeightLabel` stores a weight and a text style. Its initializer subscribes to `UIContentSizeCategory.didChangeNotification` and calls `configureFont()` on each change, and once at the end. [@a11y-dynamic-type p.211]
- `configureFont()` asks the text style for its current point size and makes a system font of that size with the stored weight. [@a11y-dynamic-type pp.211-212]

The book's sample logs the size each label gets as the setting changes [@a11y-dynamic-type pp.212-213]:

| Setting, as the log labels it | `caption1` | `headline` | `subheadline` |
|---|---|---|---|
| Default size | 12 | 17 | 15 |
| Accessibility Large | 32 | 40 | 36 |
| Extra Large | 43 | 53 | 49 |

## Implementation

### SwiftUI

A custom font scaled against `.body`, using UIKit's label size as the base [@a11y-dynamic-type p.208]:

```swift
Text("Custom Scaled")
    .font(.custom("alarmclock",
           size: UIFont.labelFontSize,
           relativeTo: .body))
```

A text style with another weight [@a11y-dynamic-type pp.213-214]:

```swift
Text("Dynamic Type")
    .font(.body)
    .fontWeight(.thin)
```

### UIKit

The label that keeps a weight across sizes [@a11y-dynamic-type p.211] ([full listing](../raw/chapters/a11y-dynamic-type.md#p211)). The custom font through `UIFontMetrics` is on [UIFontMetrics](uifontmetrics.md).

```swift
// Adapted from [@a11y-dynamic-type p.211]
class CustomWeightLabel: UILabel {
    private let fontWeight: UIFont.Weight
    private let textStyle: UIFont.TextStyle
    // …
    private func configureFont() {
        let scaledFontSize = UIFont.preferredFont(forTextStyle: textStyle).pointSize
        font = UIFont.systemFont(ofSize: scaledFontSize, weight: fontWeight)
    }
}
```

## Pitfalls

- p.208 calls `custom(_:size:relativeTo:)` a modifier, but the printed signature is a static function that returns `Font`; the sample passes it to `.font(...)`. [@a11y-dynamic-type p.208]
- p.212 says the gap between the sizes stays consistent across settings. In the printed log the order holds, but the gaps grow: `caption1` to `headline` is 5, 8 and then 10 points. [@a11y-dynamic-type pp.212-213]
- **Not in the book:** the samples load `alarmclock` and `Futuro-Bold` by name, but no chapter explains how the font file gets into the app. [@a11y-dynamic-type p.208; @ux-text p.934] The sample project's Info.plist, converted to Swift on [plutil](plutil.md), lists `alarmclock.ttf` under `UIAppFonts` without comment.
- **Not in the book:** the weight technique builds a system font. The pages do not show a custom typeface with a custom weight in UIKit. [@a11y-dynamic-type pp.211-212]

## How to test

Run the book's weight sample and change the text size while it runs: each label keeps its weight and follows the new size, and the log prints the size it applies. [@a11y-dynamic-type p.212] The ways to change the size are on [Testing Dynamic Type](dynamic-type-testing.md).

## Since the book

- **Book gap:** To bundle a font, add the `.ttf` or `.otf` file to the project with the app target checked, and list it with its extension under `UIAppFonts` ("Fonts provided by application") in the Info.plist. Load it by its PostScript name, which rarely matches the file name; SwiftUI falls back to the system font when it cannot load the font. ([Apple: Adding a custom font to your app](https://developer.apple.com/documentation/uikit/adding-a-custom-font-to-your-app), [Apple: Applying custom fonts to text](https://developer.apple.com/documentation/swiftui/applying-custom-fonts-to-text), checked 2026-12-01)
- **Book gap:** For a custom typeface in another weight, Apple's UIKit articles load that face by name (`CustomFont-Light`) and scale it with `UIFontMetrics`. SwiftUI does not synthesize bold or italic for a custom font; if the font has those variants, style it with the font's `weight(_:)` or `italic()`. ([Apple: Scaling fonts automatically](https://developer.apple.com/documentation/uikit/scaling-fonts-automatically), [Apple: Applying custom fonts to text](https://developer.apple.com/documentation/swiftui/applying-custom-fonts-to-text), checked 2026-12-01)
- **HIG, 2025-12:** The HIG's Dynamic Type tables now give each text style an emphasized weight, reached with `bold()` in SwiftUI or `traitBold` of `UIFontDescriptor` in UIKit. The HIG also advises against Ultralight, Thin and Light weights, which are hard to read at small sizes; the book's sample uses `.thin`. ([Apple: Typography](https://developer.apple.com/design/human-interface-guidelines/typography), checked 2026-12-01)
- **Book gap:** The HIG asks that a custom font behave like the system fonts, which support Dynamic Type and respond to accessibility settings such as Bold Text. ([Apple: Typography](https://developer.apple.com/design/human-interface-guidelines/typography), checked 2026-12-01)

## Related

- [UIFontMetrics](uifontmetrics.md): scaling a custom UIKit font, or any value, with a text style
- [Dynamic Type](dynamic-type.md): text styles and why fixed sizes fail
- [Text that works](text-principles.md): the chapter's principles for text, accessibility before design preference
- [Testing Dynamic Type](dynamic-type-testing.md): changing the size while the app runs
- Playbooks and checklists that use this page: [Dynamic Type and text checklist](dynamic-type-checklist.md), [Support Dynamic Type on a screen](support-dynamic-type.md)
