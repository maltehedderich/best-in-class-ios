---
type: topic
title: AirDrop
summary: "AirDrop has no framework: text, images and URLs get it through the share sheet. A custom model needs a custom UTType, a transfer representation and code that opens the file."
aliases: [share a custom model, startAccessingSecurityScopedResource, receive an AirDrop file]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-airdrop pp.1042-1046, tech-airdrop pp.1049-1053]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# AirDrop

There is no AirDrop framework to import: apps reach AirDrop through the share sheet they already use [@tech-airdrop pp.1042-1043]. There are two routes. Types that already support it get the built-in AirDrop activity for free; a custom model needs its own registered type identifier and then goes through the share sheet too [@tech-airdrop p.1043].

## Rules

- If you share text, images or URLs → do nothing extra. AirDrop appears in the share sheet from `ShareLink` and from `UIActivityViewController`. [@tech-airdrop pp.1043-1045]
- You can hide AirDrop by adding `UIActivity.ActivityType.airDrop` to `excludedActivityTypes`. The author, with AirDrop a core platform feature, struggles to see a reason to. [@tech-airdrop pp.1044-1045]
- To AirDrop a custom model, take the five steps in [How it works](#how-it-works), in either framework. [@tech-airdrop p.1045; @tech-airdrop p.1053]
- Consider making the model layer `Codable` from the start. The author always does, as a rule of thumb, because saving to disk, JSON or AirDrop comes up sooner or later; `Codable` makes sharing easy, and `Transferable` then takes about one line. [@tech-airdrop p.1053]
- If the model travels as JSON → let the custom type conform to `public.json` (the book adds `public.data`). [@tech-airdrop p.1046; @tech-airdrop p.1053]
- In SwiftUI, a model that is `Transferable` and `Codable` shows AirDrop right away. The book still walks the whole flow (declare the type, share, import) as the practical route. [@tech-airdrop p.1046]
- In UIKit → share an object, not a struct: wrap the model in an `NSObject` class that adopts `UIActivityItemSource` and reports the custom type identifier. [@tech-airdrop pp.1050-1051]
- On the receiving device, call `startAccessingSecurityScopedResource()` on the incoming URL and stop if it returns false. Then read the `Data` and decode it as you would any JSON response. [@tech-airdrop p.1050; @tech-airdrop p.1052]
- Receive the URL with `onOpenURL` in SwiftUI, or with `scene(_:openURLContexts:)` in the UIKit scene delegate. [@tech-airdrop pp.1049-1050; @tech-airdrop p.1052]

## How it works

The book's five steps for a custom model, the same in both frameworks except for steps 3 to 5 [@tech-airdrop p.1045; @tech-airdrop p.1050]:

| Step | SwiftUI | UIKit | Page |
|---|---|---|---|
| 1. Make a custom `UTType` | Exported Type Identifiers in the target's Info tab | same | [@tech-airdrop pp.1045-1046; @tech-airdrop p.1050] |
| 2. Tell Xcode the app can import it | see [Content types and custom UTTypes](uttype.md) | same | [@tech-airdrop p.1045; @tech-airdrop p.1050] |
| 3. Associate the model with the type | `Transferable` with `CodableRepresentation(contentType:)` | `UIActivityItemSource` wrapper | [@tech-airdrop pp.1049-1051] |
| 4. Present the share sheet | `ShareLink(item:preview:)` | `UIActivityViewController(activityItems: [container], applicationActivities: nil)` | [@tech-airdrop pp.1049-1052] |
| 5. Handle the incoming URL | `onOpenURL` | `scene(_:openURLContexts:)` | [@tech-airdrop pp.1049-1052] |

The Xcode setup for steps 1 and 2 is on [Content types and custom UTTypes](uttype.md). The `Transferable` conformance is on [Transferable](transferable.md), the wrapper class on [UIActivityItemSource](uiactivityitemsource.md), and `ShareLink` on [The share sheet](share-sheet.md).

## Implementation

### SwiftUI

The receiving app decodes the file the URL points to [@tech-airdrop p.1050]:

```swift
.onOpenURL { url in
    guard url.startAccessingSecurityScopedResource() else {
        return
    }

    do {
        let modelData = try Data(contentsOf: url)
        let model = try JSONDecoder().decode(Model.self,
                                             from: modelData)
    } catch {
        print("Error decoding AirDrop model:\(error.localizedDescription)")
    }
}
```

### UIKit

The scene delegate does the same with the first URL context, then hands the chapter to the root controller [@tech-airdrop p.1052] ([full listing](../raw/chapters/tech-airdrop.md#p1052)):

```swift
// Adapted from [@tech-airdrop p.1052]
func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
    guard let firstURL = URLContexts.first,
          firstURL.url.startAccessingSecurityScopedResource() else {
        return
    }

    do {
        let bookData = try Data(contentsOf: firstURL.url)
        let decodedBook = try JSONDecoder().decode(BookChapterContainer.self, from: bookData)
        // …
    } catch {
        print("Error decoding AirDrop model: \(error.localizedDescription)")
    }
}
```

## Pitfalls

- The SwiftUI receiver decodes a placeholder type `Model`, not the chapter's `BookChapter`. [@tech-airdrop p.1050]
- In UIKit, the item source returns the `BookChapter` struct for the activity, but the receiver decodes `BookChapterContainer`. As printed, the shared payload and the decoded type differ. Not compiled. [@tech-airdrop pp.1051-1052]
- The AirDrop samples start security-scoped access to the URL and never end it, and the AirDrop chapter does not say when to release it. [@tech-airdrop p.1050; @tech-airdrop p.1052] The Handoff chapter covers ending it with `stopAccessingSecurityScopedResource()`: see [Handoff](handoff.md).
- **Not in the book:** how to tell an AirDropped file from other URLs that reach the same `onOpenURL`. [@tech-airdrop pp.1049-1050] For the UIKit scene delegate, the URL schemes chapter tries the custom scheme first and treats what is left as AirDrop: see [Handling incoming URLs](url-scheme-handling.md). Where URLs arrive in general: [Where launches and hand-ins arrive](scene-entry-points.md).

## Since the book

- **Book gap:** Balance each successful `startAccessingSecurityScopedResource()` with `stopAccessingSecurityScopedResource()` as soon as you finish with the file. Access that is never released leaks kernel resources; enough leaks stop the app from adding file locations to its sandbox until it relaunches. ([Apple: startAccessingSecurityScopedResource()](https://developer.apple.com/documentation/foundation/url/startaccessingsecurityscopedresource()), checked 2026-12-01)
- **Book gap:** Apple's article on custom types says a document type should conform to `public.content`, directly or through a type that does, so people can share it over AirDrop, and to `public.data` so the Files app can represent it. `public.json` conforms to `public.text`, which conforms to both. ([Apple: Defining file and data types for your app](https://developer.apple.com/documentation/uniformtypeidentifiers/defining-file-and-data-types-for-your-app), [Apple: UTType.text](https://developer.apple.com/documentation/uniformtypeidentifiers/uttype-swift.struct/text), checked 2026-12-01)

## Related

- [The share sheet](share-sheet.md): `ShareLink`, `UIActivityViewController` and excluding activities
- [Content types and custom UTTypes](uttype.md): exporting and claiming the custom type in the target's Info tab
- [Transferable](transferable.md): linking the SwiftUI model to its type
- [UIActivityItemSource](uiactivityitemsource.md): the UIKit wrapper that reports the type identifier
- [Where launches and hand-ins arrive](scene-entry-points.md): `onOpenURL` and the scene delegate among the other entry points
- [Handling incoming URLs](url-scheme-handling.md): the scene delegate that tries a custom URL scheme before AirDrop
- [Handoff](handoff.md): balancing security-scoped access to a file URL
- [Let people share and export content](share-content.md): AirDrop next to the other sharing routes
- [Data import and export](data-import-and-export.md): where import and export go, progress and supported formats
