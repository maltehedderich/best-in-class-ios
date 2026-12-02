---
type: checklist
title: Dark Mode checklist
summary: "Checks for both appearances: semantic colors, asset variants for custom colors and images, contrast, elevation, materials and live switching."
aliases: [Dark Mode review, Dark Mode QA, light and dark appearance check]
domains: [design, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-color pp.530-534, tech-dark-mode pp.1102-1115]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Dark Mode checklist

Run this against a design file, a screen's code or the running app, before the screen ships and again after a color change. The book's warning: Dark Mode is usually an afterthought, though people will use it [@design-color pp.532-533].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app, and items that start with **Mockup:** need the design file; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Design file

- [ ] **Mockup:** Every screen has a dark version, designed along with the light one rather than after it. [@design-color pp.532-533] → [Dark Mode](dark-mode.md)
- [ ] **Mockup:** Colors are kept in terms of semantic colors, named by their role (label, secondary label) rather than by their value; even a favorite gray can be packaged as one. [@design-color pp.530-531] → [Semantic colors](semantic-colors.md)
- [ ] **Mockup:** Each custom color is one named color with light, dark and accessibility values, not one color per mode such as `labelLightMode` and `labelDarkMode`. [@design-color pp.530-531] → [Semantic colors](semantic-colors.md)

### Colors in code

- [ ] The app supports Dark Mode through the system's APIs, not through an in-app "Theme" setting that swaps the palette. [@tech-dark-mode p.1103] → [Dark Mode](dark-mode.md)
- [ ] Stock components and the system's semantic colors carry the standard UI; colors whose names begin with `system`, in `UIColor` and `Color`, adapt on their own. [@tech-dark-mode p.1107; @tech-dark-mode p.1115] → [Semantic colors](semantic-colors.md)
- [ ] **Consider:** Custom controls use semantic colors, each chosen for its purpose. System controls always adapt; on anything custom, the book says, you likely have to see to it yourself. [@tech-dark-mode p.1107] → [Semantic colors](semantic-colors.md)
- [ ] **Consider:** Text colors are chosen as the best color for typography in either style; the book says it is less about using black for text. [@tech-dark-mode p.1107] → [Semantic colors](semantic-colors.md)
- [ ] Every custom color adapts: an asset catalog color with a light and a dark value, `UIColor.init(dynamicProvider:)` in UIKit, or a `colorScheme` branch or a `UIColor` passed into `Color` in SwiftUI. [@tech-dark-mode pp.1107-1109] → [Semantic colors](semantic-colors.md)

### Images

- [ ] **Consider:** Bright images, such as branding art in onboarding, have a dark variant in the asset catalog next to the light one, which the book says keeps the pop and is easier on the eyes. **Not in the book:** what such an image set looks like in Xcode; see [Dark Mode](dark-mode.md). [@tech-dark-mode p.1114]
- [ ] **Run:** With Dark Mode on, those images show their dark variant. [@tech-dark-mode p.1114] → [Dark Mode](dark-mode.md)

### Reading the style

- [ ] UIKit code that depends on the style reads `traitCollection.userInterfaceStyle` and refreshes in `traitCollectionDidChange(_:)`. [@tech-dark-mode pp.1104-1105] → [Reading the interface style](interface-style.md)
- [ ] SwiftUI views that depend on the style read `@Environment(\.colorScheme)`. [@tech-dark-mode pp.1105-1106] → [Reading the interface style](interface-style.md)
- [ ] SwiftUI code that forces a style on the whole view tree uses `preferredColorScheme(_:)`; setting `colorScheme` yourself is typically not the route, since it changes only that view and its children. [@tech-dark-mode p.1106] → [Reading the interface style](interface-style.md)
- [ ] Code that reacts to a change of style copes with the flip iOS makes when the app leaves the screen, to take its multitasking snapshot. **Not in the book:** how to tell that flip from a real change; see [Reading the interface style](interface-style.md). [@tech-dark-mode p.1113]

### Contrast

- [ ] No color pair falls below a contrast ratio of 4.5:1, and custom foreground and background pairs aim for 7:1, small text such as captions above all. [@tech-dark-mode p.1109] → [Color contrast](color-contrast.md)
- [ ] **Run:** On a device in Dark Mode, every text and background pair still reads well; contrast is the easiest color mistake to make there. [@design-color p.533] → [Color contrast](color-contrast.md)
- [ ] SwiftUI color choices take `colorSchemeContrast` into account when it is `.increased`. **Not in the book:** what to change; see [Semantic colors](semantic-colors.md). [@tech-dark-mode p.1106]

### Elevation and materials

- [ ] **Run:** In Dark Mode, a sheet stands apart from the view behind it, as Mail's compose sheet does: iOS brightens elevated surfaces and dims the ones behind. **Not in the book:** how to read the elevation in code; see [Dark Mode](dark-mode.md). [@design-color pp.533-534; @tech-dark-mode p.1113]
- [ ] Blurred surfaces use the system materials, which work well with Dark Mode out of the box. [@tech-dark-mode pp.1109-1110] → [Materials and vibrancy](materials-and-vibrancy.md)
- [ ] **Consider:** Text on a material or an image uses vibrancy, which the book says can keep it legible: a `UIVibrancyEffect` view in UIKit, the `.secondary` foreground style in SwiftUI. [@tech-dark-mode pp.1110-1112] → [Materials and vibrancy](materials-and-vibrancy.md)

### Switching live

- [ ] **Run:** Switch Dark Mode while each screen is open: "Device Settings" in Xcode previews, "Environment Overrides" while a UIKit app runs, Control Center or Siri on a device (the Design book says Notification Center). Backgrounds and labels switch live. [@tech-dark-mode pp.1106-1107; @design-color p.533] → [Dark Mode](dark-mode.md)

## Since the book

- **iOS 17:** The UIKit item under Reading the style names `traitCollectionDidChange(_:)`, which is deprecated; observe the style with `registerForTraitChanges(_:handler:)` instead; see [Reading the interface style](interface-style.md). ([Apple: traitCollectionDidChange(_:)](https://developer.apple.com/documentation/uikit/uitraitenvironment/traitcollectiondidchange(_:)), [Apple: registerForTraitChanges(_:handler:)](https://developer.apple.com/documentation/uikit/uitraitchangeobservable-67e94/registerfortraitchanges(_:handler:)), checked 2026-12-01)
- **iOS 26:** For the elevation item, sheets adopt Liquid Glass: a larger corner radius, half sheets inset from the display edges so content peeks through, and a more opaque look at full height. The HIG still describes base and elevated background colors in Dark Mode and asks you to prefer the system background colors; see [Dark Mode](dark-mode.md). ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode), checked 2026-12-01)
- **iOS 17:** The elevation item's gap has an answer: read the level with `traitCollection.userInterfaceLevel` (`base` or `elevated`), and make part of the UI stand out by assigning `elevated` to `userInterfaceLevel` in its `traitOverrides`; see [Dark Mode](dark-mode.md). ([Apple: UIMutableTraits.userInterfaceLevel](https://developer.apple.com/documentation/uikit/uimutabletraits-13ja5/userinterfacelevel), [Apple: UITraitCollection.userInterfaceLevel](https://developer.apple.com/documentation/uikit/uitraitcollection/userinterfacelevel), [Apple: UIMutableTraits](https://developer.apple.com/documentation/uikit/uimutabletraits-13ja5), checked 2026-12-01)
- **iOS 26:** For the material items, Liquid Glass is now the material for the controls and navigation that float above the content; standard materials (`UIBlurEffect`, `UIVibrancyEffect`, SwiftUI `Material`) remain for structure inside the content layer. Sheets, popovers and bars adopt Liquid Glass on their own, so remove visual effect views added as custom backgrounds to sheets and popovers; see [Materials and vibrancy](materials-and-vibrancy.md). ([Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 27:** For the switching item, the Dark Mode options moved to Settings > Appearance (Display & Brightness in iOS 26 and earlier), with an Automatic option. Apple documents the quick switch in Control Center, where you can add Dark Mode if it is missing, not in Notification Center; see [Dark Mode](dark-mode.md). ([Apple: Use Dark Mode on your iPhone and iPad](https://support.apple.com/en-us/108350), checked 2026-12-01)

## Related

- [Dark Mode](dark-mode.md): designing both appearances, elevation, dark images and how to switch styles
- [Semantic colors](semantic-colors.md): system colors, asset catalog colors and the dynamic provider
- [Reading the interface style](interface-style.md): trait collection, `colorScheme` and the snapshot flip
- [Materials and vibrancy](materials-and-vibrancy.md): blur materials and legible text on them
- [Color contrast](color-contrast.md): checking each pair with the Color Contrast Calculator
- [Design review checklist](design-review-checklist.md): the wider review of color and hierarchy
- [Stress-test a design against real data](design-robustness-checklist.md): checks of a design against long text, no data, large text and other real conditions
