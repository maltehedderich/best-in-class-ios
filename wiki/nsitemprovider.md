---
type: api
title: NSItemProvider
summary: "An item provider promises data in one or more type identifiers and delivers it only when asked. Drag and drop, extensions and pickers all hand you one."
aliases: [NSItemProvider, NSItemProviderWriting, item provider, drag promise]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-drag-and-drop pp.1117-1119, tech-extensions pp.1315-1316, tech-live-photos pp.1153-1156]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# NSItemProvider

An item provider represents the "what" of an item that moves between apps, and it travels with a drag and its drop [@tech-drag-and-drop p.1117]. It lists uniform type identifiers; that list is a promise to deliver those formats, and the receiver picks the one it prefers [@tech-drag-and-drop p.1117]. The same class shows up in drag and drop, in extensions and in pickers.

## When to use

- If you start a drag in UIKit → wrap an item provider in a `UIDragItem`. [@tech-drag-and-drop pp.1118-1119]
- If you drag in SwiftUI → you typically use `Transferable` instead. [@tech-live-photos p.1153] The book's preference, and when `.onDrag` with an item provider still fits, are on [Drag and drop in SwiftUI](drag-and-drop-swiftui.md).
- If you write an extension that reads input → find item providers on the extension item, then load by type identifier. See [Extension activation rules and input handling](nsextensioncontext.md). [@tech-extensions pp.1315-1316]
- If a photo picker hands you a result in UIKit → load from its item provider; in SwiftUI the picker item uses `Transferable`. See [PHLivePhotoView](phlivephotoview.md). [@tech-live-photos p.1153]
- If you drag a custom model in UIKit → implement at least `NSItemProviderWriting`, and possibly `NSItemProviderReading`. [@tech-drag-and-drop p.1118]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `NSItemProvider(object:)` | initializer | Makes a provider from an object that supports it, such as an `NSString` | [@tech-drag-and-drop p.1119] |
| `NSItemProviderWriting` | protocol | Needed on a custom model so it can act as a provider | [@tech-drag-and-drop p.1118] |
| `NSItemProviderReading` | protocol | Possibly needed on a custom model as well; the book does not say when | [@tech-drag-and-drop p.1118] |
| `hasItemConformingToTypeIdentifier(_:)` | method | Checks whether the provider offers a type, for example `UTType.image.identifier` | [@tech-extensions p.1315] |
| `loadItem(forTypeIdentifier:options:completionHandler:)` | method | Loads the data for a type; the handler delivers a URL and an error | [@tech-extensions p.1315] |
| `canLoadObject(ofClass:)` | method | Checks that the provider can deliver an object of a class, e.g. `PHLivePhoto` | [@tech-live-photos pp.1153-1156] |
| `loadObject(ofClass:)` | method | Loads that object; the samples hop to the main queue inside the completion | [@tech-live-photos pp.1153-1156] |
| `loadTransferable(type:)` | method | Loads a `Transferable` value; the Live Photos sample calls it on the SwiftUI picker item | [@tech-live-photos p.1154] |

Types that already work as providers: `NSString`, `NSURL`, `UIColor`, `UIImage` and `NSAttributedString` [@tech-drag-and-drop p.1118].

## Example

The book makes a view draggable by holding a provider and returning it inside a drag item. The provider is the promise: nothing is read or converted until the drop [@tech-drag-and-drop pp.1117-1119]; the full flow, with the drop side, is on [UIDragInteraction and UIDropInteraction](uidraginteraction.md).

```swift
// Adapted from [@tech-drag-and-drop p.1119]
private let itemProvider: NSItemProvider = .init(object: textNumber as NSString)
// …
return [UIDragItem(itemProvider: itemProvider)]
```

The loading calls have their own samples: `loadItem(forTypeIdentifier:…)` on [Extension activation rules and input handling](nsextensioncontext.md) [@tech-extensions p.1315], and `canLoadObject(ofClass:)` plus `loadObject(ofClass:)` on [PHLivePhotoView](phlivephotoview.md) [@tech-live-photos p.1153]. A `loadTransferable(type:)` call on an item provider is on [Drag and drop in SwiftUI](drag-and-drop-swiftui.md).

## Gotchas

- The identifiers are hierarchical, so one item can be offered in several formats: in the book's example a photo editor may want .raw, Messages is fine with .png or .jpeg, and each receiver picks. [@tech-drag-and-drop p.1117]
- Assigning the identifiers only promises them; the data is produced when the receiver asks. [@tech-drag-and-drop p.1117]
- The prose spells `NSString` as `NSSting`. [@tech-drag-and-drop p.1118]
- The `loadItem` and `loadObject` samples both hop with `DispatchQueue.main.async` inside the completion before touching UI. [@tech-extensions p.1315; @tech-live-photos p.1156]
- The `loadObject` sample in the chapter's overview reads `{ result error in`, which lacks the comma that the end-to-end sample on p.1156 has (`{ result, error in`). [@tech-live-photos pp.1153-1156]
- **Not in the book:** a sample of `NSItemProviderWriting` or `NSItemProviderReading` on a custom model. The book names them and prints no code. [@tech-drag-and-drop p.1118]
- The book sends readers who need a breakdown of how item providers and `Transferable` work to its drag and drop and AirDrop chapters. [@tech-extensions p.1316]

## Since the book

- **iOS 27:** Apple's documentation marks `loadItem(forTypeIdentifier:options:completionHandler:)` deprecated and names `loadObject(ofClass:completionHandler:)` instead. ([Apple: loadItem(forTypeIdentifier:options:completionHandler:)](https://developer.apple.com/documentation/foundation/nsitemprovider/loaditem(fortypeidentifier:options:completionhandler:)), checked 2026-12-01)
- **Book gap:** A custom class adopts `NSItemProviderWriting` with `writableTypeIdentifiersForItemProvider` and `loadData(withTypeIdentifier:forItemProviderCompletionHandler:)`, and `NSItemProviderReading` with `readableTypeIdentifiersForItemProvider` and `object(withItemProviderData:typeIdentifier:)`. A Swift type that adopts `Transferable` goes into a provider with `register(_:)` (iOS 16); SwiftUI's drag and drop documentation says to prefer transferable items in Swift. ([Apple: NSItemProviderWriting](https://developer.apple.com/documentation/foundation/nsitemproviderwriting), [Apple: NSItemProviderReading](https://developer.apple.com/documentation/foundation/nsitemproviderreading), [Apple: register(_:)](https://developer.apple.com/documentation/foundation/nsitemprovider/register(_:)), [Apple: Drag and drop](https://developer.apple.com/documentation/swiftui/drag-and-drop), checked 2026-12-01)

## Related

- [Drag and drop](drag-and-drop.md): when and why, and the three flows
- [UIDragInteraction and UIDropInteraction](uidraginteraction.md): drag items and drop sessions around the provider
- [Transferable](transferable.md): the SwiftUI replacement for hand-built providers
- [Content types and custom UTTypes](uttype.md): the type identifiers a provider lists
- [Extension activation rules and input handling](nsextensioncontext.md): reading providers in an extension
- [Loading and showing Live Photos](phlivephotoview.md): loading a Live Photo from a picker result
- [Live Photos](live-photos.md): showing and playing Live Photos
