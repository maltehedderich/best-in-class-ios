---
type: topic
title: App Shortcuts
summary: "Vend a few quick, self-contained actions as App Intents. Share the intent code between app, widget and Siri, order the shortcuts on purpose, and keep to ten at most."
aliases: [Siri Shortcuts, App Intents, SiriKit, Shortcuts app, shortcut limit, isDiscoverable, predefined intents]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-siri-shortcuts pp.1291-1293, tech-siri-shortcuts pp.1303-1308]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# App Shortcuts

App Shortcuts are small, contained tasks that your app offers to the system. They show their worth when people chain them, run them from an automation, or meet them in places across iOS [@tech-siri-shortcuts pp.1291-1292]. They work across Apple's platforms and are available as soon as the app is installed: from Siri's suggestions, the Shortcuts app, Spotlight and widgets [@tech-siri-shortcuts p.1292]. The book builds them with the App Intents framework and leaves SiriKit, donations and the visual intent editor aside [@tech-siri-shortcuts p.1292].

## Rules

- Build your own shortcuts with the App Intents framework. [@tech-siri-shortcuts p.1292; @tech-siri-shortcuts p.1308]
- If the action belongs to a SiriKit domain (media, messaging, payments, car commands, lists and notes, workouts, VoIP calls) → use SiriKit's predefined intents; for some of them that is the only way. [@tech-siri-shortcuts p.1293]
- Offer at most 10 App Shortcuts. [@tech-siri-shortcuts p.1305]
- Not everything should be a shortcut. Apple recommends benchmarking each candidate by three criteria: it stands on its own, it works without opening the app, and it is quick and uncomplicated. [@tech-siri-shortcuts p.1305]
- Give each intent a single responsibility, so the same intent can serve other places too, such as Live Activity code. [@tech-siri-shortcuts p.1305]
- Order the shortcuts on purpose: the order the provider returns them in is the order Spotlight and the Shortcuts app show. A new shortcut probably belongs first, unless the existing ones stay more relevant. [@tech-siri-shortcuts p.1305]
- Consider moving the model layer, API utilities and data fetching into their own framework that the app, widget and intent targets share; then no target needs shims or copied models. [@tech-siri-shortcuts p.1303]
- The author thinks it wise, without being dogmatic about architecture, to make the intent the single entry point for a common action: the app's button, the widget's button and Siri all run the same intent. [@tech-siri-shortcuts pp.1303-1304]
- If an intent needs an object from the app, such as a data access layer → register it when the app initializes and inject it into the intent; if the intents also run in a widget, you'll likely need to register it in the `WidgetBundle` too. The API is on [AppIntent](appintent.md). [@tech-siri-shortcuts p.1306]
- Tell users the shortcuts exist: show a `SiriTipView`, and link to the app's actions in the Shortcuts app with `ShortcutsLink()`. Both are on [AppShortcutsProvider](appshortcutsprovider.md). [@tech-siri-shortcuts pp.1306-1307]
- If an intent only makes sense inside one widget (a quote toggle) → set `isDiscoverable` to false, so the system stops surfacing it in Core Spotlight, suggestions and elsewhere. [@tech-siri-shortcuts p.1307]

## How it works

The book's vocabulary [@tech-siri-shortcuts p.1292]:

| Term | Meaning |
|---|---|
| App Shortcut | A shortcut your app vends |
| Intent | Basically one Siri Shortcut: a predefined one, or more often your own |
| Action | What each of your intents is called; actions run in Spotlight, Siri, Shortcuts, widgets and more |
| Shortcuts app | Where people string the shortcuts together into their own workflows |

A shortcut starts with a struct that adopts the `AppIntent` protocol [@tech-siri-shortcuts p.1293]. How to write it is on [AppIntent](appintent.md); how one provider hands the intents to the system is on [AppShortcutsProvider](appshortcutsprovider.md).

SiriKit's predefined domains, as the book lists them [@tech-siri-shortcuts p.1293]:

| Domain | Intents |
|---|---|
| Media | Add to a playlist, search for media |
| Messaging | Send a message in Messages or a similar app |
| Payments | Send or receive money |
| Car Commands | CarPlay and other in-car actions, unlocking the doors for one |
| Lists and Notes | Reminders, edits in the Notes app |
| Workouts | Start or pause a workout |
| VoIP Calls | Start a VoIP call |

Widgets can hold buttons and toggles, and what they do runs through your intents, so the demo's "Say a Phrase" intent can run from a widget button [@tech-siri-shortcuts p.1303]. People can also open the app and ask Siri what they can do there; Siri lists every App Shortcut the app provides [@tech-siri-shortcuts p.1307].

## Implementation

The cited pages show no UIKit code; p.1307 only names `SiriTipUIView` and `ShortcutsUIButton` as the UIKit counterparts [@tech-siri-shortcuts p.1307].

### SwiftUI

With App Intents imported, `Button` takes an intent in its initializer, so the app runs the same intent that the widget and Siri run [@tech-siri-shortcuts p.1304]. The whole view is on [AppIntent](appintent.md); a widget's `Button(intent:)` is on [Interactive widgets](interactive-widgets.md).

```swift
// Adapted from [@tech-siri-shortcuts p.1304]
Button(intent: SayPhraseIntent(phrase: phrase), label: {
    Text("Speak Phrase")
})
```

An intent that only serves one widget keeps out of the system's suggestions [@tech-siri-shortcuts p.1307]:

```swift
struct ToggleQuoteIntent: AppIntent {
    static var isDiscoverable: Bool = false
    // Rest of app intent code
}
```

## Pitfalls

- **Not in the book:** p.1293 names the SiriKit domains, but the chapter shows no SiriKit code and does not say how to adopt a predefined intent. [@tech-siri-shortcuts p.1293]
- **Not in the book:** p.1306 says you'll likely need to register dependencies in the `WidgetBundle` as well, but prints no widget-side registration. [@tech-siri-shortcuts p.1306]
- **Not in the book:** p.1304 says this button is copied into a widget later, but prints no widget version of it. [@tech-siri-shortcuts p.1304]

## How to test

- Open the app and ask Siri what you can do here: it should list every App Shortcut the app provides. [@tech-siri-shortcuts p.1307]
- Look at the shortcuts in Spotlight and in the Shortcuts app: they should appear in the order the provider returns them. [@tech-siri-shortcuts p.1305]

Breaking on `perform()` while an intent runs from the Shortcuts app is on [AppIntent](appintent.md).

## Since the book

- **HIG, 2026-06:** For functionality common to many apps, the HIG now says to consider adopting app schemas (`AppIntent(schema:)` and the other App schema domains macros), so Siri and Apple Intelligence can surface the actions without individual App Shortcuts. Keep App Shortcuts for unique features or content no schema covers; the limit of 10 per app still holds. ([Apple: App Shortcuts (HIG)](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts), [Apple: App schema domains](https://developer.apple.com/documentation/appintents/app-schema-domains), checked 2026-12-01)
- **Apple docs:** Apple now describes SiriKit, Intents and IntentsUI as legacy support and points modern Siri and Apple Intelligence integration to App Intents. App schema domains (since iOS 18) cover audio, messages, notes, reminders, phone and other areas; Apple lists no schema domain for payments, car commands or workouts. ([Apple: SiriKit](https://developer.apple.com/documentation/sirikit), [Apple: App schema domains](https://developer.apple.com/documentation/appintents/app-schema-domains), [Apple: AppIntent(schema:)](https://developer.apple.com/documentation/appintents/appintent(schema:)), checked 2026-12-01)
- **HIG:** Put the most generally useful shortcuts first; once people use them, the system reorders them to favor the ones they use most. ([Apple: App Shortcuts (HIG)](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts), checked 2026-12-01)
- **Book gap:** App Shortcuts require `isDiscoverable` to be true for the intents they use; an intent set to false can still run from the app's UI or a widget. ([Apple: isDiscoverable](https://developer.apple.com/documentation/appintents/appintent/isdiscoverable), checked 2026-12-01)

## Related

- [AppIntent](appintent.md): the intent struct, its parameters, return types and dependencies
- [AppShortcutsProvider](appshortcutsprovider.md): phrases, short titles, symbols, tile colors, the Siri tip and the Shortcuts link
- [Interactive widgets](interactive-widgets.md): the same intent behind a widget's button or toggle
- [Surface app content across the system](surface-app-content.md): App Shortcuts next to Spotlight, widgets and quick actions
- [Accessibility shortcuts for testing](accessibility-shortcuts.md): ready-made Siri Shortcuts that toggle accessibility features
- [Widgets](widgets.md): timelines, the refresh budget and a first widget
