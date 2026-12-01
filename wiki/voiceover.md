---
type: topic
title: VoiceOver
summary: "VoiceOver moves a cursor over accessibility elements and speaks them. The app has to supply accurate elements, keep every screen navigable and avoid flooding the user."
aliases: [screen reader, Voice Over, VO, information overload]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.34-39, a11y-voiceover pp.45-50]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# VoiceOver

VoiceOver is the iOS screen reader: people navigate the device and its apps with gestures and taps, without needing to see the screen. Blind users depend on it, and so do others, for example people who get motion sick. The app's part is to supply information and to stay navigable [@a11y-voiceover p.34]. Accessibility work usually starts here [@a11y-voiceover p.50].

## Rules

- VoiceOver is usually the first stop of an accessibility pass. [@a11y-voiceover p.34; @a11y-voiceover p.50]
- Get the label, value and hint right first ([Labels, hints and values](accessibility-labels-hints-values.md)). [@a11y-voiceover p.50]
- Then look for navigation problems, and for screens so dense that VoiceOver use becomes tedious. [@a11y-voiceover p.50]
- Give every element enough context that users know what activating it will do; VoiceOver users should not meet surprises. [@a11y-voiceover p.35]
- Information overload: if a container holds three or four elements → consider reporting the container as the only element. Swiping through several labels slows the task down. [@a11y-voiceover p.47]
- If users may want the detail you merged away → offer it through the `AXCustomContentProvider` protocol ([Customized accessibility content](accessibility-custom-content.md)). [@a11y-voiceover p.47]
- If a plain `UIView` is presented like a modal → set its `accessibilityViewIsModal` to true, so VoiceOver ignores the elements underneath. [@a11y-voiceover p.47]
- If a task is done with a gesture (a slide-to-unlock style control) → override `accessibilityActivate()` so a double tap runs the same logic. The chapter shows UIKit only: the example is on [UIAccessibilityAction](uiaccessibilityaction.md#example), and SwiftUI's action modifiers are on [Custom accessibility actions](custom-accessibility-actions.md). [@a11y-voiceover pp.47-49]

## How it works

- When VoiceOver turns on, it scans the current view for accessibility elements: single ones such as a label, or grouped ones such as a container or a custom element. From each it reads the role and the content. [@a11y-voiceover p.35]
- A stock control supplies both: a `UIButton` titled "Hello World" gets the button trait and that title as its label. [@a11y-voiceover p.35]
- The focused element gets a black outline, the VoiceOver cursor. Users move the cursor through the interface and decide from what they hear. [@a11y-voiceover p.35]
- The outline's shape can be changed; the footnote names the API `UIAccessibilityPath`. See [accessibilityPath](accessibilitypath.md). [@a11y-voiceover p.35]
- Testing goes faster once you know the gestures yourself: select, activate, move to the next or previous element, the rotor, escape. [@a11y-voiceover p.36] They are listed on [VoiceOver gestures](voiceover-gestures.md).

Common VoiceOver problems and the page that fixes each:

| Problem | Fix | Page | See |
|---|---|---|---|
| Several labels per row or group | Flatten into one element | [@a11y-voiceover p.47] | [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md) |
| A modal or sheet that only closes with a gesture or a tap outside it | A visible close button, or `accessibilityPerformEscape` | [@a11y-voiceover pp.45-46] | [Dismissing modals with VoiceOver](accessible-modal-dismissal.md) |
| A gesture-only control | `accessibilityActivate()` | [@a11y-voiceover pp.47-49] | [UIAccessibilityAction](uiaccessibilityaction.md) |
| Part of the screen changes: a new control appears, or content changes or goes away | Post `.layoutChanged` | [@a11y-voiceover pp.37-38] | [Screen and layout change notifications](screen-change-notifications.md) |
| A new view takes over nearly the whole screen, such as another browser tab | Post `.screenChanged` | [@a11y-voiceover p.39] | [Screen and layout change notifications](screen-change-notifications.md) |

Elements read in the wrong order, or decorative elements read at all, are on [VoiceOver reading order and grouping](voiceover-reading-order.md).

## Pitfalls

- VoiceOver users may not be able to perform a control's gesture at all; the fix is on [Gesture-driven controls and navigation](accessible-gesture-controls.md). [@a11y-voiceover p.48]
- A sheet that closes only with a gesture can look obvious to a sighted user and still trap VoiceOver users; the author got such reports for one of his own apps. [@a11y-voiceover p.46]
- None of the APIs is hard; the work fails when you don't know they exist. [@a11y-voiceover p.49]

## How to test

Turn VoiceOver on and use the app with the [gestures](voiceover-gestures.md) [@a11y-voiceover pp.36-37]. Then turn the screen off with Screen Curtain, a three-finger triple tap [@a11y-voiceover p.37]; how to test with it is on [Screen Curtain](screen-curtain.md).

## Related

- [VoiceOver gestures](voiceover-gestures.md): the gestures to learn before testing
- [Labels, hints and values](accessibility-labels-hints-values.md): what VoiceOver speaks for each element
- [Accessibility traits](accessibility-traits.md): the role VoiceOver announces
- [Screen and layout change notifications](screen-change-notifications.md): telling VoiceOver that part of the screen or the whole screen changed
- [VoiceOver reading order and grouping](voiceover-reading-order.md): hiding decorative elements and fixing the order VoiceOver reads in
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): fewer swipes per row
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): escape handling and `accessibilityViewIsModal`
- [UIAccessibilityAction](uiaccessibilityaction.md): `accessibilityActivate()` and the slide control example
- [Custom accessibility actions](custom-accessibility-actions.md): actions specific to your app, and SwiftUI's action modifiers
- [accessibilityPath](accessibilitypath.md): giving the focus outline the element's shape
- [Screen Curtain](screen-curtain.md): testing with the display off
- [Customized accessibility content](accessibility-custom-content.md): extra detail on demand
- [The VoiceOver rotor](voiceover-rotor.md): jumping between categories of elements
- [Accessibility mindset](accessibility-mindset.md): why accessibility is checked for every feature and never finished
- [Detecting assistive technologies](assistive-technology-status.md): checking which assistive technology is running and observing the change
- [Textual context](textual-context.md): telling VoiceOver what kind of text it reads
