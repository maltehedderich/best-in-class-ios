---
type: topic
title: Low Power Mode
summary: "When Low Power Mode is on, cut what the user will not miss: animations, blur, background networking, location and syncing. React when the state changes."
aliases: [isLowPowerModeEnabled, NSProcessInfoPowerStateDidChange, LPM, battery saver]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-low-power pp.1140-1145]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Low Power Mode

Low Power Mode (iOS 9; iPad and Mac since iPadOS 15 and macOS Monterey) stretches battery life by turning off whatever drains it, so the system runs only the essentials [@tech-low-power p.1141]. Reading the state is easy; the work is deciding what your app should stop doing while it is on [@tech-low-power p.1141]. The state comes from `ProcessInfo` [@tech-low-power p.1142].

## Rules

- Compare the system's own cuts (below) with what your app does: the matches are what to pause or stop while Low Power Mode is on. You know best where your app spends energy. [@tech-low-power p.1142; @tech-low-power p.1145]
- Skip expensive animations. [@tech-low-power p.1142; @tech-low-power p.1145]
- Make vibrancy and blur effects opaque. [@tech-low-power p.1142; @tech-low-power p.1145]
- Pause background networking, and skip aggressive network calls that only refresh caches. [@tech-low-power p.1142; @tech-low-power p.1145]
- Turn off location services that aren't critical, and pause location updates. [@tech-low-power p.1142; @tech-low-power p.1145]
- Disable syncing that isn't critical, and automatic backups. [@tech-low-power p.1145]
- Don't only read the state in `viewDidLoad()` or `onAppear`; subscribe to the change notification so the app reacts when the mode changes. [@tech-low-power p.1143]
- Expect the mode to change while the app runs: iOS turns it off by itself once the battery reaches 80 percent, and users toggle it from Control Center. [@tech-low-power p.1143]
- Wrap `ProcessInfo` in one object that both UIKit and SwiftUI can use: UIKit needs notification observers to stay current, and SwiftUI offers no environment value for the mode. The book's wrapper is on [ProcessInfo](processinfo.md). [@tech-low-power pp.1143-1144]

Backing off when the device runs hot, with `thermalState`, is on [ProcessInfo](processinfo.md).

## How it works

What the system changes when Low Power Mode is on, as the book lists it (not a complete list) [@tech-low-power p.1141]:

| Area | Change |
|---|---|
| CPU and GPU | Performance reduced |
| Discretionary and background work | Paused, networking included |
| Screen | Lower brightness; shorter auto-lock timeout |
| Mail fetch, motion effects, animated wallpapers | Disabled |
| ProMotion displays | Refresh rate affected |
| 5G on iPhone 12 models | Affected, except for video streaming |

- `ProcessInfo.processInfo.isLowPowerModeEnabled` is a `Bool` you can read at any time. [@tech-low-power p.1142]
- `NSProcessInfoPowerStateDidChange` is posted through `NotificationCenter` when the mode changes. [@tech-low-power pp.1143-1145]

## Implementation

Reading the state is a property access; the book's first sample acts on it once [@tech-low-power pp.1142-1143]:

```swift
let lpmOn = ProcessInfo.processInfo.isLowPowerModeEnabled

if lpmOn {
    pauseNetworkCalls()
}
```

### SwiftUI

Without a wrapper, a view subscribes to the notification's publisher directly; the book calls this a word salad and hangs the publisher off its `ProcessUtil` object instead [@tech-low-power pp.1144-1145]:

```swift
.onReceive(NotificationCenter.default.publisher(for: NSNotification.Name.NSProcessInfoPowerStateDidChange)) { change in
    // React to change
}
```

### UIKit

The cited pages show no UIKit observer code; the book's `ProcessUtil` wrapper on [ProcessInfo](processinfo.md) serves UIKit as well. [@tech-low-power pp.1143-1144]

## Pitfalls

- **Not in the book:** `pauseNetworkCalls()` is not printed, and the pages give no code for any of the cuts they recommend (stopping animations, swapping blur for opaque colors, pausing location). [@tech-low-power pp.1142-1145]
- **Not in the book:** the pages do not say how to switch Low Power Mode on in the Simulator. [@tech-low-power pp.1141-1145]

## How to test

- Switch Low Power Mode from Control Center while the screen is open. The book's sample view shows "Enabled" or "Disabled" from the wrapper's published value, so the screen should change without a relaunch. [@tech-low-power pp.1143-1144]

## Since the book

- **Apple Support, 2026-09:** Apple's current list of what Low Power Mode limits: 5G stays on for streaming and large downloads (iPhone 12 and 13 only), Auto-Lock drops to 30 seconds, display brightness drops, some visual effects turn off, iCloud Photos pauses, and automatic downloads, email fetch and Background App Refresh turn off. It no longer names ProMotion. ([Apple: Use Low Power Mode to save battery life on your iPhone or iPad](https://support.apple.com/en-us/101604), checked 2026-12-01)
- **Apple Support, 2026-09:** The mode can also turn on without the user: on a device with Adaptive Power turned on, Low Power Mode starts when the battery drops below 20%. It still turns off at 80% charge, so keep observing the change. ([Apple: Use Low Power Mode to save battery life on your iPhone or iPad](https://support.apple.com/en-us/101604), checked 2026-12-01)
- **iOS 26:** A typed message, `ProcessInfo.PowerStateDidChangeMessage`, can be observed with `addObserver(of:for:using:)`; it interoperates with `NSProcessInfoPowerStateDidChange`, which still works. After either arrives, read `isLowPowerModeEnabled` again. ([Apple: ProcessInfo.PowerStateDidChangeMessage](https://developer.apple.com/documentation/foundation/processinfo/powerstatedidchangemessage), checked 2026-12-01)

## Related

- [ProcessInfo](processinfo.md): the `ProcessUtil` wrapper that publishes the mode and the thermal state to UIKit and SwiftUI
- [Reduce Motion](reduce-motion.md): toning down animation, the same cut for a different reason
- [Reduce Transparency](reduce-transparency.md): opaque fallbacks for blur
- [Reacting to accessibility settings](accessibility-preferences.md): the same pattern of reading a setting and subscribing to its change notification
