---
type: topic
title: VoiceOver gestures
summary: "The gestures you need to test with VoiceOver: select, activate, move between elements, scroll, escape, Magic Tap and the rotor twist."
aliases: [VoiceOver gesture list, double tap to activate, swipe to next element, VoiceOver cheat sheet]
domains: [accessibility]
frameworks: []
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.36-37, a11y-voiceover p.46, a11y-voiceover p.48, a11y-rotor pp.50-52, a11y-actions p.78, a11y-actions pp.81-82, a11y-actions pp.85-87, a11y-navigation pp.177-178, a11y-navigation pp.180-184]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# VoiceOver gestures

VoiceOver users work the device with gestures and taps instead of looking at it. Knowing the gestures yourself makes testing faster and shows how people actually use VoiceOver [@a11y-voiceover p.36]. Several gestures call into your app: activate, escape, the three-finger scroll and Magic Tap each map to an override the app may have to implement [@a11y-voiceover p.46; @a11y-voiceover p.48; @a11y-actions p.78]. The book describes the activate and Magic Tap gestures in two ways each; see Pitfalls.

## Rules

- Learn the gestures before you test a screen with VoiceOver. [@a11y-voiceover p.36]
- If a control works only by a drag or slide → VoiceOver's activate gesture has to do the same thing: override `accessibilityActivate()`. See [Gesture-driven controls and navigation](accessible-gesture-controls.md). [@a11y-voiceover p.48]
- If the app presents a popup, sheet or custom modal → the escape gesture must close it. See [Dismissing modals with VoiceOver](accessible-modal-dismissal.md). [@a11y-voiceover p.36; @a11y-navigation pp.177-178]
- If a custom view scrolls or pages its content → you may need to implement the three-finger swipe yourself with `accessibilityScroll(_:)`. Table and collection views handle it already. See [Accessibility scrolling and page turns](accessibility-scrolling.md). [@a11y-navigation pp.180-181]
- If the screen has one action that matters most (the Phone app answers or ends a call) → let Magic Tap run it through `accessibilityPerformMagicTap()`. See [Magic Tap](magic-tap.md). [@a11y-actions p.78]
- If users should jump between headings or another category with the rotor → set the right traits, or add a custom rotor. See [The VoiceOver rotor](voiceover-rotor.md). [@a11y-rotor p.52]

## How it works

The book's gesture list, by the number of fingers [@a11y-voiceover pp.36-37]:

| Fingers | Gesture | What VoiceOver does |
|---|---|---|
| One | Tap | Selects the element |
| One | Double tap | Activates the element: runs its target action or `UIAction` |
| One | Swipe right / left | Moves to the next / previous element |
| One | Slide up from the bottom edge, to the first / second vibration | Home Screen / App Switcher |
| One | Slide down from the top edge, to the first / second vibration | Control Center / Notification Center |
| Two | Tap | Pauses or resumes speech |
| Two | Double tap | Starts or stops the current action |
| Two | Double tap and hold | Edits an item's label |
| Two | Rotate | Opens the rotor |
| Two | Triple tap | Opens the Item Chooser, for faster navigation |
| Two | Scrub in a Z shape ("escape") | Goes back to the previous screen or dismisses a modal |
| Two | Swipe up | Reads the whole screen from the top |
| Two | Swipe down | Reads the whole screen "from the bottom" (see Pitfalls) |
| Three | Tap | Speaks extra information, such as the position or whether text is selected |
| Three | Double tap | Mutes or unmutes VoiceOver |
| Three | Triple tap | Turns [Screen Curtain](screen-curtain.md) on or off |
| Three | Swipe up / down | Scrolls down / up one page |
| Three | Swipe right / left | Scrolls left / right one page |
| Four | Tap near the top / bottom of the screen | Selects the first / last element |

The gestures that reach your code:

| Gesture | What the app implements | Page | See |
|---|---|---|---|
| Activate (double tap; a11y-actions p.85 says two-finger tap) | `accessibilityActivate()` | [@a11y-voiceover p.48; @a11y-actions p.85] | [Gesture-driven controls](accessible-gesture-controls.md) |
| Escape, the two-finger Z | `accessibilityPerformEscape()` | [@a11y-voiceover p.46; @a11y-actions p.78; @a11y-navigation p.177] | [Dismissing modals](accessible-modal-dismissal.md) |
| Three-finger swipe | `accessibilityScroll(_:)` | [@a11y-actions p.78; @a11y-navigation pp.180-181] | [Accessibility scrolling](accessibility-scrolling.md) |
| Magic Tap (two fingers; see Pitfalls) | `accessibilityPerformMagicTap()` | [@a11y-actions p.78; @a11y-actions p.87] | [Magic Tap](magic-tap.md) |
| Rotor, the two-finger twist | Traits and custom rotors | [@a11y-rotor p.52] | [The VoiceOver rotor](voiceover-rotor.md) |

- The rotor is a dial for moving by category, such as headings. Its options change with the context: speaking rate, misspelled words, input methods and more. [@a11y-rotor pp.50-52]
- VoiceOver users are used to the escape gesture for going back or closing things. It dismisses views presented modally or pushed in a hierarchy. [@a11y-navigation pp.177-178]
- Magic Tap runs the action that matters most in the current context; not every screen needs one. [@a11y-actions p.78] It works anywhere on the screen and stands for the whole view, not for one element. [@a11y-actions p.87]
- After a three-finger swipe in Settings, VoiceOver names the focused row and the total ("Row 34 of 122"). [@a11y-navigation p.180]
- When VoiceOver has read a whole view through, a view with the page-turn trait gets `accessibilityScroll(_:)` called so reading goes on with the next page. [@a11y-navigation pp.183-184]

## Pitfalls

- The book gives two activate gestures, a double tap on the element and a two-finger tap; both, with pages, are on [UIAccessibilityAction](uiaccessibilityaction.md#gotchas). [@a11y-voiceover p.36; @a11y-actions p.85]
- The Magic Tap gesture is printed two ways as well, a two-finger double tap and a two-finger tap; both are on [Magic Tap](magic-tap.md#pitfalls). [@a11y-actions pp.81-82; @a11y-actions p.87; @a11y-voiceover p.36]
- The list says a two-finger swipe down reads the screen "from the bottom" (p.37). The Navigation chapter has you swipe down with two fingers to hear a view read through to its end, after which the page turns (a11y-navigation pp.183-184). The book does not reconcile the two; not checked on a device. [@a11y-voiceover p.37; @a11y-navigation pp.183-184]
- The book names the escape gesture three ways: a two-finger scrub, a Z motion and the two-finger Z gesture. [@a11y-voiceover p.36; @a11y-navigation p.177]

## How to test

1. Turn VoiceOver on, open Settings, open an option that pushes a new screen, and do the escape gesture: VoiceOver goes back one level. [@a11y-navigation pp.177-178]
2. In Settings, swipe up or down with three fingers: the list scrolls and VoiceOver reads the row position. [@a11y-navigation p.180]
3. Do the same in your own app, then turn the display off with a three-finger triple tap and repeat a task. [@a11y-voiceover p.37] See [Screen Curtain](screen-curtain.md).

## Since the book

- **Book gap:** Apple's VoiceOver gesture guide settles the two-finger swipe down: it speaks the whole screen from the selected item, while a two-finger swipe up speaks it from the top. ([Apple: Use VoiceOver gestures on iPhone](https://support.apple.com/guide/iphone/use-voiceover-gestures-iph3e2e2281/ios), checked 2026-12-01)
- **Book gap:** Apple's VoiceOver testing guide settles the activate gesture as a one-finger double tap, on which the system calls `accessibilityActivate()`; a two-finger tap stops and resumes speaking. Its five key gestures for testing are swipe left or right, one-finger double tap, two-finger tap, two-finger swipe up to read everything, and three-finger triple tap for Screen Curtain. ([Apple: Supporting VoiceOver in your app](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app), [Apple: accessibilityActivate()](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityactivate()), checked 2026-12-01)

## Related

- [VoiceOver](voiceover.md): what the screen reader does with the elements you supply
- [Screen Curtain](screen-curtain.md): testing with the display off
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): making the escape gesture close your popups and sheets
- [Accessibility scrolling and page turns](accessibility-scrolling.md): making three-finger swipes and read-all page a custom view
- [Magic Tap](magic-tap.md): choosing and implementing the screen's main action
- [The VoiceOver rotor](voiceover-rotor.md): system and custom rotors
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): controls that only work by a drag or slide
- [UIAccessibilityAction](uiaccessibilityaction.md): the overrides behind activate, escape, scroll and Magic Tap
- Playbooks that use this page: [Test a screen with assistive technologies](test-accessibility.md)
