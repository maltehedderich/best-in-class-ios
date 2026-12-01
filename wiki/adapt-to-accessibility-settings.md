---
type: playbook
title: Adapt a screen to accessibility settings
summary: "Walk a screen element by element: every blur, animation, fixed font and color-only cue maps to a setting it has to respect."
aliases: [respect accessibility settings, support system accessibility settings, Reduce Motion and Reduce Transparency support]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-adaptable pp.227-246, a11y-preferences pp.272-285]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Adapt a screen to accessibility settings

When this playbook is done, every element of a screen follows the accessibility setting it answers to, and follows it live: a user who changes a setting in Settings sees the screen change when they return, with no reload or relaunch [@a11y-adaptable p.230]. Use it on any screen that was built to match the design spec, before you call it finished [@a11y-adaptable p.228].

## Before you start

- If the screen is UIKit → do step 2 first: the blur and animation steps build on its `UIAccessibility` reads and change notifications. The author keeps them in one shared settings object out of habit; if your style or architecture suits checking the values directly, the book says to do so. [@a11y-adaptable pp.231-232; @a11y-adaptable p.236] For steps 6 to 8 the cited pages show SwiftUI only; each step names the page with UIKit's API, or says the book has none.
- If the screen is SwiftUI → step 2 is one `@Environment` property per setting, with no observer code; `body` updates by itself. [@a11y-adaptable p.235]
- If one element answers to two settings (a splash view that scales in and fades out a blur) → map each part to its own setting: the scale to Reduce Motion, the blur to Reduce Transparency. [@a11y-preferences p.285] A SwiftUI key that combines the two checks is on [Custom environment keys](environmentkey.md), with the problems of the book's sample.

## Steps

1. **Map each element to its setting.** Look at the screen element by element and name the setting each one must respect; the book's What's New screen has a blur, an animation and text. [@a11y-adaptable pp.228-230] Blurs are step 3, animations step 4, text step 5, color-coded meaning and custom colors step 6, custom text buttons and borders step 7, and clutter for assistive technologies step 8. See [Reacting to accessibility settings](accessibility-preferences.md).
2. **Read each setting, and follow its changes.** Read the setting for the initial setup, then respond when the user toggles it; an `if` at load time only passes the first load. [@a11y-adaptable pp.231-232] UIKit pairs a `UIAccessibility` property, such as `isReduceTransparencyEnabled`, with a Combine publisher for its change notification, `reduceTransparencyStatusDidChangeNotification`; the book keeps both in one object it reuses [@a11y-adaptable p.232; @a11y-adaptable p.236]; SwiftUI reads `@Environment(\.accessibilityReduceTransparency)` and the like [@a11y-adaptable p.235]. See [Reacting to accessibility settings](accessibility-preferences.md).
3. **Blur → Reduce Transparency.** If it is on, hide the blur or make it opaque. [@a11y-adaptable pp.229-230] UIKit: `UIVisualEffectView` ignores the setting, so wrap it in a view that sets its `effect` to `nil` while the setting is on [@a11y-adaptable pp.233-234]. SwiftUI: leave the blur view out with an `if` [@a11y-adaptable pp.235-236], or swap `.ultraThinMaterial` for `.ultraThickMaterial` [@a11y-preferences pp.275-276]. Then re-check the text that sat on the blur; the book changes its label colors [@a11y-adaptable pp.234-235]. **Not in the book:** the code of `VisualEffectView(visualFX:)`, the wrapper the SwiftUI fix uses. [@a11y-adaptable p.236] See [Reduce Transparency](reduce-transparency.md).
4. **Animation → Reduce Motion.** If it is on, the animation does not run and the screen shows the animation's end state. Lay the screen out in the end state; only when motion is allowed, set the start state and animate. [@a11y-adaptable p.237] UIKit runs the setup and `UIView.animate` inside `if !axSettings.prefersReducedMotion`, which reads `UIAccessibility.isReduceMotionEnabled` [@a11y-adaptable pp.236-237]; SwiftUI reads `accessibilityReduceMotion` and passes `nil` to `animation` while it is on [@a11y-preferences pp.277-278]. Keep one SwiftUI modifier chain and feed the flag into it, instead of returning two views or using an `.if` extension. [@a11y-adaptable pp.238-241] **Not in the book:** how the two settings combine when the animation also brings a blur back. [@a11y-adaptable p.237] See [Reduce Motion](reduce-motion.md) and [Conditional modifiers and view identity in SwiftUI](swiftui-conditional-modifiers.md).
5. **Text → Dynamic Type.** Replace every hardcoded font size with the text style closest in default size and weight; Apple's table lists them. [@a11y-adaptable pp.242-243] UIKit sets `adjustsFontForContentSizeCategory = true` and `UIFont.preferredFont(forTextStyle:)` [@a11y-adaptable p.242]; SwiftUI uses a style such as `.font(.title2)` and keeps the weight with `.fontWeight(.semibold)` [@a11y-adaptable p.244]. In UIKit, the style's weight replaces the old one unless you take the custom-weight route. [@a11y-adaptable pp.242-243] At large sizes, stacks can flip to a vertical axis, and the book names a scroll view as further work. [@a11y-adaptable pp.243-244] See [Dynamic Type](dynamic-type.md); the whole route for text is [Support Dynamic Type on a screen](support-dynamic-type.md).
6. **Color-coded meaning and custom colors → Differentiate Without Color and Invert Colors.** If Differentiate Without Color is on, give a control whose color carries meaning another cue; the book adds a trash icon to a red "Remove from Order" button. [@a11y-preferences pp.278-279] If Invert Colors is on, find custom colors and drawing that invert badly and swap them for an adaptive color such as `.label`. [@a11y-preferences pp.280-281] SwiftUI reads `accessibilityDifferentiateWithoutColor` and `accessibilityInvertColors`. [@a11y-preferences pp.278-281] **Not in the book:** a UIKit API for Differentiate Without Color. [@a11y-preferences pp.278-279] See [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md), which also has the UIKit properties for Invert Colors, Increase Contrast and Grayscale.
7. **Custom text buttons and borders → Button Shapes and Bold Text.** If Button Shapes is on, give custom, mostly text-based buttons a visible shape, such as a rounded border, and give them a button's traits too. [@a11y-preferences p.282] If Bold Text is on, SwiftUI text styles likely get heavier by themselves; thicken borders and similar elements as well. [@a11y-preferences pp.283-284] SwiftUI reads `accessibilityShowButtonShapes` and compares `legibilityWeight` with `.bold`. [@a11y-preferences pp.282-284] Bolder text takes room: in the book's screenshot, a row label wraps onto a second line. [@a11y-preferences p.285] **Not in the book:** a UIKit API for Button Shapes. [@a11y-preferences p.282] See [Bold Text and Button Shapes](bold-text-and-button-shapes.md), which also has the UIKit Bold Text property.
8. **Strip clutter while VoiceOver or Switch Control runs.** Optional. If VoiceOver is on, reconsider elements that clutter navigation: the book's game list hides its favorite star and keeps favoriting as an accessibility action on the row. [@a11y-preferences pp.273-274] If Switch Control is on, skip animations that keep users from the elements they want, with the same inert `animation` argument. [@a11y-preferences pp.274-275] SwiftUI reads `accessibilityVoiceOverEnabled` and `accessibilitySwitchControlEnabled`; `accessibilityEnabled` only says that some technology is on. [@a11y-preferences pp.272-274] UIKit's status properties are on [Detecting assistive technologies](assistive-technology-status.md). **Not in the book:** with the star gone, the sample puts the favorite state in no label or value, and its action has no name. [@a11y-preferences pp.273-274] See [Detecting assistive technologies](assistive-technology-status.md), [Switch Control](switch-control.md) and [Custom accessibility actions](custom-accessibility-actions.md).
9. **Toggle every setting while the screen is open.** On a device, open the screen, switch to Settings, change the setting and come back: the screen must show the change at once. [@a11y-adaptable p.230; @a11y-adaptable p.234] See [Reacting to accessibility settings](accessibility-preferences.md). To flip the settings from the Mac instead, see [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md).

## Done when

- Every element of the screen is mapped to the settings it must respect. [@a11y-adaptable pp.228-230]
- Each setting, toggled in Settings while the screen is open, shows on return with no reload or relaunch. [@a11y-adaptable p.230]
- With Reduce Transparency on, the blur is gone and the text that sat on it is still readable. [@a11y-adaptable pp.234-236]
- With Reduce Motion on, the screen appears in its final state, with no animation. [@a11y-adaptable p.237]
- No text on the screen uses a hardcoded font size. [@a11y-adaptable p.244]
- The settings items of the [Accessibility audit checklist](accessibility-audit-checklist.md) and the [Dynamic Type and text checklist](dynamic-type-checklist.md) pass.

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): the read-then-observe pattern and the shared settings object
- [Reduce Transparency](reduce-transparency.md): blur, materials and the text on top
- [Reduce Motion](reduce-motion.md): skipping animations and starting in the end state
- [Dynamic Type](dynamic-type.md): text styles instead of fixed sizes
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): the color settings
- [Bold Text and Button Shapes](bold-text-and-button-shapes.md): custom buttons and borders
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): every SwiftUI value in one table
- [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md): Accessibility Inspector's Settings mode
- [Support Dynamic Type on a screen](support-dynamic-type.md): the full route for text
- [Accessibility audit checklist](accessibility-audit-checklist.md): reviewing the finished screen
- [Test a screen with assistive technologies](test-accessibility.md): a test pass with each assistive technology, in order
