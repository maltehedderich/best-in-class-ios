---
type: checklist
title: Launch and scrolling performance checklist
summary: "Checks for launch and lists: minimal delegate work, no load-time initializers, fair measurement, nothing heavy on the main thread, prefetching, downsampled images."
aliases: [performance review, app performance audit, launch and scroll audit]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-launch-time pp.627-641, ux-scrolling pp.653-675]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Launch and scrolling performance checklist

Run this against an app's launch path and its scrolling lists, in code review and then with Instruments and the Simulator, before a release. The targets behind it are Apple's launch standard of about 400 ms and frames that meet their deadline, 8.33 ms on 120 Hz displays [@ux-launch-time pp.627-628; @ux-scrolling pp.656-657]. Take fix code from the linked pages, which flag the slips in the book's samples, not from the raw chapter.

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app, a device or Instruments; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation.

## Checks

### Launch: code

- [ ] The launch callbacks do the bare minimum (set up critical objects and the interface, then return): in a UIKit app without scenes `UIApplicationWillFinishLaunching` and `UIApplicationDidFinishLaunching`, or with scenes `willConnectToSession`, `sceneWillEnterForeground` and `sceneDidBecomeActive`. **Not in the book:** where a SwiftUI `App` does this work; see the page. [@ux-launch-time p.632] → [Launch time](launch-time.md)
- [ ] Nothing loads synchronously in the app delegate. [@ux-launch-time p.630] → [The phases of a cold launch](cold-launch-phases.md)
- [ ] A scene-based app shares resources between its scenes, since several windows may be created. [@ux-launch-time pp.632-633] → [Launch time](launch-time.md)
- [ ] There is no `UIApplication` subclass and no significant work in a `UIApplicationDelegate` initializer; if there must be, it makes no heavy network request, does not block the main thread and loads no huge assets. [@ux-launch-time p.632] → [The phases of a cold launch](cold-launch-phases.md)
- [ ] The target links no framework the app no longer uses. [@ux-launch-time p.631] → [The phases of a cold launch](cold-launch-phases.md)
- [ ] Dependencies are hard linked; nothing loads libraries dynamically with `DLOpen` or `NSBundleLoad`. [@ux-launch-time p.631] → [The phases of a cold launch](cold-launch-phases.md)
- [ ] No class, in the app or a third-party dependency, uses a static `+load` initializer where lazy `+initialize` would do. **Not in the book:** the Swift counterpart; see the page. [@ux-launch-time pp.631-632] → [The phases of a cold launch](cold-launch-phases.md)
- [ ] The first screen has a flat view hierarchy, few views and no complex layout calculation. [@ux-launch-time p.633] → [Launch time](launch-time.md)
- [ ] After the first frame, costly data loads off the main queue and no network load blocks the user. [@ux-launch-time p.633] → [Launch time](launch-time.md)
- [ ] Files written during launch go into subdirectories of the app's `~/Library`, and data that must be backed up into the application support directory, located through `FileManager`. [@ux-launch-time pp.633-634] → [Launch time](launch-time.md)
- [ ] A test measures launch with `XCTOSSignpostMetric.applicationLaunch`, in the delivery pipeline or run by hand, so launch time is checked as the app grows. [@ux-launch-time p.636] → [Measuring launch time](measuring-launch-time.md)

### Launch: measurement

- [ ] **Run:** Launch times come from a Release build, not Debug. [@ux-launch-time p.635; @ux-launch-time p.637] → [Measuring launch time](measuring-launch-time.md)
- [ ] **Run:** They were taken on the oldest device the app supports, the most common one and a Pro model, in Airplane Mode. [@ux-launch-time p.635] → [Measuring launch time](measuring-launch-time.md)
- [ ] **Run:** Only cold launches were timed; no resume from the app switcher counts as a launch. [@ux-launch-time p.629] → [Launch time](launch-time.md)
- [ ] **Run:** A cold launch reaches the first interactive view in about 400 ms. [@ux-launch-time pp.627-628] → [Launch time](launch-time.md)
- [ ] **Run:** A launch that got a little faster with no code change is read as possible prewarming, not as a win. [@ux-launch-time p.634] → [Launch time](launch-time.md)
- [ ] **Run:** The App Launch template in Instruments shows no main-thread work that takes too long during launch. **Not in the book:** how to read the trace; see the page. [@ux-launch-time pp.637-638] → [Measuring launch time](measuring-launch-time.md)
- [ ] **Run:** Organizer's Launch Time shows no rise over the previous version, once enough data has come in. [@ux-launch-time pp.636-637] → [Measuring launch time](measuring-launch-time.md)

### Main thread

- [ ] SwiftUI and UIKit interface is created and updated on the main thread only. [@ux-scrolling p.657] → [Scrolling performance](scrolling-performance.md)
- [ ] Where network loads, file I/O or other work that needs no input slowed scrolling, moving it to a background queue was considered, and any interface update from there hops back to the main queue. [@ux-scrolling pp.658-659] → [Scrolling performance](scrolling-performance.md)
- [ ] Work was moved off the main thread in response to a bottleneck, not by default, and its quality of service class was chosen for the kind of work. [@ux-scrolling p.659] → [Scrolling performance](scrolling-performance.md)
- [ ] No SwiftUI model has a computed property that `body` reads and that does heavy work, such as downloading and decoding images. [@ux-scrolling pp.664-665] → [Scrolling performance](scrolling-performance.md)
- [ ] Long text is split into parts as far as the interface allows, not put into one view inside a scroll view. [@ux-scrolling p.665] → [Scrolling performance](scrolling-performance.md)

### Lists

- [ ] A collection or table view that loads content per item adopts prefetching (`UICollectionViewDataSourcePrefetching`, set as `prefetchDataSource`), fetches off the main queue and caches the result for the cell. **Not in the book:** a body for the cancel method; see the page. [@ux-scrolling pp.660-661] → [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md)
- [ ] A cell's work is done before its display phase. [@ux-scrolling pp.661-662] → [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md)
- [ ] A SwiftUI list in a `ScrollView` uses a lazy stack (`LazyVStack`) instead of `VStack`; it is the first fix when scrolling falls short. [@ux-scrolling pp.662-663] → [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md)
- [ ] UIKit lists use Auto Layout, unless Instruments proved the solver slow; manual frames and cached heights came after that proof. [@ux-scrolling p.666; @ux-scrolling p.668] → [Cell layout cost and blended layers](cell-layout-and-blending.md)
- [ ] Where cell heights are calculated, they are cached and returned from `heightForRowAt` or the collection view layout. [@ux-scrolling pp.667-668] → [Cell layout cost and blended layers](cell-layout-and-blending.md)
- [ ] Cells and their views are opaque wherever they can be: a cell takes its container's background color instead of `.clear`. [@ux-scrolling pp.668-669] → [Cell layout cost and blended layers](cell-layout-and-blending.md)

### Images

- [ ] Images in scrolling content are downsampled to the size of their view, with `preparingThumbnail(of:)` or `CGImageSourceCreateThumbnailAtIndex`, not assigned at full size. [@ux-scrolling pp.671-674] → [Image decoding and downsampling](image-downsampling.md)
- [ ] Downsampled images are cached. [@ux-scrolling p.674] → [Image decoding and downsampling](image-downsampling.md)
- [ ] Images from the app bundle or the network get extra care; images in asset catalogs are generally optimized already. [@ux-scrolling p.674] → [Image decoding and downsampling](image-downsampling.md)

### Scrolling: running the app

- [ ] **Run:** The Animation Hitches template shows no hitches while the main lists scroll. [@ux-scrolling pp.670-671] → [Scrolling performance](scrolling-performance.md)
- [ ] **Run:** For SwiftUI lists, the SwiftUI template shows no slow frames and no needless `body` invocations. [@ux-scrolling p.663] → [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md)
- [ ] **Run:** With the Simulator's Color Blended Layers on, the lists show as much green and as little red as you can get. [@ux-scrolling pp.669-670] → [Cell layout cost and blended layers](cell-layout-and-blending.md)
- [ ] **Run:** The console logs no warning about interface created on a background thread. [@ux-scrolling p.657] → [Scrolling performance](scrolling-performance.md)

## Related

- [Launch time](launch-time.md): the 400 ms goal and the launch callbacks
- [The phases of a cold launch](cold-launch-phases.md): linked frameworks, static initializers and the delegate initializer
- [Measuring launch time](measuring-launch-time.md): devices, Release builds, XCTest, Organizer and the App Launch template
- [Scrolling performance](scrolling-performance.md): the frame deadline, the main thread and the Animation Hitches template
- [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md): preparing cells early, and lazy stacks in SwiftUI
- [Cell layout cost and blended layers](cell-layout-and-blending.md): manual layout, cached heights and opaque views
- [Image decoding and downsampling](image-downsampling.md): decoded image memory, and how to shrink it
- [Build the first-run experience](first-run-experience.md): the launch as part of the first run
