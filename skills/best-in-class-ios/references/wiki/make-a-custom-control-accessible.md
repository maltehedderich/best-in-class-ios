---
type: playbook
title: Make a custom control accessible
summary: "Steps for a hand-built control: make it an element, give it a label, value, hint and traits, make it activate and adjust, then check Voice Control and Switch Control."
aliases: [custom control accessibility, accessible custom view, custom button VoiceOver]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-basics pp.24-33, a11y-voiceover p.40, a11y-voiceover pp.47-49, a11y-actions pp.77-78, a11y-actions p.85, a11y-swiftui pp.329-332, a11y-switch-control pp.94-95, a11y-scenarios pp.303-306, a11y-voice-control pp.104-106]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Make a custom control accessible

When this playbook is done, a control you built yourself (a drawn shape, an image with a tap gesture, a slider driven by a pan gesture) works with VoiceOver, Voice Control and Switch Control as well as a stock control would. Use it whenever a view responds to touch but isn't a stock `UIControl` or SwiftUI control [@a11y-basics p.24].

## Before you start

- If the control is SwiftUI and looks and acts like a stock control (a photo with "Add to Order" on it that works as a button) → do step 1 and skip steps 2 to 4: the stand-in brings the element, the label and the trait. Go on at step 5. Steps 6, 7, 9 and 10 name UIKit API only; each says what the book gives for SwiftUI. [@a11y-swiftui pp.330-332]
- If that SwiftUI control is drawn, such as a `Canvas` chart → in step 1, build the stand-in from a `ForEach` over the chart's data, one element per data point. [@a11y-swiftui p.332]
- If the control is UIKit, or a SwiftUI view you don't stand in → skip step 1 and start at step 2. SwiftUI then puts the modifiers of steps 2 to 5 on the view itself; the book's SwiftUI play icon sets its element, label and hint this way. [@a11y-basics pp.31-32]
- If part of a UIKit control is drawn and has no view of its own → step 2 adds a `UIAccessibilityElement` for that part. [@a11y-basics pp.27-28]
- If the control is a group of stock views that should be read as one → step 2 groups them into one element instead of exposing each; see [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md). [@a11y-basics pp.24-27]

## Steps

1. **Stand in a stock control (SwiftUI).** Put the stock control the view imitates inside `accessibilityRepresentation`: accessibility sees the stand-in, and the view looks the same. The stand-in is hidden and non-interactive, so keep the view's own tap handling. [@a11y-swiftui pp.330-332] See [accessibilityRepresentation](accessibilityrepresentation.md).
2. **Make it an element.** UIKit image views are not elements by default: set `isAccessibilityElement = true` [@a11y-basics pp.29-30]. A drawn part with no view of its own, or several views that carry one piece of information, become a `UIAccessibilityElement` [@a11y-basics pp.25-28]. The book's SwiftUI image opts in with `.accessibility(hidden: false)` [@a11y-basics p.31]. See [Accessibility elements](accessibility-elements.md) and [Labels, hints and values](accessibility-labels-hints-values.md).
3. **Name it, and give its value.** The label says what it is; the value gives its current state, such as a slider's level. Localize both, and keep the value in sync with the UI. [@a11y-basics p.24; @a11y-basics pp.32-33] UIKit sets `accessibilityLabel` and `accessibilityValue` [@a11y-basics pp.31-32]; SwiftUI uses `.accessibility(label:)` and `.accessibility(value:)` [@a11y-basics p.32]. See [Labels, hints and values](accessibility-labels-hints-values.md).
4. **Give it the trait of the control it imitates.** A view that can be tapped gets the button trait, as the book's tappable label does. UIKit sets `accessibilityTraits` to include `.button`; SwiftUI adds `.isButton` with `.accessibility(addTraits:)` and drops implicit traits that no longer fit, such as `.isStaticText`, with `.accessibilityRemoveTraits`. [@a11y-voiceover p.40] See [Accessibility traits](accessibility-traits.md).
5. **Add a hint if the result isn't obvious.** One short sentence on what happens when it is used. [@a11y-basics pp.30-31] UIKit sets `accessibilityHint`; SwiftUI uses `.accessibility(hint:)`. [@a11y-basics p.31] See [Labels, hints and values](accessibility-labels-hints-values.md).
6. **Make a gesture-driven control activate (UIKit).** If the control works by a pan or a full slide → override `accessibilityActivate()` and call the method the gesture calls; VoiceOver runs it on a double tap. [@a11y-voiceover pp.48-49] a11y-actions p.85 says a two-finger tap instead; both versions are on [UIAccessibilityAction](uiaccessibilityaction.md#gotchas). [@a11y-actions p.85] The cited pages show no SwiftUI code for this; SwiftUI's action modifiers are on [Custom accessibility actions](custom-accessibility-actions.md). See [Gesture-driven controls and navigation](accessible-gesture-controls.md) and [UIAccessibilityAction](uiaccessibilityaction.md).
7. **Make it step, scroll or dismiss (UIKit).** If users change its value → `accessibilityIncrement()` and `accessibilityDecrement()`; if it scrolls → `accessibilityScroll`; if it closes like a modal → `accessibilityPerformEscape()`. [@a11y-actions pp.77-78] **Not in the book:** a sample for increment and decrement, and what else an element needs before VoiceOver offers them; see [UIAccessibilityAction](uiaccessibilityaction.md). [@a11y-actions pp.77-78] The cited pages show no SwiftUI code for this; SwiftUI's action modifiers are on [Custom accessibility actions](custom-accessibility-actions.md).
8. **Give Voice Control names users would say.** If an icon has several plausible names (settings, cog, gear) or the label is too long to say → set input labels. Any of them works, and the first one is shown on screen. [@a11y-voice-control pp.105-106] UIKit sets `accessibilityUserInputLabels` [@a11y-voice-control pp.104-105]; SwiftUI uses `accessibilityInputLabels` [@a11y-voice-control p.106]. See [Accessibility input labels](accessibility-input-labels.md).
9. **Tell the accessibility engine it is interactive (UIKit).** If a view that isn't a control responds to touch, such as a label with a gesture recognizer → set `accessibilityRespondsToUserInteraction = true`, which can help the accessibility engine know it is interactive; making it an element with the button trait has a similar outcome. [@a11y-switch-control pp.94-95] The book sets this out in its Switch Control chapter but does not say what Switch Control does with it. The cited pages show no SwiftUI code for this. See [Switch Control](switch-control.md).
10. **Match the focus outline to the shape (UIKit).** Optional. Return a `UIBezierPath` in screen coordinates from `accessibilityPath`; set it to `nil` to get the default frame back. The book says this API is not exposed to SwiftUI as of iOS 15. [@a11y-scenarios pp.303-306] See [accessibilityPath](accessibilitypath.md).

## Done when

- VoiceOver stops on the control once and speaks its label and value. [@a11y-basics pp.28-32] Its traits reflect the role of the control it imitates. [@a11y-voiceover p.40]
- A double tap with VoiceOver does what the gesture does. [@a11y-voiceover pp.48-49]
- Voice Control's item names overlay shows a short name you could say out loud. [@a11y-voice-control pp.104-106]
- A non-control view that responds to touch sets `accessibilityRespondsToUserInteraction`, or is an element with the button trait. [@a11y-switch-control pp.94-95]
- The [Accessibility audit checklist](accessibility-audit-checklist.md) passes for the screen.

## Since the book

- **iOS 27.3 (beta):** Steps 2 to 5 name SwiftUI modifiers that Apple's documentation marks deprecated (iOS 27.3, in beta on the check date): use `accessibilityHidden(_:)`, `accessibilityLabel(_:)`, `accessibilityValue(_:)`, `accessibilityAddTraits(_:)` and `accessibilityHint(_:)` in place of `accessibility(hidden:)`, `accessibility(label:)`, `accessibility(value:)`, `accessibility(addTraits:)` and `accessibility(hint:)`. See [Labels, hints and values](accessibility-labels-hints-values.md) and [Accessibility traits](accessibility-traits.md). ([Apple: accessibility(hidden:)](https://developer.apple.com/documentation/swiftui/view/accessibility(hidden:)), [Apple: accessibility(label:)](https://developer.apple.com/documentation/swiftui/view/accessibility(label:)), [Apple: accessibility(value:)](https://developer.apple.com/documentation/swiftui/view/accessibility(value:)), [Apple: accessibility(addTraits:)](https://developer.apple.com/documentation/swiftui/view/accessibility(addtraits:)), [Apple: accessibility(hint:)](https://developer.apple.com/documentation/swiftui/view/accessibility(hint:)), checked 2026-12-01)
- **Book gap:** Step 1: Apple names a first choice before the stand-in: a custom style, such as a custom `ToggleStyle`, inherits its control's accessibility automatically. Use `accessibilityRepresentation(representation:)` when the view can't use its parent's accessibility elements. See [accessibilityRepresentation](accessibilityrepresentation.md). ([Apple: accessibilityRepresentation(representation:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrepresentation(representation:)), checked 2026-12-01)
- **Book gap:** Step 6 in SwiftUI: `accessibilityAction(_:_:)`, whose kind defaults to `default`, adds the action assistive technologies such as VoiceOver invoke on the view. Apple's example for a custom slider stands a `Slider` bound to the same value in with `accessibilityRepresentation(representation:)`. See [Gesture-driven controls and navigation](accessible-gesture-controls.md). ([Apple: accessibilityAction(_:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityaction(_:_:)), [Apple: accessibilityRepresentation(representation:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrepresentation(representation:)), checked 2026-12-01)
- **Book gap:** Step 6's two gestures: Apple's reference says the system calls `accessibilityActivate()` when a VoiceOver user double taps the selected element; its VoiceOver guide uses a two-finger tap to stop and resume speaking. See [UIAccessibilityAction](uiaccessibilityaction.md). ([Apple: accessibilityActivate()](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityactivate()), [Apple: Supporting VoiceOver in your app](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app), checked 2026-12-01)
- **Book gap:** Step 7: an element with the UIKit `adjustable` trait, such as a slider or picker view, must implement both `accessibilityIncrement()` and `accessibilityDecrement()`. SwiftUI's counterpart is `accessibilityAdjustableAction(_:)`, whose handler gets an increment or decrement direction. See [Accessibility traits](accessibility-traits.md). ([Apple: adjustable](https://developer.apple.com/documentation/uikit/uiaccessibilitytraits/adjustable), [Apple: accessibilityAdjustableAction(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityadjustableaction(_:)), checked 2026-12-01)
- **Book gap:** Step 9 in SwiftUI: the `accessibilityRespondsToUserInteraction(_:)` modifier (iOS 15). Without it, the value is inferred from the element's traits, its accessibility actions and gestures on it or its containers; Switch Control, Voice Control and Full Keyboard Access use it. See [Switch Control](switch-control.md). ([Apple: accessibilityRespondsToUserInteraction(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrespondstouserinteraction(_:)), checked 2026-12-01)
- **iOS 17:** Step 10 has a SwiftUI route now: `contentShape(_:_:eoFill:)` with the `accessibility` kind makes the element's accessibility frame and path, and so VoiceOver's focus ring, match the shape without changing hit-testing. Apple says this is only needed when the hit-test shape differs significantly from the visual shape. See [accessibilityPath](accessibilitypath.md). ([Apple: ContentShapeKinds.accessibility](https://developer.apple.com/documentation/swiftui/contentshapekinds/accessibility), [Apple: contentShape(_:_:eoFill:)](https://developer.apple.com/documentation/swiftui/view/contentshape(_:_:eofill:)), checked 2026-12-01)

## Related

- [accessibilityRepresentation](accessibilityrepresentation.md): borrowing a stock control's accessibility in SwiftUI
- [Accessibility elements](accessibility-elements.md): exposing views and drawn content
- [Labels, hints and values](accessibility-labels-hints-values.md): what to say about the control
- [Accessibility traits](accessibility-traits.md): what kind of control it is
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): controls that only work by a drag or slide
- [UIAccessibilityAction](uiaccessibilityaction.md): activate, increment, decrement, scroll, escape, and what the book leaves out
- [Custom accessibility actions](custom-accessibility-actions.md): named actions, and SwiftUI's action modifiers
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): reading a group of views as one element
- [Accessibility input labels](accessibility-input-labels.md): names for Voice Control
- [Switch Control](switch-control.md): ordering, interactivity and actions for switch users
- [accessibilityPath](accessibilitypath.md): a focus outline that follows the shape
- [Accessibility audit checklist](accessibility-audit-checklist.md): reviewing the finished screen
- [Make a list cell accessible](make-a-list-cell-accessible.md): the steps for an accessible list cell
