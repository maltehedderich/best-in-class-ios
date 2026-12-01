---
type: source
id: tech-widgetkit
title: "WidgetKit"
book: tech
pages: [1378, 1406]
frameworks: [swiftui]
ingested: 2026-11-30
---

# WidgetKit

Raw text: [raw/chapters/tech-widgetkit.md](../raw/chapters/tech-widgetkit.md) · Digest: [meta/digests/tech-widgetkit.json](../meta/digests/tech-widgetkit.json)

## Summary

WidgetKit puts glanceable, timely app content on the Home Screen, Lock Screen, StandBy, Today View, watchOS and macOS through a separate widget extension built only with SwiftUI. The chapter explains the timeline model (`TimelineProvider`, `TimelineEntry`, reload policies and the system-controlled update budget), the available widget families and where each one appears, and iOS 17 interactivity through App Intents. It walks through a static widget that refreshes hourly and an interactive counter widget that shares state through an app group. The tips cover Swift shims for Objective-C apps, reloading single widgets, shipping an iterative first version, in-app widget guides, and raising a widget's rank in Smart Stacks with intent donation and relevance scores. It assumes SwiftUI, extension targets and App Intents basics.

## Three Key Takeaways

1. Use widgets to surface timely information from the app. [@tech-widgetkit p.1406]
2. Offer useful, self-contained tasks as interactive widgets. [@tech-widgetkit p.1406]
3. A widget does not need every size; design for the use case first and pick sizes accordingly. [@tech-widgetkit p.1406]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-widgetkit.md#p1381) | 1381 |
| [Tips](../raw/chapters/tech-widgetkit.md#p1398) | 1398 |
| › [Objective-C Shims](../raw/chapters/tech-widgetkit.md#p1398) | 1398 |
| › [Selectively Reload Widgets](../raw/chapters/tech-widgetkit.md#p1399) | 1399 |
| › [Take an Iterative Approach to Widgets](../raw/chapters/tech-widgetkit.md#p1400) | 1400 |
| › [Widget Tips and Callouts](../raw/chapters/tech-widgetkit.md#p1400) | 1400 |
| › [Increasing Visibility in Smart Stacks](../raw/chapters/tech-widgetkit.md#p1402) | 1402 |
| [Three Key Takeaways](../raw/chapters/tech-widgetkit.md#p1406) | 1406 |

## Notes

- The prose says the sample timeline holds twenty-four entries, one per hour, but the loop runs `0 ..< 23` and so builds 23. [@tech-widgetkit p.1390]
- The chapter points to "the App Shortcuts chapter" for App Intents; the only matching chapter in Book Four is the Siri Shortcuts chapter. [@tech-widgetkit p.1385]
- The Calendar-widget screenshot labels each size in monospaced text that the author added, and the sizes are not to scale. [@tech-widgetkit p.1386]
- The size table splits across two pages; its last two rows (accessory rectangular and inline) continue on the next page. [@tech-widgetkit pp.1386-1387]

## Derived pages

<!-- generated:derived -->
- [Widgets](../wiki/widgets.md) (updated) · topic · pp.1378-1387, p.1391, pp.1396-1398, pp.1400-1402
- [App Groups](../wiki/app-groups.md) · api · pp.1393-1396
- [Interactive widgets](../wiki/interactive-widgets.md) (updated) · api · pp.1382-1385, pp.1393-1396, p.1406
- [Smart Stack relevance](../wiki/smart-stack-relevance.md) (updated) · api · pp.1402-1406
- [TimelineProvider and the widget building blocks](../wiki/timelineprovider.md) (updated) · api · pp.1382-1384, pp.1387-1392, p.1396, pp.1398-1400
- [Add a widget](../wiki/add-a-widget.md) (updated) · playbook · pp.1378-1406
- [Surface app content across the system](../wiki/surface-app-content.md) (updated) · playbook · pp.1378-1382
- [Widget checklist](../wiki/widget-checklist.md) (updated) · checklist · pp.1378-1406
<!-- /generated:derived -->
