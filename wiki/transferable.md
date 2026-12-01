---
type: api
title: Transferable
summary: "Declare once how a model moves by copy and paste, drag and drop, the share sheet and files. List representations in order of preference: receivers take the first type they support."
aliases: [Transferable, transferRepresentation, CodableRepresentation, DataRepresentation, FileRepresentation, ProxyRepresentation, Codable, CodingKeys]
domains: [ux, technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [ux-data-io pp.970-976, tech-airdrop pp.1048-1049, tech-airdrop pp.1053-1054, tech-drag-and-drop pp.1122-1124]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Transferable

`Transferable` is a protocol, introduced in iOS 16, for serializing and deserializing your models so they can be shared and transferred. It is billed as Swift-first, with a declarative API built for that job [@ux-data-io p.972]. Adopt it once and the model works with copy and paste, drag and drop, the share sheet and saving to disk [@ux-data-io p.973]. AirDrop uses it too [@tech-airdrop p.1049].

## When to use

- If a SwiftUI model should be shared, dragged, copied or exported → conform it to `Transferable` and give it one or more representations. [@ux-data-io pp.972-973]
- If the model is already `Codable` → conform to `Transferable` in essentially one line with `CodableRepresentation`. [@tech-airdrop p.1053]
- In SwiftUI drag and drop, prefer `Transferable` over `NSItemProvider` to create the promise of data. The book says the drag and drop modifiers are heading that way. [@tech-drag-and-drop p.1122]
- If a UIKit screen needs to hand out a promise of data → see [NSItemProvider](nsitemprovider.md), which the book's UIKit drag and drop uses. [@tech-drag-and-drop p.1122]
- If the model should travel as its own type → you can create a custom content type for it: [Content types and custom UTTypes](uttype.md). [@ux-data-io p.970; @ux-data-io p.974]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `Transferable` | protocol | Marks a model as transferable; you provide one static property | [@ux-data-io pp.972-973] |
| `transferRepresentation` | static property | `some TransferRepresentation`; lists the representations in order of preference | [@ux-data-io pp.973-974] |
| `CodableRepresentation(contentType:)` | representation | Uses the type's `Codable` conformance; JSON by default, custom encoding and decoding possible | [@ux-data-io p.973; @ux-data-io p.975] |
| `DataRepresentation` | representation | Converts the type to or from `Data`, for blobs or a more concrete format such as .csv | [@ux-data-io p.973] |
| `FileRepresentation` | representation | Shares the type as a file on disk; for large items such as video, the consumer gets a URL instead of the item in memory | [@ux-data-io p.973] |
| `ProxyRepresentation(exporting:)` | representation | Offers part of the model (a property such as `text`) as a type the system already supports | [@ux-data-io pp.973-974] |
| `Codable` | protocol | `Encodable` plus `Decodable`; most types, including `String`, `URL` and attributed strings, conform | [@ux-data-io pp.970-971] |
| `CodingKeys` | enum | A `String, CodingKey` enum that maps property names to keys | [@ux-data-io p.972] |
| `init(from: Decoder)`, `init(to: Encoder)` | initializers | Written by hand when the properties can't get `Codable` for free; signatures as the prose prints them | [@ux-data-io p.971] |
| `.draggable(_:)` | SwiftUI modifier | Takes a `Transferable` value; a `String` already is one | [@tech-drag-and-drop pp.1123-1124] |
| `ShareLink(item:preview:)` | SwiftUI view | Shares a `Transferable` item with a `SharePreview` | [@tech-airdrop p.1049] |

## Example

The model first: `Codable` needs no code when every property already conforms, and a `CodingKeys` enum fixes names that differ from the keys [@ux-data-io pp.971-972]; [full listing](../raw/chapters/ux-data-io.md#p971).

```swift
// Adapted from [@ux-data-io pp.971-972]
struct Post: Codable {
    let text: String
    let id: String
    let publishedAt: Date
    let lastModified: Date
}

struct Example: Codable {
    let title: String

    enum CodingKeys: String, CodingKey {
        case title = "item_title"
    }
}
```

Offer only a part of the model as plain text, so copy and paste and other text-based features can use it [@ux-data-io p.974]; [full listing](../raw/chapters/ux-data-io.md#p974):

```swift
extension Post: Transferable {
  static var transferRepresentation: some TransferRepresentation {
      ProxyRepresentation(exporting: \.text)
  }
}
```

To offer a hierarchy, list the custom type first and a fallback after it. The receiving app uses the first type it supports [@ux-data-io pp.974-975]; [full listing](../raw/chapters/ux-data-io.md#p975).

```swift
extension Post: Transferable {
    static var transferRepresentation: some TransferRepresentation {
        CodableRepresentation(contentType: .blogPost)
        CodableRepresentation(contentType: .text)
    }
}
```

The AirDrop version for one custom type, and the `ShareLink` that uses it, are on [AirDrop](airdrop.md) and [The share sheet](share-sheet.md); the `UTType` extension that supplies the content type is on [Content types and custom UTTypes](uttype.md). [@tech-airdrop pp.1048-1049]

## Gotchas

- Every representation needs a content type: your custom one, or the one that fits best. [@ux-data-io p.974]
- Order is a preference list: the receiving app uses the first type it supports. The book's example goes from its custom type to text, and says you can start with very general or very specific types, depending on the use case. [@ux-data-io pp.974-975]
- The prose spells the representation `CodeableRepresentation` (p.973); the code uses `CodableRepresentation` (p.975, p.1048). [@ux-data-io p.973; @ux-data-io p.975; @tech-airdrop p.1048]
- The prose says to make an enum "conforming to `CodingKeys`" (p.971); the code declares `enum CodingKeys: String, CodingKey` (p.972). [@ux-data-io pp.971-972]
- The p.975 sample uses `.blogPost`, which the chapter never defines; it only says a custom type can be created. See [Content types and custom UTTypes](uttype.md) for how the book declares one. [@ux-data-io p.975]
- **Not in the book:** the manual `init(to: Encoder)` is named on p.971 but no sample prints it, so the signature is unconfirmed. [@ux-data-io p.971]
- **Not in the book:** samples for `DataRepresentation` and `FileRepresentation`. They are described, not shown. [@ux-data-io p.973]
- A `String` dragged from a SwiftUI app is accepted by a UIKit drop view that looks for any text type; see [Drag and drop in SwiftUI](drag-and-drop-swiftui.md#gotchas). [@tech-drag-and-drop p.1123]
- The book also says custom types can adopt `Transferable`, and that links and images already do. [@tech-drag-and-drop p.1124]
- The author makes his model layer `Codable` from the start, as a rule of thumb: eventually he needs to save it, handle it as JSON or share it. As a bonus, power users can open the shared .json file. [@ux-data-io p.971; @tech-airdrop pp.1053-1054]

## Since the book

- **iOS 18.2:** Every `Transferable` type can now be converted outside a system interaction: `exported(as:)` returns `Data` and `export(to:contentType:)` writes a file into a directory you give it, each using the first representation that matches the content type; `init(importing:contentType:)` reads a file back through the type's `Transferable` conformance. ([Apple: export(to:contentType:)](https://developer.apple.com/documentation/coretransferable/transferable/export(to:contenttype:)), [Apple: exported(as:)](https://developer.apple.com/documentation/coretransferable/transferable/exported(as:)), [Apple: init(importing:contentType:)](https://developer.apple.com/documentation/coretransferable/transferable/init(importing:contenttype:)-4pfpm), checked 2026-12-01)
- **Book gap:** Manual encoding is the `Encodable` method `encode(to:)`, not an initializer. `DataRepresentation(contentType:exporting:importing:)` converts to and from `Data`; `FileRepresentation(contentType:exporting:importing:)` hands over a `SentTransferredFile` and receives a `ReceivedTransferredFile`. Both have import-only and export-only initializers (`importedContentType:`, `exportedContentType:`). ([Apple: encode(to:)](https://developer.apple.com/documentation/swift/encodable/encode(to:)), [Apple: Choosing a transfer representation for a model type](https://developer.apple.com/documentation/coretransferable/choosing-a-transfer-representation-for-a-model-type), [Apple: FileRepresentation](https://developer.apple.com/documentation/coretransferable/filerepresentation), checked 2026-12-01)

## Related

- [Data import and export](data-import-and-export.md): why and where to offer export
- [Content types and custom UTTypes](uttype.md): the content type each representation needs
- [The share sheet](share-sheet.md): `ShareLink` with a `Transferable` item
- [AirDrop](airdrop.md): the full flow for a custom model
- [Drag and drop in SwiftUI](drag-and-drop-swiftui.md): `draggable` and `dropDestination` with `Transferable`
- [NSItemProvider](nsitemprovider.md): the UIKit and pre-`Transferable` way to promise data
- [Drag and drop](drag-and-drop.md): move, copy and reorder, drop feedback and undo
- [UIActivityItemSource](uiactivityitemsource.md): sharing a custom model type from UIKit
- Playbooks that use this page: [Let people share and export content](share-content.md)
