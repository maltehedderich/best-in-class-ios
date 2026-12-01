---
type: source
id: tech-maps
title: "Maps"
book: tech
pages: [1188, 1205]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Maps

Raw text: [raw/chapters/tech-maps.md](../raw/chapters/tech-maps.md) · Digest: [meta/digests/tech-maps.json](../meta/digests/tech-maps.json)

## Summary

MapKit powers maps on every Apple platform, and the chapter centers on the SwiftUI `Map` view introduced in its flexible form with iOS 17, with `MKMapView` shown once as the UIKit counterpart. It teaches adding markers through a result-builder API, switching standard, imagery and hybrid map styles, searching for nearby points of interest with `MKLocalSearch`, and binding a selection to markers. The tips add Look Around previews with `LookAroundPreview`, the user's location and built-in map controls, points of interest placed through the `mapStyle` initializer, and the App Review rule about the Apple Maps logo and legal link. It assumes basic SwiftUI state and binding knowledge and some familiarity with UIKit view controllers.

## Three Key Takeaways

1. Reach for MapKit whenever an app needs geographic map features. [@tech-maps p.1205]
2. Maps suit more than GPS and navigation, so look for inventive uses in other kinds of apps. [@tech-maps p.1205]
3. Keep map experiences familiar to users even when the map serves an unusual purpose. [@tech-maps p.1205]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-maps.md#p1189) | 1189 |
| [Tips](../raw/chapters/tech-maps.md#p1197) | 1197 |
| › [LookAround](../raw/chapters/tech-maps.md#p1197) | 1197 |
| › [User Annotations and Map Controls](../raw/chapters/tech-maps.md#p1200) | 1200 |
| › [Customizing Map Styles](../raw/chapters/tech-maps.md#p1201) | 1201 |
| › [App Review](../raw/chapters/tech-maps.md#p1204) | 1204 |
| [Three Key Takeaways](../raw/chapters/tech-maps.md#p1205) | 1205 |

## Notes

- The App Review paragraph says the logo and legal link are "now shown" for a map of 200x100 or smaller; the sense of the sentence suggests "not shown", so it reads as a printed typo. [@tech-maps p.1204]
- The author says he could not confirm in the documentation that searched locations get custom marker styling automatically; the P pins are his inference. [@tech-maps p.1203]
- The `MapFig4View` and `MapFig5View` listings are fragments: the `look` state variable and the surrounding view are not shown. [@tech-maps pp.1197-1199]

## Derived pages

<!-- generated:derived -->
- [Maps in SwiftUI](../wiki/maps.md) (updated) · topic · pp.1188-1193, pp.1200-1205
- [Look Around previews](../wiki/lookaroundpreview.md) · api · pp.1197-1200
- [Map search and marker selection](../wiki/mklocalsearch.md) (updated) · api · pp.1193-1197
<!-- /generated:derived -->
