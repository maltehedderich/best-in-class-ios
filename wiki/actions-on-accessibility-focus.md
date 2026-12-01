---
type: topic
title: Running actions when an element gains focus
summary: "Run a low-cost action, such as showing a detail overlay, when an element gains accessibility focus, so switch users need fewer steps."
aliases: [automatic actions on focus, low-cost action on focus, show detail on focus]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-switch-control pp.96-98, a11y-focus pp.130-131]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Running actions when an element gains focus

Users of assistive technologies often need extra steps to activate an element. When an action is cheap and wanted nearly every time, such as revealing the caption of a photo, the app can run it the moment the element gains accessibility focus and undo it when focus moves on [@a11y-switch-control pp.96-97; @a11y-focus p.130]. iOS moves focus by itself; speeding up these users is the part left to you [@a11y-focus p.130].

## Rules

- Before you automate an action, check that it is low cost: it deletes nothing and doesn't open a new screen. [@a11y-switch-control p.98; @a11y-focus p.131]
- Then ask whether it would help or annoy if it ran on every focus. Only if it helps → run it on focus. [@a11y-switch-control p.98; @a11y-focus p.131]
- Look for candidates in every new interface or design: actions most users take anyway and that change little, such as tapping an image to see more. [@a11y-switch-control pp.96-97]
- Undo the action when focus leaves. The book's sample shows the details on focus and hides them again on loss of focus. [@a11y-switch-control p.97]
- The more such elements users scan, the more it pays: over ten or even hundreds of images, the book says one saved action each could save hours. [@a11y-switch-control p.97]

## How it works

- In UIKit, override `accessibilityElementDidBecomeFocused()` to run the action and `accessibilityElementDidLoseFocus()` to undo it. [@a11y-switch-control p.97]
- In the book's sample, one helper serves both the tap and the focus: a tap toggles the details, focus forces them shown and losing focus forces them hidden. [@a11y-switch-control p.97]
- The third focus method, and telling VoiceOver from Switch Control, are on [Accessibility focus](accessibility-focus.md).

## Implementation

The cited pages show no SwiftUI code for an action on focus; SwiftUI's focus state is on [AccessibilityFocusState](accessibilityfocusstate.md).

### UIKit

A photo screen shows its details (`dimView`) when the image gains focus and hides them when it loses focus [@a11y-switch-control pp.96-97]; [full listing](../raw/chapters/a11y-switch-control.md#p97).

```swift
// Adapted from [@a11y-switch-control p.97]
@objc private func toggleDetailsTapHandler() {
    revealDetails()
}

private func revealDetails(forceHidden:Bool? = nil) {
    if let forcedValue = forceHidden {
        dimView.isHidden = forcedValue
    } else {
        dimView.isHidden.toggle()
    }
}

override func accessibilityElementDidBecomeFocused() {
    revealDetails(forceHidden:false)
}
override func accessibilityElementDidLoseFocus() {
    revealDetails(forceHidden:true)
}
```

## Pitfalls

- **Not in the book:** which class holds the overrides. The listing comes from a view controller file (`SwitchControlFig2ViewController.swift`) while the element that gains focus is the image; the code that ties them together, and `dimView` itself, are not printed. [@a11y-switch-control pp.96-97]
- The focus chapter puts the same overrides on a `UIView` subclass that updates its own label. [@a11y-focus p.131]

## How to test

To see when UIKit calls these methods, the book suggests running its focus sample on a device: a view writes the callback it received into a label as focus arrives and leaves [@a11y-focus p.131]. See [Accessibility focus](accessibility-focus.md#how-to-test).

## Related

- [Accessibility focus](accessibility-focus.md): the three focus methods, and telling VoiceOver and Switch Control apart
- [Switch Control](switch-control.md): the users who gain most from fewer steps
- [AccessibilityFocusState](accessibilityfocusstate.md): reading focus in SwiftUI
