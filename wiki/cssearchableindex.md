---
type: api
title: Core Spotlight indexing
summary: Build an attribute set and a searchable item and add it to the index. Delete or re-index items when the data changes.
aliases: [CSSearchableIndex, CSSearchableItem, CSSearchableItemAttributeSet, CSSearchableItemActionType, deleteSearchableItems, reindex Spotlight, Spotlight thumbnails]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-spotlight pp.1327-1329, tech-spotlight pp.1333-1336]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Core Spotlight indexing

Core Spotlight indexes content with three objects: `CSSearchableItemAttributeSet` holds the content type and metadata, `CSSearchableItem` is the item you index, and `CSSearchableIndex` is the store that adds, updates and removes items [@tech-spotlight p.1327]. When to combine it with `NSUserActivity` is on [Spotlight search](spotlight.md).

## When to use

- If the content should be findable whether or not the user has seen it → build an item and add it to `CSSearchableIndex.default()`. [@tech-spotlight pp.1327-1328]
- If the user taps a result → the app gets a user activity whose type is `CSSearchableItemActionType`; handle it as you handle Handoff. [@tech-spotlight p.1329]
- If the indexed data was renamed, deleted or changed → delete or re-index the items, so the index follows the app's state. [@tech-spotlight pp.1334-1335]
- If you have no custom content type → use `.content` for the attribute set. [@tech-spotlight p.1334]
- If you want a picture beside the result → set a thumbnail on the attribute set. [@tech-spotlight p.1334]
- If the same content has a user activity → build the attribute set once and give it to both; see [NSUserActivity](nsuseractivity.md). [@tech-spotlight p.1333]

## Setup

- To reindex without code while testing: Settings, then "Developer", then "Corespotlight Testing". The screenshot shows Reindex All Items and Reindex All Items with Identifiers. [@tech-spotlight pp.1335-1336]
- The attribute set needs a uniform type identifier; the book uses its own type from an earlier chapter, `.bestInClassChapter`. See [Content types and custom UTTypes](uttype.md). [@tech-spotlight p.1327; @tech-spotlight p.1333]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `CSSearchableItemAttributeSet(contentType:)` | class | The type and metadata of one item; both Core Spotlight and `NSUserActivity` use it | [@tech-spotlight p.1327; @tech-spotlight p.1333] |
| `title`, `displayName`, `relatedUniqueIdentifier` | attribute set properties | Metadata the sample sets; `displayName` is required in practice | [@tech-spotlight pp.1327-1328] |
| `CSSearchableItem(uniqueIdentifier:domainIdentifier:attributeSet:)` | initializer | The item to index | [@tech-spotlight p.1328] |
| `uniqueIdentifier` | argument | A value unique to the content | [@tech-spotlight p.1328] |
| `domainIdentifier` | argument | Anything specific to your app's domain; for a music app an album or song name | [@tech-spotlight p.1328] |
| `CSSearchableIndex.default()` | class method | The store | [@tech-spotlight p.1328; @tech-spotlight p.1335] |
| `indexSearchableItems(_:)` | async throwing method | Adds or updates items | [@tech-spotlight p.1328; @tech-spotlight p.1335] |
| `deleteSearchableItems(withIdentifiers:)` | async throwing method | Removes items by identifier | [@tech-spotlight p.1335] |
| `CSSearchableItemActionType` | global | The `activityType` of an activity that came from Core Spotlight | [@tech-spotlight pp.1328-1329] |
| `.content` | content type | Any generalized user content from the app | [@tech-spotlight p.1334] |
| `thumbnailURL`, `thumbnailData`, `darkThumbnailURL` | attribute set properties | A thumbnail by URL, by data, and a dark mode version | [@tech-spotlight p.1334] |

## Example

Index one chapter: set the metadata, wrap it in an item and add the item to the default index [@tech-spotlight pp.1327-1328]; [full listing](../raw/chapters/tech-spotlight.md#p1327).

```swift
// Adapted from [@tech-spotlight pp.1327-1328]
func index(chapter: BookChapter) async throws {
    let identifier = chapter.id.rawValue
    let attributeSet = CSSearchableItemAttributeSet(contentType: .bestInClassChapter)
    attributeSet.title = "iOS APIs and Framework: \(chapter.rawValue)"
    attributeSet.relatedUniqueIdentifier = identifier
    attributeSet.displayName = title

    let searchableItem = CSSearchableItem(uniqueIdentifier: identifier,
                                          domainIdentifier: "com.bicBookSeries2023.A-Best-in-Class-Tour",
                                          attributeSet: attributeSet)
    try await CSSearchableIndex.default().indexSearchableItems([searchableItem])
}
```

Thumbnails are set on the attribute set by URL, by data, and with a dark mode URL [@tech-spotlight p.1334]:

```swift
let attributeSet = CSSearchableItemAttributeSet(contentType: .bestInClassChapter)

// Use a url
attributeSet.thumbnailURL = thumbnailURL()

// Or data
attributeSet.thumbnailData = UIImage(named: "thumb")!.pngData()

// And provide a dark mode version
attributeSet.darkThumbnailURL =  thumbnailDarkModeURL()
```

When the data changes, delete or update, as the book prints it [@tech-spotlight p.1335]:

```swift
let store = CSSearchableIndex.default()

// Delete
try await store.deleteSearchableItems(withIdentifiers: [docID])

// Update or add it
try await store.indexSearchableItems([docID])
```

### SwiftUI

The book's sample project is UIKit. In a SwiftUI app the same user activity arrives through the activity modifier near the root view [@tech-spotlight p.1329]:

```swift
RootView()
.onContinueUserActivity(CSSearchableItemActionType) { userActivity in
    handleActivity(userActivity)
}
```

### UIKit

The scene delegate compares the activity's type; the book's `else` branch passes other activities on to its own handler [@tech-spotlight pp.1328-1329]:

```swift
func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
    if userActivity.activityType == CSSearchableItemActionType {
        // This came from Core Spotlight. Open the chapter.
        print(userActivity.description)
    } else {
        openBookChapter(with: userActivity)
    }
}
```

## Gotchas

- Always set `displayName`. Without it the item may not show at all, and the book calls that hard to debug. [@tech-spotlight p.1328]
- The sample assigns `attributeSet.displayName = title`, but no `title` is defined in it. Not compiled. [@tech-spotlight p.1328]
- The update sample passes `docID` to `indexSearchableItems`, where the earlier samples pass `CSSearchableItem` values. The book does not explain the difference. Not compiled. [@tech-spotlight p.1328; @tech-spotlight p.1335]
- The text calls both `uniqueIdentifier` and `domainIdentifier` "the former" and misspells `domainIdentifier` once. The meaning is a unique value per item against a value for your app's domain. [@tech-spotlight p.1328]
- Without a custom thumbnail, Spotlight uses the app icon. [@tech-spotlight p.1334]
- The book's UIKit sample only prints the activity for a Core Spotlight tap; the open-the-chapter code is not shown. [@tech-spotlight p.1329]
- **Not in the book:** how to read the item's identifier from the incoming activity; the sample prints the activity's description only. [@tech-spotlight p.1329]
- **Not in the book:** indexing many items at once (the sample passes `indexSearchableItems(_:)` an array of one item and says nothing about batches), or what happens to items when the app is deleted. [@tech-spotlight pp.1327-1329; @tech-spotlight pp.1333-1335]
- **Not in the book:** the text never names the two reindex actions; they appear only in a partly cut-off Settings screenshot. [@tech-spotlight p.1336]

## Since the book

- **Apple docs:** Use `CSSearchableIndex.default()` only for prototyping and testing: it neither protects data nor supports batches. In production, create a named index with `init(name:)` or `init(name:protectionClass:)`. ([Apple: default()](https://developer.apple.com/documentation/corespotlight/cssearchableindex/default%28%29), checked 2026-12-01)
- **Apple docs:** `indexSearchableItems(_:)` takes an array of `CSSearchableItem`, so the update sample's `[docID]` only fits if `docID` is an item. ([Apple: indexSearchableItems(_:completionHandler:)](https://developer.apple.com/documentation/corespotlight/cssearchableindex/indexsearchableitems%28_:completionhandler:%29), checked 2026-12-01)
- **Book gap:** A tapped item's identifier is in the activity's `userInfo` under `CSSearchableItemActivityIdentifier`. For many items, use `beginBatch()`, `endBatch(withClientState:completionHandler:)` and `fetchLastClientState(completionHandler:)` on a named index; set `expirationDate` on long-lived items, and provide a reindexing app extension so the index stays current while the app is not running. ([Apple: CSSearchableItemActivityIdentifier](https://developer.apple.com/documentation/corespotlight/cssearchableitemactivityidentifier), [Apple: Adding your app's content to Spotlight indexes](https://developer.apple.com/documentation/corespotlight/adding-your-app-s-content-to-spotlight-indexes), checked 2026-12-01)
- **iOS 18:** App Intents entities that adopt `IndexedEntity` can be indexed directly with `indexAppEntities(_:priority:)` and removed with `deleteAppEntities(identifiedBy:ofType:)`. ([Apple: indexAppEntities(_:priority:)](https://developer.apple.com/documentation/corespotlight/cssearchableindex/indexappentities%28_:priority:%29), [Apple: CSSearchableIndex](https://developer.apple.com/documentation/corespotlight/cssearchableindex), checked 2026-12-01)

## Related

- [Spotlight search](spotlight.md): which API to use, and how to link the item and the activity
- [NSUserActivity](nsuseractivity.md): the activity side of Spotlight indexing
- [Content types and custom UTTypes](uttype.md): the `.bestInClassChapter` content type the attribute set uses
- [Where launches and hand-ins arrive](scene-entry-points.md): the callbacks that receive a Spotlight tap
- Playbooks that use this page: [Route every entry point through one function](route-user-activities.md), [Surface app content across the system](surface-app-content.md)
