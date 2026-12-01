---
type: topic
title: Search
summary: "Put search in the navigation bar unless a tab or a bottom sheet fits the app better, and build it from the standard parts: field, trailing buttons, scope bar."
aliases: [UISearchBar, UISearchController, searchable, searchCompletion, hidesSearchBarWhenScrolling, showsSearchResultsController, search bar, search placement, search field, search results controller]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-search pp.706-716, design-bars pp.481-483]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Search

Whatever the amount of data, people will want to find part of it quickly, and iOS has had a well-defined search experience for several releases [@ux-search p.706]. The most common setup is a search bar in the navigation bar, and the book's advice is to follow the platform's conventions rather than get fancy [@ux-search pp.706-707]. Suggestions, tokens, scope bars, filters and custom search UI are on [Search tokens, scopes, suggestions and filters](search-refinements.md).

## Rules

- If anything in the app needs searching → use a search bar. A plain text field would feel out of place, and you would have to rebuild what the search bar provides or go without it. [@design-bars p.482]
- Search in the navigation bar is probably the option to use most of the time: it is by far the most common approach on iOS, has a lot of system support and is well understood. [@ux-search p.709]
- If the app is built on a tab bar → consider a dedicated search tab, for near-immediate access. Once it is tapped, the usual search patterns apply. [@ux-search p.709]
- If the interface is immersive, with no navigation bar at the top and no tab bar (Maps) → consider a bottom sheet for search. [@ux-search pp.710-711]
- Make search obvious: use the well-known patterns, copy and icons that signal search, and no surprises. [@ux-search p.711]
- Make it quick: present the search interface right away, even before all the data it needs has arrived. [@ux-search p.711]
- Make it accessible, in the sense of easy to find: keep it visible where possible, not in a menu or a settings view, unless it searches only what is there. [@ux-search pp.711-712]
- Search bars usually start hidden and appear when people scroll down. To show the bar from the start, set `navigationItem.hidesSearchBarWhenScrolling = false`. [@ux-search pp.707-708]
- If the bar starts hidden → expect VoiceOver to miss it, and show the bar by default while VoiceOver is running if it does. [@ux-search p.708]
- Always include the clear button in the field's trailing position; selecting and deleting the text is far more cumbersome. The system offers buttons such as clear and bookmark, and you can add your own. [@ux-search pp.712-713; @design-bars pp.482-483]
- Decide what typing does: filter the data already on screen, or show a separate results view. In UIKit, set `showsSearchResultsController = true` to show your own results controller when search starts; skip the controller if you only filter what is showing. [@ux-search pp.714-715; @design-bars p.483]
- In SwiftUI, attach `searchable` where it belongs in `body`: SwiftUI picks the field's placement from that position and the environment. Results and suggestions are yours to drive; mark each suggestion with `.searchCompletion(_:)`. [@ux-search p.712; @ux-search pp.715-716]
- Give the field a placeholder that says what can be found; it lowers the friction to the data people want. Wording: [Search tokens, scopes, suggestions and filters](search-refinements.md). [@design-bars p.483]

## How it works

Search bars sift through the data of the current context and usually sit right below the navigation bar [@design-bars p.481]. Where search can live [@ux-search pp.708-711]:

| Place | Use when | The book's example |
|---|---|---|
| Navigation bar | Most of the time | Messages, with the bar revealed by a swipe down |
| Tab bar item | The app's navigation is built on tabs | The App Store |
| Bottom sheet | An immersive interface without top navigation or tab bar | Maps; see [Half-height sheets and detents](sheets-and-detents.md) |
| A dedicated button | not stated | not shown |

The standard parts [@ux-search pp.712-716]:

| Part | UIKit | SwiftUI | Page |
|---|---|---|---|
| Search input | `UISearchBar`, which can be pinned or collapsed | the `searchable` modifier | [@ux-search p.712; @design-bars p.482] |
| Results and interface updates | `UISearchController`, with `showsSearchResultsController` | the view hierarchy you set up | [@ux-search p.712; @ux-search p.715] |
| Trailing buttons | clear, bookmark, or your own | not shown | [@ux-search pp.712-713] |
| Scope bar | typically a `UISegmentedControl` beneath the search bar | not shown | [@ux-search p.713] |
| View shown on focus | your own view, when the bar becomes first responder | suggestions in the `searchable` closure | [@ux-search pp.714-716] |

Search is often two steps: tapping the bar can bring up a view of common searches (Messages shows recent contacts and links), and typing then either updates what is on screen or shows a different view [@ux-search pp.714-715].

## Implementation

### SwiftUI

A list with a search field, and suggestions built in the `searchable` closure [@ux-search pp.715-716]; [full listing](../raw/chapters/ux-search.md#p715).

```swift
List(places) { place in
    Text(place.name)
}
.searchable(text: $searchTerm) {
    ForEach(suggestions) { suggestion in
        HStack {
            Image(systemName:"globe.americas.fill")
                .resizable()
                .frame(width: 12, height: 12)
                .font(.caption)
            Text(suggestion.name)
        }
        .searchCompletion(suggestion.name)
    }
}
```

### UIKit

Show the bar from the start, check for VoiceOver, and ask for your own results controller [@ux-search p.708; @ux-search p.715].

```swift
// Adapted from [@ux-search p.708; @ux-search p.715]
navigationItem.hidesSearchBarWhenScrolling = false

if UIAccessibility.isVoiceOverRunning {
    // Show search bar by default
}

searchController.showsSearchResultsController = true
```

## Pitfalls

- The prose writes the SwiftUI modifier as `.searchable(text)`; the sample calls `.searchable(text: $searchTerm)`. [@ux-search p.712; @ux-search p.716]
- **Not in the book:** the VoiceOver branch holds only a comment; p.708 does not print the code that shows the bar there. [@ux-search p.708]
- **Not in the book:** setting up the `UISearchController` itself (creating it, putting its bar on screen, reading the typed text) is not printed; only the two properties above are. [@ux-search p.708; @ux-search pp.712-715]
- **Not in the book:** the SwiftUI sample does not show how `places` is filtered by `searchTerm` or where `suggestions` comes from. [@ux-search pp.715-716]

## How to test

- Turn VoiceOver on and open each screen with a hidden search bar: VoiceOver should reach the bar. See [VoiceOver](voiceover.md). [@ux-search p.708]

## Since the book

- **iOS 26:** The HIG now names three entry points for search on iPhone: a tab, a toolbar at the bottom or top of the screen, or a field inline with the content it searches. Place search in a bottom toolbar if there's room, as a field or a button that animates into a field above the keyboard; in a top toolbar (the navigation bar) it appears as a button. A bottom sheet is not among the listed placements. ([Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 26:** The book's layout, a bar stacked below the navigation bar's title, is UIKit's `stacked` placement and SwiftUI's `navigationBarDrawer`. iOS 26 adds `integrated`, `integratedButton` and `integratedCentered` to `UINavigationItem.SearchBarPlacement` and deprecates `inline`; `searchBarPlacementAllowsToolbarIntegration` (default true) lets the system put the bar among the toolbar items on iPhone. In SwiftUI, `searchToolbarBehavior(_:)` with `minimize` shows the field as a button until it is tapped. ([Apple: SearchBarPlacement.stacked](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacement-swift.enum/stacked), [Apple: SearchBarPlacement.integrated](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacement-swift.enum/integrated), [Apple: SearchBarPlacement.integratedButton](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacement-swift.enum/integratedbutton), [Apple: SearchBarPlacement.integratedCentered](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacement-swift.enum/integratedcentered), [Apple: SearchBarPlacement.inline](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacement-swift.enum/inline), [Apple: searchBarPlacementAllowsToolbarIntegration](https://developer.apple.com/documentation/uikit/uinavigationitem/searchbarplacementallowstoolbarintegration), [Apple: searchToolbarBehavior(_:)](https://developer.apple.com/documentation/swiftui/view/searchtoolbarbehavior(_:)), [Apple: navigationBarDrawer](https://developer.apple.com/documentation/swiftui/searchfieldplacement/navigationbardrawer), checked 2026-12-01)
- **iOS 18, iOS 26:** Mark a search tab with the `search` tab role (`Tab(role: .search)`) in SwiftUI or a `UISearchTab` in UIKit (iOS 18). Since iOS 26 the system sets it apart at the trailing end of the tab bar, and a search field takes the place of the tab bar. The HIG (updated 2026-06) offers a standard tab, which opens a landing page for suggestions and discovery, or a button that focuses the field at once; `tabViewSearchActivation(_:)` and `UISearchTab.automaticallyActivatesSearch` (iOS 26) activate search when the tab is selected. ([Apple: TabRole.search](https://developer.apple.com/documentation/swiftui/tabrole/search), [Apple: UISearchTab](https://developer.apple.com/documentation/uikit/uisearchtab), [Apple: tabViewSearchActivation(_:)](https://developer.apple.com/documentation/swiftui/view/tabviewsearchactivation(_:)), [Apple: SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), [Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: automaticallyActivatesSearch](https://developer.apple.com/documentation/uikit/uisearchtab/automaticallyactivatessearch), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `searchable(text:placement:prompt:suggestions:)`, the trailing-closure form the SwiftUI sample uses, deprecated: use `searchable(text:placement:prompt:)` with the `searchSuggestions(_:)` modifier, and keep `searchCompletion(_:)` on each suggestion. ([Apple: searchable(text:placement:prompt:suggestions:)](https://developer.apple.com/documentation/swiftui/view/searchable(text:placement:prompt:suggestions:)), [Apple: searchSuggestions(_:)](https://developer.apple.com/documentation/swiftui/view/searchsuggestions(_:)), checked 2026-12-01)
- **Book gap:** Create the controller with `UISearchController(searchResultsController:)`, assign it to `navigationItem.searchController`, and always set its `searchResultsUpdater`, whose `updateSearchResults(for:)` updates the results from what people type. ([Apple: init(searchResultsController:)](https://developer.apple.com/documentation/uikit/uisearchcontroller/init(searchresultscontroller:)), [Apple: UINavigationItem.searchController](https://developer.apple.com/documentation/uikit/uinavigationitem/searchcontroller), [Apple: UISearchResultsUpdating](https://developer.apple.com/documentation/uikit/uisearchresultsupdating), checked 2026-12-01)
- **Book gap:** In SwiftUI the search itself is yours: keep the text (and any tokens) in your own storage and update the results whenever it changes. ([Apple: Performing a search operation](https://developer.apple.com/documentation/swiftui/performing-a-search-operation), checked 2026-12-01)

## Related

- [Search tokens, scopes, suggestions and filters](search-refinements.md): what to show on focus, tokens, scope bars, filter menus, feedback and custom search
- [Empty states](empty-states.md): the view for no search yet or no results, and `ContentUnavailableView.search`
- [Choosing the right bar](choosing-a-bar.md): the bar vocabulary the search chapter builds on
- [Navigation bars](navigation-bars.md): the bar that usually holds the search field
- [Tab bars](tab-bars.md): when a search tab fits
- [Half-height sheets and detents](sheets-and-detents.md): the bottom sheet for search in immersive apps
- [Detecting assistive technologies](assistive-technology-status.md): `UIAccessibility.isVoiceOverRunning` and its notification
- [Spotlight search](spotlight.md): making app content findable from system search
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md), [Polish a list screen](polish-a-list-screen.md)
