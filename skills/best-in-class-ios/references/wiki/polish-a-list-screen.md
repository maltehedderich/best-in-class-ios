---
type: playbook
title: Polish a list screen
summary: "Take a list from working to finished: loading feedback, an empty state, animated reloads, search, context menus and smooth scrolling."
aliases: [list screen UX, table view polish, collection view polish]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-loading-states pp.722-733, ux-reloading-data pp.856-877, ux-search pp.706-722, ux-context-menus pp.840-849, ux-scrolling pp.660-664]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Polish a list screen

When this playbook is done, a list that already shows its data also tells people it is loading, brings new data in with a short animation, fills an empty screen with a hint and an action, can be searched, offers a context menu on its rows and scrolls smoothly. The book calls the way an app loads, shows and reloads data one of its most important interactions, and one that makes an app feel complete and polished when it is done right [@ux-reloading-data p.856; @ux-reloading-data p.877]. Use it for any table view, collection view or SwiftUI list that loads its content.

## Before you start

- If the list is SwiftUI → each step names its SwiftUI API; in step 8, start with a lazy stack and skip prefetching. [@ux-reloading-data p.862; @ux-scrolling pp.662-663]
- If the list is a UIKit table or collection view → step 3 needs a diffable data source, and step 8 adds prefetching. [@ux-reloading-data pp.862-863; @ux-scrolling pp.660-661]
- If the data is ready before the screen appears (a local cache read from disk) → skip step 1 and the animation in step 3, and show the data at once. [@ux-reloading-data p.864]
- If search only filters what is already on screen → step 5 needs no separate results view. [@ux-search p.715]
- If the rows hold nothing that can be acted on, such as rows of version information → skip step 7. [@ux-context-menus pp.840-841]
- Making each row readable by VoiceOver, Voice Control and Switch Control is its own playbook: [Make a list cell accessible](make-a-list-cell-accessible.md).

## Steps

1. **Show that the first load is happening.** For a list fetched when the screen opens, a load of a few seconds, a spinner is understood and fine; place it by how important the data is. [@ux-loading-states p.723; @ux-loading-states p.729] If the load runs longer → show determinate progress, the only way the book accepts past ten seconds; if you can't measure the bytes, count chunks of work instead. [@ux-loading-states p.724; @ux-loading-states p.729] If it runs past about five seconds → add text such as "2 of 6 Workouts", written for people ("1 item left", not kilobytes). [@ux-loading-states pp.732-733] Drive a determinate indicator from a `Progress` object. [@ux-loading-states p.733] **Not in the book:** class or modifier names for the activity indicator; see [Loading controls](loading-controls.md). [@ux-loading-states pp.725-728] See [Loading states](loading-states.md) and [Progress, ProgressView and UIProgressView](progress.md).
2. **Offer pull to refresh for data that can change.** A refresh control reloads what is already on screen at the user's request; it is not for the initial load. [@ux-loading-states p.726] **Not in the book:** its API, and what it shows when a refresh fails or returns nothing. [@ux-loading-states p.726] See [Loading controls](loading-controls.md).
3. **Animate the data in.** Keep the indicator, then animate the change from nothing to data with something short and quiet; a brief opacity fade is usually enough. Animate rows added to or removed from data already on screen too, so people see what changed. [@ux-reloading-data pp.858-861] When the change in hierarchy is drastic, the book prefers to swap the views without animation. [@ux-reloading-data pp.864-865] SwiftUI animates every mutation of the shown data with `.animation(_:value:)` or `withAnimation`; UIKit applies a diffable snapshot with `apply(_:animatingDifferences:)`. [@ux-reloading-data pp.862-863] **Not in the book:** code for the spinner followed by a fade-in; see [Reloading data](reloading-data.md). [@ux-reloading-data pp.857-859] See [Animating list updates](animated-list-updates.md).
4. **Fill the empty screen.** Show an empty data view when nothing comes back, after a network error, or when a call to action fits: hint at what will appear and offer a way to get it, such as "Create Your First Post" on a first launch. [@ux-reloading-data pp.866-867; @ux-search p.718] SwiftUI shows `ContentUnavailableView` from your own condition, in an `.overlay` over the list; UIKit assigns a `UIContentUnavailableConfiguration` to `contentUnavailableConfiguration` and rebuilds it in `updateContentUnavailableConfiguration(using:)`. [@ux-reloading-data pp.867-871] **Not in the book:** the call that makes UIKit rebuild the configuration when the data changes, and a design or code for a failed load; the loading chapter's section on failures breaks off. See [Empty states](empty-states.md). [@ux-reloading-data pp.866-871; @ux-loading-states pp.728-729]
5. **Add search where people expect it.** Put the field in the navigation bar unless a search tab or a bottom sheet fits the app better, keep it easy to find, and always include the clear button. [@ux-search pp.709-713] UIKit pairs `UISearchBar` with `UISearchController`; SwiftUI uses the `searchable` modifier and places the field from where you attach it. [@ux-search p.712] Decide whether typing filters the list or shows a results view (`showsSearchResultsController`). [@ux-search pp.714-715] Search bars usually start hidden until people scroll; `navigationItem.hidesSearchBarWhenScrolling = false` shows the bar from the start. VoiceOver may miss a hidden bar, so test for it and show the bar by default when `UIAccessibility.isVoiceOverRunning`. [@ux-search pp.707-708] **Not in the book:** the code inside that VoiceOver branch, and creating the `UISearchController` and reading the typed text; see [Search](search.md). [@ux-search p.708; @ux-search pp.712-715]
6. **Make search quick and honest.** Consider showing common searches as soon as the field gets focus; it can help. Be sure to show a progress view while results load; updating it after four or five seconds can be a nice touch. Write a placeholder that names what can be found. [@ux-search pp.717-719] If nothing matches → show an empty data view; SwiftUI has `ContentUnavailableView.search(text:)`. The search chapter says the system has no support for this; [Empty states](empty-states.md) gives both versions. [@ux-search p.718; @ux-reloading-data pp.868-869] **Not in the book:** code for the view of common searches; see [Search tokens, scopes, suggestions and filters](search-refinements.md). [@ux-search p.717] See [Empty states](empty-states.md).
7. **Give the rows a context menu.** If an item holds data people can act on → give it a menu on every screen where it appears. [@ux-context-menus pp.840-841] Offer a few high-value actions that are also reachable another way, nest at most one submenu, and group similar actions into about three sections at most; in the book's example, Delete gets a section of its own. [@ux-context-menus pp.843-848] If your audience may not know about context menus → consider an alert, shown once, that tells people to touch and hold. [@ux-context-menus p.841] Leave the title empty unless the menu acts on several selected items or is a submenu. [@ux-context-menus p.849] SwiftUI groups `.contextMenu` buttons with `Divider()` and marks Delete with `role: .destructive`; UIKit builds inline `UIMenu` groups (`.displayInline`) and a `UIAction` with `attributes: .destructive`. [@ux-context-menus pp.847-848] See [Context menus](context-menus.md).
8. **Keep scrolling smooth.** UIKit: adopt `UICollectionViewDataSourcePrefetching`, fetch off the main queue when you can, cancel prefetches that are no longer needed, and have a cell's work done before it is displayed. [@ux-scrolling pp.660-662] SwiftUI: if scrolling falls short, replace the `VStack` inside the `ScrollView` with a `LazyVStack` first, then reduce view updates and profile with the SwiftUI template in Instruments. [@ux-scrolling pp.662-663] If SwiftUI still can't scroll smoothly → consider wrapping a collection or table view. [@ux-scrolling p.662] Keep heavy work out of computed properties that `body` reads. [@ux-scrolling p.664] **Not in the book:** the table view's prefetching protocol; see [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md). [@ux-scrolling p.660] See [Scrolling performance](scrolling-performance.md).

## Done when

- Every load shows an indicator and every reload animates, except data that was ready before the screen appeared and drastic changes in hierarchy. [@ux-reloading-data p.859; @ux-reloading-data pp.864-865]
- With no data, the screen hints at what will appear and offers a way to get it. [@ux-reloading-data p.866]
- With VoiceOver running, the search bar can be reached. [@ux-search p.708]
- The same item offers the same context menu on every screen where it appears. [@ux-context-menus pp.840-841]
- Each row passes [Make a list cell accessible](make-a-list-cell-accessible.md).

## Since the book

- **Book gap:** Step 2: the refresh control is `refreshable(action:)` in SwiftUI, which shows the indicator while the async action runs, or a `UIRefreshControl` set as the scroll view's `refreshControl` in UIKit, ended with `endRefreshing()`. See [Loading controls](loading-controls.md). ([Apple: refreshable(action:)](https://developer.apple.com/documentation/swiftui/view/refreshable(action:)), [Apple: UIRefreshControl](https://developer.apple.com/documentation/uikit/uirefreshcontrol), checked 2026-12-01)
- **iOS 26:** Step 4: don't call `updateContentUnavailableConfiguration(using:)` yourself; call `setNeedsUpdateContentUnavailableConfiguration()`, or read an `Observable` model inside the method and UIKit reruns it when the model changes. See [Empty states](empty-states.md). ([Apple: updateContentUnavailableConfiguration(using:)](https://developer.apple.com/documentation/uikit/uiviewcontroller/updatecontentunavailableconfiguration(using:)), [Apple: Updating views automatically with observation tracking in UIKit](https://developer.apple.com/documentation/uikit/updating-views-automatically-with-observation-tracking-in-uikit), checked 2026-12-01)
- **iOS 26:** Step 5: the HIG now places search on iPhone in a tab, in a toolbar at the bottom (preferred if there's room) or at the top, where it appears as a button, or inline with the content; a bottom sheet is not among them. UIKit adds integrated search bar placements and SwiftUI `searchToolbarBehavior(_:)`. See [Search](search.md). ([Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), [Apple: UINavigationItem.SearchBarPlacement](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacement-swift.enum), [Apple: SearchBarPlacement.integrated](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacement-swift.enum/integrated), [Apple: searchToolbarBehavior(_:)](https://developer.apple.com/documentation/swiftui/view/searchtoolbarbehavior(_:)), checked 2026-12-01)
- **iOS 26:** Step 7: menus adopt Liquid Glass and show icons for common actions (use standard selectors such as Cut, Copy and Paste); make the actions at the top of a row's context menu match its swipe actions. See [Context menus](context-menus.md). ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **Xcode 26:** Step 8: the SwiftUI template now holds a new SwiftUI instrument that marks long view body updates (over 500 microseconds orange, over 1000 red) and shows which data change caused each update. See [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md). ([Apple: Understanding and improving SwiftUI performance](https://developer.apple.com/documentation/xcode/understanding-and-improving-swiftui-performance), checked 2026-12-01)

## Related

- [Loading states](loading-states.md): determinate or indeterminate, thresholds and wording
- [Loading controls](loading-controls.md): progress bar, refresh control or activity indicator
- [Progress, ProgressView and UIProgressView](progress.md): a determinate indicator in code
- [Reloading data](reloading-data.md): when to animate a reload, and when not to
- [Animating list updates](animated-list-updates.md): `withAnimation`, transitions and diffable snapshots
- [Empty states](empty-states.md): `ContentUnavailableView`, its UIKit configuration and custom empty views
- [Search](search.md): placement, the field and the results controller
- [Search tokens, scopes, suggestions and filters](search-refinements.md): suggestions, feedback, scope bars and filters
- [Context menus](context-menus.md): what goes in a row's menu, and how to group it
- [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md): prefetching in UIKit, lazy stacks in SwiftUI
- [Scrolling performance](scrolling-performance.md): the frame deadline and what blocks the main thread
- [Make a list cell accessible](make-a-list-cell-accessible.md): flattening rows, custom actions and input labels
