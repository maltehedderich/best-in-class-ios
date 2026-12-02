---
type: tool
title: "Environment variables"
summary: "Name and value pairs in a scheme, read through ProcessInfo. Use Apple's diagnostic variables and your own flags to force paid features or demo data."
aliases: ["NSZombieEnabled", "LIBDISPATCH_COOPERATIVE_POOL_STRICT", "CI_PRINT_TREE", "EnvironmentConfig", "env vars", "developer feature flags", "ForcePro"]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: ["journal-environment pp.1422-1430", "ux-launch-time pp.639-641"]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Environment variables

An environment variable is a name and a string value that you set per scheme in Xcode and read at runtime from `ProcessInfo` [@journal-environment p.1424; @journal-environment p.1427]. The book uses them for developer switches such as forcing paid features or demo data, and Apple has diagnostic ones of its own [@journal-environment pp.1427-1429].

## When to use

- If you need a developer toggle you can check at any point while the app runs → the author prefers an environment variable to a launch argument; in his opinion it serves the Pro toggle better. [@journal-environment p.1427]
- If you want to unlock paid features while developing → add `ForcePro` with the value `true` and check it before the entitlement check. [@journal-environment pp.1427-1428]
- If you need demo data or a demo team → add a flag and read it from one small config struct. [@journal-environment p.1428]
- If you need to override a system setting for one run (language, string length) → use a [launch argument](launch-arguments.md). [@journal-environment pp.1425-1426]
- If you need to see how dynamic linking behaves during launch → add a `DYLD_` variable. [@ux-launch-time p.640]

## Setup

1. Edit the scheme, then Run → Arguments, and add the pair under Environment Variables. [@journal-environment pp.1422-1423]
2. Fill in the name and the value in the fields Xcode gives you. The book's example is `TZ` with `UTC`. [@journal-environment p.1424]

The variable belongs to that scheme and process, so it cannot slip into a production build [@journal-environment p.1424; @journal-environment p.1427]. Reading it in code is covered by [ProcessInfo](processinfo.md).

## Usage

The difference from a launch argument, as the book draws it [@journal-environment p.1423]:

| | Launch argument | Environment variable |
|---|---|---|
| Entry in Xcode | Not a key and value pair | Name and value fields |
| Name | Starts with a dash | Any name |
| Where it lands | Overrides or adds a `UserDefaults` value for the current process only; removed when the process ends | A `[String:String]` dictionary of strings |

Read every variable through the environment dictionary [@journal-environment p.1427]:

```swift
let flags: [String:String] = ProcessInfo.processInfo.environment
```

The book's Pro toggle checks one flag, then falls back to the real entitlement [@journal-environment p.1428]:

```swift
func checkIsPro() -> Bool {
    if let flag = ProcessInfo.processInfo.environment["ForcePro"],
      flag == "true" {
        return true
    }

    return userManager.entitlements.contains("pro")
}
```

To keep the flags in one place, the book wraps each in a static property of `EnvironmentConfig`. This is the first property; the book repeats the pattern for demo data and a demo team ([full listing](../raw/chapters/journal-environment.md#p1428)). [@journal-environment pp.1428-1429]

```swift
// Adapted from [@journal-environment p.1428]
struct EnvironmentConfig {
    static var shouldForceProStatusOnUser: Bool {
        if let value = ProcessInfo.processInfo.environment["SHOULD_FORCE_PLUS"],
        value == "1" {
            return true
        } else {
            return false
        }
    }
    // …
}
```

The variables the book names [@journal-environment p.1429]:

| Name | Value | Purpose |
|---|---|---|
| `NSZombieEnabled` | `YES` | Find objects you access after they were released |
| `LIBDISPATCH_COOPERATIVE_POOL_STRICT` | `1` | Detect unsafe blocking primitives |
| `_XCAppClipURL` | A URL | Passes the URL to an App Clip; see [Testing App Clips](app-clip-testing-and-size.md) |
| `CI_PRINT_TREE` | `Graph/Output/Options` | Visualize Core Image graphs |

For the dynamic linker, `man dyld` in Terminal lists the variables, and you add them as environment variables in the scheme. The result appears in Xcode's console. The book prints these names (full list: [raw chapter](../raw/chapters/ux-launch-time.md#p640)): `DYLD_PRINT_LIBRARIES`, `DYLD_PRINT_LOADERS`, `DYLD_PRINT_SEARCHING`, `DYLD_PRINT_APIS`, `DYLD_PRINT_BINDINGS`, `DYLD_PRINT_INITIALIZERS`, `DYLD_PRINT_SEGMENTS`, `DYLD_PRINT_ENV`. [@ux-launch-time pp.639-640]

## Tips

- "Environment variable" means something else in SwiftUI: values the framework propagates through the view tree. This page is about the scheme setting. [@journal-environment p.1424]
- Metal and other Apple frameworks document debugging variables; the book says they are easy to miss, so look in the docs of each API. [@journal-environment p.1429]
- The author thinks of an environment variable as something to reach into at any point while the app runs, and of a launch argument as something to check at launch. The book says the two can do similar things but should be thought of separately. [@journal-environment p.1427]
- The book names its Pro flag two ways: `ForcePro` with `true` in the prose and `checkIsPro()`, and `SHOULD_FORCE_PLUS` with `1` in `EnvironmentConfig`. Use the name you set in the scheme. [@journal-environment pp.1427-1428]
- The struct reads `SHOLD_CREATE_DEMO_DATA`, with a missing U, while the next property reads `SHOULD_CREATE_DEMO_TEAM`. The name in code must match the scheme exactly. [@journal-environment p.1428]
- Earlier the book shows the Pro toggle as the launch argument `-EnablePro YES`, then says it is better as an environment variable. [@journal-environment p.1424; @journal-environment p.1427]

## Since the book

- **Book gap:** The scheme's Diagnostics tab has a Zombie Objects option that detects code that tries to access an already released object, and Apple's crash article sends you to the Zombies instrument to find where a zombie came from. Xcode exports the scheme's environment variables before it runs the process, and the Test and Profile actions have an Arguments tab too. ([Apple: Customizing the build schemes for a project](https://developer.apple.com/documentation/xcode/customizing-the-build-schemes-for-a-project), [Apple: Investigating crashes for zombie objects](https://developer.apple.com/documentation/xcode/investigating-crashes-for-zombie-objects), checked 2026-12-01)

## Related

- [Launch arguments](launch-arguments.md): the dash-prefixed sibling, which overrides a `UserDefaults` value for one run of the process
- [Xcode schemes](xcode-schemes.md): the scheme editor and how to keep one scheme per scenario
- [ProcessInfo](processinfo.md): the type that exposes `environment`
- [Testing App Clips and their size](app-clip-testing-and-size.md): `_XCAppClipURL` in use
- [Measuring launch time](measuring-launch-time.md): the dyld diagnostics in the launch context
