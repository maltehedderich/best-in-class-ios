---
type: topic
title: Data import and export
summary: "People own what they put into the app. Put import and export where they look for it, show progress on long jobs and say which formats you support."
aliases: [data I/O, import, export, data ownership, export formats, PDFKit, TabularData, local export]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-data-io pp.968-970, ux-data-io pp.976-983, ux-data-io pp.986-987, tech-cloudkit p.1076]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Data import and export

Data I/O is everything that gets people's data into the app and out of it again. The book frames it as ownership: people trust an app with what they enter, and a way to take that data elsewhere (when the app shuts down, when they switch, when they want to share what they made) strengthens that trust [@ux-data-io pp.968-969]. When one of the author's apps came to an end, the first question people asked him was "How do I get my data out?" [@ux-data-io p.968].

## Rules

- Offer import and export. It is convenient, and the book calls it the right thing to do, because people should own their data. [@ux-data-io p.968; @ux-data-io p.987]
- Don't count sync as data loss prevention: even with CloudKit sync, give people a way to get their data out. [@tech-cloudkit p.1076]
- Give every model you export two abilities: turning itself into binary data and back, and telling other apps what kind of data it is. [@ux-data-io p.969]
- If you share basic types (text, images, media) → iOS does most of the work. If you want to share a custom model wholesale → you can create a custom content type for it. [@ux-data-io p.970]
- Put import and export in obvious places. A settings view is probably where most people look first; while people edit or create data, it may make sense to offer it in that view. The book adds that it depends. [@ux-data-io p.976]
- If export applies to selected items → it may make sense to make the action contextual and reveal it once something is selected. [@ux-data-io p.978]
- If an export takes long to gather (years of data in a social app) → consider building it on the server, and tell people it will finish later and how it will reach them. [@ux-data-io p.978]
- If a client-side import or export is slow and not asynchronous → show progress or status updates; the book calls keeping people informed during long tasks critical. More on [Loading states](loading-states.md). [@ux-data-io pp.979-980]
- If you offer several formats → make it obvious that there are several, and make picking one just as clear, for instance by naming the formats up front. [@ux-data-io pp.980-981]
- In the author's estimate, nine exports in ten go through the system share sheet, and he thinks they should; you can still carry your app's colors and fonts into the screens around it. [@ux-data-io pp.981-982]
- Don't rebuild the share sheet; the case against it is on [The share sheet](share-sheet.md). [@ux-data-io pp.982-983]
- Pick the export route that makes the most sense in the context of your app. [@ux-data-io p.987]

## How it works

The routes the book lists for data I/O:

| Route | What it gives | Page |
|---|---|---|
| System share sheet | The trusted, familiar way out; one of the best ways to export data | [@ux-data-io p.983] |
| Copy and paste | `UIPasteBoard`, `UIPasteButton`, or items in the system's editing menu | [@ux-data-io p.983] |
| AirPrint | Printing | [@ux-data-io p.986] |
| `PDFKit`, `TabularData` | Files in .pdf and .csv format | [@ux-data-io p.986] |
| AirDrop | Uses the same APIs that serialize and deserialize the model | [@ux-data-io p.986] |
| Drag and drop | Moving items into and out of the app, which people expect | [@ux-data-io p.986] |
| iCloud | Sync across devices and protection against data loss | [@ux-data-io p.986] |

Each route has its page: [The share sheet](share-sheet.md) (with copy and paste), [AirPrint](airprint.md), [AirDrop](airdrop.md), [Drag and drop](drag-and-drop.md), [CloudKit](cloudkit.md). The model side (binary data and content type) is on [Transferable](transferable.md) and [Content types and custom UTTypes](uttype.md).

## Examples

The book's examples are screenshots of shipping apps:

| App | What it shows | Page |
|---|---|---|
| Demo | A clear export button at the top of the song screen; the screenshots show a sheet of export options and the share sheet | [@ux-data-io pp.976-977] |
| Collect | Export appears in a bottom toolbar only once an item is selected | [@ux-data-io p.978] |
| Clay | "Get a copy of your data": an alert says the export will be emailed in a few minutes | [@ux-data-io pp.978-979] |
| Procreate Pocket | Importing media shows a modal with a circular progress indicator | [@ux-data-io pp.979-980] |
| Notion | The Export row's subtitle lists "PDF, HTML, Markdown" | [@ux-data-io pp.980-981] |
| Shuffle (Pinterest) | The export screen keeps the app's bold colors and fonts | [@ux-data-io pp.981-982] |

## Pitfalls

- The book weighs sync two ways: the data I/O chapter counts iCloud as protection against data loss, while the CloudKit chapter warns not to treat sync as data loss prevention and asks for a local export anyway. [@ux-data-io p.986; @tech-cloudkit p.1076]
- **Not in the book:** `PDFKit` and `TabularData` are named, but no code shows how to produce a PDF or a CSV file. [@ux-data-io p.986]
- **Not in the book:** code for an import flow. The cited pages show import only as Procreate's progress modal; receiving a file of your own type is on [AirDrop](airdrop.md). [@ux-data-io pp.979-980]

## Since the book

- **iOS 16:** Reading the pasteboard in code (such as `UIPasteboard.general.string`) asks people to approve before the app gets the contents; since iOS 14 the system already notified them when an app read another app's pasteboard content without their intent. To paste without a prompt, use the system paste button: `UIPasteControl` in UIKit (Apple documents no `UIPasteButton` class) or `PasteButton` in SwiftUI, which delivers a `Transferable` type. ([Apple: UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol), [Apple: PasteButton](https://developer.apple.com/documentation/swiftui/pastebutton), [Apple: UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard), checked 2026-12-01)
- **Book gap:** For a PDF, draw the pages with UIKit's `UIGraphicsPDFRenderer`, or save a PDFKit `PDFDocument` with `write(to:)`. For a CSV file, build a TabularData `DataFrame` and call `writeCSV(to:options:)`, or `csvRepresentation(options:)` for `Data`. ([Apple: UIGraphicsPDFRenderer](https://developer.apple.com/documentation/uikit/uigraphicspdfrenderer), [Apple: write(to:)](https://developer.apple.com/documentation/pdfkit/pdfdocument/write(to:)), [Apple: writeCSV(to:options:)](https://developer.apple.com/documentation/tabulardata/dataframeprotocol/writecsv(to:options:)), checked 2026-12-01)
- **Book gap:** To import a file, present the system picker: `fileImporter(isPresented:allowedContentTypes:onCompletion:)` in SwiftUI, `UIDocumentPickerViewController(forOpeningContentTypes:asCopy:)` in UIKit. To save an export to Files, SwiftUI's `fileExporter(isPresented:item:contentTypes:defaultFilename:onCompletion:onCancellation:)` (iOS 17) takes a `Transferable` item; UIKit uses `UIDocumentPickerViewController(forExporting:asCopy:)`. ([Apple: fileImporter](https://developer.apple.com/documentation/swiftui/view/fileimporter(ispresented:allowedcontenttypes:oncompletion:)), [Apple: fileExporter](https://developer.apple.com/documentation/swiftui/view/fileexporter(ispresented:item:contenttypes:defaultfilename:oncompletion:oncancellation:)), [Apple: UIDocumentPickerViewController](https://developer.apple.com/documentation/uikit/uidocumentpickerviewcontroller), checked 2026-12-01)

## Related

- [Transferable](transferable.md): turning a model into data for the share sheet, drag and drop and files
- [Content types and custom UTTypes](uttype.md): declaring what kind of data you send
- [The share sheet](share-sheet.md): the default export route, why not to rebuild it, and copy and paste
- [Loading states](loading-states.md): progress and status for long imports and exports
- [Let people share and export content](share-content.md): the steps for adding each sharing route
- [CloudKit](cloudkit.md): sync, which does not replace a local export
- [AirDrop](airdrop.md), [AirPrint](airprint.md), [Drag and drop](drag-and-drop.md): the other routes out of the app
- [Quick Look](quick-look.md): previewing files that reach the app but that it cannot open itself
- Playbooks and checklists that use this page: [CloudKit sync checklist](cloudkit-sync-checklist.md), [Sync data with CloudKit](sync-data-with-cloudkit.md)
