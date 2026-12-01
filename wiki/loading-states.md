---
type: topic
title: Loading states
summary: "Loading feedback must be informational, sensible and truthful: a spinner for a few seconds, measurable progress beyond that, and text once a load drags on."
aliases: [determinate loading, indeterminate loading, skeleton UI, shimmer, long-running load, background updates, loading feedback]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-loading-states pp.722-725, ux-loading-states pp.728-733]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Loading states

Apps fetch from the network and load large data sets, so loading will happen, and it will sometimes fail. The goal is to make the wait tolerable and informative, and to report a failure gracefully [@ux-loading-states p.722]. Use this page to choose between determinate and indeterminate loading and to word the feedback; the controls themselves are on [Loading controls](loading-controls.md).

## Rules

- Make loading informational: if you can tell people how far along the load is, do. [@ux-loading-states p.722]
- Make it sensible: place the indicator by the weight of the task. A load that needs no front-and-center indicator can sit somewhere like a toolbar; a load of data critical to the app should likely get a more prominent one. [@ux-loading-states p.723]
- Make it truthful: the indicator must match the work done. Never show it 80% full when the task is 10% done; get as close to the real figure as you can. [@ux-loading-states p.723]
- Prefer determinate loading, which shows what is done and what is left. If the load may take longer than 10 seconds → determinate is the only way, or the app seems broken or frozen. [@ux-loading-states pp.723-724]
- If the load takes only a few seconds (a feed or list fetched when the app opens) → an indeterminate spinner is fine; determinate detail, and the text that usually comes with it, can distract. [@ux-loading-states p.729]
- If a longer load cannot measure bytes → chunk the work into countable operations. Four data sets to fetch give four steps, each a quarter of the progress. [@ux-loading-states p.729]
- Pair chunked progress with a label that updates as each chunk finishes ("2 of 4 workouts loaded"), move the bar in step. You can animate it too, so it moves smoothly instead of jumping. [@ux-loading-states p.729]
- If a load runs past about five seconds → tell people it is still moving, with text or a count such as "2 of 6 Workouts". Plan for this even when you do not expect slow loads. [@ux-loading-states p.732]
- Word loading labels for people, not programmers: "860 kilobytes fetched of 23,434 kilobytes" means little to most. Use Foundation's formatters so counts and sizes read right ("1 item left", "3 mb"); see [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md). [@ux-loading-states pp.732-733]
- Avoid the load altogether where you can: fetch updates in the background with iOS's background APIs, so people return to content and not to a spinner. [@ux-loading-states p.733]
- Be careful with skeleton UI. Its placeholders do not represent the data that arrives (four or five shimmering blocks, then two results with other heights), and some people take them for interactive content. The book calls it opinionated: if you still want it after weighing this, use it. [@ux-loading-states pp.730-732]
- Treat these as suggestions, not laws. Safari uses determinate loading for pages that usually load in a second or two, because a slow network can stretch that to five or ten seconds. [@ux-loading-states pp.729-730]
- Drive determinate indicators from one or more `Progress` objects; the code for both frameworks is on [Progress, ProgressView and UIProgressView](progress.md). [@ux-loading-states p.733]

## How it works

| Style | What it shows | Use when | The book's example | Page |
|---|---|---|---|---|
| Determinate | How much is done and how much is left | Progress is measurable, or the load may pass 10 seconds | A bar filling above "Sending..."; the line under Safari's address bar | [@ux-loading-states pp.723-725] |
| Indeterminate | Only that something is loading | Loads of a few seconds | A spinner beside "Checking for Update..." | [@ux-loading-states p.724; @ux-loading-states p.729] |
| Skeleton UI | Lines and shapes that shimmer in place of content; a form of indeterminate loading | Only after weighing its drawbacks | Slack and Facebook | [@ux-loading-states p.730] |

- Indeterminate loading is the most common kind on iOS. It suits long loads less well, and it is sometimes paired with a label for context. [@ux-loading-states p.724]
- Widget placeholders look like skeleton UI but are not the same: their shapes match the finished widget nearly one to one, and they mask private data. [@ux-loading-states p.731]
- The standard loading controls avoid skeleton UI's drawbacks because they claim nothing about the coming interface: a spinner says only that something is being fetched. [@ux-loading-states pp.731-732]

## Implementation

The cited pages show no SwiftUI code for a delayed label. Progress-driven indicators for both frameworks are on [Progress, ProgressView and UIProgressView](progress.md).

### UIKit

The book's sketch for a slow load: start loading, and if it is still running after five seconds, show a hidden label [@ux-loading-states p.732]; [full listing](../raw/chapters/ux-loading-states.md#p732). See Pitfalls before you copy it.

```swift
private func kickoffLoad() {
loader.begin()

DispatchQueue.main.asyncAfter(deadline: .now() + 5.0) { [weak self] in
        guard loader.isLoading else { return }
        self?.loadingText.isHidden = false
    }
}
```

## Pitfalls

- The delayed-label sketch calls `loader.begin()` and reads `loader.isLoading`, but the `Loader` class on p.733 declares `start()` and neither of those. The closure also uses `loader` without `self` while it captures `[weak self]`, so as printed it probably does not compile. Not compiled here. [@ux-loading-states pp.732-733]
- The thresholds do not line up, and the book does not reconcile them: determinate is the only way past 10 seconds (p.724), a spinner suits a few seconds (p.729), and text should appear after about five seconds (p.732). [@ux-loading-states p.724; @ux-loading-states p.729; @ux-loading-states p.732]
- A progress bar used for a quick load feels heavy and out of place; see [Loading controls](loading-controls.md). [@ux-loading-states p.725]
- The book prints "determinant" and "indeterminant" for determinate and indeterminate. [@ux-loading-states pp.723-724]
- **Not in the book:** the section "Handling Failures and Empty States" stops after half a sentence. Beyond reporting a failure gracefully, the chapter gives no design or code for a failed load. The empty case is on [Empty states](empty-states.md). [@ux-loading-states p.722; @ux-loading-states pp.728-729]
- **Not in the book:** p.733 points to iOS's APIs for loading data in the background but does not name them or show how to use them. [@ux-loading-states p.733]

## Since the book

- **HIG:** The Loading page says to show something as soon as possible and to consider placeholder text, graphics or animations while content loads, replacing them as it arrives: a softer line than the book's caution about skeleton UI. ([Apple: Loading](https://developer.apple.com/design/human-interface-guidelines/loading), checked 2026-12-01)
- **Book gap:** For a failed load, Apple recommends `ContentUnavailableView` wherever content cannot be shown, a network error included, and the HIG says that when a process stalls, give feedback that helps people understand the problem and what they can do about it. ([Apple: ContentUnavailableView](https://developer.apple.com/documentation/swiftui/contentunavailableview), [Apple: Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators), checked 2026-12-01)
- **Book gap:** To keep content fresh in the background, schedule a short refresh with the Background Tasks framework's `BGAppRefreshTaskRequest`, or handle it in SwiftUI with a scene's `backgroundTask(_:action:)`. ([Apple: Background Tasks](https://developer.apple.com/documentation/backgroundtasks), [Apple: BGAppRefreshTaskRequest](https://developer.apple.com/documentation/backgroundtasks/bgapprefreshtaskrequest), [Apple: backgroundTask(_:action:)](https://developer.apple.com/documentation/swiftui/scene/backgroundtask(_:action:)), checked 2026-12-01)
- **iOS 26:** Long work that a person starts in the foreground can continue in the background as a `BGContinuedProcessingTask`, requested with `BGContinuedProcessingTaskRequest` from that person's action; the system shows its progress in a Live Activity, and the task must report progress. ([Apple: BGContinuedProcessingTask](https://developer.apple.com/documentation/backgroundtasks/bgcontinuedprocessingtask), [Apple: BGContinuedProcessingTaskRequest](https://developer.apple.com/documentation/backgroundtasks/bgcontinuedprocessingtaskrequest), checked 2026-12-01)

## Related

- [Loading controls](loading-controls.md): progress bar, refresh control or activity indicator, and when each fits
- [Progress, ProgressView and UIProgressView](progress.md): modelling the work and binding it to the indicator in SwiftUI and UIKit
- [Reloading data](reloading-data.md): the indicator plus a short animation when the data arrives
- [Empty states](empty-states.md): what to show when the load returns nothing
- [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md): counts, sizes and plurals in loading labels
- [Variable-value symbols](sf-symbols-variable-value.md): symbols that fill with a value, another way to show progress
- [Widgets](widgets.md): the widget placeholders the book contrasts with skeleton UI
- [Polish a list screen](polish-a-list-screen.md): loading feedback as one step of finishing a list
- [Data import and export](data-import-and-export.md): where import and export go, progress and supported formats
- [Feedback and reinforcement](feedback-and-reinforcement.md): confirming actions, showing status and offering a way back
- [NSBundleResourceRequest](nsbundleresourcerequest.md): requesting and releasing tagged on-demand assets
- [On-demand resources](on-demand-resources.md): tagging assets that download after install
