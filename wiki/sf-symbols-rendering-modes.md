---
type: topic
title: SF Symbols rendering modes
summary: "Monochrome, hierarchical, palette and multicolor map color and opacity onto a symbol's layers. Recipes for each mode in SwiftUI and UIKit."
aliases: [symbolRenderingMode, UIImage.SymbolConfiguration, preferredSymbolConfiguration, foregroundStyle, monochrome, hierarchical, palette, multicolor, rendering styles]
domains: [ux, design]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-sf-symbols pp.949-951, ux-sf-symbols pp.955-958, design-color pp.538-541]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# SF Symbols rendering modes

A rendering mode decides how a symbol's layers get their color and opacity: one color for everything, one color at several opacities, a color per layer, or colors the system partly chooses [@ux-sf-symbols pp.949-950]. The book expects it to be the symbol setting you change most [@ux-sf-symbols p.949]. The design chapter calls the same options rendering styles [@design-color pp.538-540].

## Rules

- If one flat color is enough → monochrome, usually the default and around since SF Symbols arrived in iOS 13. [@ux-sf-symbols p.949]
- If you want depth from a single color → hierarchical: the system varies the opacity of that color by how important each layer is. [@ux-sf-symbols p.950]
- If you want your own color on each layer → palette, with up to three colors; given two, the tertiary layer takes the secondary's color. [@ux-sf-symbols p.950]
- If the symbol has parts with a fixed meaning, such as a delete symbol → multicolor lets you suggest colors, but the system may color some parts itself (red, or its localized variant) and you can't change them. [@ux-sf-symbols p.950]
- Expect a symbol without the mode you set to fall back to the default, typically monochrome; not every symbol supports every mode. [@ux-sf-symbols p.949]
- In SwiftUI, passing several colors to `foregroundStyle` implies palette, so `symbolRenderingMode(.palette)` can be left out. [@ux-sf-symbols pp.956-957]
- In UIKit, to set color and size together, build one configuration for each and merge them with `applying(_:)`. [@ux-sf-symbols pp.957-958]
- Try styles and colors in Apple's free SF Symbols Mac app while you design, or to prototype icons. [@design-color pp.539-540]

## How it works

In UIKit, a `UIImage.SymbolConfiguration` sets the colors and rendering, or the size: a point size and weight, or a text style and a scale. You assign it to the image view's `preferredSymbolConfiguration`, and `applying(_:)` merges two of them. SwiftUI uses modifiers instead [@ux-sf-symbols pp.956-958].

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Monochrome: one color at one opacity on every layer | `tintColor` | `.foregroundColor(.purple)` | [@ux-sf-symbols pp.949-950; @ux-sf-symbols pp.955-956] |
| Hierarchical: one color, an opacity per layer | `UIImage.SymbolConfiguration(hierarchicalColor:)` | `.symbolRenderingMode(.hierarchical)` | [@ux-sf-symbols p.950; @ux-sf-symbols p.956] |
| Palette: a color and opacity per layer, up to three | `UIImage.SymbolConfiguration(paletteColors:)` | `.symbolRenderingMode(.palette)` and `.foregroundStyle(Color.black, .tint)` | [@ux-sf-symbols p.950; @ux-sf-symbols pp.956-957] |
| Multicolor: suggested colors, some parts fixed by the system | `UIImage.SymbolConfiguration.preferringMulticolor()` plus `tintColor` | `.symbolRenderingMode(.multicolor)` | [@ux-sf-symbols p.950; @ux-sf-symbols p.957] |
| Automatic (preferred): the system picks from context, often monochrome | not shown | not shown | [@ux-sf-symbols p.950] |
| Size and weight | `UIImage.SymbolConfiguration(pointSize: 44, weight: .heavy)` | `.font(.system(size: 44, weight: .heavy, design: .default))` | [@ux-sf-symbols pp.957-958] |
| Image scale | `UIImage.SymbolConfiguration(textStyle: .body, scale: .small)` | `.imageScale(.large)` | [@ux-sf-symbols p.958] |

The book's figure draws `list.bullet.clipboard` at a heavy weight in four modes: all dark in monochrome, rows fading to light gray in hierarchical, rows in dark, violet-blue and red in palette, and a violet-blue clipboard in multicolor [@ux-sf-symbols pp.950-951].

## Implementation

### SwiftUI

The four modes, as the recipes print them [@ux-sf-symbols pp.956-957]; [full listing](../raw/chapters/ux-sf-symbols.md#p955).

```swift
// Adapted from [@ux-sf-symbols pp.956-957]
Image(systemName: "timelapse")
    .foregroundColor(.purple)

Image(systemName: "firewall.fill")
    .foregroundColor(.purple)
    .symbolRenderingMode(.hierarchical)

Image(systemName: "star.square.on.square.fill")
    .symbolRenderingMode(.palette)
    .foregroundStyle(Color.black, .tint)

Image(systemName: "folder.fill.badge.minus")
    .foregroundColor(.teal)
    .symbolRenderingMode(.multicolor)
```

Color, rendering and size together [@ux-sf-symbols p.958]:

```swift
Image(systemName: "square.and.arrow.up.trianglebadge.exclamationmark")
    .foregroundColor(.teal)
    .font(.system(size: 44,
                  weight: .heavy,
                  design: .default))
    .symbolRenderingMode(.hierarchical)
```

### UIKit

Monochrome takes the tint; the other modes take a configuration [@ux-sf-symbols pp.955-956]; [full listing](../raw/chapters/ux-sf-symbols.md#p955). Palette builds its own `config` the same way, from `paletteColors: [.black, .tintColor]` [@ux-sf-symbols p.956].

```swift
// Adapted from [@ux-sf-symbols pp.955-956]
let timelapseImageView = UIImageView(image: .init(systemName: "timelapse"))

// Monochrome by default. The `tintColor` controls
// The rendering color.
timelapseImageView.tintColor = .purple

let firewallImageView = UIImageView(image: .init(systemName: "firewall.fill"))

let config = UIImage.SymbolConfiguration(hierarchicalColor: .purple)
firewallImageView.preferredSymbolConfiguration = config
```

Multicolor sets the configuration and still a tint [@ux-sf-symbols p.957]:

```swift
let folderBadgeImageView = UIImageView(image: .init(systemName: "folder.fill.badge.minus"))
folderBadgeImageView.contentMode = .scaleAspectFit

let config = UIImage.SymbolConfiguration.preferringMulticolor()
folderBadgeImageView.preferredSymbolConfiguration = config
folderBadgeImageView.tintColor = .systemTeal
```

Color and size merged into one configuration [@ux-sf-symbols pp.957-958]; [full listing](../raw/chapters/ux-sf-symbols.md#p957).

```swift
// Adapted from [@ux-sf-symbols pp.957-958]
// …
// Controls the colors and rendering
let renderingConfig = UIImage.SymbolConfiguration(hierarchicalColor: .systemTeal)

// Controls the font size
let fontConfig = UIImage.SymbolConfiguration(pointSize: 44, weight: .heavy)

// Now, combine them
let combinedConfig = renderingConfig.applying(fontConfig)
shareWarningImageView.preferredSymbolConfiguration = combinedConfig
```

## Pitfalls

- The image-scale recipes don't match: UIKit asks for `.small` with the body text style, SwiftUI for `.large`. [@ux-sf-symbols p.958]
- **Not in the book:** code for the automatic mode, and a way to find out in code which modes a symbol supports. [@ux-sf-symbols pp.949-950]

## How to test

- Preview the modes in the SF Symbols Mac app: its inspector sets the rendering (Monochrome, Hierarchical, Palette) and the colors, such as Accent. [@design-color pp.539-540]

## Since the book

- **iOS 16:** A symbol without a rendering mode no longer always renders in monochrome: it uses its own preferred mode (`airpodsmax` defaults to hierarchical). Ask for monochrome with `UIImage.SymbolConfiguration.preferringMonochrome()`, and find a symbol's default mode in the color sidebar of the SF Symbols app. A symbol that lacks the mode you set still falls back to monochrome. ([Apple: Configuring and displaying symbol images in your UI](https://developer.apple.com/documentation/uikit/configuring-and-displaying-symbol-images-in-your-ui), [Apple: preferringMonochrome()](https://developer.apple.com/documentation/uikit/uiimage/symbolconfiguration-swift.class/preferringmonochrome()), checked 2026-12-01)
- **iOS 26:** Gradient rendering (SF Symbols 7) fills a symbol with a linear gradient made from one source color, in every rendering mode: `symbolColorRenderingMode(_:)` with `.gradient` in SwiftUI, `UIImage.SymbolConfiguration(colorRenderingMode:)` in UIKit. The HIG says it looks best at larger sizes. ([Apple: SF Symbols (HIG)](https://developer.apple.com/design/human-interface-guidelines/sf-symbols), [Apple: symbolColorRenderingMode(_:)](https://developer.apple.com/documentation/swiftui/view/symbolcolorrenderingmode(_:)), [Apple: init(colorRenderingMode:)](https://developer.apple.com/documentation/uikit/uiimage/symbolconfiguration-swift.class/init(colorrenderingmode:)), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)`, which the SwiftUI recipes use, deprecated; use `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), checked 2026-12-01)

## Related

- [SF Symbols](sf-symbols.md): sizing with fonts, weights, variants and the SF Symbols app
- [Variable-value symbols](sf-symbols-variable-value.md): partial fills, the next recipe in the same set
- [Tint and accent color](tint-and-accent-color.md): the tint the monochrome and palette samples rely on
- [symbolEffect and magic replace](symboleffect.md): animating symbols
