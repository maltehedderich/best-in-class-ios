---
type: topic
title: Materials and vibrancy
summary: "Blur materials add depth and suit Dark Mode. Put text on them with vibrancy so it stays legible."
aliases: [UIVisualEffectView, UIVibrancyEffect, blur, material, thin material, blur under the status bar]
domains: [design, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-dark-mode pp.1109-1113, design-devices pp.577-578]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Materials and vibrancy

The system materials are the views that blur whatever lies behind them. They work with Dark Mode without extra work, and they express depth, a core idea of Apple's design language [@tech-dark-mode p.1109]. Vibrancy is the partner effect for content on top: it keeps text on a material or an image legible [@tech-dark-mode p.1110]. Use this page for sheets, overlays and any text that sits on a blur.

## Rules

- Use a system material where a surface should read as a layer above the content. Sheets that come up from the bottom of the screen look especially good with one; Maps uses this pattern. [@tech-dark-mode pp.1109-1110]
- In SwiftUI, give the container a material as its background style, such as `.thinMaterial`. In UIKit, add a `UIVisualEffectView` built with a `UIBlurEffect`. [@tech-dark-mode p.1110]
- Put text that sits on a material or an image under a vibrancy effect so it stays legible. In UIKit, create a `UIVibrancyEffect` from a blur effect and a style, wrap it in a `UIVisualEffectView`, and add the label to that view's `contentView`. [@tech-dark-mode pp.1110-1111]
- In SwiftUI, use the `.secondary` foreground style; SwiftUI turns it into vibrancy, even without a material background. [@tech-dark-mode p.1112]
- If color should pass through the effect → use the vibrancy style `.label`. Every other style adapts to the alpha of the content instead. [@tech-dark-mode p.1112]
- If content scrolling under the status bar makes it hard to read → put a small blur material view right under the status bar. [@design-devices pp.577-578]

What to do when the user turns on Reduce Transparency is on [Reduce Transparency](reduce-transparency.md).

## How it works

A vibrancy effect amplifies and adjusts the colors of the content layered behind the visual effect, which makes that content more vivid. The label on top takes its look from three things: the material, the content behind it, and the vibrancy effect you pass in [@tech-dark-mode p.1111].

The vibrancy styles of `UIVibrancyEffectStyle`, in the book's listing [@tech-dark-mode p.1112]:

| Style | Raw value | Color handling |
|---|---|---|
| `.label` | 0 | Passes color through |
| `.secondaryLabel`, `.tertiaryLabel`, `.quaternaryLabel` | 1, 2, 3 | Adapts to the alpha of the content |
| `.fill`, `.secondaryFill`, `.tertiaryFill` | 4, 5, 6 | Adapts to the alpha of the content |
| `.separator` | 7 | Adapts to the alpha of the content |

## Implementation

### SwiftUI

A material behind a stack, the look of a Maps-style bottom sheet [@tech-dark-mode p.1110]:

```swift
VStack {
    content
}
.backgroundStyle(.thinMaterial)
```

Vibrant text over an image: the `.secondary` foreground style is all it takes [@tech-dark-mode p.1112]; [full listing](../raw/chapters/tech-dark-mode.md#p1112).

```swift
// Adapted from [@tech-dark-mode p.1112]
ZStack {
    Image("Healthy Food")
    Text("Healthy Food")
        .font(.system(size: 46, weight: .black))
        .fontWidth(.expanded)
        .foregroundStyle(.secondary)
}
```

### UIKit

A blur view [@tech-dark-mode p.1110]:

```swift
let blur = UIBlurEffect(style: .light)
let fxView = UIVisualEffectView(effect: blur)
view.addSubview(fxView)
```

The same vibrant label over an image, in `viewDidLoad()` [@tech-dark-mode pp.1110-1111]; [full listing](../raw/chapters/tech-dark-mode.md#p1110).

```swift
// Adapted from [@tech-dark-mode pp.1110-1111]
let img = UIImage(named: "Healthy Food")
let imgView = UIImageView(frame: view.bounds)
imgView.image = img
// …
view.addSubview(imgView)

let blur = UIBlurEffect(style: .prominent)
let vibrancyFX = UIVibrancyEffect(blurEffect: blur, style: .label)
let fxView = UIVisualEffectView(effect: vibrancyFX)
fxView.frame = view.bounds

let label = UILabel()
label.text = "Healthy Food"
// …
fxView.contentView.addSubview(label)
label.frame = fxView.bounds

view.addSubview(fxView)
```

## Pitfalls

- The SwiftUI material sample sets `.backgroundStyle(.thinMaterial)` on a `VStack`. That modifier probably only sets the style other views use for their background, so the stack may draw no material on its own. Not compiled here. [@tech-dark-mode p.1110]
- **Not in the book:** a frame or constraints for the three-line UIKit blur sample; only the vibrancy sample after it sets `fxView.frame = view.bounds`. [@tech-dark-mode p.1110] The Reduce Transparency chapter sizes its blur view with a frame and an autoresizing mask; its full listing is linked from [Reduce Transparency](reduce-transparency.md#uikit).
- **Not in the book:** a blur view behind the vibrant label. The sample builds the vibrancy effect from a blur effect but adds only the vibrancy view, straight over the image view; the screenshot shows the result. [@tech-dark-mode pp.1110-1111]
- **Not in the book:** which material sits under the status bar, how tall the blur view is, and how to pin it there; the pages show only before and after screenshots. [@design-devices pp.577-578]

## How to test

Turn on Reduce Transparency and check the fallback: see [Reduce Transparency](reduce-transparency.md#how-to-test). To toggle it from the Mac, use [Accessibility Inspector's Settings mode](accessibility-inspector-settings.md).

## Since the book

- **iOS 26:** Liquid Glass is the material for the controls and navigation that float above the content; standard materials (`UIBlurEffect`, `UIVibrancyEffect`, SwiftUI `Material`) remain for structure inside the content layer. Sheets, popovers and bars adopt Liquid Glass automatically: remove visual effect views you added as custom backgrounds to sheets and popovers. On a custom control, use `glassEffect(_:in:)` or `UIGlassEffect` sparingly. ([Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 26:** To keep content that scrolls under the status bar from obscuring it, the HIG now prefers a scroll edge effect, which places a blurred view behind the status bar (`scrollEdgeEffectStyle(_:for:)` with `ScrollEdgeEffectStyle` in SwiftUI, `UIScrollEdgeEffect` in UIKit). ([Apple: Status bars](https://developer.apple.com/design/human-interface-guidelines/status-bars), [Apple: ScrollEdgeEffectStyle](https://developer.apple.com/documentation/swiftui/scrolledgeeffectstyle), checked 2026-12-01)
- **Apple docs:** Apple describes vibrancy as what foreground elements get on a material: hierarchical styles such as `secondary` keep it, any other custom `foregroundStyle(_:)` turns it off. It does not say that `.secondary` gives vibrancy without a material, as the book does. ([Apple: Material](https://developer.apple.com/documentation/swiftui/material), checked 2026-12-01)
- **Book gap:** `backgroundStyle(_:)` sets the `backgroundStyle` environment value, which background elements such as `background(in:)` fill. To draw a material behind a view, Apple's examples use `background(_:ignoresSafeAreaEdges:)` with a material such as `.regularMaterial`. ([Apple: backgroundStyle](https://developer.apple.com/documentation/swiftui/view/backgroundstyle%28_:%29), [Apple: background(_:ignoresSafeAreaEdges:)](https://developer.apple.com/documentation/swiftui/view/background%28_:ignoressafeareaedges:%29), checked 2026-12-01)
- **Book gap:** A vibrancy effect is meant to sit in, or on top of, a `UIVisualEffectView` configured with a `UIBlurEffect`. Add subviews to the effect view's `contentView`, never to the effect view itself, and keep its alpha at 1. ([Apple: UIVibrancyEffect](https://developer.apple.com/documentation/uikit/uivibrancyeffect), [Apple: UIVisualEffectView](https://developer.apple.com/documentation/uikit/uivisualeffectview), checked 2026-12-01)

## Related

- [Dark Mode](dark-mode.md): the appearance materials adapt to, and elevation, the other way iOS shows depth
- [Reduce Transparency](reduce-transparency.md): replacing the blur when the user asks for opaque backgrounds
- [Bar materials and appearance](bar-material-appearance.md): when navigation and tab bars show their material
- [The status bar and home indicator in design](status-bar.md): the rest of the status bar advice, including why not to hide it
- [Biometric authentication with LAContext](lacontext.md): gating a screen behind Face ID, Touch ID or the passcode
- Checklists that use this page: [Dark Mode checklist](dark-mode-checklist.md)
