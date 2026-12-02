---
type: playbook
title: Let people share and export content
summary: "Pick the route for each case: share sheet, AirDrop of a custom model, drag and drop, printing, a share extension. Make a custom model Codable and tie it to its type first."
aliases: [add sharing, share from the app, sharing strategy]
domains: [technologies, ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-data-io pp.968-987, tech-airdrop pp.1042-1053, tech-extensions pp.1308-1324, tech-airprint pp.1031-1034, tech-drag-and-drop pp.1115-1117]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Let people share and export content

When this playbook is done, people can get what they made in the app out of it (to other apps, other devices, the printer) and bring other apps' data in. The book treats this as ownership: people should own their data, and export is the right thing to offer as well as a convenience [@ux-data-io p.968; @ux-data-io p.987]. Use it when you add the first share button, or when a new kind of content should leave the app.

## Before you start

- If you share only text, images or URLs → skip steps 1 to 3 and start at step 4. The share sheet offers AirDrop for these with nothing extra. [@tech-airdrop pp.1043-1045]
- If you share a custom model as a whole → do steps 1 to 3 first; step 6 then opens an AirDropped model in your app on the other device. [@tech-airdrop p.1045; @tech-airdrop p.1053]
- The framework changes step 3: SwiftUI ties the model to its type with `Transferable`, UIKit with a `UIActivityItemSource` wrapper. [@tech-airdrop p.1049; @tech-airdrop pp.1050-1051]
- If the content should be printed → do step 8. AirPrint is UIKit only; SwiftUI has no API of its own for it. [@tech-airprint pp.1032-1033]
- If people should drag items into or out of the app → do step 9. If other apps should send data to yours → do step 10. Skip the steps for routes you don't offer, and pick the routes that make the most sense for your app. [@tech-drag-and-drop p.1116; @tech-extensions p.1311; @ux-data-io p.987]

## Steps

1. **Make the model Codable.** To leave the app, a model must turn itself into binary data and back, and say what kind of data it is. [@ux-data-io p.969] `Codable` does the first: when every property already conforms it needs no code, and a `CodingKeys` enum maps key names that differ. [@ux-data-io pp.970-972] The book makes its models `Codable` from the start. [@ux-data-io p.971; @tech-airdrop p.1053] See [Transferable](transferable.md).
2. **Declare a content type (custom model).** Text, images and media need no type of your own; a custom model does. [@ux-data-io p.970] In the target's Info tab, export it under Exported Type Identifiers (description, reverse-DNS identifier, conforming to `public.data` and `public.json`, a file extension), claim the same identifier under Document Types with handler rank Owner, and set "Supports opening documents in place" to YES. [@tech-airdrop pp.1046-1048] Wrap it in a static `UTType(exportedAs:)` property. [@tech-airdrop p.1048] See [Content types and custom UTTypes](uttype.md).
3. **Tie the model to its type.** SwiftUI: conform the model to `Transferable` and return a `CodableRepresentation(contentType:)` of your type from `transferRepresentation`. [@tech-airdrop pp.1048-1049] List representations in order of preference (the book's example: its custom type, then `.text`); a receiver takes the first one it supports. [@ux-data-io pp.974-975] One conformance serves copy and paste, drag and drop, the share sheet and saving to disk. [@ux-data-io p.973] UIKit: wrap the model in an `NSObject` that adopts `UIActivityItemSource` and returns the type's identifier from `activityViewController(_:dataTypeIdentifierForActivityType:)`. [@tech-airdrop pp.1050-1051] See [Transferable](transferable.md) and [UIActivityItemSource](uiactivityitemsource.md).
4. **Put export where people look.** Offer import and export in a settings view, or on the screen where people create or edit the data; when export applies to a selection, reveal it once something is selected. [@ux-data-io p.976; @ux-data-io p.978] If you offer several formats, make that and the choice obvious, and show progress for a slow import or export. [@ux-data-io pp.979-981] **Not in the book:** code for a PDF or CSV export; `PDFKit` and `TabularData` are only named. See [Data import and export](data-import-and-export.md). [@ux-data-io p.986]
5. **Share through the system share sheet.** The author has never found a good reason to rebuild the system sheet, unless export is specialized for something like a social network via deep links; open the system one from the standard share glyph, `square.and.arrow.up`. [@ux-data-io pp.982-984] SwiftUI: `ShareLink`, and for a model `ShareLink(item:preview:)` with a `SharePreview`. [@ux-data-io p.985; @tech-airdrop p.1049] UIKit: present a `UIActivityViewController(activityItems:applicationActivities:)` with the items or the wrapper from step 3, and list activities to leave out in `excludedActivityTypes`. [@tech-airdrop p.1044; @tech-airdrop pp.1051-1052] If you want the controller's full functionality outside UIKit, you can wrap it in a representable; the book's sample exposes `excludedActivityTypes` and the completion handler. [@ux-data-io pp.984-985] See [The share sheet](share-sheet.md).
6. **Open what arrives over AirDrop.** The share sheet offers AirDrop for text, images and URLs, and for a model tied to a type; you can exclude it, but the author struggles to see a reason to. [@tech-airdrop pp.1043-1046] The receiving app gets a file URL, in `onOpenURL` in SwiftUI or in `scene(_:openURLContexts:)` in UIKit: call `startAccessingSecurityScopedResource()`, read the data and decode it as JSON. [@tech-airdrop pp.1049-1052] **Not in the book:** how to tell an AirDropped file from other URLs in `onOpenURL`; see [AirDrop](airdrop.md). Ending the security-scoped access is on [Handoff](handoff.md), and the order for a scene delegate that also handles a URL scheme on [Handling incoming URLs](url-scheme-handling.md).
7. **Offer copy and paste.** Use `UIPasteBoard`, `UIPasteButton`, or items in the system's editing menu. The editing menu avoids the alert iOS keeps showing when an app reads the pasteboard at launch. [@ux-data-io p.983] See [The share sheet](share-sheet.md).
8. **Print with AirPrint (UIKit).** The book calls AirPrint the way to print from an iOS app. [@tech-airprint p.1032] Assign an image, URL or `Data` to `printingItem` of `UIPrintInteractionController.shared`, or several to `printingItems`, then present it. Printing items and a formatter or page renderer are either/or. [@tech-airprint pp.1033-1034] The cited pages show no SwiftUI code; calling the controller from a SwiftUI button, the formatters and presenting on iPad are on [AirPrint](airprint.md). See [UIPrintInteractionController](uiprintinteractioncontroller.md).
9. **Support drag and drop.** Drag and drop moves, copies and reorders, each with a drag source and a drop destination. Make sources reliable, informative and smooth, and destinations obvious and lenient, with feedback. [@tech-drag-and-drop pp.1115-1116] Both frameworks pass an `NSItemProvider` that promises the data in several type identifiers and delivers it only on the drop. [@tech-drag-and-drop p.1117] In SwiftUI, a `Transferable` model already works with drag and drop. [@ux-data-io p.973] See [Drag and drop](drag-and-drop.md) and [NSItemProvider](nsitemprovider.md); the APIs are on [Drag and drop in SwiftUI](drag-and-drop-swiftui.md) and [UIDragInteraction and UIDropInteraction](uidraginteraction.md).
10. **Take in other apps' data with an extension.** A share extension brings data into your app or service; an action extension transforms it and can hand it back. [@tech-extensions p.1311] Both are extra targets in their own constrained process: declare the data you accept with `NSExtensionActivationRule`, do only what the task needs, and avoid APIs marked `NS_EXTENSION_UNAVAILABLE`. [@tech-extensions pp.1309-1312] An app target gets one share extension, so spend it on a critical workflow. [@tech-extensions pp.1321-1322] Share data with the app through App Groups, keep memory low, and consider telling people the extension exists. [@tech-extensions pp.1320-1324] See [Share and action extensions](share-and-action-extensions.md), [Extension activation rules and input handling](nsextensioncontext.md) and [App Groups](app-groups.md).

## Done when

- The share glyph opens the system share sheet with the content, and AirDrop is among its options. [@ux-data-io pp.983-984; @tech-airdrop p.1043]
- A custom model AirDropped to a second device opens in your app there. [@tech-airdrop p.1053]
- Import and export sit in settings or where people edit their data. [@ux-data-io p.976]
- People can get all of their data out of the app. [@ux-data-io p.968; @ux-data-io p.987]

## Since the book

- **iOS 16:** Step 7: reading the pasteboard in code (such as `UIPasteboard.general.string`) now asks people to approve before the app gets the contents. To paste without a prompt, use the system paste button: `UIPasteControl` in UIKit (Apple documents no `UIPasteButton` class) or `PasteButton` in SwiftUI; see [Data import and export](data-import-and-export.md). ([Apple: UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol), [Apple: PasteButton](https://developer.apple.com/documentation/swiftui/pastebutton), checked 2026-12-01)
- **iOS 26, iOS 27:** Step 9: SwiftUI drag and drop has grown: drops report a `DropSession` (iOS 26), and iOS 27 adds multi-item drag containers (`dragContainer(for:itemID:in:_:)`) and reordering with `reorderContainer(for:isEnabled:move:)`. Apple says to prefer `Transferable` items in Swift. See [Drag and drop in SwiftUI](drag-and-drop-swiftui.md). ([Apple: Drag and drop](https://developer.apple.com/documentation/swiftui/drag-and-drop), [Apple: DropSession](https://developer.apple.com/documentation/swiftui/dropsession), [Apple: dragContainer(for:itemID:in:_:)](https://developer.apple.com/documentation/swiftui/view/dragcontainer(for:itemid:in:_:)), [Apple: reorderContainer(for:isEnabled:move:)](https://developer.apple.com/documentation/swiftui/view/reordercontainer(for:isenabled:move:)), checked 2026-12-01)

## Related

- [Data import and export](data-import-and-export.md): where to put I/O, formats and progress
- [Transferable](transferable.md): representations and their order
- [Content types and custom UTTypes](uttype.md): the Info tab setup for a custom type
- [UIActivityItemSource](uiactivityitemsource.md): the UIKit wrapper for a custom model
- [The share sheet](share-sheet.md): `ShareLink`, `UIActivityViewController` and the case against a custom sheet
- [AirDrop](airdrop.md): the five steps and the receiving side
- [Drag and drop](drag-and-drop.md): move, copy and reorder in both frameworks
- [AirPrint](airprint.md): formatters, print info and the print command
- [Share and action extensions](share-and-action-extensions.md): when to build one and how to keep it small
- [Sync data with CloudKit](sync-data-with-cloudkit.md): syncing, which does not replace export
