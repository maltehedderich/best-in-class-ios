---
type: topic
title: SF Symbols
summary: "Treat symbols like text: size them with fonts, not frames, pick weights and variants to match, and check the SF Symbols app for availability and restrictions."
aliases: [SF Symbols app, systemName, system images, SFSymbols, symbol weights, symbolVariant, reserved symbols, symbol sizing]
domains: [ux, design]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-sf-symbols pp.945-949, ux-sf-symbols pp.953-955, ux-sf-symbols pp.959-961, ux-sf-symbols pp.963-964, ux-sf-symbols p.968, design-bars p.475]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# SF Symbols

SF Symbols is Apple's set of over 4,000 vector icons. It ships with iOS, so using a symbol adds nothing to the app's binary [@ux-sf-symbols p.945]. Symbols are images, but their API and sizing follow text: you usually size one with a font, and it adapts to settings such as Dynamic Type and Bold Text without extra work [@ux-sf-symbols p.945].

## Rules

- For icons in an iOS app, reach for SF Symbols before custom icon assets; the book's closing takeaway calls them the best way to do iconography. [@ux-sf-symbols p.968]
- Size a symbol with a font (a text style such as `.headline`, or a point size), not with a frame, so it matches the text beside it and follows Dynamic Type. [@ux-sf-symbols p.945; @ux-sf-symbols pp.960-961]
- Set a symbol's stroke weight with a font weight, from a thin one such as ultralight to a thick one such as bold or semibold; the book's figure shows the full range (table below). [@ux-sf-symbols pp.947-948]
- Ask for a variant (circle, fill, slash and so on) by its name in UIKit, such as `"heart.circle"`; in SwiftUI, by name or with `.symbolVariant(_:)`. [@ux-sf-symbols p.959]
- In SwiftUI, put `.symbolVariant(_:)` on a container to give every symbol inside it the same variant; it is an environment value. UIKit needs each variant spelled out in the name. [@ux-sf-symbols p.964]
- Give each tab bar item an image as well as a title; SF Symbols suit tab titles well. [@design-bars p.475]
- Start in Apple's SF Symbols app to browse the catalog, preview the rendering modes and see how a symbol will look at runtime. Select a symbol and press ⌘⇧V to copy its name. [@ux-sf-symbols pp.954-955; @ux-sf-symbols p.959]
- If a symbol shows an information button in the SF Symbols app → it is reserved: use it only for what Apple's note names, such as the iCloud service, or expect app review to reject the app. [@ux-sf-symbols p.963]
- In SwiftUI, use `Label` for a title with a symbol next to it, and interpolate an `Image` into `Text` for a symbol inside a sentence. [@ux-sf-symbols p.964]

## How it works

- Next to San Francisco text, a symbol centers itself optically, so it can sit a little above or below the baseline, and adjusts its stroke thickness to match the text. [@ux-sf-symbols p.946]
- A symbol has up to three layers, primary, secondary and tertiary, and the rendering mode decides how they are colored: [SF Symbols rendering modes](sf-symbols-rendering-modes.md). [@ux-sf-symbols p.946]
- The system sometimes prefers one variant: tab bars and swipe actions use a filled one. In other places, such as navigation bars, the book calls an outlined variant the better option. [@ux-sf-symbols p.948]
- Many symbols support localization out of the box: `chevron.backward` adapts its direction for right-to-left languages, and there are symbols for Devanagari, Hebrew and Arabic and variants for Thai, Chinese, Korean and other locales. [@ux-sf-symbols p.947]
- Names come from Xcode's symbol browser (⌘⇧L), which shows tags and OS availability, or from the SF Symbols app. The app is downloaded from Apple's design website, not the App Store. [@ux-sf-symbols pp.953-954]
- SwiftUI can also give a symbol a material as its style, `.foregroundStyle(.thickMaterial)`. [@ux-sf-symbols p.963]

The weights and the heart variants in the book's figures [@ux-sf-symbols pp.948-949]:

| Option | Values |
|---|---|
| Weights | Ultralight, Thin, Light, Regular, Medium, Semibold, Bold, Heavy |
| Variants | Default (outline), Circle, Fill, Rectangle, Slash, Square, Combined (Circle and Fill) |

To match a text style to a point size, the book points to the typography table in Apple's Human Interface Guidelines. At the default Large size it gives [@ux-sf-symbols p.961]:

| Style | Large Title | Title 1 | Title 2 | Title 3 | Headline | Body | Callout | Subhead | Footnote | Caption 1 | Caption 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Points | 34 | 28 | 22 | 20 | 17 (semibold) | 17 | 16 | 15 | 13 | 12 | 11 |

## Implementation

### SwiftUI

Size a symbol with a font [@ux-sf-symbols pp.960-961]. Avoid a frame height:

```swift
Image(systemName: "rays")
    .frame(height: 40)
```

Use a font instead:

```swift
Image(systemName: "rays")
    .font(.headline)
```

One variant for every symbol in a container [@ux-sf-symbols p.964]:

```swift
VStack {
    // A bunch of symbols
}
// Apply the circle variant to each of them all at once
.symbolVariant(.circle)
```

A label with a symbol, and a symbol inside text [@ux-sf-symbols p.964]:

```swift
// Adapted from [@ux-sf-symbols p.964]
Label("Label View", systemImage: "rays")
Text("Delete Image \(Image(systemName: "trash"))")
```

### UIKit

A symbol is a `UIImage` made from its name, and a variant is part of the name [@ux-sf-symbols p.953; @ux-sf-symbols p.959]. Size, weight and scale go through `UIImage.SymbolConfiguration`, on [SF Symbols rendering modes](sf-symbols-rendering-modes.md#uikit).

```swift
// Adapted from [@ux-sf-symbols p.953; @ux-sf-symbols p.959]
UIImage(systemName: "the_symbol_name")
UIImage(systemName: "heart.circle")
```

## Pitfalls

- A name that doesn't exist gives a nil image, with no crash or exception; most Xcode versions log a message to the console. [@ux-sf-symbols p.953]
- The SwiftUI modifier sample on p.959 applies `.symbolVariant(.circle)` to `"heart.circle"`, a name that already has the circle, although the prose offers the name and the modifier as alternatives. The book doesn't say what the doubled variant renders. Not run here. [@ux-sf-symbols p.959]
- The book prints the symbol browser shortcut as `⌘ + ⇧ +. L`; the keys are ⌘⇧L. [@ux-sf-symbols p.953]
- **Not in the book:** the listings behind the weight and variant figures, `SFSymbolsFig3View.swift` and `SFSymbolsFig2View.swift`, which are named but not printed. [@ux-sf-symbols pp.947-949] The variant recipe is printed (Implementation, p.959), and a font weight in code appears in the combined-configuration recipe on [SF Symbols rendering modes](sf-symbols-rendering-modes.md).

## How to test

- Open the symbol in the SF Symbols app and read its inspector: rendering previews, localization previews for left-to-right and right-to-left, and the OS versions each mode is available in. [@ux-sf-symbols p.960]

## Since the book

- **iOS 27:** The set has grown to over 7,000 symbols. A symbol added in a given year is not available on earlier systems, so check its availability in the SF Symbols app against your deployment target. ([Apple: SF Symbols](https://developer.apple.com/sf-symbols/), [Apple: SF Symbols (HIG)](https://developer.apple.com/design/human-interface-guidelines/sf-symbols), checked 2026-12-01)
- **Apple docs:** Apple documents nine symbol weights, from ultralight to black, each matching a weight of the San Francisco font; the book's figure stops at heavy. ([Apple: SF Symbols (HIG)](https://developer.apple.com/design/human-interface-guidelines/sf-symbols), [Apple: Configuring and displaying symbol images in your UI](https://developer.apple.com/documentation/uikit/configuring-and-displaying-symbol-images-in-your-ui), checked 2026-12-01)
- **Book gap:** To set a weight in code, use `fontWeight(_:)` or a font with a weight in SwiftUI, and `UIImage.SymbolConfiguration(weight:)` or `init(pointSize:weight:)` in UIKit. SwiftUI's `SymbolVariants` offers `none`, `circle`, `square`, `rectangle`, `fill` and `slash`. ([Apple: fontWeight(_:)](https://developer.apple.com/documentation/swiftui/view/fontweight(_:)), [Apple: init(weight:)](https://developer.apple.com/documentation/uikit/uiimage/symbolconfiguration-swift.class/init(weight:)), [Apple: SymbolVariants](https://developer.apple.com/documentation/swiftui/symbolvariants), checked 2026-12-01)

## Related

- [SF Symbols rendering modes](sf-symbols-rendering-modes.md): monochrome, hierarchical, palette and multicolor, and UIKit size configurations
- [Variable-value symbols](sf-symbols-variable-value.md): partial fills for levels and progress
- [symbolEffect and magic replace](symboleffect.md): animating a symbol, and swapping one for another
- [Tab bars](tab-bars.md): an image and a title on every tab
- [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md): glyphs that grow with accessibility text sizes
- [Text direction and length across languages](text-direction-and-length.md): layouts and glyphs that follow the reading direction
