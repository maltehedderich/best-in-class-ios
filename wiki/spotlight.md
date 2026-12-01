---
type: topic
title: Spotlight search
summary: "Index content with Core Spotlight when it exists whether or not the user has seen it, and with a searchable user activity when they view it. Link the two by identifier."
aliases: [Spotlight Search, Core Spotlight, isEligibleForPrediction, CSQueryContinuationActionType, CoreSpotlightContinuation, Siri Suggestions, continue a search in the app]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-spotlight pp.1325-1327, tech-spotlight pp.1329-1334, tech-spotlight pp.1336-1338]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Spotlight search

Spotlight is the main way people search on iOS, and an app can feed its own data into it, so people find that content without opening the app [@tech-spotlight p.1325]. The same APIs help the content turn up in Safari search results, Siri, Handoff and Reminders [@tech-spotlight p.1325]. Two APIs do the indexing, Core Spotlight and `NSUserActivity`, and in most cases it is fine to use both [@tech-spotlight p.1327].

## Rules

- Consider which of the two APIs fits, or whether both do. In most cases it is fine to use both for the same content, and together they give you the benefits of each. [@tech-spotlight p.1327; @tech-spotlight p.1331; @tech-spotlight p.1338]
- If content should be searchable whether or not the user has opened it → index it with Core Spotlight, which can index anything at any point in the app's lifecycle. [@tech-spotlight p.1331]
- If the user views content and may want to go straight back to it → make that screen's user activity searchable. [@tech-spotlight p.1331]
- If content must be indexed publicly on Apple's servers → you have to use `NSUserActivity`; Core Spotlight indexes locally only. [@tech-spotlight p.1331]
- Link the two entries. Index the content with Core Spotlight first; make the activity current later, through a view controller's `userActivity` or `becomeCurrent()`. Set the attribute set's `relatedUniqueIdentifier` to the identifier of the searchable item. [@tech-spotlight p.1332]
- Build the attribute set in one place and reuse it for the item and the activity; both APIs take their metadata from `CSSearchableItemAttributeSet`. [@tech-spotlight p.1330; @tech-spotlight p.1333]
- Make the activity current: assign it to the view controller's `userActivity`, or, where there is no view controller (SwiftUI), call `becomeCurrent()` on it. [@tech-spotlight p.1330]
- If an activity arrives with the type `CSSearchableItemActionType` → it came from a Core Spotlight result: open that content. It is handled like Handoff and other user activities; the code is on [Core Spotlight indexing](cssearchableindex.md). [@tech-spotlight p.1329]
- Keep the indexed content in step with the app's current data. [@tech-spotlight p.1338]
- If a Spotlight search should continue inside the app (Maps carrying on a restaurant search) → set the `CoreSpotlightContinuation` key in `Info.plist` to true, look for activities of type `CSQueryContinuationActionType`, read the search term from the `CSSearchQueryString` key of `userInfo`, and show your search UI. [@tech-spotlight pp.1336-1337]

## How it works

Searchable content lives in one of two stores [@tech-spotlight pp.1325-1326]:

- The on-device index: never shared or synced, it stays on the device. The chapter covers this one.
- Apple's server-side index: content anyone can search, driven by your website or web app. It lets people find things in your app when the app is not installed.

Core Spotlight works through three objects [@tech-spotlight p.1327]: `CSSearchableItemAttributeSet` (the content type and metadata, used by both APIs), `CSSearchableItem` (the item you index) and `CSSearchableIndex` (the store that adds, updates and removes items). Their code is on [Core Spotlight indexing](cssearchableindex.md).

How the two APIs differ [@tech-spotlight p.1331]:

| | Core Spotlight | `NSUserActivity` |
|---|---|---|
| When content is indexed | Anything, at any time | Usually once the user has viewed it |
| Purpose | Indexing local content, nothing more | Content navigation (going back to what you viewed), and much more |
| Public index on Apple's servers | No, always local | Yes, and the only way to get there |
| Other uses | None | Weighting search results, marking up web content, Siri Suggestions, other parts of the system |

When both APIs index the same data, Spotlight shows the Core Spotlight entry's display data, Siri Suggestions use the user activity, and the system boosts the content's search weight [@tech-spotlight p.1331].

## Implementation

The book's linked version builds the attribute set once: the searchable item carries the identifier, and the activity reuses the item's attribute set [@tech-spotlight pp.1332-1333]; [full listing](../raw/chapters/tech-spotlight.md#p1332). Among the cut lines, the activity sets `isEligibleForSearch` and `isEligibleForPrediction` to true [@tech-spotlight p.1333]. The activity's other properties are on [NSUserActivity](nsuseractivity.md).

```swift
// Adapted from [@tech-spotlight pp.1332-1333]
func searchableItem(for chapter: BookChapter) -> CSSearchableItem {
    let identifier = chapter.id.rawValue
    let attributeSet = CSSearchableItemAttributeSet(contentType: .bestInClassChapter)
    // …
    attributeSet.relatedUniqueIdentifier = identifier

    return CSSearchableItem(uniqueIdentifier: identifier,
                            domainIdentifier: "Book Chapter - \(chapter.id)",
                            attributeSet: attributeSet)
}
// …
func userActivity(for chapter: BookChapter) -> NSUserActivity {
    let activity = NSUserActivity(activityType: "com.bicBookSeries2023.A-Best-in-Class-Tour")
    // …
    let metadata = searchableItem(for: chapter)
    activity.contentAttributeSet = metadata.attributeSet
    return activity
}
```

The cited pages show no SwiftUI code for continuing a search in the app [@tech-spotlight pp.1336-1337].

### UIKit

With `CoreSpotlightContinuation` set to true, the scene delegate picks up the search term [@tech-spotlight p.1337]:

```swift
func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
    if userActivity.activityType == CSQueryContinuationActionType,
       let searchTerm = userActivity.userInfo?[CSSearchQueryString] as? String {
       // Show your search UI
    }
}
```

## Pitfalls

- The prose puts the continuation handling in the app delegate's `application(_:willContinueUserActivityWithType:)`; the sample implements the scene delegate's `scene(_:continue:)`. [@tech-spotlight pp.1336-1337]
- The first user-activity sample assigns the metadata to `activity.attributeSet`; the linked sample uses `activity.contentAttributeSet`. [@tech-spotlight p.1330; @tech-spotlight p.1333]
- **Not in the book:** both samples set `isEligibleForPrediction` to true, but the cited pages never say what it does. p.1331 only says that Siri Suggestions tie into user activity. [@tech-spotlight p.1330; @tech-spotlight p.1331]
- **Not in the book:** the server-side index is only described. No code or website setup for public indexing is shown. [@tech-spotlight pp.1325-1326; @tech-spotlight p.1331]
- **Not in the book:** p.1330 says that without a view controller, as in SwiftUI, you call `becomeCurrent()`, but prints no SwiftUI view that does it. [@tech-spotlight p.1330]

## How to test

Reindexing from the developer settings while you test, without code, is on [Core Spotlight indexing](cssearchableindex.md).

## Since the book

- **Apple docs:** `isEligibleForPrediction` lets Siri suggest the activity as a shortcut, in places like Spotlight and the Lock Screen (default false). Apple now says to set it, and `isEligibleForSearch`, only if the app is not yet using App Intents, and to leave them false when the app already donates App Intents or indexes `AppEntity` types. ([Apple: isEligibleForPrediction](https://developer.apple.com/documentation/foundation/nsuseractivity/iseligibleforprediction), [Apple: isEligibleForSearch](https://developer.apple.com/documentation/foundation/nsuseractivity/iseligibleforsearch), checked 2026-12-01)
- **Apple docs:** `NSUserActivity` documents `contentAttributeSet`; Apple lists no `attributeSet` property on it. Set `relatedUniqueIdentifier` on the activity's attribute set to avoid duplicate results; if no Core Spotlight item with that identifier is indexed yet, the activity is not indexed, and deleting the item deletes the activity. ([Apple: contentAttributeSet](https://developer.apple.com/documentation/foundation/nsuseractivity/contentattributeset), [Apple: relatedUniqueIdentifier](https://developer.apple.com/documentation/corespotlight/cssearchableitemattributeset/relateduniqueidentifier), checked 2026-12-01)
- **Book gap:** For the public index, set `isEligibleForPublicIndexing` to true and give the activity a `webpageURL` or `requiredUserInfoKeys`, with the same content on your website; keep a strong reference to any searchable activity. In SwiftUI, `userActivity(_:isActive:_:)` advertises an activity for the view's scene. ([Apple: isEligibleForPublicIndexing](https://developer.apple.com/documentation/foundation/nsuseractivity/iseligibleforpublicindexing), [Apple: userActivity(_:isActive:_:)](https://developer.apple.com/documentation/swiftui/view/useractivity%28_:isactive:_:%29), checked 2026-12-01)
- **iOS 26:** The app delegate's `application(_:willContinueUserActivityWithType:)` and `application(_:continue:restorationHandler:)` are deprecated; use the scene delegate's `scene(_:willContinueUserActivityWithType:)` and `scene(_:continue:)`, as the book's sample does. Apple's `CSQueryContinuationActionType` page still describes the app delegate route. ([Apple: application(_:willContinueUserActivityWithType:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application%28_:willcontinueuseractivitywithtype:%29), [Apple: CSQueryContinuationActionType](https://developer.apple.com/documentation/corespotlight/csquerycontinuationactiontype), checked 2026-12-01)

## Related

- [Core Spotlight indexing](cssearchableindex.md): indexing, updating and deleting items, content types, thumbnails, opening an item from a Spotlight tap
- [NSUserActivity](nsuseractivity.md): the activity's properties and how it becomes current
- [Where launches and hand-ins arrive](scene-entry-points.md): the callbacks that receive Spotlight taps
- [Search](search.md): the in-app search UI a continued search should open
- [Surface app content across the system](surface-app-content.md): Spotlight next to App Shortcuts, widgets and quick actions
- [Info.plist keys](info-plist-keys.md): `CoreSpotlightContinuation` among the Journal's keys
- [Handoff](handoff.md): the user-activity handling that Spotlight taps share
- Playbooks that use this page: [Route every entry point through one function](route-user-activities.md)
