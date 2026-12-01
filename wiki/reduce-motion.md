---
type: topic
title: Reduce Motion
summary: "When Reduce Motion is on, skip or tone down the animation and show the interface in the animation's end state."
aliases: [isReduceMotionEnabled, accessibilityReduceMotion, reduced motion, less motion, skip animation]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-adaptable pp.236-238, a11y-preferences pp.277-278, a11y-notifications pp.267-268]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Reduce Motion

Reduce Motion is the setting for users who want less motion in their apps. When it is on, dial back your animations, micro animations included; the system does the same, turning the navigation controller's push and pop into simple fades [@a11y-adaptable p.236; @a11y-preferences p.277]. The book's cases are entrance animations, a fade-in after a short delay and a splash view that scales in, and it skips both entirely for these users [@a11y-adaptable p.236; @a11y-preferences p.277].

## Rules

- If Reduce Motion is on → the animation does not run. [@a11y-adaptable p.237]
- Lay the interface out in the animation's end state. Only when motion is allowed, set the start state (alpha 0, no blur) and animate to the end. Done the other way round, elements stay invisible for users with Reduce Motion on. [@a11y-adaptable p.237]
- In UIKit, read `UIAccessibility.isReduceMotionEnabled`, and observe `reduceMotionStatusDidChangeNotification` for changes. [@a11y-adaptable p.236; @a11y-notifications pp.267-268]
- If your team prefers checks that read as true → add a positive property such as `prefersMotion` that returns the negation. [@a11y-adaptable p.238]
- In SwiftUI, read `@Environment(\.accessibilityReduceMotion)` and give the `animation` modifier `nil` while it is on. Keep the modifier in place and feed it the flag; why branching is worse is on [Conditional modifiers](swiftui-conditional-modifiers.md). [@a11y-adaptable p.238; @a11y-preferences pp.277-278]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Read the setting | `UIAccessibility.isReduceMotionEnabled` | `@Environment(\.accessibilityReduceMotion)` | [@a11y-adaptable p.236; @a11y-adaptable p.238] |
| Notice a change | `UIAccessibility.reduceMotionStatusDidChangeNotification` | the environment value (see [Reacting to accessibility settings](accessibility-preferences.md)) | [@a11y-notifications pp.267-268] |
| Skip the animation | run the setup and `UIView.animate` only inside `if !axSettings.prefersReducedMotion` | `.animation(axReduceMotionOn ? nil : .easeOut, value: scale)` | [@a11y-adaptable p.237; @a11y-preferences p.278] |

In the UIKit sample, the reduced-motion path does nothing at all: the views are never dimmed, so the screen already shows the end state [@a11y-adaptable p.237]. The book keeps the check in its shared settings object, next to the Reduce Transparency check [@a11y-adaptable p.236].

## Implementation

### SwiftUI

The splash view scales its icon and title in; the scale still changes, but with Reduce Motion on there is no animation to it [@a11y-preferences pp.277-278]; [full listing](../raw/chapters/a11y-preferences.md#p277):

```swift
// Adapted from [@a11y-preferences pp.277-278]
@Environment(\.accessibilityReduceMotion) var axReduceMotionOn
@State private var scale = 0.5
// …
    Group {
        // …
    }
    .scaleEffect(scale)
    .animation(axReduceMotionOn ? nil : .easeOut, value: scale)
// …
.onAppear {
    scale = 1.0
}
```

### UIKit

The settings object gets a second property, and the What's New screen only dims its views and animates them back when motion is allowed [@a11y-adaptable pp.236-237]; [full listing](../raw/chapters/a11y-adaptable.md#p237):

```swift
// Adapted from [@a11y-adaptable pp.236-237]
var prefersReducedMotion: Bool {
    get {
        return UIAccessibility.isReduceMotionEnabled
    }
}

if !axSettings.prefersReducedMotion {
    blurView.effect = nil
    let dimmedViews = [whatsNewLabel, benefitStackView, button]
    dimmedViews.forEach{ $0.alpha = 0.0 }

    UIView.animate(withDuration: 1.0, delay: 0.5, options: .curveEaseOut) {
        blurView.effect = UIBlurEffect(style: .extraLight)
        dimmedViews.forEach{ $0.alpha = 1.0 }
    } completion: { _ in }
}
```

## Pitfalls

- Building the start state first and animating to the end is the classic bug: with Reduce Motion on, nothing animates the views back in. The author shipped invisible elements this way more than once. [@a11y-adaptable p.237]
- The adaptable chapter's first SwiftUI attempt calls `.animation(.easeInOut(duration: 1.0))` with no `value:`; the preferences chapter passes `value: scale`. [@a11y-adaptable p.238; @a11y-preferences p.278]
- **Not in the book:** the UIKit animation also brings the blur back (`blurView.effect = UIBlurEffect(style: .extraLight)`) without checking Reduce Transparency, and the pages do not say how the two settings combine when both apply. One combined check is on [Custom environment keys](environmentkey.md). [@a11y-adaptable p.237]

## How to test

Turn Reduce Motion on and open the screen: it should appear at once in its final state, with no animation. Turn it off and the animation should play again. [@a11y-adaptable p.237]

## Since the book

- **iOS 15:** Apple's documentation marks the `animation(_:)` form without a value deprecated since iOS 15 and names `animation(_:value:)` or `withAnimation(_:_:)` instead; the splash sample already passes `value:`. ([Apple: animation(_:) (deprecated)](https://developer.apple.com/documentation/swiftui/view/animation(_:)-1hc0p), checked 2026-12-01)
- **iOS 26:** Reduce Motion can remove or modify Liquid Glass effects such as its fluid morphing; standard components adapt on their own, so test your custom elements and animations with the setting on. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple Support: Customize onscreen motion on iPhone](https://support.apple.com/guide/iphone/customize-onscreen-motion-iph0b691d3ed/ios), checked 2026-12-01)
- **iOS 26.4:** SwiftUI adds `accessibilityPrefersCrossFadeTransitions`, true when Reduce Motion and Prefer Cross-Fade Transitions are both on; then avoid slide animations and prefer cross-fades. UIKit has reported the same as `UIAccessibility.prefersCrossFadeTransitions` since iOS 14. ([Apple: accessibilityPrefersCrossFadeTransitions](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilitypreferscrossfadetransitions), [Apple: prefersCrossFadeTransitions](https://developer.apple.com/documentation/uikit/uiaccessibility/preferscrossfadetransitions), checked 2026-12-01)
- **Book gap:** Apple treats the two settings separately: with Reduce Motion on, the HIG says to avoid animating into and out of blurs; with Reduce Transparency on, backgrounds should be opaque. ([Apple: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), [Apple: accessibilityReduceTransparency](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducetransparency), checked 2026-12-01)

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): the read-then-observe pattern every setting uses
- [Conditional modifiers and view identity in SwiftUI](swiftui-conditional-modifiers.md): why to feed the flag into one modifier chain instead of returning two views
- [Micro animations](micro-animations.md): the small animations this setting asks you to dial back
- [Reduce Transparency](reduce-transparency.md): the blur this screen also animates
- [Custom environment keys](environmentkey.md): one SwiftUI value that combines Reduce Motion and Reduce Transparency
- [Animated images preference](animated-images-preference.md): the separate setting for GIF playback
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): every SwiftUI accessibility setting read through `@Environment`
- [Low Power Mode](low-power-mode.md): what to cut while Low Power Mode is on
- [UIAccessibility notifications](uiaccessibility-notifications.md): every UIKit accessibility notification
- Playbooks that use this page: [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md)
