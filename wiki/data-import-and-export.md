---
type: topic
title: Data import and export
summary: "People own what they put into the app. Put import and export where they look for it, show progress on long jobs and say which formats you support."
aliases: [data I/O, import, export, data ownership, export formats, PDFKit, TabularData, local export]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-data-io pp.968-970, ux-data-io pp.976-983, ux-data-io pp.986-987, tech-cloudkit p.1076]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Data import and export

Data I/O is everything that gets people's data into the app and out of it again. The book frames it as ownership: people trust an app with what they enter, and a way to take that data elsewhere (when the app shuts down, when they switch, when they want to share what they made) strengthens that trust [@ux-data-io pp.968-969]. The question users ask first when an app ends is "How do I get my data out?" [@ux-data-io p.968].

## Rules

- Offer import and export. It is convenient, and the book calls it the right thing to do, because people should own their data. [@ux-data-io p.968; @ux-data-io p.987]
- Don't count sync as data loss prevention: even with CloudKit sync, give people a way to get their data out. [@tech-cloudkit p.1076]
- Give every model you export two abilities: turning itself into binary data and back, and telling other apps what kind of data it is. [@ux-data-io p.969]
- If you share basic types (text, images, media) → let iOS do the work. If you share a custom model → create a custom content type for it. [@ux-data-io p.970]
- Put import and export where people look first: a settings view, or the screen where they are editing or creating the data. [@ux-data-io p.976]
- If export applies to selected items → reveal the export action once something is selected. [@ux-data-io p.978]
- If an export takes long to gather (years of data in a social app) → consider building it on the server, and tell people it will finish later and how it will reach them. [@ux-data-io p.978]
- If a client-side import or export is slow and not asynchronous → show progress or status updates; the book calls keeping people informed during long tasks critical. More on [Loading states](loading-states.md). [@ux-data-io pp.979-980]
- If you offer several formats → make it obvious that there are several, and make picking one just as clear, for instance by naming the formats up front. [@ux-data-io pp.980-981]
- Run export through the system share sheet, but keep your app's colors and fonts on the screens around it. [@ux-data-io pp.981-982]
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
