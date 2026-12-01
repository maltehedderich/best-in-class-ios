---
type: api
title: UIActivityItemSource
summary: "In UIKit, wrap a model in an object that implements UIActivityItemSource and reports the custom type identifier to the share sheet."
aliases: [UIActivityItemSource, dataTypeIdentifierForActivityType, activity item source]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-airdrop pp.1050-1052, tech-airdrop pp.1054-1055]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIActivityItemSource

A UIKit protocol that an object adopts to hand a model to `UIActivityViewController`. The protocol needs an object, so a struct model gets a wrapper class [@tech-airdrop p.1050]. Its last method is how a custom `UTType` is wired to the shared model, the way `Transferable` does it in SwiftUI [@tech-airdrop p.1051].

## When to use

- If you share a custom model through the UIKit share sheet (AirDrop included) → wrap it in an `NSObject` that adopts `UIActivityItemSource`. [@tech-airdrop pp.1050-1051]
- If your model is a struct → write the wrapper anyway; the protocol requires an object. [@tech-airdrop p.1050; @tech-airdrop p.1054]
- If your model layer is not made of structs → the book thinks it is probably still a good idea to create a model just for sharing, so the logic stays out of the rest of the code. [@tech-airdrop p.1054]
- If the sharing logic grows (a title, a description, a string built from properties) → keep it in the wrapper. [@tech-airdrop p.1054]
- If the app is SwiftUI → conform the model to `Transferable` instead, as the book does for SwiftUI; see [Transferable](transferable.md). [@tech-airdrop p.1051]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIActivityItemSource` | protocol | Adopted by an `NSObject` wrapper around the model | [@tech-airdrop p.1050] |
| `activityViewControllerPlaceholderItem(_:)` | method | Returns a placeholder for the share sheet; the sample returns the chapter's `rawValue` | [@tech-airdrop p.1051] |
| `activityViewController(_:itemForActivityType:)` | method | Returns the item to share | [@tech-airdrop p.1051] |
| `activityViewController(_:dataTypeIdentifierForActivityType:)` | method | Returns the custom type's identifier, which ties the model to the `UTType` | [@tech-airdrop p.1051] |
| `UIActivityViewController(activityItems:applicationActivities:)` | initializer | Takes the wrapper in `activityItems`; the sample passes `nil` for the activities | [@tech-airdrop p.1052] |
| `UTType.bestInClassChapter` | custom type | The sample's own `UTType`, whose `identifier` the third method returns | [@tech-airdrop p.1051] |

## Example

The wrapper holds the model and answers the three methods [@tech-airdrop pp.1050-1051] ([full listing](../raw/chapters/tech-airdrop.md#p1050)):

```swift
// Adapted from [@tech-airdrop pp.1050-1051]
class BookChapterContainer: NSObject, Codable, UIActivityItemSource {
    let bookChapter: BookChapter

    init(_ chapter: BookChapter) {
        self.bookChapter = chapter
    }

    func activityViewControllerPlaceholderItem(_ activityViewController: UIActivityViewController) -> Any {
        return self.bookChapter.rawValue
    }

    func activityViewController(_ activityViewController: UIActivityViewController, itemForActivityType activityType: UIActivity.ActivityType?) -> Any? {
        return self.bookChapter
    }

    func activityViewController(_ activityViewController: UIActivityViewController, dataTypeIdentifierForActivityType activityType: UIActivity.ActivityType?) -> String {
        return UTType.bestInClassChapter.identifier
    }
}
```

The next form is presenting it from a row selection [@tech-airdrop pp.1051-1052] ([full listing](../raw/chapters/tech-airdrop.md#p1051)):

```swift
// Adapted from [@tech-airdrop pp.1051-1052]
func tableView(_ tableView: UITableView, didSelectRowAt indexPath: IndexPath) {
    // …
    let container = BookChapterContainer(chapter)

    // Show the share sheet
    let activityController = UIActivityViewController(activityItems: [container],
                         applicationActivities: nil)
    present(activityController, animated: true)
}
```

## Gotchas

- As printed, `itemForActivityType` returns `self.bookChapter`, the struct, while the receiving scene delegate decodes `BookChapterContainer`. The shared payload and the decoded type differ. Not compiled. The receiving side is on [AirDrop](airdrop.md). [@tech-airdrop pp.1051-1052]
- The placeholder returns the chapter's `rawValue`, a string, while the item is the struct. The book does not comment on the difference. [@tech-airdrop p.1051]
- **Not in the book:** what the sheet does with the placeholder; the sample only returns one. [@tech-airdrop p.1051] The `UTType.bestInClassChapter` extension is printed in the chapter's SwiftUI part: see [Content types and custom UTTypes](uttype.md).

## Since the book

- **Book gap:** The placeholder needs no real data, but should be configured as closely as possible to the real item and be something the activity can handle, or an activity may get empty content. The real item may be of a different type. ([Apple: activityViewControllerPlaceholderItem(_:)](https://developer.apple.com/documentation/uikit/uiactivityitemsource/activityviewcontrollerplaceholderitem(_:)), checked 2026-12-01)
- **Book gap:** Apple describes `activityViewController(_:dataTypeIdentifierForActivityType:)` as returning the type identifier for items provided as data, and says to implement it when you provide items as `NSData` objects; for Mail, declare the exported type in `UTExportedTypeDeclarations`. ([Apple: activityViewController(_:dataTypeIdentifierForActivityType:)](https://developer.apple.com/documentation/uikit/uiactivityitemsource/activityviewcontroller(_:datatypeidentifierforactivitytype:)), checked 2026-12-01)

## Related

- [AirDrop](airdrop.md): the five steps for a custom model and the receiving side
- [The share sheet](share-sheet.md): `UIActivityViewController`, excluded activities and the SwiftUI `ShareLink`
- [Content types and custom UTTypes](uttype.md): declaring the type the wrapper reports
- [Transferable](transferable.md): the SwiftUI counterpart of this wrapper
- Playbooks that use this page: [Let people share and export content](share-content.md)
