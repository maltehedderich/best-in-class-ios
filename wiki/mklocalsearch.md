---
type: api
title: Map search and marker selection
summary: "Search for nearby places with MKLocalSearch, show the results as markers and bind the map's selection to the chosen item."
aliases: [MKLocalSearch, MKMapItem, map search, marker selection, nearby places]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-maps pp.1193-1197]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Map search and marker selection

`MKLocalSearch` finds places near a region, and each result is an `MKMapItem` that a SwiftUI `Marker` can show [@tech-maps pp.1194-1195]. A `Map` with a selection binding then tells you which marker the user tapped [@tech-maps p.1196]. The map itself, its styles and controls are on [Maps in SwiftUI](maps.md).

## When to use

- If the map should show places the framework finds (parking, say) → search with `MKLocalSearch` and show each result with `Marker(item:)`. [@tech-maps pp.1194-1195]
- If the app shows annotations and people should tap them → pass a selection binding to `Map`. Any `Hashable` type works, as long as the markers represent that type. [@tech-maps p.1196]
- If markers stand for different kinds of data (an arbitrary pin and map items) → tag each marker and use the tag's type, such as `Int`, for the selection. [@tech-maps p.1197]
- If the app is UIKit → `MKMapItem` and the search code stay essentially the same. [@tech-maps p.1196]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `MKLocalSearch.Request()` | initializer | Builds the search request | [@tech-maps p.1194] |
| `naturalLanguageQuery` | property | The search text, such as "Parking Spots" | [@tech-maps p.1194] |
| `resultTypes` | property | `.pointOfInterest` limits results to points of interest | [@tech-maps p.1194] |
| `region` | property | An `MKCoordinateRegion` with a `center` and a `span` | [@tech-maps p.1194] |
| `MKLocalSearch(request:)` | initializer | The search | [@tech-maps p.1194] |
| `start()` | async method | Runs the search; `response.mapItems` holds the results | [@tech-maps pp.1194-1195] |
| `MKMapItem` | type | One result; also the selection type in the book's sample | [@tech-maps pp.1194-1196] |
| `Marker(item:)` | SwiftUI view | A marker for an `MKMapItem` | [@tech-maps p.1195] |
| `Map(selection:)` | SwiftUI view | Binds the selected item; accepts any `Hashable` | [@tech-maps p.1196] |
| `.tag(_:)` | modifier | Gives a marker its own selection value | [@tech-maps p.1197] |

## Example

Search for parking near a coordinate and keep the results in state; the map lists them as markers [@tech-maps pp.1194-1195]; [full listing](../raw/chapters/tech-maps.md#p1194).

```swift
// Adapted from [@tech-maps pp.1194-1195]
@State private var parking: [MKMapItem] = []

private func showParking() {
    let request = MKLocalSearch.Request()
    request.naturalLanguageQuery = "Parking Spots"
    request.resultTypes = .pointOfInterest
    request.region = MKCoordinateRegion(center: .applePark,
                                        span: .searchSpan)

    Task {
        let search = MKLocalSearch(request: request)
        let response = try? await search.start()
        parking = response?.mapItems ?? []
    }
}
```

The markers, with a selection binding on the map [@tech-maps p.1196]; [full listing](../raw/chapters/tech-maps.md#p1196).

```swift
// Adapted from [@tech-maps p.1196]
@State private var selection: MKMapItem? = nil

Map(selection: $selection) {
    Marker("Apple Park", coordinate: .applePark)

    ForEach(parking, id: \.self) { parking in
        Marker(item: parking)
    }
}
// …
```

When the selection is not the map item itself, tag the markers [@tech-maps p.1197]:

```swift
// Use an Int instead of map items
@State private var selection: Int? = nil

Map(selection: $selection) {
    Marker("Apple Park", coordinate: .applePark)
        .tag(0)
    ForEach(parking, id: \.self) { parkingSpot in
        Marker(item: parkingSpot)
            .tag(parking.firstIndex(of: parkingSpot) ?? 0)
    }
}
```

## Gotchas

- The book's sample starts the search in a `Task` and awaits `start()` with `try?`, so in the sample a failed search leaves the list empty. [@tech-maps pp.1194-1195]
- MapKit infers what you are looking for and may restyle the markers on its own: the parking search gets blue pins with a "P". [@tech-maps p.1195]
- With `MKMapItem` as the selection type, the selection changes to the tapped parking spot. [@tech-maps p.1197]
- In the tag sample, `.tag(0)` marks Apple Park and the results are tagged by their index in `parking`, so a result at index 0 shares a tag with Apple Park. As printed, the first result and Apple Park both use 0. [@tech-maps p.1197]
- **Not in the book:** `.applePark` and `.searchSpan` are used but never defined. [@tech-maps pp.1194-1195]
- **Not in the book:** code that reacts to the selection changing, beyond the binding itself. The Look Around page's fetch runs when the selection changes, but its trigger is not printed either; see [Look Around previews](lookaroundpreview.md). [@tech-maps pp.1196-1197]

## Since the book

- **iOS 18:** To show a place card (hours, phone number, address) for a selected map item, apply `mapItemDetailSelectionAccessory(_:)` to the marker; `mapItemDetailPopover(isPresented:item:displaysMap:attachmentAnchor:)` presents one from any view. The Maps guidelines added place cards in December 2024. ([Apple: mapItemDetailSelectionAccessory(_:)](https://developer.apple.com/documentation/mapkit/mapcontent/mapitemdetailselectionaccessory(_:)), [Apple: mapItemDetailPopover](https://developer.apple.com/documentation/swiftui/view/mapitemdetailpopover(ispresented:item:displaysmap:attachmentanchor:)), [Apple: Maps](https://developer.apple.com/design/human-interface-guidelines/maps), checked 2026-12-01)

## Related

- [Maps in SwiftUI](maps.md): the map, markers, styles and controls this search runs on
- [Look Around previews](lookaroundpreview.md): the preview for the selected place
