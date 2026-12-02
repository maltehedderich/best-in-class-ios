---
type: topic
title: Search tokens, scopes, suggestions and filters
summary: "Offer common searches on focus, combine criteria with tokens, narrow with a scope bar, filter through a menu or sheet, and show progress for slow searches."
aliases: [search tokens, scope bar, UISegmentedControl, search suggestions, filter button, customized search, search scopes, search placeholder]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-search pp.713-714, ux-search pp.716-722, design-bars pp.489-492]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Search tokens, scopes, suggestions and filters

Once the search field is in place, these patterns make search faster: common searches shown up front, tokens that combine criteria, a scope bar for categories, filters for more, and honest feedback while results load [@ux-search pp.716-719; @design-bars pp.489-490]. Placement, the field and the results controller are on [Search](search.md).

## Rules

- When the field gets focus, it can help to show what people commonly search for, as Messages does with recently shared links and contacts. Done well, it can save the search altogether. [@ux-search p.717; @ux-search p.722]
- Let people combine criteria with search tokens, such as a year and a place in Photos, instead of typing one long query. [@ux-search pp.716-717; @design-bars pp.489-490]
- Make tokens from terms people commonly search for. Tokens combine, and each can be undone with one tap. [@design-bars p.490]
- Add a scope bar when results fall into a few known categories, such as note types (.pdf, .txt) in a notes app. [@ux-search pp.713-714]
- If a scope bar would need more than three options → the filtering has probably outgrown it, or you offer too much that may not be relevant. [@ux-search p.714]
- Don't add much more than a segmented control to the search bar; a crowded search bar overwhelms. [@design-bars p.490]
- If the scope bar is too limiting → add a filter button with a filter icon; most people know it refines the search. [@ux-search p.719]
- If there are four or five filter options → a context menu probably makes sense; it can also nest a submenu. [@ux-search pp.719-720]
- If filtering takes more than that → consider presenting every option in a sheet or a modal view. [@ux-search p.720]
- Show where the search stands, whether results update as people type or after they submit. If the data comes from an API, show a progress view, a spinner or anything else. [@ux-search p.719]
- If a search runs past about four or five seconds → a refreshed message saying you are still fetching can be a nice touch. [@ux-search p.719]
- Write a placeholder that names what can be found ("Find bookings, flights and more…" in a travel app), not a bare "Search…". [@ux-search p.719]
- Stick to the platform's search patterns unless you have a compelling reason not to. [@ux-search p.722]
- If you build custom search UI anyway → try to design it so it reinforces the standard conventions: a search button brings up search, and a text field narrows the results. Things 3's custom search stays functional because it is easy to understand. [@ux-search pp.720-721]
- In UIKit, change the search bar's fonts, colors and padding through its text label, which is public. [@ux-search p.721]

## How it works

How far to go when narrowing results, as the book scales it [@ux-search pp.713-714; @ux-search pp.719-720]:

| Options | Pattern |
|---|---|
| A few known categories, three at most | Scope bar beneath the search bar, typically a `UISegmentedControl` |
| Four or five | Filter button that opens a context menu |
| More involved | Filter button that opens a sheet or a modal view |

- Tokens are a different tool: they combine criteria inside the field rather than pick one category. "All photos from 2019 that were in New York City, New York" becomes a year token plus a place token. [@ux-search p.717]
- The book says there are no hard and fast rules for filtering; the table is its way of thinking about it. [@ux-search p.719]
- Few apps use tokens. The book's guess is that they came in quietly, as an iOS 13 enhancement. [@design-bars p.490]

## Examples

- **Photos:** a "December" token in the field, suggestions with photo counts below it [@ux-search p.717]; a "March" token followed by the typed text "2" [@design-bars p.490].
- **Mail:** a two-part scope bar, All Mailboxes or Current Mailbox, above suggested searches. [@ux-search pp.713-714; @design-bars p.490]
- **Messages:** tapping the search field shows recent contacts and shared links. [@ux-search p.717]
- **A video game app:** filters for the games themselves, plus a submenu that filters them by platform. [@ux-search pp.719-720]
- **Things 3:** a gesture opens a card-style Quick Find with recent lists. Apart from the card, it works like any other search. The slide's caption asks that custom search stay understandable, easy to find and accessible. [@ux-search pp.720-721]

## Pitfalls

- Custom search rarely ends up in between: it tends to go either great or terrible. [@ux-search p.720]
- A search that shows a static screen while it fetches leaves people wondering whether they did something wrong or the app froze. [@ux-search p.719]
- **Not in the book:** no code and no API names for search tokens, the scope bar's setup, the filter button or the search bar's text label. `UISegmentedControl` is the only class named. [@ux-search pp.713-714; @ux-search pp.716-721; @design-bars pp.489-490]
- **Not in the book:** the book presents search tokens as a UIKit feature and gives no SwiftUI route. [@ux-search p.716]
- **Not in the book:** p.717 recommends a view of common searches on focus but prints no code for it. The nearest samples, the SwiftUI suggestions closure and the UIKit results-controller flag, are on [Search](search.md). [@ux-search p.717]

## Since the book

- **iOS 16:** SwiftUI has search tokens too: `searchable(text:tokens:placement:prompt:token:)`, and scope bars through `searchScopes(_:scopes:)`. The HIG suggests pairing tokens with search suggestions, since people may not know which tokens exist. ([Apple: searchable(text:tokens:placement:prompt:token:)](https://developer.apple.com/documentation/swiftui/view/searchable(text:tokens:placement:prompt:token:)), [Apple: searchScopes(_:scopes:)](https://developer.apple.com/documentation/swiftui/view/searchscopes(_:scopes:)), [Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)
- **Book gap:** In UIKit the search bar exposes its field as `searchTextField`, a `UISearchTextField` (iOS 13) that holds `UISearchToken` objects in its `tokens` array. A scope bar comes from `scopeButtonTitles` on `UISearchBar` (shown with two or more titles); `UISearchController.scopeBarActivation` sets when it appears. ([Apple: UISearchTextField](https://developer.apple.com/documentation/uikit/uisearchtextfield), [Apple: UISearchBar.searchTextField](https://developer.apple.com/documentation/uikit/uisearchbar/searchtextfield), [Apple: scopeBarActivation](https://developer.apple.com/documentation/uikit/uisearchcontroller/scopebaractivation-swift.property), checked 2026-12-01)
- **Book gap:** For common searches on focus, set `searchSuggestions` on `UISearchController` (iOS 16) or use the `searchSuggestions(_:)` modifier in SwiftUI. The HIG suggests recent searches before search begins and predictive suggestions as people type. ([Apple: UISearchController.searchSuggestions](https://developer.apple.com/documentation/uikit/uisearchcontroller/searchsuggestions), [Apple: searchSuggestions(_:)](https://developer.apple.com/documentation/swiftui/view/searchsuggestions(_:)), [Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)

## Related

- [Search](search.md): placement, the search field, trailing buttons and the results controller
- [Empty states](empty-states.md): the view for no search yet or no results
- [Context menus](context-menus.md): building the menu behind a filter button
- [Breaking conventions tactfully](breaking-conventions.md): when a custom pattern, such as a custom search, is worth it
- [Loading controls](loading-controls.md): the spinner and progress bar for slow searches
- Playbooks that use this page: [Polish a list screen](polish-a-list-screen.md)
