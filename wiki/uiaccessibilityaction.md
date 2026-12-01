---
type: api
title: UIAccessibilityAction
summary: "UIKit overrides that tell assistive technologies how an element activates, steps its value, scrolls and dismisses. Call your existing logic from them; most return a Bool."
aliases: [UIAccessibilityAction, accessibilityActivate, accessibilityIncrement, accessibilityDecrement, system accessibility actions, adjustable control]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-actions pp.77-78, a11y-actions pp.81-82, a11y-actions pp.85-87, a11y-voiceover p.36, a11y-voiceover p.41, a11y-voiceover pp.48-49]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# UIAccessibilityAction

A UIKit informal protocol of six methods, the system actions. Unlike custom actions, they are not objects you create: you override a method [@a11y-actions p.77]. The accessibility engine calls it when the user performs the matching action, and the override also tells the system what the element can do, for example that it scrolls, or what increasing a picker's value means [@a11y-actions p.78].

## When to use

- If the action is one of the standard ones (activate, step a value, scroll, dismiss, the screen's main action) → override the method. If it is specific to your app → use a custom action. Many screens need both. [@a11y-actions p.78]
- If a control only works through a gesture, such as a slide to confirm → override `accessibilityActivate()` and run the gesture's logic. [@a11y-voiceover pp.48-49; @a11y-actions p.85]
- If that action is the main task of the whole screen → `accessibilityPerformMagicTap()` may fit better. [@a11y-actions p.85]
- If an element has a value users step up or down, as a picker does → the book names `accessibilityIncrement()` and `accessibilityDecrement()`, but shows no sample (see Gotchas). [@a11y-actions pp.77-78]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityActivate() -> Bool` | override | Activates the element; returns whether it worked. p.48 ties it to a double tap on the element | [@a11y-actions p.77; @a11y-voiceover p.48] |
| `accessibilityIncrement()` | override | Tells the element to increment its value | [@a11y-actions p.77] |
| `accessibilityDecrement()` | override | Tells the element to decrement its value | [@a11y-actions p.77] |
| `accessibilityScroll(_:) -> Bool` | override | Scrolls in the `UIAccessibilityScrollDirection` passed in; returns whether it worked | [@a11y-actions p.78] |
| `accessibilityPerformEscape() -> Bool` | override | Dismisses the current modal view; returns whether it worked | [@a11y-actions p.78] |
| `accessibilityPerformMagicTap() -> Bool` | override | Runs the screen's most important action (the Phone app answers or ends a call); not every screen needs one | [@a11y-actions p.78] |

Scrolling, escape and Magic Tap have their own pages: [Accessibility scrolling](accessibility-scrolling.md), [Dismissing modals](accessible-modal-dismissal.md), [Magic Tap](magic-tap.md).

## Example

A slide-to-confirm control: the pan gesture and the override call the same method [@a11y-voiceover pp.48-49]; [full listing](../raw/chapters/a11y-voiceover.md#p49).

```swift
// Adapted from [@a11y-voiceover p.49]
class SlideControl: UIView {
    override func accessibilityActivate() -> Bool {
        fullSlidePerformed()
        return true
    }

    // Abbreviated
    @objc func updateSlide(_ sender:UIPanGestureRecognizer) {
        // If they've moved to the end...
        fullSlidePerformed()
    }

    private func fullSlidePerformed() {
        messageLbl.text = "Done"
    }
}
```

## Gotchas

- Don't copy the action's logic into the override; call the method the UI already uses and return `true`. Two copies drift apart the next time the behavior changes. [@a11y-actions pp.85-87]
- The overrides return a `Bool` even where your own method has no notion of failing; wrap the call rather than changing the method. [@a11y-actions pp.85-86]
- **Not in the book:** pp.77-78 list `accessibilityIncrement()` and `accessibilityDecrement()`, but print no sample and do not say what else an element needs before VoiceOver offers them. The `.adjustable` trait appears once, in a trait sample that does not mention these methods ([Accessibility traits](accessibility-traits.md)). [@a11y-actions pp.77-78; @a11y-voiceover p.41]
- The activate gesture differs by page. a11y-voiceover p.48 says a double tap on the element, as does the one-finger gesture list on p.36. a11y-actions p.85 says a two-finger tap. [@a11y-voiceover p.36; @a11y-voiceover p.48; @a11y-actions p.85]
- The Magic Tap gesture is printed as a two-finger double tap and as a two-finger tap; both, with pages, are on [Magic Tap](magic-tap.md#pitfalls). [@a11y-actions pp.81-82; @a11y-actions p.87]
- Magic Tap stands for the whole view, not for one element; which action to give it is on [Magic Tap](magic-tap.md). [@a11y-actions p.87]
- Printed typos: `UIAccessibilitySCrollDirection` is `UIAccessibilityScrollDirection`, `UIAccessiblityAction` is `UIAccessibilityAction`, and `accessibilityMagicTap` is `accessibilityPerformMagicTap`. [@a11y-actions p.78; @a11y-actions p.81; @a11y-actions p.87]

## Since the book

- **Book gap:** Apple ties the two together: an element such as a slider or picker view gets the `adjustable` trait, and an element with that trait must implement both `accessibilityIncrement()` and `accessibilityDecrement()`; assistive technology users then adjust it with their own gestures. The SwiftUI counterpart is `accessibilityAdjustableAction(_:)`, whose closure receives an increment or decrement direction. ([Apple: UIAccessibilityAction](https://developer.apple.com/documentation/objectivec/uiaccessibilityaction), [Apple: adjustable](https://developer.apple.com/documentation/uikit/uiaccessibilitytraits/adjustable), [Apple: accessibilityAdjustableAction(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityadjustableaction(_:)), checked 2026-12-01)
- **Book gap:** Apple's documentation settles the activate gesture: the system calls `accessibilityActivate()` when a VoiceOver user double taps the selected element. Apple's VoiceOver testing guide lists a one-finger double tap to activate, and a two-finger tap to stop and resume speaking. ([Apple: accessibilityActivate()](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityactivate()), [Apple: Supporting VoiceOver in your app](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app), checked 2026-12-01)

## Related

- [Custom accessibility actions](custom-accessibility-actions.md): actions specific to your app, and the SwiftUI modifiers
- [Magic Tap](magic-tap.md): choosing the screen's main action
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): auditing gesture recognizers
- [Accessibility scrolling and page turns](accessibility-scrolling.md): `accessibilityScroll` for custom paging views
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): `accessibilityPerformEscape`
- [Accessibility traits](accessibility-traits.md): the trait list, `.adjustable` included
- [VoiceOver gestures](voiceover-gestures.md): every VoiceOver gesture the book lists
- [VoiceOver](voiceover.md): what VoiceOver needs from every screen
- Playbooks that use this page: [Make a custom control accessible](make-a-custom-control-accessible.md)
