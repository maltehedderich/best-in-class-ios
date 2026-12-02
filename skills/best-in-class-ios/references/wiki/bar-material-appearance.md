---
type: topic
title: Bar materials and appearance
summary: "By default a bar shows its background material only when content scrolls under it. The bar appearance APIs restyle that behavior."
aliases: [UITabBarAppearance, scroll edge appearance, bar background material, translucent bars, bar mask images]
domains: [design]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [design-bars pp.487-489]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Bar materials and appearance

By default, iOS hides the background material of tab bars and navigation bars while no content lies beneath them, and shows it once content is under them [@design-bars p.488]. In Photos, the tab bar has no material until the "6 Photos" label scrolls under it; then the material animates in [@design-bars p.489]. Both looks can be restyled [@design-bars p.489]. The same tips warn that a custom back button image needs a matching mask image [@design-bars p.487].

## Rules

- If the design needs a different look, such as no blur or an opaque color → restyle the bar with the `UITabBarAppearance` APIs. The book offers this as an option for design reasons, not as a recommendation. [@design-bars p.489]
- If you restyle → you can give content scrolled beneath the bar and no content beneath it a look of their own, fonts included, and control when each one applies. [@design-bars p.489]
- If you replace the back chevron with a custom back button image → also supply a matching custom mask image. Without it, popping a view off the navigation stack shows an unwanted clipping effect. The book's advice is to keep the chevron ([Navigation bars](navigation-bars.md)). [@design-bars p.487]

## How it works

The default, as the chapter describes it [@design-bars pp.488-489]:

| Content under the bar | Background material |
|---|---|
| None | Hidden: the bar shows no material |
| Scrolled beneath the bar | Shown: the material animates in |

What the appearance APIs can change, per the book: the blur, an opaque color instead of it, the fonts, and when each style takes effect [@design-bars p.489].

## Examples

- **Photos, tab bar:** on the left, no visible material, with "6 Photos" just above the bar; on the right, a light translucent background with a thin top edge once the label has scrolled under it. [@design-bars p.489]

## Pitfalls

- The tip's heading covers navigation and tab bars, but the only API it names is `UITabBarAppearance`. [@design-bars pp.488-489]
- **Not in the book:** the chapter prints no code and does not name the properties that hold the two looks (content beneath the bar or not). It says nothing about the navigation bar's counterpart to `UITabBarAppearance`, or about SwiftUI. [@design-bars pp.488-489]
- **Not in the book:** what a custom mask image looks like and which API takes it; the tip names none. [@design-bars p.487]

## Since the book

- **iOS 26:** Tab bars, toolbars and navigation bars take on Liquid Glass, and system bars keep content legible beneath them with a scroll edge effect by default (`scrollEdgeEffectStyle(_:for:)` in SwiftUI, `UIScrollEdgeEffect` in UIKit). Apple asks you to reduce custom backgrounds on `UINavigationBar`, `UITabBar` and `UIToolbar` and let the system decide, because custom appearances can interfere with Liquid Glass and the scroll edge effect. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), checked 2026-12-01)
- **Book gap:** The two looks are `standardAppearance` and `scrollEdgeAppearance` on `UITabBar` and `UINavigationBar`, set to a `UITabBarAppearance` or `UINavigationBarAppearance`; methods such as `configureWithOpaqueBackground()` set the background. In SwiftUI, `toolbarBackground(_:for:)` and `toolbarBackgroundVisibility(_:for:)` style a bar's background. ([Apple: UITabBar.scrollEdgeAppearance](https://developer.apple.com/documentation/uikit/uitabbar/scrolledgeappearance), [Apple: UINavigationBarAppearance](https://developer.apple.com/documentation/uikit/uinavigationbarappearance), [Apple: toolbarBackground](https://developer.apple.com/documentation/swiftui/view/toolbarbackground%28_:for:%29), [Apple: configureWithOpaqueBackground()](https://developer.apple.com/documentation/uikit/uibarappearance/configurewithopaquebackground()), [Apple: toolbarBackgroundVisibility(_:for:)](https://developer.apple.com/documentation/swiftui/view/toolbarbackgroundvisibility(_:for:)), checked 2026-12-01)
- **Book gap:** A custom back image and its mask go in together, with `setBackIndicatorImage(_:transitionMaskImage:)` on `UINavigationBarAppearance`; the mask image masks content that flows under the back indicator during push and pop. The HIG still prefers the standard Back symbol. ([Apple: setBackIndicatorImage](https://developer.apple.com/documentation/uikit/uinavigationbarappearance/setbackindicatorimage%28_:transitionmaskimage:%29), [Apple: backIndicatorTransitionMaskImage](https://developer.apple.com/documentation/uikit/uinavigationbarappearance/backindicatortransitionmaskimage), [Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), checked 2026-12-01)

## Related

- [Navigation bars](navigation-bars.md): the bar whose back button the mask image belongs to, and its other parts
- [Tab bars](tab-bars.md): the bar in the Photos example, and its items
- [Materials and vibrancy](materials-and-vibrancy.md): blur materials in general, and text on top of them
- [Reduce Transparency](reduce-transparency.md): the accessibility setting that replaces blur with an opaque background
- [Choosing the right bar](choosing-a-bar.md): which bar holds navigation, actions or filtering
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
