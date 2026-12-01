---
type: source
id: tech-spotlight
title: "Spotlight Search"
book: tech
pages: [1325, 1338]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Spotlight Search

Raw text: [raw/chapters/tech-spotlight.md](../raw/chapters/tech-spotlight.md) · Digest: [meta/digests/tech-spotlight.json](../meta/digests/tech-spotlight.json)

## Summary

Spotlight integration makes an app's content searchable on the device without opening the app. The chapter centers on two APIs, Core Spotlight (`CSSearchableItemAttributeSet`, `CSSearchableItem`, `CSSearchableIndex`) and `NSUserActivity`, and on when to use each or both together. It shows how to index items, handle the taps that arrive from Spotlight in UIKit and SwiftUI, link the two APIs through a shared identifier, and then covers tips on content types, thumbnails, updating the index, reindexing during development and continuing a search inside the app. It assumes basic familiarity with user activities, scene delegates and uniform type identifiers.

## Three Key Takeaways

1. Lift the app's content in Spotlight results by taking part in Spotlight suggestions. [@tech-spotlight p.1338]
2. Decide deliberately between Core Spotlight and user activity, or use both when each adds something. [@tech-spotlight p.1338]
3. Keep the index in sync with the app's current data. [@tech-spotlight p.1338]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-spotlight.md#p1327) | 1327 |
| [Tips](../raw/chapters/tech-spotlight.md#p1333) | 1333 |
| › [Generalized Content Types](../raw/chapters/tech-spotlight.md#p1333) | 1333 |
| › [Provide Thumbnails](../raw/chapters/tech-spotlight.md#p1334) | 1334 |
| › [Handle Changing Data](../raw/chapters/tech-spotlight.md#p1334) | 1334 |
| › [Index Debugging](../raw/chapters/tech-spotlight.md#p1335) | 1335 |
| › [Continuing Searches In-App](../raw/chapters/tech-spotlight.md#p1336) | 1336 |
| [Three Key Takeaways](../raw/chapters/tech-spotlight.md#p1338) | 1338 |

## Notes

- Takeaway 1 speaks of "Spotlight suggestions", a term the chapter body never uses; the nearest content is the search-weight boost and Siri Suggestions that come from combining both APIs. [@tech-spotlight pp.1331-1338]
- The explanation of `uniqueIdentifier` and `domainIdentifier` calls both "the former", and `domainIdentifier` is misspelled once; the intended meaning is a per-item unique value versus an app-specific grouping value. [@tech-spotlight p.1328]
- The first sample assigns `displayName = title`, but no `title` is defined in it. [@tech-spotlight p.1328]
- The user-activity sample assigns `activity.attributeSet`, while the linked sample uses `activity.contentAttributeSet`; both print `keywords` with `as! Set` and no type parameter. [@tech-spotlight pp.1330-1333]
- The update sample passes `docID` values to `indexSearchableItems`, whereas the earlier samples pass `CSSearchableItem` values. [@tech-spotlight p.1335]
- The prose puts the query-continuation handling in the app delegate's `application(_:willContinueUserActivityWithType:)`, but the sample implements it in the scene delegate's `scene(_:continue:)`. [@tech-spotlight pp.1336-1337]
- The names of the two reindex actions appear only in the Settings screenshot, which is partly cut off. [@tech-spotlight p.1336]

## Derived pages

<!-- generated:derived -->
- [Spotlight search](../wiki/spotlight.md) (updated) · topic · pp.1325-1327, pp.1329-1334, pp.1336-1338
- [Content types and custom UTTypes](../wiki/uttype.md) (updated) · api · pp.1333-1334
- [Core Spotlight indexing](../wiki/cssearchableindex.md) (updated) · api · pp.1327-1329, pp.1333-1336
- [NSUserActivity](../wiki/nsuseractivity.md) (updated) · api · pp.1329-1331
- [Where launches and hand-ins arrive](../wiki/scene-entry-points.md) (updated) · api · pp.1328-1329
- [Route every entry point through one function](../wiki/route-user-activities.md) (updated) · playbook · pp.1328-1329
- [Surface app content across the system](../wiki/surface-app-content.md) (updated) · playbook · pp.1325-1333
<!-- /generated:derived -->
