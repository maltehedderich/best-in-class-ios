---
type: source
id: ux-search
title: "Search"
book: ux
pages: [706, 722]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Search

Raw text: [raw/chapters/ux-search.md](../raw/chapters/ux-search.md) · Digest: [meta/digests/ux-search.json](../meta/digests/ux-search.json)

## Summary

Search on iOS follows established conventions, and the chapter teaches where to place search (navigation bar by default, a tab bar item, or a bottom sheet), what its standard parts are (search input, trailing buttons, scope bar, search controller), and how to polish it. It centers on `UISearchBar`, `UISearchController`, `UISegmentedControl` and the SwiftUI `searchable` modifier with `searchCompletion`, plus UIKit search tokens. The tips cover suggestions on focus, empty data views, progress feedback, filtering through context menus or sheets, and when a customized search UI is acceptable. It assumes familiarity with iOS bars, navigation controllers and basic SwiftUI lists.

## Three Key Takeaways

1. Nearly every iOS app gains from offering search. [@ux-search p.722]
2. Keep to the platform's established search patterns unless there is a strong reason to depart. [@ux-search p.722]
3. Surface common data up front when search opens to make searching faster. [@ux-search p.722]

## Section map

| Section | Page |
|---|---|
| [Where to Include Searching](../raw/chapters/ux-search.md#p708) | 708 |
| › [Navigation bars](../raw/chapters/ux-search.md#p709) | 709 |
| › [Tab Bars](../raw/chapters/ux-search.md#p709) | 709 |
| › [Bottom Sheet](../raw/chapters/ux-search.md#p710) | 710 |
| [Components of Searching](../raw/chapters/ux-search.md#p712) | 712 |
| › [Search Input](../raw/chapters/ux-search.md#p712) | 712 |
| › [Search Input Buttons](../raw/chapters/ux-search.md#p712) | 712 |
| › [Scope Bar](../raw/chapters/ux-search.md#p713) | 713 |
| [The Search Controller](../raw/chapters/ux-search.md#p714) | 714 |
| [Tips](../raw/chapters/ux-search.md#p716) | 716 |
| › [Leverage Search Tokens in UIKit](../raw/chapters/ux-search.md#p716) | 716 |
| › [Hint at Common Data](../raw/chapters/ux-search.md#p717) | 717 |
| › [Empty Data](../raw/chapters/ux-search.md#p718) | 718 |
| › [Feedback](../raw/chapters/ux-search.md#p719) | 719 |
| › [Filtering Patterns](../raw/chapters/ux-search.md#p719) | 719 |
| › [Customized Search](../raw/chapters/ux-search.md#p720) | 720 |
| [Three Key Takeaways](../raw/chapters/ux-search.md#p722) | 722 |

## Notes

- The Tab Bars text names the App Store as the example of a search tab, but the slide on that page shows a different app's tab bar (Today, News+, Audio, Following, Search). [@ux-search pp.709-710]
- The Maps slide on the trailing-buttons page shows the search text printed as "Cupterino", a misspelling of Cupertino. [@ux-search p.713]
- The SwiftUI `searchable` sample is split across a page break, with the closing brace of the `List` starting the second fenced block. [@ux-search pp.715-716]

## Derived pages

<!-- generated:derived -->
- [Empty states](../wiki/empty-states.md) (updated) · topic · p.718
- [Half-height sheets and detents](../wiki/sheets-and-detents.md) (updated) · topic · pp.710-711
- [Search](../wiki/search.md) (updated) · topic · pp.706-716
- [Search tokens, scopes, suggestions and filters](../wiki/search-refinements.md) (updated) · topic · pp.713-714, pp.716-722
- [Polish a list screen](../wiki/polish-a-list-screen.md) (updated) · playbook · pp.706-722
- [Stress-test a design against real data](../wiki/design-robustness-checklist.md) (updated) · checklist · p.718
<!-- /generated:derived -->
