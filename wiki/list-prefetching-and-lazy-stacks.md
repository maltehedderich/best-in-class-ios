---
type: topic
title: Prefetching, cell reuse and lazy stacks
summary: "In UIKit, start loading in the prefetch callbacks and cancel when asked. In SwiftUI, swap VStack for LazyVStack before you try anything else."
aliases: [UICollectionViewDataSourcePrefetching, prefetchItemsAt, cancelPrefetchingForItemsAt, LazyVStack, lazy stacks, cell reuse, prefetching]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-scrolling pp.660-664]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Prefetching, cell reuse and lazy stacks

Collection and table views scroll large data sets fast because they reuse cells and can fetch content before it reaches the screen [@ux-scrolling pp.660-661]. SwiftUI's lazy stacks get a similar effect by creating views only when they are needed [@ux-scrolling p.662]. Use this page when a list or grid stutters, or before you build one that loads images or models per row. The frame deadline and the main thread are on [Scrolling performance](scrolling-performance.md).

## Rules

- In a collection or table view, adopt the prefetching protocol to fetch models or assets before their cells are displayed. [@ux-scrolling pp.660-661]
- Even better, when you can, do the prefetch work off the main queue, so it does not block what UIKit needs. [@ux-scrolling p.660]
- Store what you prefetched in a cache that the cell reads later. [@ux-scrolling p.661]
- You can also cancel prefetch calls, in `collectionView(_:cancelPrefetchingForItemsAt:)`. [@ux-scrolling p.661]
- Know the cell lifecycle: cells are not allocated and freed over and over, but go into a reuse pool and come back with the data for their new index. [@ux-scrolling p.661]
- Have a cell's work done before the display phase. Prefetching lets you finish it long before the cell appears. [@ux-scrolling pp.661-662]
- In SwiftUI, if scrolling is not where you want it → replace the stack inside the `ScrollView` with a lazy stack first (`VStack` → `LazyVStack`). [@ux-scrolling pp.662-663]
- After the lazy stack, reduce view updates and profile with the SwiftUI template in Instruments. [@ux-scrolling p.663]
- If SwiftUI still cannot reach the scrolling you need → consider wrapping a collection or table view. Their imperative API lets you tune every phase: reuse, measurement, layout. [@ux-scrolling p.662]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Create views only when needed | Cells go into a reuse pool and come back with new data | Lazy stacks | [@ux-scrolling pp.661-662] |
| Prepare content before it is visible | `UICollectionViewDataSourcePrefetching`, set as the collection view's `prefetchDataSource` | not shown | [@ux-scrolling pp.660-661] |
| Cancel prepared work | `collectionView(_:cancelPrefetchingForItemsAt:)` | not shown | [@ux-scrolling p.661] |
| Find where `body` invocations come from, and slow frames | not shown | The SwiftUI template in Instruments | [@ux-scrolling p.663] |

A reused cell goes through two phases, and you can tweak what happens in either [@ux-scrolling pp.661-662]:

| Phase | What happens | Where your work belongs |
|---|---|---|
| Preparation | The cell gets your data model (through a delegate or a configuration handler) and tries to size itself | Here, or earlier through prefetching |
| Display | The content is on screen | Your work needs to be done by this point, which is what makes prefetching valuable |

Collection and table views now prepare cells much further ahead than in earlier iOS versions, which makes smooth scrolling easier [@ux-scrolling p.662]. Prefetching can shift the reuse timeline a little, for example when the user suddenly changes scroll direction [@ux-scrolling p.661]. For table views the API is very similar, since both controls work through protocols [@ux-scrolling p.660].

## Implementation

### SwiftUI

Swap the stack inside the scroll view [@ux-scrolling pp.662-663]:

```swift
// Adapted from [@ux-scrolling pp.662-663]
// From this
ScrollView {
    VStack {
        ForEach(model, id: \.identifier) { model in
            SomeView(data: model)
        }
    }
}

// To this
ScrollView {
    LazyVStack {
        ForEach(model, id: \.identifier) { model in
            SomeView(data: model)
        }
    }
}
```

### UIKit

The prefetch method of `UICollectionViewDataSourcePrefetching`, as printed [@ux-scrolling p.661]:

```swift
func collectionView(_ collectionView: UICollectionView, prefetchItemsAt indexPaths: [IndexPath]) {
    // Async data fetch
    indexPaths.forEach {
        let imageURL = data[indexPath.item]
        someAPIObject.downloadImage(with: imageURL)
        // Persist in a cache to later use for the cell
    }
}
```

The cancel method, which the book prints as a signature only [@ux-scrolling p.661]:

```swift
func collectionView(_ collectionView: UICollectionView, cancelPrefetchingForItemsAt indexPaths: [IndexPath])
```

## Pitfalls

- The prose prints the property as `prefetchDatasource`; the property is `prefetchDataSource`. [@ux-scrolling p.660]
- Inside the `forEach` closure the sample reads `indexPath`, which the closure never declares; it takes no named parameter. As printed it probably does not compile; not compiled. [@ux-scrolling p.661]
- **Not in the book:** `data`, `someAPIObject` and the cache are not printed, and neither is how the cell reads from the cache. [@ux-scrolling p.661]
- **Not in the book:** a body for the cancel method, or how to stop the downloads it should cancel. [@ux-scrolling p.661]
- **Not in the book:** the table view's prefetching protocol. p.660 says the API is similar and shows only the collection view one. [@ux-scrolling p.660]
- **Not in the book:** how to wrap a collection or table view for use in SwiftUI. [@ux-scrolling p.662]
- **Not in the book:** which view updates to reduce after switching to a lazy stack, and how. [@ux-scrolling p.663]
- **Not in the book:** a horizontal sample. The section title names `VStack` and `HStack`; the sample shows only `LazyVStack`. [@ux-scrolling pp.662-663]

## How to test

- For SwiftUI, open the SwiftUI template in Instruments. It traces where `body` invocations come from, tracks dynamic property updates over time and highlights slow frames. [@ux-scrolling p.663]

Hitches in either framework show up in the Animation Hitches template; see [Scrolling performance](scrolling-performance.md#how-to-test).

## Related

- [Scrolling performance](scrolling-performance.md): the frame deadline, the main thread and the Animation Hitches template
- [Image decoding and downsampling](image-downsampling.md): what to do with prefetched images before a cell shows them
- [Cell layout cost and blended layers](cell-layout-and-blending.md): sizing cells in the preparation phase, with cached heights
- [Animating list updates](animated-list-updates.md): diffable snapshots and animated changes to the same lists
- Playbooks and checklists that use this page: [Launch and scrolling performance checklist](performance-checklist.md), [Polish a list screen](polish-a-list-screen.md)
