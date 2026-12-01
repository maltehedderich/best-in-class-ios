---
type: tool
title: Measuring launch time
summary: "Measure Release builds, if you can on an old, a common and a Pro device and in Airplane Mode, with the XCTest launch metric, Organizer, the App Launch template and MetricKit."
aliases: [XCTOSSignpostMetric.applicationLaunch, App Launch, Organizer, MXMetricManagerSubscriber, MetricKit, DYLD diagnostics, man dyld, launch benchmark]
domains: [ux, tooling]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-launch-time pp.635-641]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Measuring launch time

Launch times vary with conditions, so the book measures them the same way across several devices, then uses five tools: an XCTest launch metric, Xcode's Organizer, the App Launch template in Instruments, MetricKit and the dyld environment variables [@ux-launch-time pp.635-640]. They answer whether the launch is fast enough, whether it got slower between versions, and where the time goes. The goal and the fixes are on [Launch time](launch-time.md).

## When to use

- If you want launch numbers you can repeat, in a CI pipeline or by hand → add the XCTest launch metric. [@ux-launch-time p.636]
- If you want to spot a regression between released versions → compare them in Organizer's Launch Time. [@ux-launch-time pp.636-637]
- If you need to find what makes a launch slow → profile with the App Launch template, the book's number one tool for launch work. [@ux-launch-time p.637]
- If you want the launch data delivered to the app, to handle as you see fit → adopt MetricKit. [@ux-launch-time p.639]
- If you want to see what the dynamic linker does during launch → set dyld environment variables. [@ux-launch-time pp.639-640]

## Setup

1. Set the scheme's build configuration to Release; most schemes are on Debug. The book's figure sets it in the scheme editor under Run → Info → Build Configuration. [@ux-launch-time p.635; @ux-launch-time p.637]
2. If you can, pick three devices, min-mid-max: the oldest (slowest) device the app runs on, the most common one, and a high-end Pro model if you can. [@ux-launch-time p.635]
3. Turn on Airplane Mode if you can, so network conditions you don't control stay out of the numbers. [@ux-launch-time p.635]

The scheme editor and its actions are on [Xcode schemes](xcode-schemes.md).

## Usage

XCTest has a dedicated signpost metric for launches; measure the app's launch by bundle identifier [@ux-launch-time p.636]:

```swift
measure(metrics: [XCTOSSignpostMetric.applicationLaunch]) {
    XCUIApplication(bundleIdentifier:"com.your.identifier").launch()
}
```

The other tools:

| Tool | How to use it | Page |
|---|---|---|
| Organizer | Open the Organizer in Xcode and select the Launch Time metric: time to first frame in milliseconds, per app version, filtered by device and percentile | [@ux-launch-time p.636] |
| App Launch | In Instruments, choose the App Launch template; check first for work that blocks the main thread | [@ux-launch-time pp.637-638] |
| MetricKit | Conform to `MXMetricManagerSubscriber`; MetricKit collects data over 24 hours and delivers it to the app, launches included | [@ux-launch-time p.639] |
| `man dyld` | Run it in Terminal to list the dyld environment variables, then add the ones you want to the scheme as environment variables; the output appears in Xcode's console | [@ux-launch-time pp.639-640] |

```bash
man dyld
```

The variables the book lists, as of its writing: `DYLD_FRAMEWORK_PATH`, `DYLD_FALLBACK_FRAMEWORK_PATH`, `DYLD_VERSIONED_FRAMEWORK_PATH`, `DYLD_LIBRARY_PATH`, `DYLD_FALLBACK_LIBRARY_PATH`, `DYLD_VERSIONED_LIBRARY_PATH`, `DYLD_IMAGE_SUFFIX`, `DYLD_INSERT_LIBRARIES`, `DYLD_PRINT_TO_FILE`, `DYLD_PRINT_LIBRARIES`, `DYLD_PRINT_LOADERS`, `DYLD_PRINT_SEARCHING`, `DYLD_PRINT_APIS`, `DYLD_PRINT_BINDINGS`, `DYLD_PRINT_INITIALIZERS`, `DYLD_PRINT_SEGMENTS`, `DYLD_PRINT_ENV`, `DYLD_SHARED_REGION`, `DYLD_SHARED_CACHE_DIR` [@ux-launch-time pp.639-640]. Adding them to a scheme is on [Environment variables](environment-variables.md).

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| XCTest launch timestamps | How the launch performs in this build | Audit them as the app grows, in the delivery pipeline or by hand | [@ux-launch-time p.636] |
| Organizer's Launch Time bars, one per version | The typical (50th percentile) time to first frame of each release | Compare versions once enough data has come in; a rise is a regression | [@ux-launch-time pp.636-637] |
| Work on the main thread that may take too much time | It blocks the main thread, usually the first spot to check; UIKit and SwiftUI run on it, so users notice a long block | Minimize, prioritize, optimize (below) | [@ux-launch-time p.638] |
| MetricKit launch data | In theory the same data Organizer shows | Handle it in the app as you need | [@ux-launch-time p.639] |
| dyld output in Xcode's console | How dynamic linking behaves during the launch | not shown | [@ux-launch-time p.640] |

The App Launch template has three goals [@ux-launch-time pp.638-639]:

1. **Minimize work:** defer anything that does not help push the app's first frame.
2. **Prioritize work:** if critical data or network calls load on the main thread, consider a background queue, or audit the quality of service of the queues you already use.
3. **Optimize work:** look for the remaining wins, such as less data needed only for the launch, better data structures, or objects computed lazily.

## Tips

- Organizer only gets data from people who agreed, during iOS setup, to share it with developers. The author has no hard number; others told him about 25 percent. [@ux-launch-time p.637]
- The author checks Organizer between versions, once enough data has rolled in. [@ux-launch-time p.637]
- The book's Organizer figure is one app's history, falling from about 700 ms in an old version to about 450 ms; read it as an example of the layout. [@ux-launch-time p.636]
- SwiftUI apps built on the `App` type are measured with the same tools as UIKit apps: Instruments, XCTest and the rest. At the time of writing the author knew of no Apple documentation on how their launch differs, if at all. [@ux-launch-time p.639]
- The section heading prints "MetrickKit"; the framework is MetricKit. [@ux-launch-time p.639]
- **Not in the book:** how to read an App Launch trace (its tracks and what each one shows); the pages show only the template chooser. [@ux-launch-time pp.637-638]
- **Not in the book:** any MetricKit code beyond the protocol name, and which payload holds the launch data. [@ux-launch-time p.639]
- **Not in the book:** which build configuration the XCTest measurement uses. The figure sets only the Run action to Release and leaves Test on Debug. [@ux-launch-time p.635]
- **Not in the book:** what each dyld variable prints; the list has no descriptions. [@ux-launch-time pp.639-640]

## Since the book

- **iOS 14:** `XCTOSSignpostMetric.applicationLaunch` is deprecated: use `XCTApplicationLaunchMetric`; `init(waitUntilResponsive:)` can also wait until the app is responsive. ([Apple: applicationLaunch](https://developer.apple.com/documentation/xctest/xctossignpostmetric/applicationlaunch), [Apple: XCTApplicationLaunchMetric](https://developer.apple.com/documentation/xctest/xctapplicationlaunchmetric), checked 2026-12-01)
- **Book gap:** The scheme's Run, Test and Profile actions each have their own Build Configuration, so set Release on the action you measure with. ([Apple: Customizing the build schemes for a project](https://developer.apple.com/documentation/xcode/customizing-the-build-schemes-for-a-project), checked 2026-12-01)
- **Xcode 26 and 27:** Organizer's Launch Time shows a recommended value on the chart when it has enough data (Xcode 26); Xcode 27 refines its similar-app goals and adds Generate Recommendations for Launch diagnostics. The Launches pane lists the longest-running functions at launch with their stack traces. ([Apple: Xcode 26 Release Notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-26-release-notes), [Apple: Xcode 27 Release Notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes), [Apple: Reducing your app’s launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time), checked 2026-12-01)
- **iOS 27:** `MetricManager` replaces `MXMetricManager` and its subscriber protocol: hold one instance and iterate `metricReports` with `for await`. Apple's documentation marks `MXAppLaunchMetric` deprecated (iOS 27.3, in beta on the check date). Launch data comes as `TimeToFirstDrawMetric`, `OptimizedTimeToFirstDrawMetric`, `ApplicationResumeTimeMetric` and `ExtendedLaunchMetric`, which covers work you wrap in `trackLaunchTask(id:onTrackingError:_:)`. ([Apple: MetricKit updates](https://developer.apple.com/documentation/updates/metrickit), [Apple: MetricManager](https://developer.apple.com/documentation/metrickit/metricmanager), [Apple: MXAppLaunchMetric](https://developer.apple.com/documentation/metrickit/mxapplaunchmetric), [Apple: ExtendedLaunchMetric](https://developer.apple.com/documentation/metrickit/extendedlaunchmetric), checked 2026-12-01)
- **Book gap:** The App Launch template records a time profile, which shows the code running during launch, and a thread-state trace, which shows when threads are active or blocked and why. Time the main thread spends running or preempted is time it cannot draw or handle input. ([Apple: Reducing your app’s launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time), checked 2026-12-01)

## Related

- [Launch time](launch-time.md): the 400 ms goal, what to measure (cold launches, not resumes), prewarming
- [The phases of a cold launch](cold-launch-phases.md): where the time goes, phase by phase, and what to change
- [Environment variables](environment-variables.md): adding the dyld variables to a scheme
- [Xcode schemes](xcode-schemes.md): the Run and Profile actions, and a default Instruments template
- [Launch and scrolling performance checklist](performance-checklist.md): the measurement checks for a review
- Playbooks that use this page: [Build the first-run experience](first-run-experience.md)
