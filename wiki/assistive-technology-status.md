---
type: topic
title: Detecting assistive technologies
summary: "Read whether VoiceOver, Switch Control, AssistiveTouch or Guided Access is running, observe the change, and pause Switch Control during an animation where its scanning makes no sense."
aliases: [UIAccessibility.isVoiceOverRunning, pauseAssistiveTechnology, resumeAssistiveTechnology, AssistiveTouch, Guided Access, is VoiceOver running]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-notifications pp.253-255, a11y-notifications pp.261-264, a11y-preferences pp.272-274]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Detecting assistive technologies

UIKit reports each assistive technology through a status property on `UIAccessibility` and a notification that fires when the technology starts or stops [@a11y-notifications p.253; @a11y-notifications p.255; @a11y-notifications pp.263-264]. SwiftUI has environment values for VoiceOver and Switch Control, and one that only says whether any technology is on [@a11y-preferences pp.272-274]. Use them to adapt the interface while a technology runs, and pause Switch Control where its scanning would make no sense [@a11y-notifications pp.261-262].

## Rules

- If you need to know which technology is on → check that technology's own status. `accessibilityEnabled` only says that some assistive technology is active. [@a11y-preferences pp.272-273]
- In the change handler, read the status property: apply the adaptation when the technology runs, undo it when it stops. [@a11y-notifications p.253; @a11y-notifications p.255]
- If VoiceOver is on → reconsider elements that clutter the screen or get in the way of navigation. The book's game list hides its favorite star and keeps favoriting as an accessibility action. [@a11y-preferences pp.273-274]
- If VoiceOver is on and the screen uses custom navigation → the book's UIKit sample hints, in comments only, at perhaps a bottom custom modal and a default UIKit presentation instead. [@a11y-notifications p.255]
- If Switch Control is on → strip away flows that could get in the user's way; animations are a common one. The SwiftUI sample is on [Switch Control](switch-control.md). [@a11y-preferences p.274]
- If an animation plays where Switch Control scanning might not make sense → post `pauseAssistiveTechnology` before it and `resumeAssistiveTechnology` after it, both with the Switch Control identifier. [@a11y-notifications pp.261-263]
- Balance every pause with a resume; the two are always used as a pair. [@a11y-notifications pp.262-263]
- Pause and resume affect only Switch Control for now. [@a11y-notifications pp.262-263]
- If AssistiveTouch or Guided Access is running → the samples hide chrome the user may not need in that mode, and restore it when the mode ends. [@a11y-notifications pp.263-264]

## How it works

The status property holds the current state; the notification only tells you that it changed. All the change notifications below are observed, never posted by you [@a11y-notifications p.253; @a11y-notifications p.255; @a11y-notifications pp.263-264].

| Technology | UIKit status | Change notification | SwiftUI value | Page |
|---|---|---|---|---|
| Any | not shown | not shown | `accessibilityEnabled` | [@a11y-preferences pp.272-273] |
| VoiceOver | `UIAccessibility.isVoiceOverRunning` | `voiceOverStatusDidChangeNotification` | `accessibilityVoiceOverEnabled` | [@a11y-notifications p.255; @a11y-preferences p.273] |
| Switch Control | `UIAccessibility.isSwitchControlRunning` | `switchControlStatusDidChangeNotification` | `accessibilitySwitchControlEnabled` | [@a11y-notifications p.253; @a11y-preferences p.274] |
| AssistiveTouch | `UIAccessibility.isAssistiveTouchRunning` | `assistiveTouchStatusDidChangeNotification` | not shown | [@a11y-notifications p.263] |
| Guided Access | `UIAccessibility.isGuidedAccessEnabled` | `guidedAccessStatusDidChangeNotification` | not shown | [@a11y-notifications p.264] |

Pausing is a posted notification: `UIAccessibility.post(notification: .pauseAssistiveTechnology, argument:)` with `UIAccessibility.AssistiveTechnologyIdentifier.notificationSwitchControl` as the argument, and the same call with `.resumeAssistiveTechnology` to end it [@a11y-notifications pp.262-263].

## Implementation

### SwiftUI

`accessibilityEnabled` cannot tell which technology is on, so the book pairs it with `UIAccessibility.isVoiceOverRunning` inside the view [@a11y-preferences pp.272-273]. That sample is on [Accessibility environment values in SwiftUI](accessibility-environment-values.md#example).

While VoiceOver runs, the game list drops its favorite star; the action stays reachable as an accessibility action [@a11y-preferences pp.273-274]; [full listing](../raw/chapters/a11y-preferences.md#p273).

```swift
// Adapted from [@a11y-preferences pp.273-274]
@Environment(\.accessibilityVoiceOverEnabled) var axVoiceOverOn
let videogames = VideoGame.data

var body: some View {
    List(videogames) { game in
        HStack {
            Text(game.name)
            Spacer()
            if !axVoiceOverOn {
                Image(systemName: game.isFavorite ? "star.fill" : "star")
                    .foregroundColor(.indigo)
            }
        }
        .accessibilityAction {
            // Toggle favorites
        }
    }
}
```

### UIKit

The VoiceOver status handler; `axPublisher` is the book's wrapper around `NotificationCenter`, explained on [Reacting to accessibility settings](accessibility-preferences.md) [@a11y-notifications p.255]:

```swift
let voiceOverStatusChanged = axPublisher.voiceOverStatusChanged
    .sink { _ in
        if UIAccessibility.isVoiceOverRunning {
            // Perhaps make a bottom custom modal and default UIKit presentation
        } else {
            // Use custom navigation
        }
}
```

Pause Switch Control before the animation and resume it once the animation is done [@a11y-notifications pp.262-263]; [full listing](../raw/chapters/a11y-notifications.md#p262).

```swift
// Adapted from [@a11y-notifications pp.262-263]
// Do some animation within the interface where Switch Control
// Scanning might not make sense to occur

let pauseID = UIAccessibility.AssistiveTechnologyIdentifier.notificationSwitchControl

UIAccessibility.post(notification: .pauseAssistiveTechnology, argument: pauseID)

// After some animation within the interface finishes
// …
UIAccessibility.post(notification: .resumeAssistiveTechnology, argument: pauseID)
```

## Pitfalls

- p.263 contradicts itself on AssistiveTouch: the notification is not posted unless Guided Access is enabled, yet AssistiveTouch can be on without Guided Access. The book does not say which holds. [@a11y-notifications p.263]
- **Not in the book:** pp.272-273 read `UIAccessibility.isVoiceOverRunning` inside a SwiftUI view, but do not say whether the view updates when VoiceOver starts or stops. The next sample, on p.273, reads `accessibilityVoiceOverEnabled` instead. [@a11y-preferences pp.272-273]
- **Not in the book:** the cited pages show no SwiftUI value for AssistiveTouch or Guided Access, and no SwiftUI call that pauses Switch Control. [@a11y-notifications pp.261-264; @a11y-preferences pp.272-274]
- **Not in the book:** pp.261-263 do not say what Switch Control users notice during a pause, or what happens when a pause is never resumed (an animation that is cancelled, say). [@a11y-notifications pp.261-263]
- **Not in the book:** the AssistiveTouch and Guided Access samples name the change only in comments ("hide some chrome"); the pages do not say which chrome. [@a11y-notifications pp.263-264]

## Since the book

- **Book gap:** Apple's reference settles the AssistiveTouch condition one way: the user must enable Guided Access for `assistiveTouchStatusDidChangeNotification` to post, and for `isAssistiveTouchRunning` to return the correct value. ([Apple: assistiveTouchStatusDidChangeNotification](https://developer.apple.com/documentation/uikit/uiaccessibility/assistivetouchstatusdidchangenotification), [Apple: isAssistiveTouchRunning](https://developer.apple.com/documentation/uikit/uiaccessibility/isassistivetouchrunning), checked 2026-12-01)
- **Book gap:** Apple documents that `accessibilityVoiceOverEnabled` and `accessibilitySwitchControlEnabled` change as the user turns the feature on or off. The `isVoiceOverRunning` reference says nothing about SwiftUI; for changes it points to `voiceOverStatusDidChangeNotification`. So in a SwiftUI view, the environment value, not the static property, is the one documented to follow the change. ([Apple: accessibilityVoiceOverEnabled](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityvoiceoverenabled), [Apple: accessibilitySwitchControlEnabled](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityswitchcontrolenabled), [Apple: isVoiceOverRunning](https://developer.apple.com/documentation/uikit/uiaccessibility/isvoiceoverrunning), checked 2026-12-01)
- **iOS 27:** `AccessibilitySettings.isApplicationAccessibilityEnabled` is `true` when at least one assistive technology (VoiceOver, Switch Control, Voice Control or Full Keyboard Access) has requested the app's accessibility information, so an app can skip building expensive accessibility data otherwise. Like `accessibilityEnabled`, it does not say which technology; it can change while the app runs. ([Apple: isApplicationAccessibilityEnabled](https://developer.apple.com/documentation/accessibility/accessibilitysettings/isapplicationaccessibilityenabled), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)`, used in the game list sample, deprecated (iOS 27.3, in beta on the check date); use `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), checked 2026-12-01)

## Related

- [UIAccessibility notifications](uiaccessibility-notifications.md): every accessibility notification, with its status property
- [Switch Control](switch-control.md): what to change while Switch Control runs, with the SwiftUI animation sample
- [VoiceOver](voiceover.md): what the screen reader needs from every screen
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): all the SwiftUI accessibility values in one table
- [Reacting to accessibility settings](accessibility-preferences.md): observing notifications with Combine and the `AXPublisher` wrapper
- [Custom accessibility actions](custom-accessibility-actions.md): naming the action that stands in for the hidden favorite star
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): alternatives for controls that need a drag, slide or custom gesture
- [Search](search.md): where search goes and the parts it is built from
