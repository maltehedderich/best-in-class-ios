---
type: topic
title: Reduce Transparency
summary: "When Reduce Transparency is on, replace blur and translucent materials with an opaque background and re-check the contrast of text that sat on the blur."
aliases: [isReduceTransparencyEnabled, accessibilityReduceTransparency, reduceTransparencyStatusDidChangeNotification, opaque backgrounds, blur fallback]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-adaptable pp.232-236, a11y-preferences pp.275-277, a11y-notifications pp.254-255]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Reduce Transparency

Users who prefer opaque backgrounds turn on Reduce Transparency, under Settings › Display & Text Size [@a11y-adaptable p.232]. Any blur you add has to follow it: hide the blur, make the material thicker, or put a solid color in its place [@a11y-adaptable pp.235-236; @a11y-preferences p.275].

## Rules

- If Reduce Transparency is on → remove the blur, as the book's fixes do, or consider making blurred views from background materials more opaque or using a solid color in their place. [@a11y-adaptable pp.235-236; @a11y-preferences p.275]
- In UIKit, don't count on `UIVisualEffectView`: it ignores the setting. Wrap it in a view that sets its `effect` to `nil` while the setting is on and restores the effect when it is off. [@a11y-adaptable pp.233-234]
- Update the blur live: subscribe to `UIAccessibility.reduceTransparencyStatusDidChangeNotification` and read `UIAccessibility.isReduceTransparencyEnabled` in the handler. [@a11y-adaptable pp.233-234; @a11y-notifications pp.254-255]
- When the blur goes, re-check what sat on it. Without the blur the book's text lacks contrast, so the view controller subscribes to the same publisher and switches the label colors. [@a11y-adaptable pp.234-235]
- In SwiftUI, read `@Environment(\.accessibilityReduceTransparency)` and either leave the blur view out with an `if`, or swap `.ultraThinMaterial` for `.ultraThickMaterial`, which acts more like a solid color. [@a11y-adaptable pp.235-236; @a11y-preferences pp.275-276]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Read the setting | `UIAccessibility.isReduceTransparencyEnabled` | `@Environment(\.accessibilityReduceTransparency)` | [@a11y-adaptable pp.232-233; @a11y-adaptable p.235] |
| Notice a change | `reduceTransparencyStatusDidChangeNotification`, through a Combine publisher | automatic: `body` updates | [@a11y-adaptable p.232; @a11y-adaptable p.235] |
| Remove the blur | `fxView.effect = nil` | `if !prefersReduceTransparency { VisualEffectView(…) }` | [@a11y-adaptable pp.234-236] |
| Thicken a material | not shown | `.background(axReduceTransparencyOn ? .ultraThickMaterial : .ultraThinMaterial)` | [@a11y-preferences p.276] |
| The content on top | a second subscriber to the same publisher sets a new `textColor` | the `blendMode` switches from `.overlay` to `.plusDarker` | [@a11y-adaptable p.235; @a11y-preferences p.276] |

The book's comparison shows a floating tab bar that lets the wallpaper show through, and the same bar with a solid, near-white background [@a11y-preferences p.277].

## Implementation

### SwiftUI

The blur in the What's New screen is simply left out when the setting is on [@a11y-adaptable pp.235-236]; [full listing](../raw/chapters/a11y-adaptable.md#p235):

```swift
// Adapted from [@a11y-adaptable pp.235-236]
@Environment(\.accessibilityReduceTransparency) var prefersReduceTransparency
// …
if !prefersReduceTransparency {
    VisualEffectView(visualFX: UIBlurEffect(style: .extraLight))
}
```

The floating bar picks its material, and the blend mode of its content, from the setting [@a11y-preferences pp.275-276]; [full listing](../raw/chapters/a11y-preferences.md#p275):

```swift
// Adapted from [@a11y-preferences pp.275-276]
@Environment(\.accessibilityReduceTransparency) var axReduceTransparencyOn
// …
    .foregroundColor(.primary)
    .blendMode(axReduceTransparencyOn ? .plusDarker : .overlay)
// …
    .background(axReduceTransparencyOn ? .ultraThickMaterial : .ultraThinMaterial)
```

### UIKit

`AdaptableBlurView`, a `UIView` subclass, holds a `UIVisualEffectView` as its only subview, sets it up from the current value and updates it on every change [@a11y-adaptable pp.233-234]; [full listing](../raw/chapters/a11y-adaptable.md#p233). `AccessibilitySettings` is the book's helper object from [Reacting to accessibility settings](accessibility-preferences.md#uikit).

```swift
// Adapted from [@a11y-adaptable pp.233-234]
private let axSettings = AccessibilitySettings()
// …
init(withEffect effect:UIVisualEffect) {
    // …
    self.sub = axSettings.reduceTransparencyPublisher.sink { [weak self] _ in
        guard let self = self else { return }
        self.updateBlurViewAppearance()
    }
    // …
    updateBlurViewAppearance()
}
// …
private func updateBlurViewAppearance() {
    if self.axSettings.prefersReducedTransparency {
        self.fxView.effect = nil
    } else {
        self.fxView.effect = self.effect
    }
}
```

The view controller subscribes to the same publisher and picks the text color: `self.axSettings.prefersReducedTransparency ? .white : .black` [@a11y-adaptable p.235]; [full listing](../raw/chapters/a11y-adaptable.md#p235).

## Pitfalls

- A stock `UIVisualEffectView` keeps blurring with Reduce Transparency on; the setting has no effect on it until you build that in. [@a11y-adaptable p.233]
- Removing the blur can leave text without enough contrast. Check every label that sat on the blur, not only the blur view; the book recolors the title and each feature row. [@a11y-adaptable pp.234-235]
- The material swap makes the bar thicker, not opaque: `.ultraThickMaterial` only acts more like a solid color. Where you need it opaque, the book's alternative is a solid color. [@a11y-preferences p.275]
- **Not in the book:** the SwiftUI fix uses `VisualEffectView(visualFX:)`, a wrapper from the sample project whose code is not printed. [@a11y-adaptable p.236]
- **Not in the book:** the material sample omits the bar's content ("Ommitted for readability"), so the pages do not show what the blend mode applies to. [@a11y-preferences p.276]

## How to test

Open the screen on a device, switch to Settings, toggle Reduce Transparency and return: the blur should go, or come back, at once, and the text should stay readable [@a11y-adaptable p.234; @a11y-adaptable p.236]. Check the text against its new background with [Color contrast](color-contrast.md).

## Since the book

- **iOS 26:** Liquid Glass changes its appearance when Reduce Transparency or Increase Contrast is on, and standard components adapt automatically. Test your own blurs and custom elements with the setting on. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), checked 2026-12-01)
- **iOS 26:** In the HIG, controls and navigation that float above content, like the book's bar, form a functional layer on Liquid Glass; standard materials remain for the content layer, where thicker ones give better contrast. SwiftUI's `Material` still offers `ultraThinMaterial` and `ultraThickMaterial`. ([Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Apple: ultraThinMaterial](https://developer.apple.com/documentation/swiftui/shapestyle/ultrathinmaterial), [Apple: ultraThickMaterial](https://developer.apple.com/documentation/swiftui/shapestyle/ultrathickmaterial), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)` deprecated (iOS 27.3, in beta on the check date) in favor of `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), checked 2026-12-01)

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): the read-then-observe pattern and the shared settings object
- [Materials and vibrancy](materials-and-vibrancy.md): the blur materials this setting replaces
- [Color contrast](color-contrast.md): checking the text once the background changes
- [Reduce Motion](reduce-motion.md): the same screen's entrance animation, which also fades the blur in
- [Custom environment keys](environmentkey.md): one SwiftUI value that combines Reduce Transparency and Reduce Motion
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): every SwiftUI accessibility setting read through `@Environment`
- [Bar materials and appearance](bar-material-appearance.md): when bars show their material, and the appearance APIs that restyle them
- [Low Power Mode](low-power-mode.md): what to cut while Low Power Mode is on
- [UIAccessibility notifications](uiaccessibility-notifications.md): every UIKit accessibility notification
- Playbooks that use this page: [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md)
