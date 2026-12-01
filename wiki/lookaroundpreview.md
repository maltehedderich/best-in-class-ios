---
type: api
title: Look Around previews
summary: "Request a Look Around scene for the selected place and show it in a LookAroundPreview, which expands to full screen on tap."
aliases: [LookAroundPreview, MKLookAroundSceneRequest, Look Around, street-level view]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-maps pp.1197-1200]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Look Around previews

Look Around shows what a place looks like from a first-person view. In SwiftUI, `LookAroundPreview` shows a small preview of it in whatever layout you choose, and the user can expand it into the full-screen, immersive view and tap around and move [@tech-maps pp.1197-1198].

## When to use

- If the user selects a place and a street-level view would help → fetch its scene with `MKLookAroundSceneRequest` and show a `LookAroundPreview`. [@tech-maps pp.1197-1198]
- Show the preview only when you have a scene: the book checks that the backing `MKMapItem` supports Look Around, and shows the small view only then. [@tech-maps p.1198; @tech-maps p.1199]
- If the preview must fit the layout → give it the size you need: it matches that size and does its best to adapt, whether it covers the whole view or has a fixed frame. The book shows a long strip and a small square. [@tech-maps p.1199]
- For the search and the selection that feed it → see [Map search and marker selection](mklocalsearch.md). [@tech-maps p.1198]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `MKLookAroundScene` | type | The scene to show; the sample keeps it in a local state variable | [@tech-maps p.1198] |
| `MKLookAroundSceneRequest(mapItem:)` | initializer | Requests the scene for a map item | [@tech-maps p.1199] |
| `scene` | async property | The request's result, awaited | [@tech-maps p.1199] |
| `LookAroundPreview(scene:)` | SwiftUI view | Takes a binding to the scene; tap to expand to full screen | [@tech-maps p.1199] |

## Example

Fetch the scene for the selected item, clearing the old one first [@tech-maps pp.1198-1199]; [full listing](../raw/chapters/tech-maps.md#p1198).

```swift
// Adapted from [@tech-maps pp.1198-1199]
private func fetchLookAround() {
    guard let selectedPoint = selection else {
        return
    }
    look = nil

    Task {
        let req = MKLookAroundSceneRequest(mapItem: selectedPoint)
        look = try? await req.scene
    }
}
```

Show the preview in a bottom inset once `look` is set; it expands on tap [@tech-maps p.1199]; [full listing](../raw/chapters/tech-maps.md#p1199).

```swift
.safeAreaInset(edge: .bottom) {
    VStack(spacing: 0) {
        if let _ = look {
            LookAroundPreview(scene: $look)
                .frame(height: 100)
                .clipShape(RoundedRectangle(cornerRadius: 22))
                .padding(.horizontal)
        }
        Button("Show Parking") {
            showParking()
        }
    }
}
```

## Gotchas

- Call `fetchLookAround()` when the selection binding changes. [@tech-maps p.1198]
- The sample sets `look = nil` before the request, so the previous place's preview disappears while the new scene loads. [@tech-maps p.1199]
- **Not in the book:** the declaration of `look` (its type is `MKLookAroundScene` per the prose; the code treats it as optional) and the `onChange` that calls `fetchLookAround()` are not printed; the listing is a fragment. [@tech-maps pp.1198-1199]
- **Not in the book:** the check that the map item supports Look Around is described, but no code shows it. [@tech-maps p.1198]
- **Not in the book:** no code reacts to the user leaving full-screen Look Around. [@tech-maps pp.1198-1200]

## Since the book

- **Book gap:** `LookAroundPreview(scene:)` takes a `Binding<MKLookAroundScene?>`, and the request's async `scene` property returns an optional `MKLookAroundScene`, so the sample's `look` is an optional scene. The initializer also takes `allowsNavigation`, `showsRoadLabels`, `pointsOfInterest` and `badgePosition`. ([Apple: init(scene:allowsNavigation:showsRoadLabels:pointsOfInterest:badgePosition:)](https://developer.apple.com/documentation/mapkit/lookaroundpreview/init(scene:allowsnavigation:showsroadlabels:pointsofinterest:badgeposition:)), [Apple: MKLookAroundSceneRequest.scene](https://developer.apple.com/documentation/mapkit/mklookaroundscenerequest/getscenewithcompletionhandler(_:)), checked 2026-12-01)
- **Book gap:** To open the full-screen viewer yourself and learn when people leave it, use `lookAroundViewer(isPresented:scene:allowsNavigation:showsRoadLabels:pointsOfInterest:onDismiss:)`. ([Apple: lookAroundViewer](https://developer.apple.com/documentation/swiftui/view/lookaroundviewer(ispresented:scene:allowsnavigation:showsroadlabels:pointsofinterest:ondismiss:)), checked 2026-12-01)

## Related

- [Maps in SwiftUI](maps.md): the map the preview sits on
- [Map search and marker selection](mklocalsearch.md): the search and selection that choose the place
