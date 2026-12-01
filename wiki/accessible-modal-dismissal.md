---
type: topic
title: Dismissing modals with VoiceOver
summary: "Every modal needs a visible close button or an accessibilityPerformEscape handler, and a view that only imitates a modal should set accessibilityViewIsModal to true."
aliases: [accessibilityPerformEscape, accessibilityViewIsModal, escape gesture, two-finger Z gesture, two-finger scrub, implied modality, VoiceOver trap]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.45-47, a11y-navigation pp.177-180]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Dismissing modals with VoiceOver

Many apps show a modal view or bottom sheet that closes only with a gesture, such as a tap on the dimmed content behind it. A sighted user sees the way out; a VoiceOver user can be stuck [@a11y-voiceover pp.45-46]. VoiceOver users go back or dismiss with the escape gesture, a two-finger Z, so custom popups, alerts and sheets have to answer it [@a11y-navigation pp.177-179].

## Rules

- If a modal, sheet, popup or custom alert closes only by a gesture → give VoiceOver users an obvious way out: a visible close button, or an `accessibilityPerformEscape()` override. [@a11y-voiceover pp.45-46; @a11y-navigation p.178]
- Override `accessibilityPerformEscape()` on the presented view or its view controller, call the dismissal code you already have, and return `true`. [@a11y-voiceover p.46; @a11y-navigation p.179]
- Return `false` if the dismissal failed; the accessibility engine relies on the result. Dismissing rarely fails, so most overrides return `true`. [@a11y-navigation p.179]
- If a plain `UIView` is presented the way a view controller would be → set its `accessibilityViewIsModal` to `true`, so VoiceOver focuses on that view and skips the elements beneath it. [@a11y-voiceover p.47]
- If a bottom sheet rises from the bottom and closes on a tap → make the escape gesture its accessible exit. [@a11y-navigation p.179]
- Search the app for every place where a VoiceOver user could get stuck with no way back. [@a11y-navigation p.179]
- In SwiftUI, control every presentation through its binding. SwiftUI has no view modifier for this override; needing one usually means you are fighting the framework. [@a11y-navigation pp.179-180]

## How it works

- The escape gesture, also called the two-finger Z gesture, dismisses views presented modally or pushed in a hierarchy. In Settings it pops back to the previous screen. [@a11y-navigation pp.177-178]
- VoiceOver calls `accessibilityPerformEscape()` when the user performs the gesture. [@a11y-voiceover p.46]
- `accessibilityViewIsModal` tells VoiceOver that a view is presented modally. Without it, VoiceOver also picks up every element below the view, such as the table view of the screen that presented it. [@a11y-voiceover p.47]

Which fix fits which presentation:

| Presentation | Fix | Page |
|---|---|---|
| Custom view controller transition, such as a sheet that closes on a tap outside it | A close button, or `accessibilityPerformEscape()` on the view controller | [@a11y-voiceover pp.45-46] |
| Plain `UIView` that imitates a presented view controller | `accessibilityViewIsModal = true`; the escape override applies here too | [@a11y-voiceover p.47] |
| Custom popup or alert over a dimming view | `accessibilityPerformEscape()` on the popup view | [@a11y-navigation pp.178-179] |
| SwiftUI presentation | Drive it from its binding; there is no escape modifier | [@a11y-navigation pp.179-180] |

## Implementation

The cited pages show no SwiftUI code: SwiftUI exposes no modifier for the escape override [@a11y-navigation p.179].

### UIKit

A custom popup view shrinks itself and fades its dimming view, then removes both; the override calls the same method [@a11y-navigation p.179] ([full listing](../raw/chapters/a11y-navigation.md#p179)):

```swift
// Adapted from [@a11y-navigation p.179]
@objc func dismiss() {
    UIView.animate(withDuration: 0.25, delay: 0.0, options: .curveEaseOut) {
        self.transform = CGAffineTransform(scaleX: 0.25, y: 0.25)
        self.parentDimmerView?.alpha = 0.0
    } completion: { done in
        if done {
            self.parentDimmerView?.removeFromSuperview()
            self.removeFromSuperview()
        }
    }
}

override func accessibilityPerformEscape() -> Bool {
    dismiss()
    return true
}
```

A presented view controller dismisses itself the same way, as printed under "Modality" [@a11y-voiceover p.46]:

```swift
func accessibilityPerformEscape() -> Bool {
   dismiss(animated: true)
   return true
}
```

## Pitfalls

- A sheet whose exit looks obvious can still trap VoiceOver users. The author built one with a custom view controller transition and soon heard from VoiceOver users who could not leave it. [@a11y-voiceover p.46]
- The p.46 sample declares `accessibilityPerformEscape()` without `override`; the p.179 sample has it. The sentence that introduces p.46's sample is garbled as well. [@a11y-voiceover p.46; @a11y-navigation p.179]
- The escape override is not only for custom view controller transitions: a plain view presented like a modal needs it too. [@a11y-voiceover p.47]
- **Not in the book:** p.47 says to override `accessibilityViewIsModal` and set it to `true`, but prints no code for it. [@a11y-voiceover p.47]

## How to test

1. With VoiceOver on, open Settings, open an option that pushes a screen, and do the escape gesture: VoiceOver goes back. Your own popups and sheets should answer the gesture the same way. [@a11y-navigation pp.177-178]
2. Open each popup, sheet and custom alert in your app and do the escape gesture; each should close. [@a11y-navigation p.179]
3. In a view presented as a modal, swipe through every element: nothing from the screen beneath should be read. [@a11y-voiceover p.47]

Getting stuck in a sheet with [Screen Curtain](screen-curtain.md) on is the same failure. The gestures are on [VoiceOver gestures](voiceover-gestures.md).

## Since the book

- **iOS 13:** SwiftUI does have an escape handler: `accessibilityAction(_:_:)` with the `escape` kind, the action that dismisses a modal view or cancels an operation. A custom SwiftUI popup or sheet can answer the escape gesture with it, against the book's statement that SwiftUI exposes no modifier for the override. ([Apple: escape](https://developer.apple.com/documentation/swiftui/accessibilityactionkind/escape), [Apple: accessibilityAction(_:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityaction(_:_:)), checked 2026-12-01)
- **Book gap:** SwiftUI's counterpart of `accessibilityViewIsModal` is the `isModal` trait (add it with `accessibilityAddTraits(_:)`): while a modal element is visible, assistive technologies ignore its sibling elements that are not modal. ([Apple: isModal](https://developer.apple.com/documentation/swiftui/accessibilitytraits/ismodal), [Apple: accessibilityAddTraits(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityaddtraits(_:)), checked 2026-12-01)
- **Book gap:** Apple declares `accessibilityViewIsModal` as a settable `Bool` on every object (`{ get set }`), so a view can set it to `true`, for example when it is created, instead of overriding the getter. The reference page has no further discussion. ([Apple: accessibilityViewIsModal](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityviewismodal), checked 2026-12-01)

## Related

- [Modality](modality.md): when to present modally, and the exit control every modal needs
- [UIAccessibilityAction](uiaccessibilityaction.md): `accessibilityPerformEscape()` among the other system action overrides
- [Accessible navigation](accessible-navigation.md): why every screen needs a way back
- [VoiceOver gestures](voiceover-gestures.md): the escape gesture and the rest of the list
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): other features that only work by a gesture
- [Screen Curtain](screen-curtain.md): testing navigation with the display off
- [VoiceOver](voiceover.md): the other common VoiceOver pitfalls
- [Custom view controller transitions](custom-view-controller-transitions.md): the custom presentations that most often lack an exit
- [Half-height sheets and detents](sheets-and-detents.md): the system bottom sheet
- [System modals](system-modals.md): alerts, action sheets and the share sheet
- Checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md)
