---
type: source
id: tech-low-power
title: "Reacting to Low Power Mode"
book: tech
pages: [1140, 1149]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Reacting to Low Power Mode

Raw text: [raw/chapters/tech-low-power.md](../raw/chapters/tech-low-power.md) · Digest: [meta/digests/tech-low-power.json](../meta/digests/tech-low-power.json)

## Summary

Low Power Mode and how an app should adapt to it, built almost entirely on `ProcessInfo`. It lists what the system throttles or pauses in this mode and which app activities (animations, blur, background networking, location, syncing) to cut in response. The code centers on `isLowPowerModeEnabled` and the power-state change notification, wrapped in one Combine-backed `ObservableObject` that serves both UIKit and SwiftUI. The Tips section extends the same wrapper to the thermal state and points to other `ProcessInfo` values and an LLDB expression for sudden terminations. It assumes familiarity with SwiftUI views, `NotificationCenter` and Combine basics.

## Three Key Takeaways

1. Low Power Mode makes the system itself switch off expensive operations device-wide. [@tech-low-power p.1149]
2. Query Low Power Mode and adapt the app's own behavior when it is on. [@tech-low-power p.1149]
3. Put `ProcessInfo` behind an abstraction so UIKit and SwiftUI code can both use it easily. [@tech-low-power p.1149]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-low-power.md#p1141) | 1141 |
| [Tips](../raw/chapters/tech-low-power.md#p1145) | 1145 |
| › [Leveraging ProcessInfo for More](../raw/chapters/tech-low-power.md#p1145) | 1145 |
| [Three Key Takeaways](../raw/chapters/tech-low-power.md#p1149) | 1149 |

## Notes

- The LLDB expression is introduced as a way to find the cause of a sudden termination, but it reads the sudden-termination disabling count, and it sits in a `swift` code fence although it is Objective-C. [@tech-low-power p.1147]
- The `ProcessUtil` listing on p.1143-1144 declares `thermalStateChanged` but never subscribes to it; the subscription and the `thermalState` property only appear later, in the Tips section. [@tech-low-power pp.1143-1147]

## Derived pages

<!-- generated:derived -->
- [Low Power Mode](../wiki/low-power-mode.md) (updated) · topic · pp.1140-1145
- [ProcessInfo](../wiki/processinfo.md) (updated) · api · pp.1143-1149
<!-- /generated:derived -->
