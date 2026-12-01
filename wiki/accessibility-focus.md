---
type: topic
title: Accessibility focus
summary: "Focus is the element an assistive technology rests on, which is not the same as selected. Observe it, move it from code, and check which technology holds it."
aliases: [UIAccessibilityFocus, accessibilityElementDidBecomeFocused, accessibilityElementDidLoseFocus, accessibilityElementIsFocused, AssistiveTechnologyIdentifier, accessibilityAssistiveTechnologyFocusedIdentifiers, UIAccessibility.focusedElement, VoiceOver focus]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-focus pp.126-128, a11y-focus pp.130-133]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility focus

Accessibility focus is the element that VoiceOver, Voice Control or another assistive technology currently rests on. It answers "Where am I?" for users who can't scan the screen by eye [@a11y-focus p.126]. Focus lets them inspect an element without activating it, which is how they scan an interface [@a11y-focus p.126].

## Rules

- Don't treat focus as selection or activation. A focused element is one the user can activate or select next. [@a11y-focus p.126]
- In UIKit, override the methods of `UIAccessibilityFocus` to react when focus changes. [@a11y-focus p.127]
- In SwiftUI, bind an `AccessibilityFocusState` property with the `accessibilityFocused(_:equals:)` modifier; see [AccessibilityFocusState](accessibilityfocusstate.md). [@a11y-focus p.128]
- Leave the routine moves to iOS, which focuses elements on its own. Your part is to save steps for users who need extra ones to activate things. [@a11y-focus p.130]
- If a low-cost action would help on every focus → run it automatically; see [Running actions when an element gains focus](actions-on-accessibility-focus.md). [@a11y-focus pp.130-131]
- The code for VoiceOver and switch users is usually the same. If you need to tell them apart during focus changes → ask which technology holds focus with `accessibilityAssistiveTechnologyFocusedIdentifiers()`. [@a11y-focus p.132]
- If you need the element that has focus → call `UIAccessibility.focusedElement(using:)` with an `AssistiveTechnologyIdentifier` for one technology, or `nil` for the latest focus from either. [@a11y-focus p.133]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| React to focus | override `accessibilityElementDidBecomeFocused()`, `accessibilityElementDidLoseFocus()`, `accessibilityElementIsFocused() -> Bool` | an `@AccessibilityFocusState` property bound with `.accessibilityFocused` | [@a11y-focus pp.127-128] |
| Move focus from code | not shown | assign a value to the focus state | [@a11y-focus p.130] |
| Which technology holds focus | `accessibilityAssistiveTechnologyFocusedIdentifiers()` | not shown | [@a11y-focus p.132] |
| The focused element | `UIAccessibility.focusedElement(using:)` | not shown | [@a11y-focus p.133] |

Moving VoiceOver focus in UIKit: see [Screen and layout change notifications](screen-change-notifications.md). Scoping a SwiftUI focus state to one technology: see [AccessibilityFocusState](accessibilityfocusstate.md#symbols).

- `AssistiveTechnologyIdentifier` has two values: `.notificationSwitchControl` and `.notificationVoiceOver`. [@a11y-focus p.132]
- The identifier method belongs to the `UIAccessibilityFocus` informal protocol, so any accessibility element can call it; the book calls it from the view controller on screen. It returns `nil` when no assistive technology is active. [@a11y-focus p.132]
- `focusedElement(using:)` returns the element focused now, or the one focused most recently. [@a11y-focus p.133]

## Implementation

The SwiftUI samples are on [AccessibilityFocusState](accessibilityfocusstate.md#example).

### UIKit

A `UIView` subclass writes its focus state into a label [@a11y-focus p.131]; [full listing](../raw/chapters/a11y-focus.md#p131).

```swift
// Adapted from [@a11y-focus p.131]
override func accessibilityElementDidLoseFocus() {
    focusLabel.text = "I lost\nfocus."
}

override func accessibilityElementDidBecomeFocused() {
    focusLabel.text = "I've become\nfocused."
}

override func accessibilityElementIsFocused() -> Bool {
    focusLabel.text = "I am\nfocused."
    return true
}
```

A view controller asks which technology is active (in `viewDidLoad()`) and which element VoiceOver focuses (in `viewDidAppear(_:)`) [@a11y-focus pp.132-133]; [full listing](../raw/chapters/a11y-focus.md#p132).

```swift
// Adapted from [@a11y-focus pp.132-133]
// …
let identifier: String = accessibilityAssistiveTechnologyFocusedIdentifiers()?.first.debugDescription ?? "Identifier Unavailable"
// …
let currentVoiceOverFocus = UIAccessibility.focusedElement(using: .notificationVoiceOver)
print("Current focus is on: \(String(describing: currentVoiceOverFocus))")
```

## Pitfalls

- p.127 lists `accessibilityElementIsFocused()` with the two callbacks as a way to respond to focus changes, but it returns a `Bool`, and the p.131 sample sets the label inside it and returns `true`. [@a11y-focus p.127; @a11y-focus p.131]
- **Not in the book:** when the system calls `accessibilityElementIsFocused()`, and what the value it returns changes. [@a11y-focus p.127; @a11y-focus p.131]
- **Not in the book:** the p.132 sample only turns the first identifier into a debug string. A comparison with `.notificationSwitchControl` or `.notificationVoiceOver` is not printed. [@a11y-focus p.132]
- `focusedElement(using:)` can return an element that had focus earlier, not one that has it now. [@a11y-focus p.133]

## How to test

- Put a view like the p.131 sample on screen, run it on a device and move focus onto it and away: its label shows which callback ran last. [@a11y-focus p.131]
- Print the result of `UIAccessibility.focusedElement(using:)`. The book's output names a `UILabel` with its frame and text. [@a11y-focus p.133]

## Since the book

- **Book gap:** Apple describes `accessibilityElementIsFocused()` as returning whether an assistive technology is virtually focused on the element; the methods sent after focus arrives and after it leaves are `accessibilityElementDidBecomeFocused()` and `accessibilityElementDidLoseFocus()`. Apple does not say when the system calls `accessibilityElementIsFocused()`. ([Apple: accessibilityElementIsFocused()](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityelementisfocused()), [Apple: UIAccessibilityFocus](https://developer.apple.com/documentation/objectivec/uiaccessibilityfocus), checked 2026-12-01)
- **Book gap:** `accessibilityAssistiveTechnologyFocusedIdentifiers()` returns an optional set of `UIAccessibility.AssistiveTechnologyIdentifier` values, so test the set for `notificationVoiceOver` or `notificationSwitchControl` instead of reading its first element. ([Apple: accessibilityAssistiveTechnologyFocusedIdentifiers()](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityassistivetechnologyfocusedidentifiers()), [Apple: UIAccessibility.AssistiveTechnologyIdentifier](https://developer.apple.com/documentation/uikit/uiaccessibility/assistivetechnologyidentifier), checked 2026-12-01)

## Related

- [AccessibilityFocusState](accessibilityfocusstate.md): reading and moving focus in SwiftUI, and limiting it to one technology
- [Running actions when an element gains focus](actions-on-accessibility-focus.md): which actions to run on focus, with a UIKit sample
- [Screen and layout change notifications](screen-change-notifications.md): moving VoiceOver focus after the screen changes
- [Keyboard focus and selection](keyboard-focus-navigation.md): the focus a hardware keyboard moves on iPad
- [Switch Control](switch-control.md): the switch users this focus also serves
- [accessibilityPath](accessibilitypath.md): giving the VoiceOver focus frame the element's real shape
