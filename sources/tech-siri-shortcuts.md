---
type: source
id: tech-siri-shortcuts
title: "Siri Shortcuts"
book: tech
pages: [1291, 1308]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Siri Shortcuts

Raw text: [raw/chapters/tech-siri-shortcuts.md](../raw/chapters/tech-siri-shortcuts.md) · Digest: [meta/digests/tech-siri-shortcuts.json](../meta/digests/tech-siri-shortcuts.json)

## Summary

App Shortcuts are small actions an app vends to Siri, the Shortcuts app, Spotlight, widgets and other system surfaces. The chapter builds them with the App Intents framework: an `AppIntent` struct with a title, parameters and a `perform()` method, plus one `AppShortcutsProvider` that lists the intents. It covers return types, parameter prompting, tile colors, sharing intents with widgets, dependency injection, ordering, the 10-shortcut limit, `SiriTipView` and hiding widget-only intents. SiriKit appears only for the few domains that still need its predefined intents. It assumes basic SwiftUI and a widget target for the sharing advice.

## Three Key Takeaways

1. App Intents is the current way to build shortcuts on iOS. [@tech-siri-shortcuts p.1308]
2. Offer useful, quick actions so the app's value reaches across the system. [@tech-siri-shortcuts p.1308]
3. Build main flows as App Intents so widgets, shortcuts and the app share them. [@tech-siri-shortcuts p.1308]

## Section map

| Section | Page |
|---|---|
| [Predefined Intents](../raw/chapters/tech-siri-shortcuts.md#p1293) | 1293 |
| [How it Works](../raw/chapters/tech-siri-shortcuts.md#p1293) | 1293 |
| [Tips](../raw/chapters/tech-siri-shortcuts.md#p1298) | 1298 |
| › [Understanding Return Types for Custom Intents](../raw/chapters/tech-siri-shortcuts.md#p1298) | 1298 |
| › [Performing Parameter Resolution](../raw/chapters/tech-siri-shortcuts.md#p1301) | 1301 |
| › [Supply a Color for Spotlight and More](../raw/chapters/tech-siri-shortcuts.md#p1301) | 1301 |
| › [Architecting for Siri Shortcuts](../raw/chapters/tech-siri-shortcuts.md#p1303) | 1303 |
| › [Use App Intents for Common Actions](../raw/chapters/tech-siri-shortcuts.md#p1303) | 1303 |
| › [Designing Shortcuts](../raw/chapters/tech-siri-shortcuts.md#p1305) | 1305 |
| › [Control App Shortcuts Ordering](../raw/chapters/tech-siri-shortcuts.md#p1305) | 1305 |
| › [Handling App Dependencies](../raw/chapters/tech-siri-shortcuts.md#p1306) | 1306 |
| › [Exposing Shortcuts](../raw/chapters/tech-siri-shortcuts.md#p1306) | 1306 |
| › [Marking Intents as Undiscoverable](../raw/chapters/tech-siri-shortcuts.md#p1307) | 1307 |
| [Three Key Takeaways](../raw/chapters/tech-siri-shortcuts.md#p1308) | 1308 |

## Notes

- The `SayPhraseIntent` sample returns `some ProvidesDialog` without `IntentResult`, while the Tips say that omitting `IntentResult` from a multi-type return compiles but never runs `perform()`. [@tech-siri-shortcuts pp.1294-1300]
- The text calls `appShortcuts` a result builder, not an array, but the recap sample on p.1305 returns an array literal from it. [@tech-siri-shortcuts pp.1297-1305]

## Derived pages

<!-- generated:derived -->
- [App Shortcuts](../wiki/app-shortcuts.md) (updated) · topic · pp.1291-1293, pp.1303-1308
- [AppIntent](../wiki/appintent.md) (updated) · api · pp.1293-1295, pp.1298-1301, p.1304, p.1306
- [AppShortcutsProvider](../wiki/appshortcutsprovider.md) (updated) · api · pp.1295-1298, pp.1301-1303, pp.1305-1307
- [Interactive widgets](../wiki/interactive-widgets.md) (updated) · api · pp.1303-1305
- [Surface app content across the system](../wiki/surface-app-content.md) (updated) · playbook · pp.1291-1298
<!-- /generated:derived -->
