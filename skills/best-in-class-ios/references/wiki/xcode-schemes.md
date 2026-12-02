---
type: tool
title: "Xcode schemes"
summary: "A scheme stores settings per action: build, run, test, profile, analyze, archive. Extra schemes can cover a language you test, each store you ship to, or a team's streamlined setup."
aliases: ["build scheme", "scheme editor", "Edit Scheme", "Find Implicit Dependencies", "main thread checker", "test plans", "default Instruments template", "Wait for the executable to be launched"]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: ["journal-schemes pp.1448-1453", "journal-intro p.1421", "tech-quick-actions pp.1354-1355"]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Xcode schemes

A scheme can manage one target or several, and every scheme can do different things: it holds one set of settings per action (Build, Run, Test, Profile, Analyze, Archive) [@journal-schemes pp.1448-1450]. The book's uses for extra schemes: larger organizations set them up to streamline development, indies keep one per store, and the author most often uses one to pass launch arguments and change the simulator's language [@journal-schemes p.1448; @journal-schemes p.1453].

## When to use

- If you test another language often → make a scheme with a language [launch argument](launch-arguments.md), so you skip the Settings app. [@journal-schemes p.1448]
- If you need to debug code that runs while the app launches, such as a Home Screen quick action → make the Run action wait for the executable. [@tech-quick-actions pp.1354-1355]
- If you need pushes from APNS during a test → run with the Release build configuration. [@journal-schemes p.1451]
- If you always profile with the same Instruments template → set it once under Profile. [@journal-schemes pp.1451-1452]
- If your team ships to several stores or needs streamlined setups → keep one scheme per case. [@journal-schemes p.1453] For a region, see [Testing other languages and regions](testing-localization.md).

## Setup

1. Open the scheme menu in the toolbar. It lists your schemes, then Edit Scheme..., New Scheme... and Manage Schemes.... [@journal-schemes p.1449]
2. Pick Edit Scheme. The left list shows the six actions, each with a build configuration; the tabs on the right differ by action. [@journal-schemes pp.1449-1450]
3. Duplicate Scheme and Manage Schemes are also in the editor, with a Shared checkbox. [@journal-schemes p.1450]

A new project starts with one scheme, and each new target, a widget extension for instance, gets its own. One scheme can build several targets. [@journal-schemes p.1448]

## Usage

| Action | What you set there | Page |
|---|---|---|
| Build | Build order (parallel, or manual) and Find Implicit Dependencies | [@journal-schemes p.1450] |
| Run | Tasks before and after a build, launch arguments, environment variables, LLDB init file, build configuration, diagnostics, options | [@journal-schemes p.1451] |
| Test | The target for the XCTest suite, the build configuration and the test plan | [@journal-schemes p.1451] |
| Profile | The build configuration and the default Instruments template for Product → Profile | [@journal-schemes pp.1451-1452] |
| Analyze | One option: the build configuration, Debug or Release | [@journal-schemes p.1452] |
| Archive | The build configuration, the archive name, and a way to reveal it in the Organizer | [@journal-schemes pp.1452-1453] |

To debug an app launch that something else triggers, such as a quick action, choose Edit Scheme → Run → Info → Launch and check "Wait for the executable to be launched". LLDB then attaches when the process starts, so you can set a breakpoint anywhere in the app's lifecycle, for example in `scene(_:willConnectTo:options:)`. [@tech-quick-actions pp.1354-1355]

## Reading the result

| What you set | What it does | What to do | Page |
|---|---|---|---|
| Manual build order | Builds the target's dependencies in the listed order; this can make builds slower, and the book calls it deprecated | Build in parallel unless a legacy setup forces otherwise | [@journal-schemes p.1450] |
| Find Implicit Dependencies | On by default; gives Xcode more information about a target's dependencies, so it can speed up and schedule builds | Leave on | [@journal-schemes p.1450] |
| Diagnostics: main thread checker, memory tools, address sanitizer | Runtime checks; they affect build times and LLDB | Turn them off when finished | [@journal-schemes p.1451] |
| Profile → Instruments set to Time Profiler | Instruments opens with that template | Pick the one you use most; default is the template chooser | [@journal-schemes pp.1451-1452] |

## Tips

- Run → Info can name LLDB files that your debug sessions use. [@journal-schemes p.1451]
- Run → Arguments is where launch arguments and environment variables go; see the entry on them. [@journal-schemes p.1451]
- Build configurations such as Debug or Release are chosen per action. [@journal-schemes p.1451]
- The Options tab can launch the app with state restoration, and set a working directory. [@journal-schemes p.1452]
- Learning schemes from a colleague saved the author time for over a decade; the book treats a custom scheme as a skill worth passing on. [@journal-intro p.1421]
- The book's tour uses a new Mac app project. [@journal-schemes p.1449]
- **Not in the book:** how to create and attach a test plan; p.1451 only says the Test action is where you manage it. [@journal-schemes p.1451]

## Since the book

- **Xcode 16:** A new project asks for a Testing System: Swift Testing with XCTest UI tests, or XCTest for unit and UI tests. Xcode adds a "Tests" and a "UITests" target either way. ([Apple: Adding tests to your Xcode project](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project), checked 2026-12-01)
- **Apple docs:** The push environment follows the `aps-environment` entitlement, which Xcode sets from the provisioning profile: a development profile uses `development` (sandbox), a production profile and TestFlight use `production`. Apple ties it to the profile, not to the build configuration. ([Apple: APS Environment Entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/aps-environment), checked 2026-12-01)
- **Book gap:** Xcode creates a default test plan with all tests of the scheme's test targets. Edit it with Product > Scheme > Edit Test Plan, add one with Product > Test Plan > New Test Plan, and pick the scheme's default under Manage Test Plans. Since Xcode 16 a plan can select Swift Testing tests by tag. ([Apple: Improving code assessment by organizing tests into test plans](https://developer.apple.com/documentation/xcode/organizing-tests-to-improve-feedback), checked 2026-12-01)

## Related

- [Launch arguments](launch-arguments.md): what to type under Arguments Passed On Launch
- [Environment variables](environment-variables.md): the name and value pairs of the same tab
- [Testing other languages and regions](testing-localization.md): the per-region scheme in context
- [Measuring launch time](measuring-launch-time.md): Release builds, the App Launch template in Instruments and the dyld variables
- [Home Screen quick actions](quick-actions.md): the launch-debugging case
- [Development assets](development-assets.md): another per-target Xcode setting
