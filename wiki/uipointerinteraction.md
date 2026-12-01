---
type: api
title: UIPointerInteraction
summary: "Add a pointer interaction to a custom view and return a style from its delegate: an effect built from a targeted preview, or a shape such as a beam."
aliases: [UIPointerInteraction, UIPointerInteractionDelegate, UIPointerStyle, UIPointerEffect, UIPointerShape, isPointerInteractionEnabled, pointerStyleProvider, willEnter, verticalBeam, pointer shape, reveal on hover]
domains: [ux]
frameworks: [uikit]
platforms: [ipad]
sources: [ux-pointer pp.904-907, ux-pointer pp.909-911]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIPointerInteraction

The UIKit way to give a view a pointer effect or shape. A `UIPointerStyle` is a `UIPointerEffect` plus a shape, vended by a `UIPointerInteractionDelegate`, much as drag and drop works [@ux-pointer p.904]. SwiftUI uses `.hoverEffect` and `.onHover`, shown on [Pointer support](pointer-support.md).

## When to use

- If a plain `UIView` should react to the pointer → add a `UIPointerInteraction` with a delegate; the view has none by default. [@ux-pointer pp.904-905]
- If a `UIButton` should get an effect → skip the delegate and set `isPointerInteractionEnabled` and `pointerStyleProvider`. [@ux-pointer p.905]
- If the pointer's shape should say what the element does (an I-beam, a crosshair) → return a `UIPointerStyle` with a `UIPointerShape`. [@ux-pointer pp.906-907]
- If an element should appear while the pointer is near → animate in `willEnter` and out in `willExit`. [@ux-pointer pp.909-910]
- If people should drag a selection rectangle → see [Band selection](band-selection.md). [@ux-pointer p.909]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIPointerInteraction(delegate:)` | initializer | The interaction you add with `addInteraction(_:)` | [@ux-pointer pp.904-905] |
| `pointerInteraction(_:styleFor:)` | delegate method | Returns the `UIPointerStyle?` for a `UIPointerRegion` | [@ux-pointer p.905] |
| `UIPointerEffect.lift(_:)` | factory | A lift effect from a `UITargetedPreview` | [@ux-pointer p.905] |
| `UIPointerStyle(effect:shape:)` | initializer | Effect plus an optional shape; `nil` shape in the sample | [@ux-pointer p.905] |
| `UIPointerStyle(shape:constrainedAxes:)` | initializer | A shape alone, such as a beam | [@ux-pointer pp.906-907] |
| `isPointerInteractionEnabled` | `UIButton` property | Opts a button in | [@ux-pointer p.905] |
| `pointerStyleProvider` | `UIButton` closure | Takes `button, proposedEffect, proposedShape` and returns a `UIPointerStyle?` | [@ux-pointer p.905] |
| `UIPointerShape` | enum | `.path(UIBezierPath)`, `.roundedRect(_:radius:)`, `.verticalBeam(length:)`, `.horizontalBeam(length:)`, `defaultCornerRadius` | [@ux-pointer p.906] |
| `pointerInteraction(_:willEnter:animator:)` | delegate method | Runs as the pointer enters; add animations to the animator | [@ux-pointer p.910] |
| `pointerInteraction(_:willExit:animator:)` | delegate method | Runs as the pointer leaves | [@ux-pointer p.910] |
| `UIPointerInteractionAnimating` | protocol | The animator's type; `addAnimations { }` | [@ux-pointer p.910] |

## Example

A lift effect on a plain view [@ux-pointer pp.904-905]; [full listing](../raw/chapters/ux-pointer.md#p904).

```swift
// Adapted from [@ux-pointer pp.904-905]
let boxView = UIView(frame: .zero)
// Add box view to hierarchy, see code sample in
// Demo project for complete setup...

let pointerInteraction = UIPointerInteraction(delegate: self)
boxView.addInteraction(pointerInteraction)

func pointerInteraction(_ interaction: UIPointerInteraction, styleFor region: UIPointerRegion) -> UIPointerStyle? {
    guard let interactionView = interaction.view else { return nil }
    // Use a lift effect
    let lift = UIPointerEffect.lift(UITargetedPreview(view: interactionView))

    // Return a fully formed pointer style
    return UIPointerStyle(effect: lift, shape: nil)
}
```

A button opts in without the delegate [@ux-pointer p.905]:

```swift
liftButton.isPointerInteractionEnabled = true
liftButton.pointerStyleProvider = { button, proposedEffect, proposedShape -> UIPointerStyle? in
    return UIPointerStyle(effect: .lift(proposedEffect.preview), shape: proposedShape)
}
```

A shape alone, here the built-in vertical beam; `.path` takes your own `UIBezierPath`, as in the book's crosshair [@ux-pointer pp.906-907]; [full listing](../raw/chapters/ux-pointer.md#p906).

```swift
return UIPointerStyle(shape: .verticalBeam(length: 20),
                      constrainedAxes: .vertical)
```

Reveal on hover: the animator runs your changes alongside the pointer [@ux-pointer p.910]; [full listing](../raw/chapters/ux-pointer.md#p910).

```swift
// Adapted from [@ux-pointer p.910]
func pointerInteraction(_ interaction: UIPointerInteraction, willEnter
region: UIPointerRegion, animator: UIPointerInteractionAnimating) {
    // …
    animator.addAnimations {
        self.dynamicView.alpha = 1
        self.dynamicView.frame.origin.y += 100
    }
}
```

`willExit` mirrors it: it fades `dynamicView` out and moves it back to the view's center [@ux-pointer p.910].

## Gotchas

- The prose names the button property `allowsPointerInteraction`; the code sets `isPointerInteractionEnabled`. The Example uses the code's name. [@ux-pointer p.905]
- Buttons get no pointer effect by default, and a plain `UIView` has no interaction at all. [@ux-pointer pp.904-905]
- The crosshair sample returns `constrainedAxes: .vertical` like the beam sample. The book does not say what that does for a crosshair. [@ux-pointer pp.906-907]
- Do not add effects to every row or large button; their tap targets are generous enough. [@ux-pointer p.911]
- **Not in the book:** the reveal sample uses `dynamicView` and shows no code for creating it or for setting its first `alpha`. [@ux-pointer p.910]
- **Not in the book:** the sample's `styleFor` returns a beam, so the page does not show how `UIPointerRegion` limits where the style applies. [@ux-pointer p.910]
- **Not in the book:** the hover effect (tint, scale, shadow) is described on p.904, but no UIKit code for it is printed. [@ux-pointer p.904]
- For revealing elements on hover, SwiftUI has no specific API; track hover with `.onHover`. [@ux-pointer p.910]

## Since the book

- **Book gap:** The UIKit hover effect is `UIPointerEffect.hover(_:preferredTintMode:prefersShadow:prefersScaledContent:)`, built from a `UITargetedPreview` like lift; the view changes while the pointer keeps its default shape. ([Apple: UIPointerEffect.hover](https://developer.apple.com/documentation/uikit/uipointereffect-swift.enum/hover(_:preferredtintmode:prefersshadow:prefersscaledcontent:)), checked 2026-12-01)
- **Book gap:** For a plain highlight or lift on a view, `UIView.hoverStyle` (iOS 17) takes a `UIHoverStyle`: an effect such as `UIHoverHighlightEffect` or `UIHoverLiftEffect`, plus an optional `UIShape`, with no delegate. ([Apple: hoverStyle](https://developer.apple.com/documentation/uikit/uiview/hoverstyle), [Apple: UIHoverStyle](https://developer.apple.com/documentation/uikit/uihoverstyle), checked 2026-12-01)
- **Book gap:** To limit a style to part of a view, return a `UIPointerRegion` from `pointerInteraction(_:regionFor:defaultRegion:)`, or `nil` where the interaction should not customize the pointer. Accessories such as arrows go in a style's `accessories`, as `UIPointerAccessory` values (iOS 15). Apple names the button property `isPointerInteractionEnabled`, `false` by default. ([Apple: pointerInteraction(_:regionFor:defaultRegion:)](https://developer.apple.com/documentation/uikit/uipointerinteractiondelegate/pointerinteraction(_:regionfor:defaultregion:)), [Apple: UIPointerStyle](https://developer.apple.com/documentation/uikit/uipointerstyle), [Apple: accessories](https://developer.apple.com/documentation/uikit/uipointerstyle/accessories), [Apple: isPointerInteractionEnabled](https://developer.apple.com/documentation/uikit/uibutton/ispointerinteractionenabled), checked 2026-12-01)

## Related

- [Pointer support](pointer-support.md): when to use which effect, auditing, testing in Simulator
- [Band selection](band-selection.md): the other pointer feature on iPad
- [Context menu previews](context-menu-previews.md): previews for context menus
- [Polish an app for iPad](polish-for-ipad.md): the whole iPad pass, of which pointer effects are one step
