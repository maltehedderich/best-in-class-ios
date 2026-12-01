---
type: api
title: Interactive widgets
summary: "A Button or Toggle in a widget runs an App Intent, and the widget then reloads its timeline. The book's sample keeps its counter in an app group's shared defaults."
aliases: [Button(intent:), interactive widget, widget button, widget toggle, intent in a widget]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-widgetkit pp.1382-1385, tech-widgetkit pp.1393-1396, tech-widgetkit p.1406, tech-siri-shortcuts pp.1303-1305]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Interactive widgets

From iOS 17, a widget can run code. Its `Button` and `Toggle` views take an App Intent, run it, and then reload the widget's timeline with an animation [@tech-widgetkit pp.1384-1385]. They are the only interactive views a widget supports [@tech-widgetkit pp.1383-1384]. The book's sample is a counter that the widget's button increments [@tech-widgetkit p.1393].

## When to use

- If the app has a useful, self-contained task → offer it as a widget button or toggle. [@tech-widgetkit p.1406]
- If the same action exists in the app, Siri and a widget → write one App Intent and call it from all of them, so there is a single code path. [@tech-siri-shortcuts pp.1303-1304]
- If you only want a tap to open the app → no intent is needed; widgets have always been able to launch the app. [@tech-widgetkit p.1384]

## Setup

- Enable App Groups on the app target and on the widget extension target, so both read the same user defaults. [@tech-widgetkit p.1393]
- Put the intent and the model it changes where both targets can use them: the sample uses `Counter` and `ExampleIntent` in the app and in the widget extension. [@tech-widgetkit pp.1393-1396] For code that several targets use, the Siri Shortcuts chapter says you should really consider a framework of its own for the model layer and API code. [@tech-siri-shortcuts p.1303]
- Import `AppIntents` in the file that declares the intent and in the widget file. [@tech-widgetkit pp.1393-1395]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `Button(intent:label:)` | initializer | A button that runs an intent; the label closure is the button's content | [@tech-siri-shortcuts p.1304] |
| `Button(intent:) { … }` | initializer | The trailing-closure form the widget sample uses | [@tech-widgetkit p.1396] |
| `Toggle` | view | The other interactive widget view; the pages print no sample | [@tech-widgetkit p.1385] |
| `AppIntent` | protocol | The unit of work, with `title`, `description` and `perform()` | [@tech-widgetkit p.1394] |
| `perform() async throws -> some IntentResult` | method | Runs when the button is tapped; the sample returns `.result()` | [@tech-widgetkit p.1394] |
| `UserDefaults(suiteName:)` | initializer | Opens the app group's shared defaults | [@tech-widgetkit p.1394] |
| `Timeline(entries:policy:)` with `.never` | call | One entry; the timeline reloads when the intent fires or the app reloads it | [@tech-widgetkit pp.1395-1396] |

## Example

The shared model and the intent, in the app target [@tech-widgetkit pp.1393-1394] ([full listing](../raw/chapters/tech-widgetkit.md#p1393)):

```swift
// Adapted from [@tech-widgetkit p.1394]
class Counter {
    private static let sharedDefaults: UserDefaults = UserDefaults(suiteName: "CHANGE_TO_YOUR_APP_GROUP_NAME")!
    static func incrementCount() {
        var count = sharedDefaults.integer(forKey: "count")
        count += 1
        sharedDefaults.set(count, forKey: "count")
    }
    // … currentCount() reads the same key
}
struct ExampleIntent: AppIntent {
    static var title: LocalizedStringResource = "Increment Count"
    static var description = IntentDescription("Increments a shared count with the main app.")
    func perform() async throws -> some IntentResult {
        Counter.incrementCount()
        return .result()
    }
}
```

In the widget extension, the timeline has one entry and never ends on its own; the view passes the intent to a button [@tech-widgetkit pp.1395-1396] ([full listing](../raw/chapters/tech-widgetkit.md#p1395)):

```swift
// Adapted from [@tech-widgetkit pp.1395-1396]
func getTimeline(in context: Context, completion: @escaping (Timeline<Entry>) -> ()) {
    let timeline = Timeline(entries: [SimpleEntry(date: Date(),
                                                  count: "\(Counter.currentCount())")],
                            policy: .never)
    completion(timeline)
}
// …
VStack {
    Text("Count:")
    Text(entry.count)
    Button(intent: ExampleIntent()) {
        Text("Increment Count")
    }
}
.containerBackground(.fill.tertiary, for: .widget)
```

## Gotchas

- Anything but `Button` and `Toggle` is not interactive, and lists do not work. A widget that uses an unsupported view shows a giant red X. [@tech-widgetkit pp.1383-1384]
- The sample uses the same `ExampleIntent` in the app target and in the widget, as the Siri Shortcuts chapter announced: it says the in-app intent button is copied and pasted into a widget. [@tech-widgetkit p.1396; @tech-siri-shortcuts p.1304]
- A reload that comes from the widget running an app intent costs no budget. [@tech-widgetkit p.1382]
- The sample's timeline uses `.never` because the app reloads it, or the reload happens when the button is tapped. [@tech-widgetkit p.1396]
- The app side of the sample re-reads the count from the shared defaults when the scene phase changes, so the app shows what the widget button changed. [@tech-widgetkit pp.1394-1395]
- The book's app sample keeps the placeholder `"CHANGE_TO_YOUR_APP_GROUP_NAME"`; it leaves App Groups off in the sample project because they need a team identifier. [@tech-widgetkit pp.1393-1394]
- **Not in the book:** the pages do not print a `Toggle(intent:)` sample, nor how an intent asks the widget to reload when the app is not running. [@tech-widgetkit pp.1384-1385; @tech-widgetkit p.1396]
- **Not in the book:** the Siri Shortcuts chapter says the in-app `Button(intent:label:)` is copied into a widget later, but the pages cited here print no widget version of it. [@tech-siri-shortcuts p.1304]

## Since the book

- **iOS 27:** An intent can say which process may run it: set `allowedExecutionTargets` to an `IntentExecutionTargets` value (the main app, an App Intents extension, the WidgetKit extension); by default any target may. A widget `Button` can also run `RunSystemShortcutIntent` to open another app or perform an App Shortcut, a custom shortcut or a system action. ([Apple: allowedExecutionTargets](https://developer.apple.com/documentation/appintents/appintent/allowedexecutiontargets), [Apple: RunSystemShortcutIntent](https://developer.apple.com/documentation/appintents/runsystemshortcutintent), [Apple: App Intents updates](https://developer.apple.com/documentation/updates/appintents), checked 2026-12-01)
- **Book gap:** A toggle takes the intent through `Toggle(isOn:intent:label:)`, with a plain `Bool` for `isOn`; it shows its new state at once, before `perform()` finishes. When `perform()` returns, the system reloads the widget's timeline, whether or not the app runs: a button or toggle interaction always guarantees a reload. The intent runs in the widget extension's process unless it opens the app or is, for example, a `LiveActivityIntent` or `AudioPlaybackIntent`. ([Apple: Adding interactivity to widgets and Live Activities](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities), checked 2026-12-01)
- **Book gap:** On a locked device, buttons and toggles stay inactive until the person unlocks it. Of the accessory families, only `accessoryCircular` and `accessoryRectangular` (on iPhone and iPad) can hold them. ([Apple: Adding interactivity to widgets and Live Activities](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities), checked 2026-12-01)

## Related

- [Widgets](widgets.md): when a widget should be interactive, and the unsupported-view rule
- [TimelineProvider and the widget building blocks](timelineprovider.md): entries, reload policies and reloading one widget
- [AppIntent](appintent.md): the protocol behind the intent the button runs
- [App Shortcuts](app-shortcuts.md): the same intent used from Siri and Spotlight
- [App Groups](app-groups.md): the shared defaults suite the counter reads and writes
- Playbooks and checklists that use this page: [Widget checklist](widget-checklist.md), [Add a widget](add-a-widget.md)
