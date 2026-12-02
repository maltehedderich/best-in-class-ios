---
type: playbook
title: Add a widget
summary: "From an empty extension to a shipped widget: entry model, provider and reload policy, a view per family, shared data, interactivity, then a callout so users find it."
aliases: [build a widget, create a widget extension, WidgetKit setup]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-widgetkit pp.1378-1406]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Add a widget

When this playbook is done, the app ships one widget that shows timely information from a timeline, has a layout for each size it offers, shares data with the app, and that people know how to add. Reach for it when an app gets its first widget; people now expect third-party apps to support them [@tech-widgetkit p.1380]. The book's approach throughout: start small, then go deep and wide [@tech-widgetkit p.1398].

## Before you start

- Settle what the first widget does with the book's three questions: what quick, useful information can it show, should people act on it, and which sizes fit. Build the one widget those answers describe, and expand it later. [@tech-widgetkit p.1400]
- If people should act on the widget → do step 7; it needs iOS 17 or later. Otherwise skip step 7. [@tech-widgetkit pp.1384-1385]
- If the data changes on a schedule, like the book's chapter that changes every hour → step 4 returns dated entries and ends with `atEnd` or `.after(Date)`. If it only changes when the user acts or the app changes it → step 4 returns one entry with `.never`, and steps 7 and 8 trigger the reloads. [@tech-widgetkit pp.1382-1383; @tech-widgetkit p.1396]
- If the app is UIKit → the widget is still written in SwiftUI; widgets are built with SwiftUI only. [@tech-widgetkit p.1381]
- If the app is Objective-C → step 8 reaches `WidgetCenter` through a Swift shim. [@tech-widgetkit p.1398]
- If users should choose what the widget shows → it needs a dynamic configuration instead of the static one in step 5. **Not in the book:** the code for it; see [TimelineProvider and the widget building blocks](timelineprovider.md). [@tech-widgetkit p.1391]

## Steps

1. **Add a WidgetKit extension target.** A widget is its own extension, so the usual extension rules apply: models and data code in a framework or Swift package that the app and the extension both use will help. [@tech-widgetkit p.1381] See [Widgets](widgets.md).
2. **Share data through an app group.** Enable App Groups on the app target and on the widget extension target, then read and write the shared values through `UserDefaults(suiteName:)`. [@tech-widgetkit pp.1393-1394] **Not in the book:** how to create and name the group identifier; see [App Groups](app-groups.md).
3. **Model an entry.** Define a struct that adopts `TimelineEntry`. The protocol requires a `date`, which tells WidgetKit when to show the entry; the rest is your own data. [@tech-widgetkit p.1388] See [TimelineProvider and the widget building blocks](timelineprovider.md).
4. **Write the provider and pick a reload policy.** A `TimelineProvider` supplies a placeholder entry for the widget gallery, a snapshot, and the timeline: dated entries plus a policy for what happens after the last one, `atEnd`, `.after(Date)` or `.never`. [@tech-widgetkit pp.1382-1383; @tech-widgetkit p.1388] Ask for the fewest updates that keep the widget useful: every update spends from a budget, and the system has the final say. [@tech-widgetkit pp.1381-1382] See [TimelineProvider and the widget building blocks](timelineprovider.md) and [Widgets](widgets.md).
5. **Declare the widget.** A `Widget` struct with a `kind` string returns a `StaticConfiguration(kind:provider:)` that builds the view, and sets `.supportedFamilies`, `.configurationDisplayName` and `.description`. Without `.supportedFamilies`, every size is on offer. [@tech-widgetkit p.1391] Several widgets go in a `WidgetBundle`. [@tech-widgetkit p.1388] **Not in the book:** how a `WidgetBundle` is declared; see [TimelineProvider and the widget building blocks](timelineprovider.md).
6. **Build a view per size, with the signed-out and empty states first.** Before it lays out content, the view checks for a signed-out user and for empty data and shows a view for each; then it switches on `widgetFamily` from the environment. [@tech-widgetkit pp.1397-1398] Only `Button` and `Toggle` are interactive and lists don't work at all; an unsupported view shows a giant red X. [@tech-widgetkit pp.1383-1384] See [Widgets](widgets.md). **Not in the book:** the case names of the families other than small, medium and large; see [Widgets](widgets.md).
7. **Make it interactive (iOS 17 and later).** Give a `Button` or `Toggle` an App Intent; the widget runs it, and the timeline reloads with an animation. [@tech-widgetkit pp.1384-1385] If the content only changes when the user acts, end the timeline with `.never`, as the book's counter sample does: the app or the button tap reloads it. The sample keeps the count in the app group's shared defaults and uses the same intent in the app target and in the widget. [@tech-widgetkit pp.1382-1383; @tech-widgetkit pp.1393-1396] See [Interactive widgets](interactive-widgets.md). **Not in the book:** a `Toggle` sample; see [Interactive widgets](interactive-widgets.md).
8. **Consider reloading only the widget that changed.** When the app changes data a widget shows, consider reloading just that widget by its kind with `WidgetCenter.shared.reloadTimelines(ofKind:)`. `reloadAllTimelines()` is not always wise: it can deplete the budget, and reloads past it risk being ignored. An Objective-C app calls `WidgetCenter` through a Swift shim, because those APIs exist only in Swift. [@tech-widgetkit pp.1398-1399] See [TimelineProvider and the widget building blocks](timelineprovider.md).
9. **Help it rise in Smart Stacks.** Optional. Donate the intent that powers the widget when people run it often, declare a `RelevantIntent` for a time that matters later, or give entries a `TimelineEntryRelevance` score. [@tech-widgetkit pp.1402-1405] See [Smart Stack relevance](smart-stack-relevance.md).
10. **Consider telling people the widget exists.** Widgets can still be tricky to set up, so the author thinks a callout, a tip or something similar that says the app has widgets, and even how to add one, is a good idea. [@tech-widgetkit pp.1400-1402] See [Widgets](widgets.md).
11. **Grow it later.** Once the first widget works, add sizes, more or less information, configuration options, and places such as StandBy. [@tech-widgetkit p.1400] See [Widgets](widgets.md).

## Done when

- The widget shows in the gallery under its display name and description. [@tech-widgetkit p.1391]
- It can be added with the steps Buffer's in-app widget guide lists: press and hold the Home Screen, tap +, scroll to the app and choose a widget. [@tech-widgetkit p.1402]
- No size it offers shows the red X. [@tech-widgetkit p.1384]
- A signed-out user and empty data each get their own view. [@tech-widgetkit p.1397]
- Data the app changes reaches the widget after a reload of its kind, and an interactive widget shows the new value after its button runs. [@tech-widgetkit p.1396; @tech-widgetkit p.1399]
- The [Widget checklist](widget-checklist.md) passes.

## Since the book

- **iOS 26:** Step 6: in the clear and tinted Home Screen appearances (Liquid Glass), the system renders the widget in the `accented` rendering mode, removes its background and tints its content white. Read `widgetRenderingMode` from the environment, adjust the layout for that mode, and group views with `widgetAccentable(_:)`; see [Widgets](widgets.md). ([Apple: Optimizing your widget for accented rendering mode and Liquid Glass](https://developer.apple.com/documentation/widgetkit/optimizing-your-widget-for-accented-rendering-mode-and-liquid-glass), checked 2026-12-01)
- **iOS 27:** Step 7: an intent can restrict which process runs it with `allowedExecutionTargets` (the main app, an App Intents extension or a WidgetKit extension); by default any target may. See [Interactive widgets](interactive-widgets.md). ([Apple: allowedExecutionTargets](https://developer.apple.com/documentation/appintents/appintent/allowedexecutiontargets), checked 2026-12-01)
- **iOS 26:** Step 8: a server can also ask for a reload with a WidgetKit push notification (`WidgetPushHandler`), which reloads timelines like `reloadAllTimelines()`. The system budgets these pushes too; they add to timeline updates and do not replace them. See [TimelineProvider and the widget building blocks](timelineprovider.md). ([Apple: Updating widgets with WidgetKit push notifications](https://developer.apple.com/documentation/widgetkit/updating-widgets-with-widgetkit-push-notifications), checked 2026-12-01)
- **Apple docs:** Step 9: Apple's Smart Stack article lists only relevance scores on timeline entries and donated intents as clues on iPhone and iPad; `RelevantIntent` with `RelevantIntentManager` is a clue for Apple Watch only. See [Smart Stack relevance](smart-stack-relevance.md). ([Apple: Increasing the visibility of widgets in Smart Stacks](https://developer.apple.com/documentation/widgetkit/widget-suggestions-in-smart-stacks), checked 2026-12-01)
- **iOS 18:** Done when (adding the widget): Apple's guide adds a widget through Edit, not a + button: touch and hold the Home Screen background until the apps jiggle, tap Edit, then Add Widget. See [Widgets](widgets.md). ([Apple Support: Add, edit, and remove widgets on iPhone](https://support.apple.com/guide/iphone/add-edit-and-remove-widgets-iphb8f1bf206/ios), checked 2026-12-01)

## Related

- [Widgets](widgets.md): what a widget is for, the sizes and where each appears, the production view, how to test
- [TimelineProvider and the widget building blocks](timelineprovider.md): entry, provider, reload policies, the configuration, reloading by kind
- [Interactive widgets](interactive-widgets.md): buttons and toggles that run App Intents, and the shared counter sample
- [App Groups](app-groups.md): the shared defaults the app and the extension both read
- [Smart Stack relevance](smart-stack-relevance.md): donations, relevant intents and relevance scores
- [AppIntent](appintent.md): the intent a widget button runs
- [Widget checklist](widget-checklist.md): reviewing the finished widget
- [Surface app content across the system](surface-app-content.md): when a widget is the right surface, and when another one is
