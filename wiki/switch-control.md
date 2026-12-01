---
type: topic
title: Switch Control
summary: "Good VoiceOver support carries most of Switch Control. Add confirmation for consequential actions, mark custom views as interactive and relax timeouts."
aliases: [UIAccessibility.isSwitchControlRunning, switchControlStatusDidChangeNotification, accessibilityRespondsToUserInteraction, accessibilitySwitchControlEnabled, error-tolerant interface, auto scanning, step scanning, switch hardware]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-switch-control pp.88-91, a11y-switch-control pp.94-96, a11y-switch-control pp.98-99, a11y-preferences pp.274-275, a11y-voice-control p.111]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Switch Control

Switch Control lets people with limited mobility use an iPhone or iPad through switch hardware, often mounted on a chair or wheelchair and worked by a tap, by breath or in other ways. The switch moves focus through the accessible elements, and activating the focused one opens a menu of actions for it [@a11y-switch-control pp.88-89]. An app with a strong VoiceOver implementation is most of the way there; the extra work is mostly navigation order and exposing elements to the accessibility APIs [@a11y-switch-control pp.90-91; @a11y-switch-control p.99].

## Rules

- Get VoiceOver right first. Labels, values, hints, custom actions and system actions all carry over to Switch Control. [@a11y-switch-control pp.90-91]
- If `UIAccessibility.isSwitchControlRunning` is true → make the interface more error tolerant, for example with a confirm step after the action. [@a11y-switch-control pp.89-90]
- Confirm destructive actions, and above all while Switch Control runs: a user can pick "Delete" by accident when it sits next to "Save". [@a11y-switch-control p.90]
- If the setting can change while your screen is open → observe `switchControlStatusDidChangeNotification` and read the value again. [@a11y-switch-control p.90]
- In SwiftUI, read `accessibilitySwitchControlEnabled` from the environment and strip what gets in the way, such as entrance animations. [@a11y-preferences pp.274-275]
- If the intended order inside a container is not top-to-bottom, then left-to-right → change it with `accessibilityNavigationStyle`; see [accessibilityNavigationStyle](accessibilitynavigationstyle.md). [@a11y-switch-control p.89; @a11y-switch-control p.91]
- If a view takes input the accessibility engine can't see, such as a label with a gesture recognizer → set `accessibilityRespondsToUserInteraction = true`. [@a11y-switch-control p.94]
- Or reach a similar result with an element that has the button trait: `isAccessibilityElement = true` and `accessibilityTraits = [.button]`. [@a11y-switch-control pp.94-95]
- Add custom actions early. The Switch Control menu lists them next to gestures and swipe actions, so one action serves VoiceOver and switch users; see [Custom accessibility actions](custom-accessibility-actions.md). [@a11y-switch-control p.95]
- If a task takes an accessibility user five steps where a touch user needs one swipe → shorten it; the fix is usually a few lines of code. [@a11y-switch-control pp.95-96]
- If a cheap action, such as revealing a photo's caption, would help each time an element is reached → run it on focus; see [Running actions when an element gains focus](actions-on-accessibility-focus.md). [@a11y-switch-control p.96]
- If Switch Control is on → relax timeouts, such as the time allowed to enter a two-factor code. [@a11y-switch-control p.98]
- If the screen shows sensitive information → consider a toggle to show or hide it, so switch users control whether it appears. Switch hardware is often mounted on a wheelchair, so people nearby can see the screen. [@a11y-switch-control p.98]

## How it works

The three ways to scan [@a11y-switch-control p.89]:

| Method | How focus moves | How the element is activated |
|---|---|---|
| Auto scanning | On its own after a set interval (one second per element, say), top-to-bottom, then left-to-right, through every accessible element | The user presses the switch |
| Manual scanning | The user triggers each move; needs at least two switches | not shown |
| Single switch step scanning | The user presses the switch to move to the next item | Automatically, once the user takes no action for a set interval |

- Activating the focused element opens a menu with Tap, gestures, custom actions and swipe actions; swipe actions can carry SF Symbol images. [@a11y-switch-control pp.88-89; @a11y-switch-control p.95]
- The book finds only one API made just for Switch Control, `UIAccessibilityNavigationStyle`. Most of the rest is the VoiceOver work you already do. [@a11y-switch-control p.91]

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Is Switch Control on? | `UIAccessibility.isSwitchControlRunning` | `@Environment(\.accessibilitySwitchControlEnabled)` | [@a11y-switch-control p.90; @a11y-preferences p.274] |
| Notice that it changed | `switchControlStatusDidChangeNotification` | not shown | [@a11y-switch-control p.90] |
| Mark a view as interactive | `accessibilityRespondsToUserInteraction` (added in iOS 13) | not shown | [@a11y-switch-control p.94] |
| Set how a container is scanned | `accessibilityNavigationStyle` | not shown | [@a11y-switch-control p.91] |

## Implementation

### SwiftUI

A "Getting Started" splash view scales its content in and passes `nil` to `animation` while Switch Control is on, so nothing animates [@a11y-preferences pp.274-275]; [full listing](../raw/chapters/a11y-preferences.md#p274).

```swift
// Adapted from [@a11y-preferences pp.274-275]
@Environment(\.accessibilitySwitchControlEnabled) var axSwitchControlOn
@State private var scale = 0.5

VStack(alignment: .leading, spacing: 8.0) {
    Group {
        // …
    }
    .scaleEffect(scale)
    .animation(axSwitchControlOn ? nil : .easeOut, value: scale)
}
.onAppear {
    scale = 1.0
}
```

### UIKit

Check the setting once, or react when it changes [@a11y-switch-control p.90]; [full listing](../raw/chapters/a11y-switch-control.md#p90). The book prints the constant and the `NotificationCenter` call on one line; the snippet breaks that line in two (see Pitfalls).

```swift
// Adapted from [@a11y-switch-control p.90]
if UIAccessibility.isSwitchControlRunning {
    // Consider any interface tweaks to make things
    // More error tolerant, such as double opt-in
    // Actions (i.e. action -> confirm action)
}

// Or, change things dynamically from a notification
let switchToggleNote = UIAccessibility.switchControlStatusDidChangeNotification
NotificationCenter.default
    .publisher(for: switchToggleNote).sink { note in
    // Query value and respond
}.store(in: &subs)
```

## Pitfalls

- `accessibilityRespondsToUserInteraction` is derived from other properties; set it when you need to state the element's intent. A `.notEnabled` trait makes it false automatically. [@a11y-switch-control p.94]
- The property says the element can be interacted with, which is more than being an accessibility element. [@a11y-switch-control p.94]
- p.90 prints `UIAccessibility.switchControlStatusDidChangeNotification NotificationCenter.default` on one line, so the listing does not compile as printed. [@a11y-switch-control p.90]
- **Not in the book:** the `subs` collection that stores the subscription is not declared on p.90. [@a11y-switch-control p.90]
- **Not in the book:** a SwiftUI counterpart of `accessibilityRespondsToUserInteraction`; pp.94-95 show UIKit only. [@a11y-switch-control pp.94-95]
- **Not in the book:** how long a relaxed timeout should be. p.98 names the two-factor screen but gives no duration. [@a11y-switch-control p.98]
- p.91 says only one API was made specifically for Switch Control, yet p.90 already uses `isSwitchControlRunning` and its change notification. [@a11y-switch-control pp.90-91]

## How to test

- Use Voice Control as a quick first pass: anything you can activate with Voice Control you can activate with Switch Control, and the reverse. It does not replace going through the flows yourself. [@a11y-voice-control p.111]

Turning Voice Control on and reading its overlays is on [Voice Control](voice-control.md) and [Test a screen with assistive technologies](test-accessibility.md).

## Since the book

- **Book gap:** In SwiftUI, mark a view as interactive with the `accessibilityRespondsToUserInteraction(_:)` modifier (iOS 15). Apple says that without it the value is inferred from the element's traits, its accessibility actions and gestures on it or its containers, and that Switch Control, Voice Control and Full Keyboard Access use it. ([Apple: accessibilityRespondsToUserInteraction(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrespondstouserinteraction(_:)), checked 2026-12-01)
- **Book gap:** SwiftUI needs no change notification: Apple says the `accessibilitySwitchControlEnabled` environment value changes as the user turns Switch Control on or off. ([Apple: accessibilitySwitchControlEnabled](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityswitchcontrolenabled), checked 2026-12-01)
- **iOS 26:** UIKit notification payloads are strongly typed (`NotificationCenter.MessageIdentifier`), and the status change also comes as the message `UIAccessibility.SwitchControlStatusDidChangeMessage`. `switchControlStatusDidChangeNotification` is not deprecated. ([Apple: UIAccessibility.SwitchControlStatusDidChangeMessage](https://developer.apple.com/documentation/uikit/uiaccessibility/switchcontrolstatusdidchangemessage), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: switchControlStatusDidChangeNotification](https://developer.apple.com/documentation/uikit/uiaccessibility/switchcontrolstatusdidchangenotification), checked 2026-12-01)
- **HIG, 2025-06:** The HIG gives no timeout length either. It says to minimize time-boxed interface elements, because people using assistive technologies may need more time to traverse the interface, and to prefer dismissing views with an explicit action. ([Apple: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), checked 2026-12-01)
- **Book gap:** Switch Control is not available in Simulator, so test on a device. Add a switch under Settings › Accessibility › Switch Control › Switches, and set up the Accessibility Shortcut to turn Switch Control off again. ([Apple: Performing accessibility testing for your app](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app), checked 2026-12-01)

## Related

- [accessibilityNavigationStyle](accessibilitynavigationstyle.md): scanning a container as one stop and fixing the order inside it
- [Running actions when an element gains focus](actions-on-accessibility-focus.md): saving switch users a step on every element
- [Custom accessibility actions](custom-accessibility-actions.md): the actions that show up in the Switch Control menu
- [Voice Control](voice-control.md): the other technology for users with motor disabilities, and its overlays for a quick check
- [Detecting assistive technologies](assistive-technology-status.md): which technologies are running, observing changes, and pausing Switch Control
- [Accessibility traits](accessibility-traits.md): the button and not-enabled traits
- [Accessibility focus](accessibility-focus.md): observing and moving the focus of assistive technologies
- Playbooks that use this page: [Make a custom control accessible](make-a-custom-control-accessible.md)
