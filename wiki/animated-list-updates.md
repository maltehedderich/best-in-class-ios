---
type: api
title: Animating list updates
summary: "SwiftUI animates a state change through the animation modifier or withAnimation. UIKit applies a diffable snapshot and lets the data source diff and animate."
aliases: [withAnimation, ".animation(_:value:)", ".transition", snapshot, animatingDifferences, diffable data source, implicit animation, asymmetric transition]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-reloading-data pp.861-864, ux-reloading-data pp.874-876]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Animating list updates

The APIs that turn a data change into an animated reload. SwiftUI updates the view from state, so an implicit or explicit animation on the mutation is all it takes; UIKit table and collection views use a diffable data source, which compares snapshots and animates the differences [@ux-reloading-data pp.861-863]. When to animate and when not to is on [Reloading data](reloading-data.md).

## When to use

- If SwiftUI shows the data → animate every mutation of it, implicitly with `.animation(_:value:)` or explicitly with `withAnimation`. [@ux-reloading-data p.862]
- If the data is a list → the author prefers the implicit modifier: most of the time list changes should animate, and the explicit route needs `withAnimation` wherever the data is mutated. p.862 leaves the choice to your engineering preferences or needs. [@ux-reloading-data p.862; @ux-reloading-data pp.874-875]
- If you want more control over when changes animate → take the explicit route and wrap them in `withAnimation`, as p.874 does with `self.isShowingLogInButton.toggle()`. [@ux-reloading-data pp.874-875]
- If added and removed rows should have their own effect → put `.transition` on the views of a `ForEach` that is not inside a `List`. [@ux-reloading-data p.875]
- If UIKit shows the data in a table or collection view → use a diffable data source and apply snapshots with `animatingDifferences: true`, instead of managing index paths. [@ux-reloading-data pp.862-863]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `.animation(.default, value:)` | SwiftUI modifier | Implicit: any change of the value, such as the displayed array, animates | [@ux-reloading-data p.862; @ux-reloading-data pp.874-875] |
| `withAnimation { … }` | SwiftUI function | Explicit: the changes made in the closure animate | [@ux-reloading-data p.862; @ux-reloading-data p.874] |
| `.transition(_:)` | SwiftUI modifier | How a view animates as it enters or leaves the view graph | [@ux-reloading-data p.875] |
| `.asymmetric(insertion:removal:)` | transition | One transition for insertion, another for removal | [@ux-reloading-data p.875] |
| `.slide`, `.opacity.combined(with: .scale)` | transitions | Slide in; fade and scale down on the way out | [@ux-reloading-data p.875] |
| `datasource.snapshot()` | method of the diffable data source | Returns a snapshot to fill with sections and items | [@ux-reloading-data p.863] |
| `appendSections(_:)`, `appendItems(_:)` | snapshot methods | Add sections and items | [@ux-reloading-data p.863] |
| `apply(_:animatingDifferences:)` | method of the diffable data source | Applies the snapshot; the flag controls whether the differences animate | [@ux-reloading-data pp.862-863] |
| `NSIndexPath` | type | What you managed by hand before diffable data sources | [@ux-reloading-data p.863] |

## Example

### SwiftUI

Implicit and explicit animation of the same list [@ux-reloading-data p.862]; [full listing](../raw/chapters/ux-reloading-data.md#p862). The implicit form on a `List` with a `ForEach` is on pp.874-875.

```swift
@State private var foods: [Food] = []

// Implicit
List(foods) { food in
    Text(food.name)
}
.animation(.default, value: foods)

// Explicit
List(foods) { food in
    Text(food.name)
}

// Somewhere else down the line
withAnimation {
    let newFoods = Food.random()
foods.append(newFoods)
}
```

Rows in a bare `ForEach` slide in when added and fade and shrink when removed [@ux-reloading-data pp.875-876]; [full listing](../raw/chapters/ux-reloading-data.md#p875).

```swift
// Adapted from [@ux-reloading-data pp.875-876]
ZStack {
    // …
    VStack {
        ForEach(games){ game in
            VideoGameCell(game: game)
                // …
                // Animate the transition
                .transition(.asymmetric(insertion: .slide, removal: .opacity.combined(with: .scale)))
        }
    }
}
```

### UIKit

Fill a snapshot and let the data source animate what changed [@ux-reloading-data p.863]:

```swift
var snap = datasource.snapshot()
snap.appendSections([0])
snap.appendItems(Place.places())
datasource.apply(snap, animatingDifferences: true)
```

## Gotchas

- The explicit route animates only the mutations you wrap, so it has to be used wherever the data is mutated; that is one reason the author enjoys implicit animations, with generally less to think about. [@ux-reloading-data p.875]
- `List` and some other view types override your transition; a `ForEach` on its own honors it. [@ux-reloading-data p.875]
- The diffable data source does not rebuild everything: it works out what changed between the old and the new snapshot and animates only that. So the book sees (mostly) no issue with running similar update code every time, and unless the data set is especially large, no need to work out the differences yourself. [@ux-reloading-data p.863]
- The prose says to create a new snapshot for each update, but the sample starts from `datasource.snapshot()` and appends section `0` and the items to it. Run a second time as printed, it probably appends them to a snapshot that already holds them. Not run here. [@ux-reloading-data p.863]
- **Not in the book:** `Food`, `Food.random()`, `Place.places()`, `games`, `VideoGameCell` and the creation of `datasource` are not printed in these pages; p.862 points to the book's other UIKit samples for diffable data sources. [@ux-reloading-data pp.862-863; @ux-reloading-data pp.874-875]

## Since the book

- **Book gap:** Create the data source with `init(collectionView:cellProvider:)` on `UICollectionViewDiffableDataSource` (or use `UITableViewDiffableDataSource` for a table view). Apple documents two ways to build a snapshot: start from an empty `NSDiffableDataSourceSnapshot` and append sections and items, or change the one `snapshot()` returns; every section and item needs a unique identifier. ([Apple: UICollectionViewDiffableDataSource](https://developer.apple.com/documentation/uikit/uicollectionviewdiffabledatasource-9tqpa), [Apple: NSDiffableDataSourceSnapshot](https://developer.apple.com/documentation/uikit/nsdiffabledatasourcesnapshot-swift.struct), checked 2026-12-01)

## Related

- [Reloading data](reloading-data.md): when to animate a reload, how quietly, and when to skip the animation
- [Empty states](empty-states.md): transitioning an empty data view in and out, and checking a snapshot for items
- [Drag and drop in table and collection views](table-view-drag-and-drop.md): reordering rows with a diffable data source
- [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md): prefetching, cell reuse and lazy stacks for smooth lists
- Playbooks that use this page: [Polish a list screen](polish-a-list-screen.md)
