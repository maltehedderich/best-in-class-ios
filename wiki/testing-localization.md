---
type: tool
title: Testing other languages and regions
summary: "Preview both layout directions, pass language and locale launch arguments, and keep a scheme per region so testing another territory is one click."
aliases: [Application Region, Application Language, region-specific scheme, test a locale, layout direction preview]
domains: [ux, tooling]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [ux-localization pp.779-784]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Testing other languages and regions

Three ways to see an app in another territory without touching the device's settings: SwiftUI previews with a layout direction injected, launch arguments in the scheme, and a dedicated scheme with its own region [@ux-localization pp.779-783]. The book's advice is to test early and often; which route fits depends on the UI framework [@ux-localization p.779].

## When to use

- If you need a SwiftUI view in both reading directions → inject `layoutDirection` into the environment of its previews. [@ux-localization pp.779-780]
- If you need the running app in another locale, in UIKit or SwiftUI → add a launch argument to the scheme. [@ux-localization pp.780-781]
- If you test one territory often → make a dedicated scheme for it instead of juggling launch arguments. [@ux-localization pp.782-783]
- If you would otherwise change the region in the Simulator's Settings app → use one of these instead; that route also needs a reboot. [@ux-localization p.783]

## Setup

Launch arguments go in the scheme editor's Run action, under Arguments Passed On Launch on the Arguments tab; the region is on the Options tab [@ux-localization p.781; @ux-localization p.783]. The editor itself is on [Xcode schemes](xcode-schemes.md).

## Usage

### Preview both directions (SwiftUI)

Inject each direction into one preview of the same view [@ux-localization p.780]; [full listing](../raw/chapters/ux-localization.md#p780). The view, which picks its arrow from the direction, is on [Text direction and length across languages](text-direction-and-length.md#swiftui).

```swift
struct ILFig1View_Previews: PreviewProvider {
    static var previews: some View {
        Group {
            ILFig1View()
                .environment(\.layoutDirection, LayoutDirection.leftToRight)
            ILFig1View()
                .environment(\.layoutDirection, LayoutDirection.rightToLeft)
        }
    }
}
```

### Pass a locale at launch

Edit the scheme and add the locale under Arguments Passed On Launch; the book's example is `-AppleLocale (en-AU)` for Australia [@ux-localization p.781]. The arguments for the language alone, forced right-to-left text, unlocalized strings and doubled strings, with what each one shows, are on [Launch arguments](launch-arguments.md).

### Keep a scheme per region

For a territory you test often [@ux-localization pp.782-783]:

1. Duplicate your existing scheme.
2. Name it after the region, for example "My App (German)".
3. Open the scheme's Run (Debug) action, then Options, and set Application Region to the region you need.

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| The arrow next to "Go Back" points the other way in the right-to-left preview | The view picks its glyph from the layout direction | not shown | [@ux-localization pp.779-780] |
| Every localized string appears twice; titles wrap and button text reaches the edges (the book's Buffer welcome screen) | The layout has too little room for longer text | Make room for longer strings; see [Text direction and length](text-direction-and-length.md) | [@ux-localization p.782] |

## Tips

- The book counts launch arguments among the best tools for internationalization testing: they surface issues quickly. [@ux-localization p.782]
- Give the language code, not the language name; the argument is keyed by its ISO 639 code. [@ux-localization p.781]
- The text's example is `-AppleLocale (en-AU)`, while the screenshot of the scheme editor on the same page shows `-AppleLanguages (es)`. [@ux-localization p.781]
- The text calls the setting "Application Region"; the screenshot labels it "App Region". [@ux-localization p.783]
- The screenshot's Options tab also shows App Language and a Localization Debugging checkbox, "Show non-localized strings"; the text doesn't mention them. [@ux-localization p.783]
- The scheme routes work whether the app uses UIKit or SwiftUI; the previews are SwiftUI's. [@ux-localization pp.779-780]
- **Not in the book:** a way to preview a UIKit screen in both directions; the chapter's preview code is SwiftUI only. [@ux-localization pp.779-780]

## Since the book

- **iOS 27:** `PreviewProvider` is deprecated; use the `#Preview` macro (`Preview(_:body:)`) and set `layoutDirection` with `environment(_:_:)` on the previewed view. Apple's article on previewing localizations also sets the `locale` environment value to preview a language. ([Apple: PreviewProvider](https://developer.apple.com/documentation/swiftui/previewprovider), [Apple: Preview(_:body:)](https://developer.apple.com/documentation/swiftui/preview(_:body:)), [Apple: Previewing localizations](https://developer.apple.com/documentation/xcode/previewing-localizations), checked 2026-12-01)
- **Apple docs:** Xcode names the scheme's options App Language and App Region (Run, Options), as the book's screenshot does; System Language and System Region follow the device. ([Apple: Testing localizations when running your app](https://developer.apple.com/documentation/xcode/testing-localizations-when-running-your-app), checked 2026-12-01)
- **Book gap:** The App Language menu also lists pseudolanguages, among them Double-Length, Right-to-Left, Accented, Bounded String and Tall, and Localization Debugging has Show non-localized strings. ([Apple: Preparing your interface for localization](https://developer.apple.com/documentation/xcode/preparing-your-interface-for-localization), checked 2026-12-01)
- **Book gap:** UIKit views and view controllers can be previewed with `#Preview`; the canvas's Device Settings can switch the language, and Interface Builder's preview offers localizations and pseudolanguages. Apple documents no preview trait for the layout direction. ([Apple: Adding previews to your interface files](https://developer.apple.com/documentation/xcode/adding-previews-to-your-interface-files), [Apple: Interacting with previews in the canvas](https://developer.apple.com/documentation/xcode/interacting-with-previews-in-the-canvas), [Apple: Previewing localizations](https://developer.apple.com/documentation/xcode/previewing-localizations), checked 2026-12-01)

## Related

- [Launch arguments](launch-arguments.md): every localization argument and what it shows
- [Xcode schemes](xcode-schemes.md): the scheme editor, duplicating and sharing schemes
- [Text direction and length across languages](text-direction-and-length.md): what to fix when a direction or length test fails
- [Localization checklist](localization-checklist.md): the review these tests feed
- [Internationalization](internationalization.md): what to test for, touchpoint by touchpoint
- [Color meaning across cultures](cultural-color-meaning.md): how the meaning of a color changes across cultures
- [Measurement and MeasurementFormatter](measurement.md): storing and formatting units with `Measurement`
- Playbooks that use this page: [Localize an app](localize-an-app.md)
