---
type: topic
title: Haptics
summary: "Use impact for physical metaphors, notification for outcomes and selection for changing values. Use them sparingly, on iPad too, and let people turn them off."
aliases: [haptic feedback, Taptic Engine, vibration, Core Haptics, CHHapticEngine, AHAP, optional haptics, button haptics]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-haptics pp.802-805, ux-haptics pp.807-809, ux-haptics pp.810-812, design-feedback pp.517-518]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Haptics

Haptics give a digital interaction a physical response, so it feels tangible instead of rigid [@ux-haptics pp.802-803]. Apple Pay plays a sound and a haptic when a payment goes through, and the force trackpad replaces a mechanical click with haptics. Without them, the payment would feel broken and the clicks would seem not to register [@ux-haptics p.803]. The design chapter files haptics under tactile feedback, which binds the user's action to the device [@design-feedback pp.517-518]. The generator classes are on [Feedback generators](haptic-feedback-generators.md).

## Rules

- Choose the family by what the haptic says: impact for a physical metaphor, notification for the outcome of a task, selection for a changing selection (table below). [@ux-haptics p.805; @ux-haptics p.807]
- Find the places by using the app while you build it. Haptics are a matter of feel; you don't design them in Figma, Sketch or Adobe XD. [@ux-haptics p.804]
- Stock pickers, switches and sliders already play haptics. Look for other interactions where a small bump or tap would make them livelier or reinforce them. [@ux-haptics p.804; @design-feedback p.518]
- Prefer the stock patterns. People recognize them and know what they mean, so used correctly they bring muscle memory with them. [@ux-haptics p.808]
- If you need your own pattern, haptics synced to audio, or an AHAP file → use Core Haptics. The book does not cover it: it suits very interactive apps such as games, and the stock haptics are enough for most apps. [@ux-haptics pp.807-808]
- Don't skip iPad. A guard that returns early on the `.pad` idiom is a mistake: Core Haptics also plays on paired game controllers that support haptics, such as recent Xbox or PlayStation ones, through `CHHapticEngine`. [@ux-haptics p.808]
- Don't play a haptic on every button tap; `Button` and `UIButton` don't by default, for a reason. If the button produces an outcome, such as placing an order or posting → a haptic can reflect that outcome. [@ux-haptics pp.808-809]
- Wrap the generators in one helper so that any stock haptic is one call away; the book's `Haptics` struct is on [Feedback generators](haptic-feedback-generators.md). [@ux-haptics p.809; @ux-haptics p.810]
- Let people turn haptics off inside the app, even though they can switch them off for the whole device. A Boolean in user defaults is probably enough; check it at the top of the wrapper functions, as the book's selection sample does. [@ux-haptics pp.810-811]
- Keep haptics in support of the interaction; they should never overpower it. [@ux-haptics p.812]
- Don't add haptics to every control you build. [@design-feedback p.518]

## How it works

UIKit groups the stock patterns into three families [@ux-haptics p.805; @ux-haptics p.807]. Their styles and outcomes are on [Feedback generators](haptic-feedback-generators.md#symbols).

| Family | Use it when | Page |
|---|---|---|
| Impact | A real-world physical interaction is now digital: something snaps into place or collides with another element or a bound. Keynote's anvil transition is the book's picture of it | [@ux-haptics p.805] |
| Notification | A task is done and you know its outcome: an asynchronous task, a high-impact flow, anything whose outcome users benefit from feeling | [@ux-haptics p.807] |
| Selection | An element changes its selection, as a time picker does while it scrolls. There is one pattern only | [@ux-haptics p.807] |

- The stock haptics live in UIKit. Core Haptics extends what the Taptic Engine can do: your own patterns, physical collisions, patterns started and stopped at will, haptics in sync with audio, and patterns in AHAP (Apple Haptic Audio Pattern) JSON files. [@ux-haptics p.807]
- A haptic can strengthen an interaction that already exists, as on the keyboard, or replace a physical one, as on the trackpad. [@ux-haptics p.803]
- Apple Pay does two things at once with its sound and haptic: it reinforces the action and reports that it worked. [@design-feedback p.518]

## Implementation

The cited pages show no SwiftUI code for haptics.

### UIKit

The book prints this iPad check as the mistake to avoid; setting up haptics after it would skip paired game controllers [@ux-haptics p.808]:

```swift
guard UIDevice.current.userInterfaceIdiom != .pad else {
    return
}

// Setup haptics
```

The opt-out is one guard at the top of each wrapper function; `AppPrefs.hapticsEnabled()` is the app's own helper [@ux-haptics pp.810-811] ([full listing](../raw/chapters/ux-haptics.md#p810)):

```swift
// Adapted from [@ux-haptics pp.810-811]
static func hapticsSelectionFeedback() {
    guard AppPrefs.hapticsEnabled() else { return }
    // …
}
```

## Pitfalls

- Too many haptics: if every button plays one, that is probably too much. The design chapter adds: don't spam alerts, and don't block interaction to reinforce it. [@ux-haptics p.809; @design-feedback p.518]
- The chapter's second takeaway says custom patterns are made with Core Audio, while its Core Haptics section names Core Haptics and `CHHapticEngine`. The source card calls the takeaway a probable slip. [@ux-haptics pp.807-808; @ux-haptics p.812]
- **Not in the book:** the body of `AppPrefs.hapticsEnabled()`, and the in-app switch that stores the preference. [@ux-haptics pp.810-811]
- **Not in the book:** any Core Haptics code: no `CHHapticEngine` setup, no AHAP file, no game controller sample. [@ux-haptics pp.807-808]
- **Not in the book:** a SwiftUI way to play haptics; the cited pages use the UIKit generators only. [@ux-haptics p.807; @ux-haptics p.809]

## How to test

- To get a feel for the stock patterns, play them in `HapticsFig1View`, the playground the author included in the book's demo project. [@ux-haptics p.807]

## Since the book

- **Book gap:** In SwiftUI, play haptics with `sensoryFeedback(_:trigger:)`, which plays a `SensoryFeedback` value such as `selection`, `success`, `warning`, `error` or `impact(weight:intensity:)` when the trigger value changes (iOS 17). The system decides whether a haptic plays (device hardware, app in the foreground, the system Haptics setting); Apple says not to check the device type or app state before you trigger feedback, which agrees with the rule not to skip iPad. ([Apple: Playing haptic feedback in your app](https://developer.apple.com/documentation/applepencil/playing-haptic-feedback-in-your-app), [Apple: sensoryFeedback(_:trigger:)](https://developer.apple.com/documentation/swiftui/view/sensoryfeedback(_:trigger:)), [Apple: SensoryFeedback](https://developer.apple.com/documentation/swiftui/sensoryfeedback), checked 2026-12-01)
- **Book gap:** For Core Haptics, create a `CHHapticEngine`, keep a strong reference to it, and start it with `start()` or `start(completionHandler:)`; AHAP files hold patterns as JSON-like key-value pairs. For a game controller, get the engine from the controller's `haptics` (`GCDeviceHaptics`) with `createEngine(withLocality:)`, and check `supportedLocalities` to see whether the controller has haptics. ([Apple: CHHapticEngine](https://developer.apple.com/documentation/corehaptics/chhapticengine), [Apple: Representing haptic patterns in AHAP files](https://developer.apple.com/documentation/corehaptics/representing-haptic-patterns-in-ahap-files), [Apple: GCDeviceHaptics](https://developer.apple.com/documentation/gamecontroller/gcdevicehaptics), [Apple: haptics](https://developer.apple.com/documentation/gamecontroller/gccontroller/haptics), checked 2026-12-01)

## Related

- [Feedback generators](haptic-feedback-generators.md): the three UIKit generator classes, their styles and outcomes, and the `Haptics` wrapper
- [Feedback and reinforcement](feedback-and-reinforcement.md): tactile feedback among the four kinds, and the caution against too much feedback
- [Micro animations](micro-animations.md): the visual counterpart, such as a disabled element that jiggles while a haptic plays
- [Playfulness](playfulness.md): small optional delights that stay out of the way
- [VoiceOver announcements](voiceover-announcements.md): posting a spoken announcement when a change updates the interface
