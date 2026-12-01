---
type: topic
title: Maps in SwiftUI
summary: "Build a map from Map and Marker content, switch styles at runtime, show the user's location and the built-in controls, and never hide the Apple Maps logo or legal link."
aliases: [MapKit, Map, Marker, MapStyle, mapStyle, MKMapView, UserAnnotation, MapUserLocationButton, Apple Maps logo, points of interest, map controls]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-maps pp.1188-1193, tech-maps pp.1200-1205]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Maps in SwiftUI

MapKit powers every map on Apple platforms, from iOS and iPadOS to macOS, tvOS, watchOS, visionOS and Mac Catalyst [@tech-maps p.1189]. In SwiftUI you use the `Map` view, which became much more flexible in iOS 17 and takes its markers from a result builder; the chapter's SwiftUI code relies on that API. In UIKit the counterpart is `MKMapView` [@tech-maps pp.1189-1190]. Search, selection and Look Around have their own pages.

## Rules

- Use MapKit whenever the app needs geographic map features, and look past GPS and navigation for other uses. [@tech-maps p.1205]
- Keep the map familiar to users, even when it serves an unusual purpose. [@tech-maps p.1205]
- In SwiftUI, build the map with `Map` and put `Marker`s in its content closure. One marker with a title and a coordinate already gives a full, working map. [@tech-maps pp.1189-1190]
- In UIKit, add an `MKMapView` with flexible width and height, and add an `MKPointAnnotation` with a title and a coordinate for each pin. [@tech-maps p.1190]
- Pick the emphasis by the map's role: the default style (rich, saturated, inviting interaction) when the map is the main content, the muted style when it only supports other data. [@tech-maps p.1191]
- Keep the `MapStyle` in `@State` and apply it with `.mapStyle`. Changing the value re-renders the map, so users can switch styles at runtime. [@tech-maps pp.1192-1193]
- Before you place annotations for common kinds of places yourself, check whether the standard style's points of interest already show them. [@tech-maps pp.1201-1202]
- If you show the user with `UserAnnotation` → add `MapUserLocationButton` as well; the annotation alone does not move the map to the user. [@tech-maps pp.1200-1201]
- Add the built-in controls (`MapCompass`, `MapScaleView`, `MapUserLocationButton`, `MapPitchToggle`) in `.mapControls`, or place them anywhere: they are ordinary SwiftUI views. [@tech-maps p.1201]
- Don't hide the Apple Maps logo or the legal link. Leave about 7 points of padding at their sides and about 10 points above and below; hiding them can get the app rejected. [@tech-maps p.1204]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Map view | `MKMapView` | `Map` | [@tech-maps pp.1189-1190] |
| Pin | `MKPointAnnotation`, added with `addAnnotation` | `Marker` in the content closure | [@tech-maps pp.1189-1190] |
| Look | default and muted emphasis | `MapStyle` through `.mapStyle` | [@tech-maps p.1191] |
| The user's position | not shown | `UserAnnotation` | [@tech-maps p.1200] |
| Controls | not shown | `MapCompass`, `MapScaleView`, `MapUserLocationButton`, `MapPitchToggle` | [@tech-maps p.1201] |
| Built-in points of interest | not shown | `.standard(pointsOfInterest:)` | [@tech-maps p.1201] |

The three SwiftUI styles [@tech-maps p.1191]:

| Style | Shows |
|---|---|
| `.standard` | A map that looks like vector graphics, in rich, vibrant colors; the same as UIKit's standard style |
| `.imagery` | Satellite imagery |
| `.hybrid` | Satellite imagery with roads and names from the standard style on top |

The standard style's initializer also takes `elevation` (`.realistic`), `emphasis` (`.muted`), `pointsOfInterest` (`.including(_:)` with `MKPointOfInterestCategory` values) and `showsTraffic` [@tech-maps p.1201]. The book lists 39 point-of-interest categories, among them airports, ATMs, cafés, EV chargers, hospitals, parking, pharmacies, public transit, restrooms and zoos [@tech-maps pp.1202-1203].

## Implementation

### SwiftUI

A whole map with one marker [@tech-maps p.1189]:

```swift
// Adapted from [@tech-maps p.1189]
Map() {
    Marker("Apple Park",
           coordinate: .applePark)
}
```

Switching styles at runtime: a segmented picker sets `selection`, and `onChange` turns it into a style [@tech-maps pp.1192-1193] ([full listing](../raw/chapters/tech-maps.md#p1192)):

```swift
// Adapted from [@tech-maps pp.1192-1193]
@State private var selection: Int = 0
@State private var style: MapStyle = .standard

Map() {
    Marker("Apple Park", coordinate: .applePark)
}
.mapStyle(style)
// …
.onChange(of: selection) {
    switch selection {
    case 0: style = .standard
    case 1: style = .imagery
    case 2: style = .hybrid
    default: style = .standard
    }
}
```

The user's location with the built-in controls [@tech-maps pp.1200-1201]:

```swift
// Adapted from [@tech-maps p.1201]
Map {
    UserAnnotation()
}
.mapControls {
    MapCompass()
    MapScaleView(anchorEdge: .leading)
    MapUserLocationButton()
    MapPitchToggle()
}
```

Parking from the style, with no annotations of your own [@tech-maps pp.1201-1202]:

```swift
// Adapted from [@tech-maps p.1201]
private let poi: [MKPointOfInterestCategory] = [.parking]

Map()
    .mapStyle(.standard(elevation: .realistic,
                        emphasis: .muted,
                        pointsOfInterest: .including(poi),
                        showsTraffic: true))
```

### UIKit

The same map with one pin, in `viewDidLoad()` [@tech-maps p.1190]. The cited pages show no UIKit code for styles, the user's location or controls.

```swift
// Adapted from [@tech-maps p.1190]
let map = MKMapView(frame: view.bounds)
view.addSubview(map)
map.autoresizingMask = [.flexibleWidth,
                        .flexibleHeight]

let ap = MKPointAnnotation()
ap.title = "Apple Park"
ap.coordinate = .applePark
map.addAnnotation(ap)
```

## Pitfalls

- `UserAnnotation()` puts the user on the map but does not focus the map on them. [@tech-maps p.1200]
- The App Review paragraph says the logo and legal link are "now shown" when the map is 200×100 or smaller. Next to "in other cases", the sentence reads as if "not shown" was meant; the book says no more. [@tech-maps p.1204]
- The author believes that searching for one of the point-of-interest categories gets custom markers (the blue "P" parking pins) for free, but says he could not confirm it in the documentation. [@tech-maps p.1203]
- **Not in the book:** `.applePark` is a coordinate the sample project defines; the cited pages do not print its definition. [@tech-maps p.1189]
- **Not in the book:** the cited pages show `UserAnnotation` and `MapUserLocationButton` without any location permission request or Info.plist key. [@tech-maps pp.1200-1201]
- **Not in the book:** p.1191 names UIKit's default and muted emphasis styles but prints no UIKit code that sets them. [@tech-maps p.1191]

## Since the book

- **iOS 18, iOS 27:** `MKPointOfInterestCategory` now lists more than 80 categories, not the 39 the book counts: iOS 18 added ones such as `castle` and `animalService`, iOS 27 ones such as `airportTerminal` and `scenicView`. Check Apple's list before you filter points of interest. ([Apple: MKPointOfInterestCategory](https://developer.apple.com/documentation/mapkit/mkpointofinterestcategory), checked 2026-12-01)
- **Book gap:** The system gives an app no location data until it is authorized: add `NSLocationWhenInUseUsageDescription` to the Info.plist (requests fail at once without it) and ask with `CLLocationManager`'s `requestWhenInUseAuthorization()` when people reach the feature that needs it, not at launch. ([Apple: Requesting authorization to use location services](https://developer.apple.com/documentation/corelocation/requesting-authorization-to-use-location-services), [Apple: NSLocationWhenInUseUsageDescription](https://developer.apple.com/documentation/bundleresources/information-property-list/nslocationwheninuseusagedescription), checked 2026-12-01)
- **HIG, 2024-12:** The Maps guidelines suggest 7 points of padding beside the Apple logo and legal link and 10 points above and below, allow parts of the interface to cover them temporarily but not all the time, and say they aren't shown on maps smaller than 200x100 pixels, so the book's "now shown" reads as "not shown". ([Apple: Maps](https://developer.apple.com/design/human-interface-guidelines/maps), checked 2026-12-01)
- **Book gap:** In UIKit, set the emphasis with a `MKStandardMapConfiguration` created with `init(emphasisStyle:)` (`MKStandardMapConfiguration.EmphasisStyle`, default or muted) and assign it to the map view's `preferredConfiguration` (iOS 16). ([Apple: init(emphasisStyle:)](https://developer.apple.com/documentation/mapkit/mkstandardmapconfiguration/init(emphasisstyle:)), [Apple: preferredConfiguration](https://developer.apple.com/documentation/mapkit/mkmapview/preferredconfiguration), checked 2026-12-01)

## Related

- [Map search and marker selection](mklocalsearch.md): finding nearby places with `MKLocalSearch`, showing them as markers and binding the map's selection
- [Look Around previews](lookaroundpreview.md): the street-level preview for a selected place, which expands to full screen
