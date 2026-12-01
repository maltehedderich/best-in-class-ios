---
type: topic
title: Gesture-driven controls and navigation
summary: "A view or flow that relies only on a drag, slide or custom gesture almost always needs an accessible route: accessibilityActivate, Magic Tap or a visible control that does the same."
aliases: [gesture-only control, slide to confirm, audit gesture recognizers, custom gesture navigation, missing accessibilityActivate]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.47-49, a11y-actions pp.84-85, a11y-navigation pp.189-191]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Gesture-driven controls and navigation

Some controls finish a task with a gesture, in the way the first iPhone's slide to unlock did, and some apps move between screens with custom gestures. VoiceOver users may not be able to perform those gestures, so each one needs an accessible route to the same result [@a11y-voiceover p.48; @a11y-navigation p.189].

## Rules

- Audit your gesture recognizers. A view or flow that relies only on a gesture almost certainly needs work for assistive technologies. [@a11y-actions pp.84-85]
- If a control completes its task through a gesture → override `accessibilityActivate()` and run the same logic, so activating the element does what the full gesture does. [@a11y-voiceover pp.48-49; @a11y-actions p.85]
- Keep one copy of that logic: the override and the gesture handler call the same method. [@a11y-voiceover p.49; @a11y-actions p.85]
- If the action is critical to the screen as a whole rather than to the element → `accessibilityPerformMagicTap()` may be the better choice. [@a11y-actions p.85]
- If a gesture is the only way to navigate → while VoiceOver is active, add a control for the same move, such as a button that presents or dismisses the current view. [@a11y-navigation p.189]
- Support the escape gesture for custom alerts, modal views and any screen without an obvious way out. See [Dismissing modals with VoiceOver](accessible-modal-dismissal.md). [@a11y-navigation p.189]
- If the navigation leans heavily on visual cues or grouping (a cover flow whose side cards suggest a swipe) → consider more verbose labels or hints that tell VoiceOver users how to move around. [@a11y-navigation p.190]
- Never make navigation exclusively gesture based. Assume a VoiceOver user will use the app. [@a11y-navigation p.190]
- Keep navigation predictable and dependable; it is usually not the place to experiment. [@a11y-navigation p.191]

## How it works

Gestures can give power users a fast route, but most people skip past them or never learn they exist [@a11y-navigation p.190]. Each gesture-only feature needs one of these routes:

| Gesture-only feature | Accessible route | Page |
|---|---|---|
| A control finished by a pan or a full slide | `accessibilityActivate()` calls the gesture's logic | [@a11y-voiceover pp.48-49; @a11y-actions p.85] |
| An action that matters to the whole screen | `accessibilityPerformMagicTap()` | [@a11y-actions p.85] |
| Functions of subviews hidden by flattening a cell | Custom actions, `accessibilityActivate` or another accessibility API | [@a11y-actions p.84] |
| Navigation only by gesture | A button for the same move while VoiceOver runs | [@a11y-navigation p.189] |
| A popup or modal with no visible exit | The escape gesture | [@a11y-navigation p.189] |
| A layout that implies swiping, such as a cover flow | Consider more verbose labels or hints | [@a11y-navigation p.190] |

## Implementation

The cited pages show no SwiftUI code for gesture-driven controls.

### UIKit

In an audit, look for a recognizer that is the only way to use a view, such as the slide control's pan gesture [@a11y-actions p.85]:

```swift
let slideGesture = UIPanGestureRecognizer(target: self, action: #selector(updateSlide(_:)))
sliderView.addGestureRecognizer(slideGesture)
```

The fix overrides `accessibilityActivate()` in the control, calls `fullSlidePerformed()` (the method the pan handler calls once the slide reaches the end) and returns `true` [@a11y-voiceover p.49; @a11y-actions p.85]. The full `SlideControl` is on [UIAccessibilityAction](uiaccessibilityaction.md#example).

## Pitfalls

- A VoiceOver user may not be able to complete a slide or a similar gesture at all; without the override, the task stays out of reach. [@a11y-voiceover p.48]
- The book names two activate gestures: a double tap on the element (a11y-voiceover p.48) and a two-finger tap (a11y-actions p.85). See [UIAccessibilityAction](uiaccessibilityaction.md#gotchas). [@a11y-voiceover p.48; @a11y-actions p.85]
- Flattening a cell hides its subviews' functions on purpose; see [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md#pitfalls). [@a11y-actions p.84]
- **Not in the book:** the cited pages show the activate override in UIKit only and give no SwiftUI route for a drag or slide control. SwiftUI's action modifiers are on [Custom accessibility actions](custom-accessibility-actions.md). [@a11y-voiceover pp.48-49]
- **Not in the book:** p.189 says to add a navigation button while VoiceOver is active, but shows no code for it. Checking whether VoiceOver runs is on [Detecting assistive technologies](assistive-technology-status.md). [@a11y-navigation p.189]

## How to test

- With VoiceOver on, focus the control and activate it: the result of the full gesture should appear; in the book's sample, the label reads "Done". [@a11y-voiceover pp.48-49]
- With [Screen Curtain](screen-curtain.md) on, try to reach every feature from a cold start. A feature you can't reach may be one VoiceOver users don't know exists. [@a11y-navigation p.189]

## Related

- [UIAccessibilityAction](uiaccessibilityaction.md): the `SlideControl` example and the other system action overrides
- [Custom accessibility actions](custom-accessibility-actions.md): named actions, and SwiftUI's action modifiers
- [Gesture design](gesture-design.md): which gestures to use in the first place
- [Make a custom control accessible](make-a-custom-control-accessible.md): the full procedure for a control you built yourself
- [Magic Tap](magic-tap.md): when the screen's main action fits better than activate
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the escape gesture for popups and sheets
- [Accessible navigation](accessible-navigation.md): reachability and a way back for every screen
- [Labels, hints and values](accessibility-labels-hints-values.md): writing the fuller labels and hints
- [Detecting assistive technologies](assistive-technology-status.md): knowing when VoiceOver is running
- [VoiceOver gestures](voiceover-gestures.md): what VoiceOver users can do instead of your gesture
- [Supporting Zoom](zoom-support.md): making custom gestures and content work with Zoom
- Checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md)
