---
type: source
id: ux-launch-time
title: "Launch Time"
book: ux
pages: [627, 641]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Launch Time

Raw text: [raw/chapters/ux-launch-time.md](../raw/chapters/ux-launch-time.md) · Digest: [meta/digests/ux-launch-time.json](../meta/digests/ux-launch-time.json)

## Summary

App launch time, measured from the icon tap to the first interactive view, with Apple's bar at about 400 ms. The chapter separates cold launch, warm launch and resume, then walks the six phases of a cold launch (dyld and libSystemInit, runtime initialization, interface initialization, application initialization, first frame, extended phase) and says what the app can influence in each. The tips cover where to store launch data, prewarming, how to measure fairly (Release builds, three devices, Airplane Mode), and the tools: XCTest launch metrics, Xcode Organizer, the Instruments App Launch template, MetricKit and dyld environment variables. It assumes basic UIKit app and scene delegate knowledge, and treats SwiftUI apps as measurable with the same tools.

## Three Key Takeaways

1. Launch is the first impression of the app, so spend time making it fast. [@ux-launch-time p.641]
2. Part of the launch sequence is out of the app's hands, but much of it is not; understanding the sequence shows where to fix problems. [@ux-launch-time p.641]
3. Keep checking launch speed as the app grows so it does not regress. [@ux-launch-time p.641]

## Section map

| Section | Page |
|---|---|
| [Understanding the Launch Process](../raw/chapters/ux-launch-time.md#p629) | 629 |
| [Tips](../raw/chapters/ux-launch-time.md#p633) | 633 |
| › [Storing Launch Data Correctly](../raw/chapters/ux-launch-time.md#p633) | 633 |
| › [Prewarming](../raw/chapters/ux-launch-time.md#p634) | 634 |
| › [Measure Accurately](../raw/chapters/ux-launch-time.md#p635) | 635 |
| › [XCTest](../raw/chapters/ux-launch-time.md#p636) | 636 |
| › [Leverage Organizer](../raw/chapters/ux-launch-time.md#p636) | 636 |
| › [State Preservation](../raw/chapters/ux-launch-time.md#p637) | 637 |
| › [Use Instruments to Benchmark Launches](../raw/chapters/ux-launch-time.md#p637) | 637 |
| › [Consider MetrickKit](../raw/chapters/ux-launch-time.md#p639) | 639 |
| › [What About SwiftUI?](../raw/chapters/ux-launch-time.md#p639) | 639 |
| › [Take Advantage of DYLD Diagnostics](../raw/chapters/ux-launch-time.md#p639) | 639 |
| [Three Key Takeaways](../raw/chapters/ux-launch-time.md#p641) | 641 |

## Notes

- The code listings for `+[MyAmazingClass load]` and `+[Class initialize]` are Objective-C class methods printed in Swift code fences; the surrounding text also has a stray "w" after the colon introducing them. [@ux-launch-time p.631]
- The section heading "Consider MetrickKit" is misspelled in print; the body and API name use MetricKit. [@ux-launch-time p.639]
- The Organizer figure is a sample (app versions 8.6.3 to 10.2, one release dated 12/3/20), so treat its layout as an example. [@ux-launch-time p.636]
- The launch-lifecycle text names `UIApplicationWillFinishLaunching` and `UIApplicationDidFinishLaunching` as the non-scene hooks; they are printed as bare constant-style names, not as delegate method signatures. [@ux-launch-time p.632]

## Derived pages

<!-- generated:derived -->
- [Launch time](../wiki/launch-time.md) (updated) · topic · pp.627-629, pp.632-635, p.637
- [State restoration](../wiki/state-restoration.md) (updated) · topic · p.637
- [The phases of a cold launch](../wiki/cold-launch-phases.md) (updated) · topic · pp.629-633
- [Build the first-run experience](../wiki/first-run-experience.md) (superseded) · playbook · pp.627-637
- [Launch and scrolling performance checklist](../wiki/performance-checklist.md) (updated) · checklist · pp.627-641
- [Environment variables](../wiki/environment-variables.md) · tool · pp.639-641
- [Measuring launch time](../wiki/measuring-launch-time.md) (updated) · tool · pp.635-641
<!-- /generated:derived -->
