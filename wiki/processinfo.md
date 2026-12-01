---
type: api
title: ProcessInfo
summary: "ProcessInfo reports Low Power Mode, the thermal state and environment variables. Wrap it in one observable object that serves UIKit and SwiftUI."
aliases: [ProcessInfo, NSProcessInfo, thermalState, thermalStateDidChangeNotification, onReceive, _suddenTerminationDisablingCount, ProcessUtil, thermal state]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-low-power pp.1143-1149, journal-environment pp.1427-1428]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# ProcessInfo

`ProcessInfo` is Foundation's thread-safe singleton for information about the running process: Low Power Mode, the thermal state, the host name, environment variables and arguments [@tech-low-power p.1145; @journal-environment p.1427]. The book wraps it in one `ObservableObject`, `ProcessUtil`, so UIKit and SwiftUI read the same published values [@tech-low-power p.1143].

## When to use

- If you need to know whether Low Power Mode is on, or react when it changes → read `isLowPowerModeEnabled` and observe `NSProcessInfoPowerStateDidChange`. What to cut is on [Low Power Mode](low-power-mode.md). [@tech-low-power pp.1143-1144]
- If the app should back off when the device runs hot → read `thermalState` and observe `thermalStateDidChangeNotification`. [@tech-low-power pp.1146-1147]
- If you need a developer flag set in the scheme → read `environment`, a `[String:String]`. The flags and the scheme setup are on [Environment variables](environment-variables.md). [@journal-environment p.1427]
- If several views need the values → keep one `ProcessUtil` object instead of querying in `viewDidLoad()` or `onAppear`. [@tech-low-power p.1143]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `ProcessInfo.processInfo` | singleton | The shared instance; `ProcessInfo` also accepts the shorthand `let info: ProcessInfo = .processInfo` | [@tech-low-power pp.1145-1146] |
| `isLowPowerModeEnabled` | `Bool` property | Whether Low Power Mode is on | [@tech-low-power p.1144] |
| `NSProcessInfoPowerStateDidChange` | notification name | Posted when the mode changes; used as `NSNotification.Name.NSProcessInfoPowerStateDidChange` | [@tech-low-power p.1143; @tech-low-power p.1145] |
| `thermalState` | property, `ProcessInfo.ThermalState` | `.nominal`, `.fair`, `.serious`, `.critical` | [@tech-low-power pp.1146-1147] |
| `ProcessInfo.thermalStateDidChangeNotification` | notification name | Posted when the thermal state changes | [@tech-low-power p.1143] |
| `hostName` | `String` property | The machine name, for example `jordans-macbook-pro.local` | [@tech-low-power pp.1145-1146] |
| `environment` | `[String:String]` property | Every environment variable of the process | [@journal-environment p.1427] |
| `ProcessUtil` | the book's `ObservableObject` | Publishes `lowPowerModeOn` and `thermalState`, and exposes the two notification publishers | [@tech-low-power pp.1143-1144; @tech-low-power p.1147] |
| `onReceive(_:) { … }` | SwiftUI view modifier with a trailing closure | Runs the closure for each notification the publisher delivers | [@tech-low-power p.1144] |
| `_suddenTerminationDisablingCount` | private property | Read in LLDB to find the cause of a sudden termination | [@tech-low-power p.1147] |

## Example

The wrapper keeps the Low Power Mode state in a published property and updates it from the notification publisher. The book prints it across two pages [@tech-low-power pp.1143-1144]; [full listing](../raw/chapters/tech-low-power.md#p1143).

```swift
// Adapted from [@tech-low-power pp.1143-1144]
// … (imports Foundation and Combine)
class ProcessUtil: ObservableObject {
    private typealias NC = NotificationCenter
    @Published private(set) var lowPowerModeOn: Bool = false
    let info = ProcessInfo.processInfo
    let lowPowerModeChanged = NC.default.publisher(for: NSNotification.Name.NSProcessInfoPowerStateDidChange)
    let thermalStateChanged = NC.default.publisher(for: ProcessInfo.thermalStateDidChangeNotification)
    private var subs: [AnyCancellable] = []
    init() {
        lowPowerModeOn = info.isLowPowerModeEnabled
        lowPowerModeChanged.sink { [weak self] _ in
            guard let self = self else { return }
            self.lowPowerModeOn = self.info.isLowPowerModeEnabled
        }
        .store(in: &subs)
    }
}
```

A view owns the object with `@StateObject` and reads its values [@tech-low-power p.1144]:

```swift
@StateObject private var processUtil = ProcessUtil()
// …
Text("Low Power Mode: \(processUtil.lowPowerModeOn ? "Enabled" : "Disabled")")
```

To react in a view instead of reading a value, subscribe to the publisher the object carries [@tech-low-power pp.1144-1145]. The long form without the wrapper is on [Low Power Mode](low-power-mode.md).

```swift
.onReceive(processUtil.lowPowerModeChanged) { change in
    // React to change
}
```

For the thermal state, add a published property and a second subscription to `ProcessUtil`, following the same pattern [@tech-low-power p.1147]:

```swift
// Xcode -> ProcessUtil.swift

// Add in the published property
@Published private(set) var thermalState: ProcessInfo.ThermalState = .nominal

// Listen for any changes in its initializer
thermalStateChanged.sink { [weak self] _ in
    guard let self = self else { return }
    self.thermalState = self.info.thermalState
}
.store(in: &subs)
```

A view then switches over `processUtil.info.thermalState` and colors the label: green for `.nominal`, yellow for `.fair`, red for `.serious`, bold red for `.critical`, with `@unknown default` for the rest [@tech-low-power pp.1146-1147]; [full listing](../raw/chapters/tech-low-power.md#p1146).

## Gotchas

- Subscribe in `init()` and set the first value there too; a property read once at launch goes stale when the user toggles the mode in Control Center or iOS turns it off at 80 percent charge. [@tech-low-power pp.1143-1144]
- The first `ProcessUtil` listing declares `thermalStateChanged` but never subscribes to it. The `thermalState` property and its subscription appear only in the Tips section. [@tech-low-power pp.1143-1144; @tech-low-power p.1147]
- SwiftUI has no environment value for these states, and UIKit needs notification observers to stay current; that is why the book wraps `ProcessInfo`. [@tech-low-power p.1143]
- `ProcessInfo` interprets environment variables and arguments as UTF-8 strings and ignores one that cannot be converted. [@tech-low-power p.1146]
- The LLDB line is Objective-C, although the book prints it in a `swift` fence, and the book introduces it as a way to find the cause of a sudden termination while it reads the sudden-termination disabling count. Copy it into the debugger console, not into Swift. [@tech-low-power p.1147]
  ```
  p (long)[[NSClassFromString(@"NSProcessInfo") processInfo] _suddenTerminationDisablingCount]
  ```
- **Not in the book:** how UIKit code uses `ProcessUtil`; the pages show only SwiftUI views and name no UIKit observer. [@tech-low-power pp.1143-1147]
- **Not in the book:** what each thermal state means for the app, and which work to pause at `.serious` or `.critical`. [@tech-low-power p.1146]

## Since the book

- **iOS 17:** Apple's migration article describes moving from `ObservableObject` to the Observation framework: mark the wrapper `@Observable` and hold it in `@State` instead of `@StateObject`, so views update only for the properties they read. ([Apple: Migrating from the Observable Object protocol to the Observable macro](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro), checked 2026-12-01)
- **iOS 26:** Both changes have typed messages for `addObserver(of:for:using:)`: `ProcessInfo.PowerStateDidChangeMessage` and `ProcessInfo.ThermalStateDidChangeMessage`. They interoperate with the notification names on this page, which still work; Apple says to read `thermalState` before adding the thermal observer. ([Apple: ProcessInfo.ThermalStateDidChangeMessage](https://developer.apple.com/documentation/foundation/processinfo/thermalstatedidchangemessage), [Apple: ProcessInfo.PowerStateDidChangeMessage](https://developer.apple.com/documentation/foundation/processinfo/powerstatedidchangemessage), checked 2026-12-01)
- **Book gap:** In UIKit, Apple's route is a plain observer: register with `addObserver(_:selector:name:object:)` for `NSProcessInfoPowerStateDidChange` and query `isLowPowerModeEnabled` when it fires. ([Apple: isLowPowerModeEnabled](https://developer.apple.com/documentation/foundation/processinfo/islowpowermodeenabled), checked 2026-12-01)
- **Book gap:** Apple says what to cut per thermal state: at `.fair`, defer background work such as prefetching or index updates; at `.serious`, reduce networking, Bluetooth, location accuracy, CPU and GPU work, frame rate and rendering detail; at `.critical`, cut CPU, GPU and I/O to the minimum needed for interaction and stop using the camera, flash, microphone and speaker if possible. ([Apple: ThermalState.fair](https://developer.apple.com/documentation/foundation/processinfo/thermalstate-swift.enum/fair), [Apple: ThermalState.serious](https://developer.apple.com/documentation/foundation/processinfo/thermalstate-swift.enum/serious), [Apple: ThermalState.critical](https://developer.apple.com/documentation/foundation/processinfo/thermalstate-swift.enum/critical), checked 2026-12-01)

## Related

- [Low Power Mode](low-power-mode.md): what the system turns off and what your app should stop doing
- [Environment variables](environment-variables.md): scheme variables read through `environment`, with the book's `EnvironmentConfig` struct
