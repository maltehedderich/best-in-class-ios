---
type: api
title: Progress, ProgressView and UIProgressView
summary: "Model work with a Progress object and bind it to ProgressView in SwiftUI or to UIProgressView through observedProgress."
aliases: [Progress, ProgressView, UIProgressView, observedProgress, completedUnitCount, totalUnitCount, "publisher(for:)"]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-loading-states pp.733-736]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Progress, ProgressView and UIProgressView

`Progress` is the object that tells a loading indicator how much of the work is done; one or more of them can aggregate several loading operations [@ux-loading-states p.733]. SwiftUI's `ProgressView` takes a `Progress` and updates itself, label included; UIKit's `UIProgressView` follows one through `observedProgress`, and any text is up to you [@ux-loading-states pp.733-735].

## When to use

- If you show determinate loading → model the work with `Progress` and hand it to the system indicator. [@ux-loading-states p.733]
- If the UI is SwiftUI → pass the `Progress` to `ProgressView`; it updates itself and adds a text label. [@ux-loading-states p.733]
- If the UI is UIKit → set the bar's `observedProgress`, and observe `completedUnitCount` with Combine if you want text as well. [@ux-loading-states p.735]
- If the work may need to stop → `Progress` can be cancelled and paused, and it reports lifecycle events such as cancellation and completion. [@ux-loading-states p.735]

Which kind of loading, and which control: see [Loading states](loading-states.md) and [Loading controls](loading-controls.md).

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `Progress(totalUnitCount:)` | initializer | The work to do, in units; the sample uses 100 | [@ux-loading-states p.733] |
| `completedUnitCount` | property of `Progress` | Units done so far; the sample adds one per timer tick | [@ux-loading-states pp.733-734] |
| `ProgressView(_:)` | SwiftUI view | Shows a `Progress` and updates with it, with a text label | [@ux-loading-states pp.733-734] |
| `UIProgressView(progressViewStyle: .bar)` | UIKit view | A progress bar in the bar style | [@ux-loading-states p.734] |
| `observedProgress` | property of `UIProgressView` | The `Progress` the bar follows | [@ux-loading-states p.735] |
| `publisher(for: \.completedUnitCount)` | method | A Combine publisher of the completed count, for your own text | [@ux-loading-states p.735] |
| `AnyCancellable` | Combine type | Holds the subscriptions; the samples keep them in `subs` | [@ux-loading-states pp.733-735] |

## Example

Both samples share the book's `Loader`, in which a Combine timer adds one unit of 100 every tenth of a second [@ux-loading-states pp.733-734]; [full listing](../raw/chapters/ux-loading-states.md#p733).

```swift
class Loader: ObservableObject {
    private var subs: [AnyCancellable] = []
    var work: Progress = Progress(totalUnitCount: 100)

    func start() {
        subs.forEach { $0.cancel() }
        subs.removeAll()
        Timer.publish(every: 0.10, on: .main, in: .default)
            .autoconnect()
            .sink { [weak self] tick in
                let current = self?.work.completedUnitCount ?? 0
                self?.work.completedUnitCount = current + 1
        }
        .store(in: &subs)
    }
}
```

### SwiftUI

`ProgressView` takes the `Progress` directly [@ux-loading-states p.734]:

```swift
struct LoadingStatesFig1View: View {
    @StateObject private var loader = Loader()

    var body: some View {
        VStack(spacing: 8.0) {
            Text("Downloading Workouts")
            ProgressView(loader.work)
        }
        .padding()
        .onAppear {
            loader.start()
        }
    }
}
```

### UIKit

The bar follows the same `Loader` through `observedProgress` [@ux-loading-states pp.734-735]; [full listing](../raw/chapters/ux-loading-states.md#p734).

```swift
// Adapted from [@ux-loading-states pp.734-735]
class LoadingStatesFig1ViewController: BaseSampleViewController {
    private let progressBar = UIProgressView(progressViewStyle: .bar)
    private let loader = Loader()

    override func viewDidLoad() {
        super.viewDidLoad()
        view.addSubview(progressBar)
        progressBar.translatesAutoresizingMaskIntoConstraints = false
        progressBar.observedProgress = loader.work
        // …
        loader.start()
    }
}
```

For text next to the bar, subscribe to the completed count [@ux-loading-states p.735]:

```swift
private var subs: [AnyCancellable] = []

// In initializer or viewDidLoad:
loader.work.publisher(for: \.completedUnitCount).sink { completedWork in
    // Update UI with completedWork
}
.store(in: &subs)
```

## Gotchas

- Text feedback differs: `ProgressView` adds a label by itself, while with `UIProgressView` you manage any text yourself. [@ux-loading-states p.733; @ux-loading-states p.735]
- The sample's timer never stops: it keeps adding units after `completedUnitCount` reaches `totalUnitCount`, and nothing cancels it at completion. [@ux-loading-states pp.733-734]
- `work` is a plain property of an `ObservableObject`, not `@Published`; the book relies on `ProgressView` updating "according to its progress". [@ux-loading-states pp.733-734]
- The UIKit sample reuses the SwiftUI sample's `Loader` and centers a 260-point-wide bar with Auto Layout. [@ux-loading-states pp.734-735]
- **Not in the book:** p.733 says several `Progress` objects can aggregate loading operations, and p.735 says they can be cancelled, paused and observed for cancellation and completion. Neither page prints how: no code aggregates, cancels, pauses or observes completion. [@ux-loading-states p.733; @ux-loading-states p.735]
- **Not in the book:** the samples drive `Progress` from a timer only. How to feed it from a real download or from chunks of work is not shown. [@ux-loading-states pp.733-735]

## Since the book

- **iOS 17:** SwiftUI supports Swift Observation: Apple's migration guide replaces `ObservableObject` with the `Observable()` macro and `StateObject` with `State`. `ObservableObject` and `StateObject` are not deprecated. ([Apple: Migrating from the Observable Object protocol to the Observable macro](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro), [Apple: StateObject](https://developer.apple.com/documentation/swiftui/stateobject), [Apple: ObservableObject](https://developer.apple.com/documentation/combine/observableobject), checked 2026-12-01)
- **Book gap:** Aggregate work as a tree: give a parent `Progress` children with `addChild(_:withPendingUnitCount:)`; its `fractionCompleted` updates continuously, its `completedUnitCount` only when a child finishes. A download's `URLSessionTask` has its own `progress` to add as a child. Halt with `cancel()`, `pause()` and `resume()`, and react in `cancellationHandler`, `pausingHandler` and `resumingHandler`. ([Apple: Progress](https://developer.apple.com/documentation/foundation/progress), [Apple: URLSessionTask.progress](https://developer.apple.com/documentation/foundation/urlsessiontask/progress), checked 2026-12-01)
- **iOS 27:** Foundation adds `ProgressManager`, a progress type with a total and a completed count; `subprogress(assigningCount:)` on `Progress` hands part of its units to a child `ProgressManager`. `Progress` itself is not deprecated. ([Apple: ProgressManager](https://developer.apple.com/documentation/foundation/progressmanager), [Apple: subprogress(assigningCount:)](https://developer.apple.com/documentation/foundation/progress/subprogress(assigningcount:)), checked 2026-12-01)

## Related

- [Loading states](loading-states.md): when determinate loading is worth it, chunking work, and labels
- [Loading controls](loading-controls.md): progress bar against refresh control and activity indicator
- [NSBundleResourceRequest](nsbundleresourcerequest.md): download progress for on-demand resources
- Playbooks that use this page: [Polish a list screen](polish-a-list-screen.md)
