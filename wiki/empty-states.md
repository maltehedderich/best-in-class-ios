---
type: topic
title: Empty states
summary: "When there is no data, use the space to hint at what will appear and offer an action. ContentUnavailableView and its UIKit configuration are built for this."
aliases: [ContentUnavailableView, ContentUnavailableView.search, UIContentUnavailableConfiguration, contentUnavailableConfiguration, updateContentUnavailableConfiguration, overlay, empty data view, zero state, no results view]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-reloading-data pp.866-874, ux-search p.718, ux-loading-states pp.728-729]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Empty states

Every app starts with no data, or has none at some point. The "empty data" view fills that gap: it hints at what will show once there is data and offers a clear way to get it [@ux-reloading-data p.866]. SwiftUI's `ContentUnavailableView` and UIKit's content-unavailable configurations are built for it. A custom view is effortless in SwiftUI and a bit harder in UIKit [@ux-reloading-data p.866; @ux-reloading-data pp.872-873].

## Rules

- Show an empty data view when no data comes back, when a network error occurred, or when a call to action is warranted. [@ux-reloading-data pp.866-867]
- Give it two jobs: hint at what will appear once there is data, and offer a clear call to action to get it. [@ux-reloading-data p.866]
- In search, use the middle of the view for it when nothing has been searched yet or nothing matched. [@ux-search p.718]
- On a first launch, use it to tell people what to do next, such as "Create Your First Post" in a social app. [@ux-search p.718]
- Reach for the system views first: `ContentUnavailableView` in SwiftUI, a `UIContentUnavailableConfiguration` in UIKit. [@ux-reloading-data pp.866-867; @ux-reloading-data p.870]
- In SwiftUI, show and hide `ContentUnavailableView` from your own condition, like any other view; nothing presents it for you. The book's sample transitions it in and out. [@ux-reloading-data pp.867-868]
- If a search found nothing → use `ContentUnavailableView.search(text:)`; it is localized and adds the searched string to its text. [@ux-reloading-data pp.868-869]
- If the empty view needs a call to action ("Add a Favorite" for an empty favorites list) → put the button in the `actions` closure. [@ux-reloading-data pp.869-870]
- In UIKit, assign a configuration to the view controller's `contentUnavailableConfiguration`. Rebuild it in `updateContentUnavailableConfiguration(using:)`, and assign `nil` when no empty view should show. [@ux-reloading-data pp.870-871]
- If a custom SwiftUI empty view is needed → the book prefers testing for emptiness inside `.overlay` to a `ZStack` with opacity or an `if/else`: the overlay's only job is the empty view, and it centers content over a greedy `List` or `ScrollView`. [@ux-reloading-data pp.872-873]
- If a custom UIKit empty view sits over a diffable data source → the author abstracts the reloading function so it can check for empty data after a reload: the sample's one function applies the snapshot, then adds the empty view when the snapshot has no item identifiers and removes it otherwise. [@ux-reloading-data pp.873-874]
- If UIKit data lives outside a diffable data source → observe its changes (the book prefers Combine) and change the view hierarchy when it empties. [@ux-reloading-data p.873]

## How it works

The book's routes, side by side [@ux-reloading-data pp.866-874]:

| What | SwiftUI | UIKit |
|---|---|---|
| Built-in empty view | `ContentUnavailableView` with a label, a description and optional actions | `UIContentUnavailableConfiguration` assigned to `contentUnavailableConfiguration` |
| No search results | `ContentUnavailableView.search(text:)` | not shown |
| Loading | not shown | `UIContentUnavailableConfiguration.loading()` |
| Empty preset | not shown | `.empty()`, then set `image` and `text` |
| Call to action | a `Button` in `actions:` | buttons are among the options; no sample |
| Custom view | `.overlay { if … }` over the list | add or remove a subview after each `apply` |

The UIKit configuration also offers a title, text attributes, buttons and images. Like other content configurations, you create one, assign it to the view controller, and have UIKit update it when needed. [@ux-reloading-data pp.870-871]

## Implementation

### SwiftUI

An overlay shows the empty view while the array is empty [@ux-reloading-data pp.867-868]; [full listing](../raw/chapters/ux-reloading-data.md#p867). The buttons that fill and empty `displayedNames` wrap the change in `withAnimation` [@ux-reloading-data p.867].

```swift
// Adapted from [@ux-reloading-data pp.867-868]
Form {
    // …
    List(displayedNames, id: \.self) { name in
        Text(name)
    }
}
.overlay {
    if displayedNames.isEmpty {
        ContentUnavailableView {
            Label("No Names", systemImage: "person.fill")
        } description: {
            Text("Tap Add Names to get started.")
        }
        .transition(.blurReplace())
    }
}
```

For no search results, one line does it: `ContentUnavailableView.search(text: "Cheap flights!")` shows "No Results for" the string and a hint to check the spelling [@ux-reloading-data p.869]. A call to action goes in `actions` [@ux-reloading-data pp.869-870]:

```swift
ContentUnavailableView {
    Label("No Favorites", systemImage: "star")
} description: {
    Text("When you favorite items, they'll show up here.")
} actions: {
    Button("Add a Favorite") {
        showAddFavorites.toggle()
    }
}
```

### UIKit

A loading view takes two lines in `viewDidLoad()`: `let loadingConfig = UIContentUnavailableConfiguration.loading()`, then `contentUnavailableConfiguration = loadingConfig` [@ux-reloading-data p.871]. An empty view is rebuilt from state in the override [@ux-reloading-data p.871]:

```swift
override func updateContentUnavailableConfiguration(using state: UIContentUnavailableConfigurationState) {
    var emptyView: UIContentUnavailableConfiguration? = nil

    if !createDrawing {
        emptyView = .empty()
        emptyView?.image = .init(systemName: "scribble.variable")
        emptyView?.text = "Create a Drawing"
    }

    contentUnavailableConfiguration = emptyView
}
```

A custom view over a diffable data source, checked after every reload [@ux-reloading-data pp.873-874]; [full listing](../raw/chapters/ux-reloading-data.md#p873):

```swift
// Adapted from [@ux-reloading-data pp.873-874]
private func reloadData(_ places: [Place]) {
    var snap = datasource.snapshot()
    snap.appendSections([0])
    snap.appendItems(places)
    datasource.apply(snap)

    // Empty data? Show the empty data view.
    if datasource.snapshot().itemIdentifiers.isEmpty {
        view.addSubview(emptyView)
        // …
    } else {
        emptyView.removeFromSuperview()
    }
}
```

## Pitfalls

- The book disagrees with itself on system support. The Search chapter says there is none for empty data views in search (p.718); the Reloading Data chapter offers `ContentUnavailableView.search` for exactly that case (pp.868-869). [@ux-search p.718; @ux-reloading-data pp.868-869]
- p.871 says you "invoke" `updateContentUnavailableConfiguration(using:)`, but the sample overrides it. [@ux-reloading-data p.871]
- The text prints the UIKit view once as `UI ContentUnavailableView`; the class is `UIContentUnavailableView`. [@ux-reloading-data p.866; @ux-reloading-data p.870]
- The alternatives to the overlay are sketches, not code: the `ZStack` one writes `isEmpty?`, and the `if/else` one puts the `List` in the empty branch. Don't copy them. [@ux-reloading-data pp.872-873]
- In the full UIKit listing, the width and height constraints tie `emptyView` to its own width and height, so they probably constrain nothing. Not run here. [@ux-reloading-data p.874]
- **Not in the book:** the call that makes UIKit run `updateContentUnavailableConfiguration(using:)` again when the data changes, and what `createDrawing` is. [@ux-reloading-data pp.870-871]
- **Not in the book:** the custom `emptyView` of both custom samples, and a UIKit configuration with a button. [@ux-reloading-data pp.871-874]
- **Not in the book:** an error state. A network error is a reason to show an empty data view, but no sample shows one, and the loading chapter's section on failures and empty states breaks off after half a sentence. [@ux-reloading-data pp.866-867; @ux-loading-states pp.728-729]

## Since the book

- **iOS 17, iOS 26:** UIKit has `UIContentUnavailableConfiguration.search()` for searches with no results, next to SwiftUI's `ContentUnavailableView.search(text:)`, both since iOS 17. Don't call `updateContentUnavailableConfiguration(using:)` yourself: call `setNeedsUpdateContentUnavailableConfiguration()`, or, since iOS 26, read an `Observable` model inside it and UIKit reruns it when the model changes (iOS 18 needs the `UIObservationTrackingEnabled` key), an alternative to the book's Combine route. ([Apple: search()](https://developer.apple.com/documentation/uikit/uicontentunavailableconfiguration-swift.struct/search()), [Apple: updateContentUnavailableConfiguration(using:)](https://developer.apple.com/documentation/uikit/uiviewcontroller/updatecontentunavailableconfiguration(using:)), [Apple: Updating views automatically with observation tracking in UIKit](https://developer.apple.com/documentation/uikit/updating-views-automatically-with-observation-tracking-in-uikit), [Apple: UIObservationTrackingEnabled](https://developer.apple.com/documentation/bundleresources/information-property-list/uiobservationtrackingenabled), checked 2026-12-01)
- **Book gap:** For a call to action in UIKit, set the configuration's `button` (and `secondaryButton`), each a `UIButton.Configuration`, and give it an action through `buttonProperties.primaryAction` (iOS 17). The view controller's `contentUnavailableConfiguration` also accepts a `UIHostingConfiguration`, to show a SwiftUI view. ([Apple: button](https://developer.apple.com/documentation/uikit/uicontentunavailableconfiguration-swift.struct/button), [Apple: primaryAction](https://developer.apple.com/documentation/uikit/uicontentunavailableconfiguration-swift.struct/buttonproperties-swift.struct/primaryaction), [Apple: contentUnavailableConfiguration](https://developer.apple.com/documentation/uikit/uiviewcontroller/contentunavailableconfiguration-4b95e), [Apple: secondaryButton](https://developer.apple.com/documentation/uikit/uicontentunavailableconfiguration-swift.struct/secondarybutton), checked 2026-12-01)

## Related

- [Reloading data](reloading-data.md): the reload that leads to an empty state, and how to animate it
- [Animating list updates](animated-list-updates.md): `withAnimation`, transitions and diffable snapshots
- [Loading states](loading-states.md): feedback while the data is still on its way
- [Search tokens, scopes, suggestions and filters](search-refinements.md): what to show when search opens, before any results
- [Search](search.md): where the search field goes and its standard parts
- [Polish a list screen](polish-a-list-screen.md): the empty state as one step of finishing a list
- Checklists that use this page: [Stress-test a design against real data](design-robustness-checklist.md)
