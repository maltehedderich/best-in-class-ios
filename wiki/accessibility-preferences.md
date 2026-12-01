---
type: topic
title: Reacting to accessibility settings
summary: "Read each setting when the view is set up and subscribe to its change notification, so the interface updates live. SwiftUI environment values do both for you."
aliases: [accessibility settings, AXPublisher, NotificationCenter, observe an accessibility setting, accessibility user preferences, live accessibility checks]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-adaptable pp.227-236, a11y-adaptable pp.244-246, a11y-notifications pp.246-250, a11y-preferences pp.270-272, a11y-settings pp.353-355]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Reacting to accessibility settings

An adaptable interface follows the user's accessibility settings, not only the design spec, and it follows them while the app is running [@a11y-adaptable p.228; @a11y-adaptable p.230]. Most settings are handled the same way: read the setting for the initial setup, then respond when the user toggles it [@a11y-adaptable p.231]. UIKit does the second step with notifications; SwiftUI hands you the settings as environment values that refresh the view on their own [@a11y-preferences pp.270-271; @a11y-adaptable p.235].

## Rules

- Audit each screen element by element and name the setting each one must respect: a blur → Reduce Transparency, an animation → Reduce Motion, text → Dynamic Type. [@a11y-adaptable pp.228-230]
- Read the setting when you set the view up, and also observe its change. An `if` on the setting at load time only works for the first load. [@a11y-adaptable pp.231-232]
- If the user changes a setting in Settings while your screen is loaded → the screen shows the change when they come back, without a reload or a relaunch. [@a11y-adaptable p.230]
- In UIKit, keep the reads and the publishers in one shared object and reuse it; the book subscribes to the same publisher in a blur subview and in its view controller. [@a11y-adaptable p.231; @a11y-adaptable p.236]
- If reading the values directly suits your architecture better → do that. The shared object pays off because the same accessibility logic recurs across an app. [@a11y-adaptable p.236]
- In UIKit, any of three observer routes works; pick what your codebase can maintain. The author favors a Combine publisher from `NotificationCenter`, with the subscription stored; selector observers are an Objective-C carryover, and block observers are prone to retain cycles. [@a11y-notifications pp.248-250]
- In the subscriber, read the matching `UIAccessibility` property to learn the new state, as the book's samples do. [@a11y-notifications p.250]
- In SwiftUI, read the setting with `@Environment` and a key path and declare the view for both states. No observer code is needed: the value updates and SwiftUI re-renders `body`. [@a11y-preferences pp.270-271; @a11y-adaptable p.235]
- The properties of the system's `AccessibilitySettings` struct have change notifications too; observe them with the same pattern. [@a11y-settings p.353; @a11y-settings p.355]
- Build these patterns early. Paying the design and engineering cost once, up front, is what makes adaptable interfaces realistic. [@a11y-adaptable pp.230-231; @a11y-adaptable p.246]
- Double back after quick design tweaks and messy merges: a hard-coded font size slips into production easily. [@a11y-adaptable p.244]

## How it works

The two steps in each framework, shown with Reduce Transparency [@a11y-adaptable pp.231-232; @a11y-adaptable p.235]:

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Read the setting | `UIAccessibility.isReduceTransparencyEnabled` | `@Environment(\.accessibilityReduceTransparency)` | [@a11y-adaptable p.231; @a11y-adaptable p.235] |
| Notice a change | `NotificationCenter.default.publisher(for: UIAccessibility.reduceTransparencyStatusDidChangeNotification)` | automatic: `body` updates | [@a11y-adaptable p.232; @a11y-adaptable p.235] |
| Where the logic lives | a shared object: `AccessibilitySettings` (adaptable chapter) or `AXPublisher` (notifications chapter) | the view, which states both outcomes up front | [@a11y-adaptable p.231; @a11y-notifications p.249; @a11y-preferences p.271] |

- Reduce Transparency and several other options sit in Settings › Display & Text Size, and almost every one of them has a Boolean property in `UIAccessibility.h`. [@a11y-adaptable p.232]
- The SwiftUI names follow the `UIAccessibility.h` names because they express nearly the same ideas, and most are read-only. [@a11y-preferences p.272]
- UIKit updates the interface by hand in response to an event; SwiftUI declares up front what should happen and lets the system carry it out. [@a11y-preferences p.271]

Where each setting is handled:

- Reduce Transparency: [Reduce Transparency](reduce-transparency.md)
- Reduce Motion: [Reduce Motion](reduce-motion.md)
- Differentiate Without Color, Invert Colors, Increase Contrast, Grayscale: [Color settings](accessibility-color-settings.md)
- Bold Text, Button Shapes: [Bold Text and Button Shapes](bold-text-and-button-shapes.md)
- VoiceOver, Switch Control and other assistive technologies: [Detecting assistive technologies](assistive-technology-status.md)
- Animated images: [Animated images preference](animated-images-preference.md)
- Every SwiftUI value: [Accessibility environment values](accessibility-environment-values.md). Every UIKit notification: [UIAccessibility notifications](uiaccessibility-notifications.md)

## Implementation

### SwiftUI

One `@Environment` property per setting, read in `body` [@a11y-preferences p.270]. The samples live with each setting: start at [Accessibility environment values](accessibility-environment-values.md).

### UIKit

The adaptable chapter's settings object pairs the current value with a publisher for its change notification [@a11y-adaptable p.232]; [full listing](../raw/chapters/a11y-adaptable.md#p232):

```swift
class AccessibilitySettings {
    var prefersReducedTransparency: Bool {
        get {
            return UIAccessibility.isReduceTransparencyEnabled
        }
    }

    let reduceTransparencyPublisher = NotificationCenter.default.publisher(for: UIAccessibility.reduceTransparencyStatusDidChangeNotification)
}
```

The notifications chapter wraps one publisher per notification in `AXPublisher` and reads the status property in the sink [@a11y-notifications pp.249-250]; [full listing](../raw/chapters/a11y-notifications.md#p249):

```swift
// Adapted from [@a11y-notifications pp.249-250]
struct AXPublisher {
    let switchControlStatusChanged = NotificationCenter.default.publisher(for: UIAccessibility.switchControlStatusDidChangeNotification, object: nil)
    //... and other accessibility notifications
}

private let axPublisher = AXPublisher()

let switchChangedSub = axPublisher.switchControlStatusChanged.sink { _ in
    if UIAccessibility.isSwitchControlRunning {
        // Perform any switch control considerations
    } else {
        // Or, undo them
    }
}
```

## Pitfalls

- A one-time `if UIAccessibility.isReduceTransparencyEnabled { … } else { … }` passes on the first load and fails the reactive test: the screen ignores a later change. [@a11y-adaptable p.232]
- The adaptable chapter names its own helper class `AccessibilitySettings` (p.231). The settings chapter reads a system type of the same name, `AccessibilitySettings.animatedImagesEnabled` (p.353). They are different types; see [AccessibilitySettings](accessibilitysettings.md) for the system one. [@a11y-adaptable p.231; @a11y-settings p.353]
- The settings chapter's SwiftUI live check passes the notification-name constant `AccessibilitySettings.animatedImagesEnabledDidChangeNotification` to `onChange(of:)`, although the prose around it says to follow the notification pattern. A constant never changes, so the closure probably never runs; not run here. See [Animated images preference](animated-images-preference.md). [@a11y-settings p.353]

## How to test

Open the screen, switch to Settings, toggle the setting, and return: the screen must show the change at once, with no reload and no restart [@a11y-adaptable p.230; @a11y-adaptable p.234]. Do it on a device [@a11y-adaptable p.234].

## Since the book

- **iOS 26:** `NotificationCenter` adds typed, concurrency-safe messages that you observe with `addObserver(of:for:using:)`, and UIKit's accessibility notifications gained message types such as `UIAccessibility.ReduceTransparencyStatusDidChangeMessage`. The Combine route the book favors, `publisher(for:object:)`, is not deprecated. ([Apple: Foundation updates](https://developer.apple.com/documentation/updates/foundation), [Apple: UIAccessibility.ReduceTransparencyStatusDidChangeMessage](https://developer.apple.com/documentation/uikit/uiaccessibility/reducetransparencystatusdidchangemessage), [Apple: publisher(for:object:)](https://developer.apple.com/documentation/foundation/notificationcenter/publisher(for:object:)), checked 2026-12-01)

## Related

- [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md): the audit of a whole screen, step by step
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): every SwiftUI value, with what it reports
- [UIAccessibility notifications](uiaccessibility-notifications.md): every UIKit notification, posted or observed
- [Reduce Transparency](reduce-transparency.md): replacing blur with an opaque background
- [Reduce Motion](reduce-motion.md): skipping animations and starting in the end state
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): Differentiate Without Color, Invert Colors, Increase Contrast
- [Bold Text and Button Shapes](bold-text-and-button-shapes.md): thicker borders and outlined text buttons
- [Custom environment keys](environmentkey.md): one SwiftUI value for a check you repeat
- [AccessibilitySettings](accessibilitysettings.md): the system struct with newer settings and their notifications
- [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md): switching accessibility settings and text size from the Mac while the app runs
- [Animated images preference](animated-images-preference.md): playing GIFs only when the user allows animated images
- [Detecting assistive technologies](assistive-technology-status.md): checking which assistive technology is running and observing the change
- [Low Power Mode](low-power-mode.md): what to cut while Low Power Mode is on
- [VoiceOver announcements](voiceover-announcements.md): announcing changes the user cannot see
- Checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md)
