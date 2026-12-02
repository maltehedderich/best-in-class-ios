---
type: topic
title: The phases of a cold launch
summary: "A cold launch runs six phases, from dyld to an optional extended phase. Know what your app controls in each: linked libraries, static initializers, first-frame work."
aliases: [dyld, static initializers, libSystemInit, DLOpen, runtime initialization, interface initialization, extended phase, dynamic linker]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-launch-time pp.629-633]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# The phases of a cold launch

A cold launch, where the app is read from disk into memory, is the launch worth improving, and it runs through six phases [@ux-launch-time pp.629-630]. Every launch fix lands in one of them, so knowing the sequence tells you where to look [@ux-launch-time p.629]. The goal and the general launch rules are on [Launch time](launch-time.md).

## Rules

- Do less, and do it in the right place: the more work, the slower the launch, and loading data synchronously in the app delegate is asking for trouble. [@ux-launch-time p.630]
- Remove linked frameworks the app no longer uses. Nobody keeps them on purpose; libraries added over the years are simply forgotten once they stop being relevant. [@ux-launch-time p.631]
- Avoid `DLOpen` and `NSBundleLoad` if you can: loading libraries dynamically probably undoes the gains of dyld's caching. Hard link all dependencies instead. [@ux-launch-time p.631]
- If code follows the static initialization pattern `+[MyAmazingClass load]` → in most cases you can sidestep it with lazy initialization, `+[Class initialize]`. A load method runs on every launch. [@ux-launch-time p.631]
- Look for load methods in third-party dependencies too, not only in your own code. [@ux-launch-time p.632]
- Try not to subclass `UIApplication` or do significant work in a `UIApplicationDelegate` initializer. If you must → no heavy network requests, no blocking the main thread, no huge assets in memory; do that work later, on a background queue. [@ux-launch-time p.632]
- In phases 4 to 6 your own code runs: keep the launch callbacks to the bare minimum, the first view hierarchy flat and simple, and costly loads off the main queue. The callbacks and these rules in full are on [Launch time](launch-time.md). [@ux-launch-time pp.632-633]
- In the extended phase, also watch for any other event that could block interaction; the aim is to be responsive and interactive. [@ux-launch-time p.633]

## How it works

You can affect nearly all six phases; a few, such as `libSystemInit`, have fixed costs you cannot touch [@ux-launch-time p.630]. The phases in order:

| Phase | What happens | What your app controls | Page |
|---|---|---|---|
| 1. System interface initialization | Two parts: `dyld`, the dynamic linker, loads the shared libraries and frameworks; then `libSystemInit` creates the app's low-level components | Linked frameworks and dynamic loading; `libSystemInit` is a fixed system cost | [@ux-launch-time pp.629-631] |
| 2. Static runtime initialization | The Objective-C and Swift runtimes are initialized | Static initializers (`load` methods); otherwise nothing | [@ux-launch-time pp.630-632] |
| 3. Interface initialization | Interface elements are prepared, and `UIApplication` and `UIApplicationDelegate` are created | A `UIApplication` subclass or a heavy delegate initializer | [@ux-launch-time p.630; @ux-launch-time p.632] |
| 4. Application initialization | Delegate callbacks run, and scene delegate methods in scene-based apps; your own code starts to matter | Everything in the launch callbacks; most likely the biggest gains | [@ux-launch-time p.630; @ux-launch-time p.632] |
| 5. Initial frame rendering | The first views are created, laid out and drawn; the usual view lifecycle callbacks run | Number of views, depth of the hierarchy, layout cost | [@ux-launch-time p.630; @ux-launch-time p.633] |
| 6. Extended phase | Optional: app-specific logic between the first frame commit and what the user sees | Main-queue loads, blocking network calls | [@ux-launch-time p.630; @ux-launch-time p.633] |

When the dynamic linker moved to dyld 3, around iOS 13, apps got faster with no work on their side: runtime dependencies are now cached on the system [@ux-launch-time pp.630-631]. The extended phase only happens if your app has code to run between its first frame commit and the final frame [@ux-launch-time p.630].

The launch lifecycle goes much deeper (Grand Central Dispatch policy tuning, sandboxing, eliminating runtime system calls); the book sticks to the basics, which already give quick wins [@ux-launch-time p.633].

## Pitfalls

- `+[MyAmazingClass load]` and `+[Class initialize]` are Objective-C class methods, though the book prints them in Swift code fences. [@ux-launch-time p.631]
- **Not in the book:** what the Swift counterpart of a static `load` initializer is, or how to switch Swift code to lazy initialization; the chapter shows only the Objective-C forms. [@ux-launch-time pp.631-632]
- **Not in the book:** how to find unused linked frameworks, `load` methods or dynamic loading in a project; the chapter says to look but names no tool for it. [@ux-launch-time pp.631-632]

The dyld environment variables that show what the linker does during a launch are on [Measuring launch time](measuring-launch-time.md).

## Since the book

- **Xcode 15:** Mergeable dynamic libraries give release builds launch times similar to static linking while debug builds keep dynamic linking; set `MERGED_BINARY_TYPE` to `automatic` on the app target. Apple still says each embedded third-party framework adds to launch time. ([Apple: Configuring your project to use mergeable libraries](https://developer.apple.com/documentation/xcode/configuring-your-project-to-use-mergeable-libraries), [Apple: Reducing your app’s launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time), checked 2026-12-01)
- **Book gap:** Code that runs before `main()` includes C++ static constructors, Objective-C `+load` methods, functions marked `__attribute__((constructor))` and anything in the `__DATA,__mod_init_func` section; move it later in the life cycle where possible. The dyld Activity instrument in Instruments measures the time spent in static initializers, and the Time Profiler's App Life Cycle timeline splits a launch into process initialization, UIKit initialization, initial scene rendering and initial frame rendering. ([Apple: Reducing your app’s launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time), checked 2026-12-01)

## Related

- [Launch time](launch-time.md): the 400 ms goal, cold and warm launches, the launch callbacks, prewarming
- [Measuring launch time](measuring-launch-time.md): the App Launch template and the dyld diagnostics that show where a phase spends its time
- Playbooks and checklists that use this page: [Launch and scrolling performance checklist](performance-checklist.md), [Build the first-run experience](first-run-experience.md)
