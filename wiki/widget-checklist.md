---
type: checklist
title: Widget checklist
summary: "Checks for a widget: content is glanceable, reloads respect the budget, every supported family has a layout, signed-out and empty states exist, users are told it exists."
aliases: [widget review, widget QA, widget release check]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-widgetkit pp.1378-1406]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Widget checklist

Run this against a widget extension and the app code that feeds it, in code review or on a device, before the widget ships. Building one step by step is [Add a widget](add-a-widget.md).

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the widget running on a device or in the Simulator; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Purpose and scope

- [ ] The widget shows information that is useful and timely enough to act on. [@tech-widgetkit p.1381] → [Widgets](widgets.md)
- [ ] The first version is one widget in the sizes its content needs, not every size in every place at once. [@tech-widgetkit p.1400; @tech-widgetkit p.1406] → [Widgets](widgets.md)
- [ ] `.supportedFamilies` lists the sizes the widget is designed for; without it, every size is on offer. [@tech-widgetkit p.1391] → [TimelineProvider and the widget building blocks](timelineprovider.md)
- [ ] The configuration sets `.configurationDisplayName` and `.description` for the widget gallery. [@tech-widgetkit p.1391] → [TimelineProvider and the widget building blocks](timelineprovider.md)
- [ ] If users choose what the widget shows, it uses a dynamic configuration, not `StaticConfiguration`. **Not in the book:** the code for a dynamic configuration; see [TimelineProvider and the widget building blocks](timelineprovider.md). [@tech-widgetkit p.1391] → [TimelineProvider and the widget building blocks](timelineprovider.md)

### Timeline and reloads

- [ ] The entry type adopts `TimelineEntry` and carries the `date` on which to show it. [@tech-widgetkit p.1388] → [TimelineProvider and the widget building blocks](timelineprovider.md)
- [ ] The provider supplies a placeholder, a snapshot and a timeline. [@tech-widgetkit p.1388] → [TimelineProvider and the widget building blocks](timelineprovider.md)
- [ ] The reload policy fits how the data changes: `atEnd` or `.after(Date)` for data on a schedule, `.never` when only the app or an intent changes it. [@tech-widgetkit pp.1382-1383; @tech-widgetkit p.1396] → [TimelineProvider and the widget building blocks](timelineprovider.md)
- [ ] The timeline asks for the fewest updates that keep the widget useful, whether that is once a day or once a minute. [@tech-widgetkit pp.1381-1382] → [Widgets](widgets.md)
- [ ] **Consider:** The app reloads one widget by its kind with `reloadTimelines(ofKind:)` rather than every widget with `reloadAllTimelines()`, which can deplete the budget. [@tech-widgetkit p.1399] → [TimelineProvider and the widget building blocks](timelineprovider.md)
- [ ] An Objective-C app reaches `WidgetCenter` through a Swift shim. [@tech-widgetkit p.1398] → [TimelineProvider and the widget building blocks](timelineprovider.md)

### Shared data

- [ ] The app target and the widget extension both have App Groups enabled and read the same `UserDefaults(suiteName:)` suite. [@tech-widgetkit pp.1393-1394] → [App Groups](app-groups.md)
- [ ] **Consider:** Models and data code live in a framework or Swift package that the app and the extension share; the book says that will help. [@tech-widgetkit p.1381] → [Widgets](widgets.md)

### Layout and states

- [ ] Before it lays out content, the view checks for a signed-out user and shows a sign-in view instead. [@tech-widgetkit p.1397] → [Widgets](widgets.md)
- [ ] Empty data shows its own view. [@tech-widgetkit p.1397] → [Widgets](widgets.md)
- [ ] The view reads `widgetFamily` from the environment and gives each supported size a layout that fits it. [@tech-widgetkit p.1385; @tech-widgetkit pp.1397-1398] → [Widgets](widgets.md)
- [ ] The only interactive views are `Button` and `Toggle`, and the widget uses no list. [@tech-widgetkit pp.1383-1384] → [Widgets](widgets.md)
- [ ] **Run:** No supported size shows the giant red X that marks an unsupported view. [@tech-widgetkit p.1384] → [Widgets](widgets.md)
- [ ] **Run:** If the widget links to the app, tapping it opens the app. **Not in the book:** how a tap leads to a particular screen; see [Widgets](widgets.md). [@tech-widgetkit p.1384] → [Widgets](widgets.md)

### Interactivity

- [ ] Every button or toggle in the widget runs an App Intent; this interactivity needs iOS 17 or later. [@tech-widgetkit pp.1384-1385] → [Interactive widgets](interactive-widgets.md)
- [ ] **Consider:** The state an intent changes lives where both the app and the widget read it; the book's sample keeps it in the app group's shared defaults. [@tech-widgetkit pp.1393-1394] → [Interactive widgets](interactive-widgets.md)
- [ ] The tasks the widget offers are useful and self-contained. [@tech-widgetkit p.1406] → [Interactive widgets](interactive-widgets.md)
- [ ] **Run:** Tapping the widget's button changes the data, and the widget reloads with the new value. [@tech-widgetkit p.1384; @tech-widgetkit p.1396] → [Interactive widgets](interactive-widgets.md)

### Discovery and Smart Stacks

- [ ] **Consider:** The app tells people it has widgets, and even how to add them, with a callout, a tip or something similar; the author thinks it a good idea. [@tech-widgetkit pp.1400-1402] → [Widgets](widgets.md)
- [ ] **Run:** The widget can be added with the steps Buffer's in-app widget guide lists: press and hold the Home Screen, tap +, scroll to the app and choose a widget. [@tech-widgetkit p.1402] → [Widgets](widgets.md)
- [ ] An intent that people run over and over and that powers the widget is donated, through `IntentDonationManager` or `donate()` on the intent. [@tech-widgetkit pp.1402-1403] → [Smart Stack relevance](smart-stack-relevance.md)
- [ ] **Consider:** An intent that will matter at a known later time is declared as a `RelevantIntent` with that date range. [@tech-widgetkit pp.1403-1404] → [Smart Stack relevance](smart-stack-relevance.md)
- [ ] **Consider:** Entries whose importance changes over time carry a `TimelineEntryRelevance` score. [@tech-widgetkit p.1405] → [Smart Stack relevance](smart-stack-relevance.md)

## Since the book

- **iOS 26:** The `widgetFamily` layout item: in the clear and tinted Home Screen appearances (Liquid Glass), the system renders the widget in the `accented` rendering mode, removes its background and tints its content white. Read `widgetRenderingMode` from the environment, adjust the layout for that mode, and group views with `widgetAccentable(_:)`; see [Widgets](widgets.md). ([Apple: Optimizing your widget for accented rendering mode and Liquid Glass](https://developer.apple.com/documentation/widgetkit/optimizing-your-widget-for-accented-rendering-mode-and-liquid-glass), checked 2026-12-01)
- **Apple docs:** The `RelevantIntent` item: Apple's Smart Stack article lists only relevance scores on timeline entries and donated intents as clues on iPhone and iPad; `RelevantIntent` with `RelevantIntentManager` is a clue for Apple Watch only. See [Smart Stack relevance](smart-stack-relevance.md). ([Apple: Increasing the visibility of widgets in Smart Stacks](https://developer.apple.com/documentation/widgetkit/widget-suggestions-in-smart-stacks), checked 2026-12-01)
- **iOS 18:** The **Run:** item on adding the widget: Apple's guide adds a widget through Edit, not a + button: touch and hold the Home Screen background until the apps jiggle, tap Edit, then Add Widget. See [Widgets](widgets.md). ([Apple Support: Add, edit, and remove widgets on iPhone](https://support.apple.com/guide/iphone/add-edit-and-remove-widgets-iphb8f1bf206/ios), checked 2026-12-01)

## Related

- [Add a widget](add-a-widget.md): building the widget step by step, and fixing a failed item in context
- [Widgets](widgets.md): purpose, sizes, signed-out and empty states, the red X, telling users
- [TimelineProvider and the widget building blocks](timelineprovider.md): entries, reload policies, the configuration, reloading by kind
- [Interactive widgets](interactive-widgets.md): buttons and toggles backed by App Intents
- [App Groups](app-groups.md): the shared defaults suite
- [Smart Stack relevance](smart-stack-relevance.md): donations, relevant intents and scores
