---
type: topic
title: Dark Mode
summary: "Design the dark appearance from the start. Semantic colors and system controls give most of it for free; check contrast, elevated surfaces and images."
aliases: [dark appearance, UIUserInterfaceLevel, elevation, dark mode images, elevated surfaces]
domains: [design, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-color pp.532-534, tech-dark-mode pp.1102-1104, tech-dark-mode p.1106, tech-dark-mode pp.1113-1115]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Dark Mode

Dark Mode is a system setting that draws the whole interface, your app included, in darker colors. Users switch it themselves or let iOS follow a schedule that turns it on around dusk [@tech-dark-mode pp.1102-1103; @tech-dark-mode p.1115]. What it really expresses is how bright the user wants the system's interface to be, and apps should respect that choice [@tech-dark-mode p.1103]. People pick it for its looks or rely on it for accessibility, when bright colors are hard on their eyes [@design-color p.533; @tech-dark-mode p.1103].

## Rules

- Design the dark appearance from the start, next to the light one. It is usually an afterthought: the book has seen high-fidelity mockups made in light mode only, with nothing for dark mode. [@design-color pp.532-533]
- Expect people to use it: iOS offers it while a new device is set up, and it is quick to switch on. [@design-color p.533]
- Support it with the system's Dark Mode APIs, not an in-app "Theme" setting that swaps the palette. [@tech-dark-mode p.1103]
- Build on stock components and [semantic colors](semantic-colors.md); together they give most of Dark Mode for free. [@tech-dark-mode pp.1103-1104; @tech-dark-mode p.1115]
- Make every custom color adapt to the style too; the asset catalog and the dynamic provider are on [Semantic colors](semantic-colors.md). [@tech-dark-mode p.1115]
- Test on devices from the beginning. Contrast problems show up quickly and are the easiest color mistake to make in dark mode. [@design-color p.533]
- Let iOS handle elevation: it tweaks some colors of modal surfaces so they stand out from the view behind. As far as the author can tell, you cannot set the elevation yourself, but you can query it from `UITraitCollection`; for developers the name is `UIUserInterfaceLevel`. [@design-color p.533; @tech-dark-mode p.1113]
- If an image runs bright, as branding art in onboarding may → have your designer make a dark variant and put it in the asset catalog next to the light one. iOS swaps them for you; no code needed. [@tech-dark-mode p.1114]

## How it works

Elevation is about modality. If a root view and a modal view over it used the same black, the eye could not tell where one ends and the other begins. iOS therefore dims colors in the interface behind, so it recedes, and brightens them on the elevated one, which then comes forward [@tech-dark-mode p.1113]. For a designer the effect is that a control's color may change depending on its elevation [@design-color p.533].

Reading the style in code, and the flips it goes through when the app moves to the background, are on [Reading the interface style](interface-style.md). Blur materials are on [Materials and vibrancy](materials-and-vibrancy.md).

## Examples

- **Xcode, split down the middle:** the same window in the regular (light) interface and in Dark Mode. [@tech-dark-mode p.1103]
- **Mail's compose sheet:** the sheet and the view behind it both use the primary background color. The sheet is elevated, so in dark mode its black is slightly lighter, and the two surfaces don't merge. The book admits it is hard to see in a screenshot. [@design-color pp.533-534]
- **The four label colors on Base, Elevated and Light:** a figure from Apple's Human Interface Guidelines; `label` to `quaternaryLabel` get dimmer in each panel, and the Elevated panel sits on a slightly lighter gray than Base. [@tech-dark-mode pp.1113-1114]

## Pitfalls

- The two chapters disagree on where users switch it: design-color p.533 says Notification Center, tech-dark-mode p.1106 says Control Center. [@design-color p.533; @tech-dark-mode p.1106]
- Code that reacts to the style also runs when the user leaves the app, because iOS flips the style to take its multitasking snapshot; see [Reading the interface style](interface-style.md#gotchas). [@tech-dark-mode p.1113]
- **Not in the book:** how to read the elevation in code. The pages name `UIUserInterfaceLevel` and say `UITraitCollection` can be queried, but print no property and no sample. [@design-color p.533; @tech-dark-mode p.1113]
- **Not in the book:** what an image set with a dark variant looks like in Xcode. The pages show none; p.1114 says only that images work like the color set on [Semantic colors](semantic-colors.md). [@tech-dark-mode p.1114]

## How to test

- Switch Dark Mode with the "Device Settings" button in Xcode previews, or with the "Environment Overrides" button while a UIKit app runs. [@tech-dark-mode p.1106]
- On a device, switch it from Control Center or ask Siri (p.1106; p.533 says Notification Center, see Pitfalls). [@tech-dark-mode p.1106]
- To see elevation, open Mail's compose sheet on an iPhone with dark mode on and compare its black with the black of the view behind it. [@design-color p.534]

Environment Overrides is described on [Testing Dynamic Type](dynamic-type-testing.md). The full review is the [Dark Mode checklist](dark-mode-checklist.md).

## Since the book

- **iOS 26:** Sheets adopt Liquid Glass: a larger corner radius, half sheets inset from the display edges so content peeks through, and a more opaque look at full height. The HIG still describes base and elevated background colors for sheets and popovers in Dark Mode, and asks you to prefer the system background colors so that separation shows. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode), checked 2026-12-01)
- **iOS 27:** The Dark Mode options moved to Settings > Appearance (Display & Brightness in iOS 26 and earlier), with Automatic and a schedule. Apple documents the quick switch in Control Center, not Notification Center: touch and hold the brightness bar, or add the Dark Mode control. ([Apple: Use Dark Mode on your iPhone and iPad](https://support.apple.com/en-us/108350), checked 2026-12-01)
- **iOS 17:** Apple documents setting the elevation, not only reading it: assign `.elevated` to `userInterfaceLevel` in a view's or view controller's `traitOverrides` to make part of the UI stand out. Read it with `traitCollection.userInterfaceLevel` (`UIUserInterfaceLevel.base` or `.elevated`); the system assigns `.elevated` to alerts and popovers. ([Apple: UIMutableTraits.userInterfaceLevel](https://developer.apple.com/documentation/uikit/uimutabletraits-13ja5/userinterfacelevel), [Apple: traitOverrides](https://developer.apple.com/documentation/uikit/uiview/traitoverrides-fd9z), [Apple: UITraitCollection.userInterfaceLevel](https://developer.apple.com/documentation/uikit/uitraitcollection/userinterfacelevel), checked 2026-12-01)
- **Book gap:** An image set in the asset catalog takes light, dark and high-contrast variants through its Appearance attributes; the system draws the matching variant and redraws it when the setting changes. Symbol and template images need no separate variants. ([Apple: Providing images for different appearances](https://developer.apple.com/documentation/uikit/providing-images-for-different-appearances), checked 2026-12-01)

## Related

- [Semantic colors](semantic-colors.md): system colors, asset catalog colors with dark values, and the dynamic provider
- [Reading the interface style](interface-style.md): `traitCollection`, `colorScheme`, `preferredColorScheme(_:)` and the background flips
- [Color contrast](color-contrast.md): checking text against its background in both appearances
- [Materials and vibrancy](materials-and-vibrancy.md): blur materials and legible text on them
- [App themes](app-themes.md): why a light, dark or system picker is not a theme
- [Dark Mode checklist](dark-mode-checklist.md): the checks for both appearances
- [Color starts with typography](color-hierarchy.md): ranking content with text colors and their shades
- [Tint and accent color](tint-and-accent-color.md): where iOS applies the app's tint, and the brand color as a likely fit for it
- [PencilKit](pencilkit.md): the canvas and tool picker, and what PencilKit leaves to you
- Checklists that use this page: [Stress-test a design against real data](design-robustness-checklist.md)
