---
type: api
title: Smart Stack relevance
summary: "Raise a widget's rank in Smart Stacks by donating intents, declaring relevant intents for a time or place, and scoring timeline entries."
aliases: [IntentDonationManager, RelevantIntentManager, RelevantIntent, TimelineEntryRelevance, Smart Stack, intent donation, relevance score]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-widgetkit pp.1402-1406]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Smart Stack relevance

Three ways tell iOS when a widget is the best one to show in a Smart Stack: donate the intent that powers the widget, declare an intent that will be relevant later, or give timeline entries a relevance score. Each suits a different situation [@tech-widgetkit p.1402].

## When to use

- If users run the same intent over and over and a widget uses it → donate it, with `IntentDonationManager` or `donate()` on the intent. A widget already in a Smart Stack is more likely to rise to the top; if it is not in one, the system will likely suggest it. [@tech-widgetkit p.1403]
- If an intent will matter later today, such as a game that starts in the evening → declare a `RelevantIntent` with a date range. [@tech-widgetkit pp.1403-1404]
- If the widget's own entries differ in importance over time → give each entry a `TimelineEntryRelevance` score. [@tech-widgetkit p.1405]
- If you want the widget only in Smart Stacks → know that a manual donation reaches further: the system may also surface the intent in Spotlight, as a Lock Screen shortcut, on the Siri watch face and more. [@tech-widgetkit p.1403]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `IntentDonationManager.shared` | singleton | Donates an intent that powers a widget | [@tech-widgetkit p.1402] |
| `donate(intent:)` | async throwing method | Donates through the manager | [@tech-widgetkit pp.1402-1403] |
| `donate()` | async throwing method on `AppIntent` | The same donation without the manager | [@tech-widgetkit p.1403] |
| `RelevantIntent(_:widgetKind:relevance:)` | initializer | An intent, the widget kind it belongs to, and when it is relevant | [@tech-widgetkit p.1404] |
| `.date(from:to:)` | relevance value | A start and end time for the relevance window | [@tech-widgetkit p.1404] |
| `RelevantIntentManager.shared` | singleton | Receives the relevant intents | [@tech-widgetkit p.1404] |
| `updateRelevantIntents(_:)` | async throwing method | Sends an array of relevant intents | [@tech-widgetkit p.1404] |
| `TimelineEntryRelevance(score:)` | struct | A score for one entry; you pick the scale, such as 1-10 or 1-100 | [@tech-widgetkit p.1405] |
| `relevance` | property of a `TimelineEntry` | Returns an optional `TimelineEntryRelevance` | [@tech-widgetkit p.1405] |

## Example

Donate an intent that powers a widget, then the shorter form on the intent itself [@tech-widgetkit pp.1402-1403] ([full listing](../raw/chapters/tech-widgetkit.md#p1402)):

```swift
// Adapted from [@tech-widgetkit pp.1402-1403]
func donateIntent() async {
    let manager = IntentDonationManager.shared
    let intent = ExampleIntent()

    do {
        let _ = try await manager.donate(intent: intent)
    } catch {
        print(error.localizedDescription)
    }
}
// … the second form replaces the manager lines with:
//     let _ = try await intent.donate()
```

Declare an intent that becomes relevant between 19:00 and 21:00 [@tech-widgetkit pp.1403-1404] ([full listing](../raw/chapters/tech-widgetkit.md#p1404)):

```swift
// Adapted from [@tech-widgetkit p.1404]
func donateIntent() async {
    let intent = FavoriteTeamScoreIntent()
    // … builds startTime (19:00) and endTime (21:00) from the calendar
    let gameIntent = RelevantIntent(intent,
                                    widgetKind: "WidgetExample",
                                    relevance: .date(from: startTime, to: endTime))
    let manager = RelevantIntentManager.shared

    do {
        let _ = try await manager.updateRelevantIntents([gameIntent])
    } catch {
        print(error.localizedDescription)
    }
}
```

Score the entries; a game day outranks a game week, and a bye week scores zero [@tech-widgetkit p.1405]:

```swift
struct FavoriteTeamEntry: TimelineEntry {
    let date: Date
    let status: GameStatus
    let team: Team
    var relevance: TimelineEntryRelevance? {
        switch status {
        case .isGameday:
            return .init(score: 10)
        case .isGameWeek:
            return .init(score: 5)
        case .isByeWeek:
            return .init(score: 0)
        }
    }
```

## Gotchas

- The `TimelineEntryRelevance` sample ends without the closing brace of the struct, where the listing meets the page break; it is printed that way. [@tech-widgetkit pp.1405-1406]
- The `RelevantIntent` sample runs ahead of the event: the book says the code fires in the morning, before the game. [@tech-widgetkit p.1404]
- The two donation samples are both named `donateIntent()`; they are alternatives, not one function. [@tech-widgetkit pp.1403-1404]
- The relevant-intent sample passes the widget's kind (`"WidgetExample"`) as `widgetKind`, so the string has to match the widget's `kind`. [@tech-widgetkit p.1404]
- **Not in the book:** where to call the donation (the book says "as you see fit" while users navigate), how the system weighs the three signals against each other, and whether a score outside the entry's own timeline matters. [@tech-widgetkit pp.1403-1405]
- **Not in the book:** the bodies of `FavoriteTeamScoreIntent`, `GameStatus` and `Team`, and how a relevance score maps to a place in the stack. [@tech-widgetkit pp.1404-1405]

## Since the book

- **Apple docs:** Apple's Smart Stack article lists only two clues for iPhone and iPad: a relevance score (and duration) on timeline entries, and donated intents. `RelevantIntent` with `RelevantIntentManager`, and the provider's `relevance()` callback, are clues for Apple Watch only; RelevanceKit, which supplies `RelevantContext`, says its API has no effect on other platforms. Don't count on the book's relevant-intent sample to move a widget in an iPhone or iPad Smart Stack. ([Apple: Increasing the visibility of widgets in Smart Stacks](https://developer.apple.com/documentation/widgetkit/widget-suggestions-in-smart-stacks), [Apple: RelevanceKit](https://developer.apple.com/documentation/relevancekit), checked 2026-12-01)
- **iOS 26:** `RelevantContext.date(from:to:)`, the relevance value the sample passes, is deprecated; use `date(interval:kind:)` or `date(range:kind:)`. ([Apple: date(from:to:)](https://developer.apple.com/documentation/relevancekit/relevantcontext/date(from:to:)), checked 2026-12-01)
- **Book gap:** For a donation to raise a widget, the intent conforms to `PredictableIntent`; for a configurable widget, its `predictionConfiguration` maps the intent's values to the widget's parameters. Donate only after the person completes the action in the app, and delete donations that no longer apply. ([Apple: Increasing the visibility of widgets in Smart Stacks](https://developer.apple.com/documentation/widgetkit/widget-suggestions-in-smart-stacks), [Apple: IntentDonationManager](https://developer.apple.com/documentation/appintents/intentdonationmanager), checked 2026-12-01)
- **Book gap:** WidgetKit compares scores only relative to each other, across all of the provider's timelines, so keep one scale; a score of 0 or lower means the widget is not relevant and is never rotated to the top. The score is one factor among others the system weighs. ([Apple: Increasing the visibility of widgets in Smart Stacks](https://developer.apple.com/documentation/widgetkit/widget-suggestions-in-smart-stacks), [Apple: TimelineEntryRelevance](https://developer.apple.com/documentation/widgetkit/timelineentryrelevance), checked 2026-12-01)

## Related

- [Widgets](widgets.md): when a widget is worth building, and why one useful widget comes first
- [TimelineProvider and the widget building blocks](timelineprovider.md): the entries and kinds that the relevance APIs refer to
- [AppIntent](appintent.md): the intents that get donated
- Playbooks and checklists that use this page: [Widget checklist](widget-checklist.md), [Add a widget](add-a-widget.md)
