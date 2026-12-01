---
type: api
title: TimelineProvider and the widget building blocks
summary: "A widget is a configuration, a SwiftUI view, an entry model and a provider that returns dated entries with a reload policy. Consider reloading only the kind that changed."
aliases: [TimelineProvider, TimelineEntry, Timeline, getTimeline, Widget, StaticConfiguration, containerBackground, WidgetCenter, reloadTimelines, reloadAllTimelines, getCurrentConfigurations, reload policy, Objective-C shim]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-widgetkit pp.1382-1384, tech-widgetkit pp.1387-1392, tech-widgetkit p.1396, tech-widgetkit pp.1398-1400]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# TimelineProvider and the widget building blocks

A widget has four parts: a `Widget` struct that the app vends (several go in a `WidgetBundle`), a SwiftUI view, a `TimelineEntry` type as the data model, and a `TimelineProvider` that supplies the entries [@tech-widgetkit p.1388]. The book compares them to model, view and controller [@tech-widgetkit p.1388]. When and why to build a widget is on [Widgets](widgets.md).

## When to use

- If a widget shows data that changes over time → return dated entries from the provider and end the timeline with a reload policy. [@tech-widgetkit pp.1382-1383]
- If the app changes data a widget shows → consider reloading just that widget by its kind; reloading all of them is not always wise and can deplete the budget. [@tech-widgetkit p.1399]
- If the content only changes when the user acts → return one entry with the `.never` policy and reload from the app or from the intent; see [Interactive widgets](interactive-widgets.md). [@tech-widgetkit p.1396]
- If the app is Objective-C → wrap `WidgetCenter` in a Swift shim, because those APIs are Swift only. [@tech-widgetkit p.1398]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `Widget` | protocol | One widget the app provides; `WidgetBundle` vends several | [@tech-widgetkit p.1388] |
| `TimelineEntry` | protocol | The data model; it requires a `Date` property, which says when to show the entry | [@tech-widgetkit p.1388; @tech-widgetkit p.1389] |
| `TimelineProvider` | protocol | Supplies a placeholder entry, a snapshot and the timeline | [@tech-widgetkit p.1388] |
| `placeholder(in:)` | method | The entry shown while users browse widgets to add, or when it is first added | [@tech-widgetkit p.1388] |
| `getSnapshot(in:completion:)` | method | Entries that represent the current time and state of the widget | [@tech-widgetkit pp.1388-1389] |
| `getTimeline(in:completion:)` | method | The core of the update mechanism: builds the entries and a `Timeline` | [@tech-widgetkit pp.1389-1390] |
| `Timeline(entries:policy:)` | struct | Holds the entries and says when to build the next timeline | [@tech-widgetkit p.1391] |
| `atEnd`, `.after(Date)`, `.never` | reload policies | New timeline after the last date, after a given date, or only when the app or an intent reloads it | [@tech-widgetkit p.1382; @tech-widgetkit pp.1382-1383] |
| `StaticConfiguration(kind:provider:)` | configuration | A widget with no options for the user | [@tech-widgetkit p.1391] |
| `.supportedFamilies(_:)` | modifier | The sizes on offer; all of them by default | [@tech-widgetkit p.1391] |
| `.configurationDisplayName(_:)`, `.description(_:)` | modifiers | Title and description in the widget gallery | [@tech-widgetkit p.1391] |
| `.containerBackground(_:for:)` | modifier | The widget's background, passed `.fill.tertiary` and `.widget` | [@tech-widgetkit p.1391] |
| `WidgetCenter.shared` | singleton | The entry point for reload requests | [@tech-widgetkit p.1398] |
| `reloadAllTimelines()` | method | Reloads every widget timeline; it can drain the budget | [@tech-widgetkit pp.1398-1399] |
| `reloadTimelines(ofKind:)` | method | Reloads one widget, found by its kind string | [@tech-widgetkit p.1399] |
| `getCurrentConfigurations(_:)` | method | Passes a result with the widgets the user has added; each has a `kind` | [@tech-widgetkit p.1399] |

## Example

The entry and provider of the book's hourly widget; the placeholder and snapshot use the same fixed entry [@tech-widgetkit pp.1388-1390] ([full listing](../raw/chapters/tech-widgetkit.md#p1389)):

```swift
// Adapted from [@tech-widgetkit pp.1389-1390]
struct Provider: TimelineProvider {
    func placeholder(in context: Context) -> ChapterEntry {
        ChapterEntry(date: Date(), book: .Accessibility, chapter: .AXNotifications)
    }
    func getSnapshot(in context: Context,
                     completion: @escaping (ChapterEntry) -> ()) {
        let entry = ChapterEntry(date: Date(), book: .Accessibility, chapter: .AXNotifications)
        completion(entry)
    }
    func getTimeline(in context: Context,
                     completion: @escaping (Timeline<Entry>) -> ()) {
        var entries: [ChapterEntry] = []
        // … loop that appends one entry per hour
        let timeline = Timeline(entries: entries,
                                policy: .atEnd)
        completion(timeline)
    }
}
```

The loop that fills `entries`, one entry per hour with random data [@tech-widgetkit p.1390]:

```swift
// Adapted from [@tech-widgetkit p.1390]
let currentDate = Date()
for hourOffset in 0 ..< 23 {
    let entryDate = Calendar.current.date(byAdding: .hour,
                                          value: hourOffset,
                                          to: currentDate)!
    let (book, chapter) = ChapterEntry.randomData()
    let entry = ChapterEntry(date: entryDate, book: book, chapter: chapter)
    entries.append(entry)
}
```

The `Widget` that ties provider and view together [@tech-widgetkit pp.1391-1392]:

```swift
struct WidgetExample: Widget {
    let kind: String = "WidgetExample"
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: kind,
                            provider: Provider()) { entry in
            WidgetExampleEntryView(entry: entry)
                .containerBackground(.fill.tertiary, for: .widget)
        }
        .supportedFamilies([.systemSmall])
        .configurationDisplayName("Chapter Widget")
        .description("Shows a random book and chapter from the Best-in-Class series.")
    }
}
```

Reload only the widget of one kind from the app [@tech-widgetkit p.1399]:

```swift
func reloadWidgetOf(type: String) {
    WidgetCenter.shared.getCurrentConfigurations { result in
        guard case .success(let widgets) = result else {
            print("No widgets were found.")
            return
        }
        if let match = widgets.first(where: { $0.kind == type }) {
            WidgetCenter.shared.reloadTimelines(ofKind: match.kind)
        }
    }
}
```

An Objective-C app calls `WidgetCenter` through a Swift class marked `@objc` whose class method calls `WidgetCenter.shared.reloadAllTimelines()`, and imports the generated `AppName-Swift.h` header [@tech-widgetkit pp.1398-1399]; [full listing](../raw/chapters/tech-widgetkit.md#p1398).

## Gotchas

- The prose says the timeline holds twenty-four entries, one per hour, but the loop runs `0 ..< 23` and builds 23. [@tech-widgetkit p.1388; @tech-widgetkit p.1390]
- Reloads cost budget: stay within it, or reloads run the risk of being ignored. Reloading every timeline wholesale with `reloadAllTimelines()` is not always the best idea, and it can deplete the budget. [@tech-widgetkit p.1399]
- Some reloads are free: the app is in the foreground or has an active audio or navigation session, the widget runs an app intent or an animation, the locale changes, or Dynamic Type or accessibility settings change. [@tech-widgetkit p.1382]
- A `.never` timeline only refreshes when the app or an intent reloads it. [@tech-widgetkit pp.1382-1383; @tech-widgetkit p.1396]
- The book prints the Objective-C call `[SwiftShims reloadAllWidgets];` inside a `swift` code fence. [@tech-widgetkit pp.1398-1399]
- A `StaticConfiguration` has no options the user can change. Letting them choose the book and chapter needs a dynamic configuration. [@tech-widgetkit p.1391]
- **Not in the book:** the code for a dynamic configuration, and what a `Context` offers beyond being a parameter of the three provider methods. [@tech-widgetkit pp.1388-1391]
- **Not in the book:** how `WidgetBundle` is declared; the page names it and prints no sample. [@tech-widgetkit p.1388]
- **Not in the book:** the declarations of `Book`, with the `allCases` and `chapters()` that `randomData()` calls, and of `BookChapter`, and where the reload helper is called from. [@tech-widgetkit pp.1388-1389; @tech-widgetkit p.1399]

## Since the book

- **iOS 26:** In the clear and tinted Home Screen appearances (Liquid Glass), the system renders widgets in the `accented` rendering mode and removes the widget's background, as it does in StandBy and CarPlay; the widget's views have to read well without it. Details are on [Widgets](widgets.md). ([Apple: Optimizing your widget for accented rendering mode and Liquid Glass](https://developer.apple.com/documentation/widgetkit/optimizing-your-widget-for-accented-rendering-mode-and-liquid-glass), [Apple: Widgets (HIG)](https://developer.apple.com/design/human-interface-guidelines/widgets), checked 2026-12-01)
- **iOS 26:** A server can also ask for a reload with a WidgetKit push notification: a `WidgetPushHandler`, attached with `pushHandler(_:)`, receives the push token. The system budgets these pushes too and reloads as with `reloadAllTimelines()`; they add to timeline updates and do not replace them. ([Apple: Updating widgets with WidgetKit push notifications](https://developer.apple.com/documentation/widgetkit/updating-widgets-with-widgetkit-push-notifications), checked 2026-12-01)
- **Apple docs:** The list of reloads that cost no budget now also includes reloads while the app is the current Now Playing app (`MPNowPlayingInfoCenter`); in StandBy the system refreshes the widget at its own rate, also free. Don't request a reload for locale or appearance changes: the system updates widgets itself. ([Apple: Keeping a widget up to date](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date), checked 2026-12-01)
- **Book gap:** A configurable widget uses `AppIntentConfiguration` with an intent that conforms to `WidgetConfigurationIntent` and an `AppIntentTimelineProvider`; before iOS 17 it used SiriKit intents. Several widgets ship from one extension through a `@main` struct that conforms to `WidgetBundle`. The provider's `Context` (`TimelineProviderContext`) offers `family`, `displaySize`, `isPreview` and `environmentVariants`. ([Apple: Making a configurable widget](https://developer.apple.com/documentation/widgetkit/making-a-configurable-widget), [Apple: WidgetBundle](https://developer.apple.com/documentation/swiftui/widgetbundle), [Apple: TimelineProviderContext](https://developer.apple.com/documentation/widgetkit/timelineprovidercontext), checked 2026-12-01)

## Related

- [Widgets](widgets.md): when to build a widget, the families table and how to test
- [Interactive widgets](interactive-widgets.md): a provider with the `.never` policy and an intent that reloads it
- [App Groups](app-groups.md): the shared container the app and the extension read data from
- [Smart Stack relevance](smart-stack-relevance.md): scoring timeline entries with `TimelineEntryRelevance`
- Playbooks and checklists that use this page: [Widget checklist](widget-checklist.md), [Add a widget](add-a-widget.md)
