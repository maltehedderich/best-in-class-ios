---
type: source
id: ux-data-io
title: "Getting Data In and Out"
book: ux
pages: [968, 987]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Getting Data In and Out

Raw text: [raw/chapters/ux-data-io.md](../raw/chapters/ux-data-io.md) · Digest: [meta/digests/ux-data-io.json](../meta/digests/ux-data-io.json)

## Summary

Data import and export, framed as giving people ownership of what they put into an app. The chapter first covers the code side: Uniform Type Identifiers as content types, `Codable` for turning models into data, and `Transferable` with its four representations covering the pasteboard, drag and drop, the share sheet and writing to disk. It then gives UX tips on where to place I/O controls, how to handle long exports, progress, multiple formats, app styling and why not to rebuild the share sheet. It closes with the system routes to use (pasteboard, `UIActivityViewController`, `ShareLink`, PDFKit, TabularData, AirDrop, iCloud) and assumes basic Swift and SwiftUI/UIKit knowledge.

## Three Key Takeaways

1. Export and import are a matter of people owning their data, so offer them because it is convenient and also because it is the right thing to do. [@ux-data-io p.987]
2. The system offers several ways to export data; choose the one that fits the context of the app. [@ux-data-io p.987]
3. Once a model is expressible through `Codable`, it can be turned into whatever form is needed. [@ux-data-io p.987]

## Section map

| Section | Page |
|---|---|
| [Making Your Data Exportable](../raw/chapters/ux-data-io.md#p969) | 969 |
| [Tips](../raw/chapters/ux-data-io.md#p976) | 976 |
| › [Make I/O Obvious](../raw/chapters/ux-data-io.md#p976) | 976 |
| › [Provide Progress Where Possible](../raw/chapters/ux-data-io.md#p979) | 979 |
| › [Provide Context Over Supported Formats](../raw/chapters/ux-data-io.md#p980) | 980 |
| › [Leverage your App's Voice](../raw/chapters/ux-data-io.md#p981) | 981 |
| › [Rethink Custom Share Sheets](../raw/chapters/ux-data-io.md#p982) | 982 |
| › [APIs for Data I/O](../raw/chapters/ux-data-io.md#p983) | 983 |
| [Three Key Takeaways](../raw/chapters/ux-data-io.md#p987) | 987 |

## Notes

- Prose spells the `Transferable` representation `CodeableRepresentation` (p.973); the code on p.975 uses `CodableRepresentation`. [@ux-data-io pp.973-975]
- Prose on p.984 names `UIActivityItemViewController`; the code on pp.984-985 uses `UIActivityViewController`. [@ux-data-io pp.984-985]
- Prose on p.971 names an `init(to: Encoder)` initializer for manual encoding; no code in the chapter shows it, so the signature is unconfirmed here. [@ux-data-io p.971]
- Prose on p.971 says to create an enum "conforming to `CodingKeys`"; the code on p.972 declares `enum CodingKeys: String, CodingKey`. [@ux-data-io pp.971-972]
- The code on p.975 uses a `.blogPost` content type that the chapter never defines; the prose only says a custom UT type can be created. [@ux-data-io p.975]
- The app examples on pp.977-982 (Demo, Collect, Clay, Procreate, Notion, Shuffle) exist only as screenshots; the placement, progress, format-hint and branding tips depend on seeing them. [@ux-data-io pp.977-982]

## Derived pages

<!-- generated:derived -->
- [Data import and export](../wiki/data-import-and-export.md) (updated) · topic · pp.968-970, pp.976-983, pp.986-987
- [The share sheet](../wiki/share-sheet.md) (updated) · topic · pp.982-986
- [Content types and custom UTTypes](../wiki/uttype.md) (updated) · api · pp.970-975
- [Transferable](../wiki/transferable.md) (updated) · api · pp.970-976
- [Wrapping UIKit controllers and views for SwiftUI](../wiki/uiviewcontrollerrepresentable.md) (updated) · api · pp.984-985
- [Let people share and export content](../wiki/share-content.md) (updated) · playbook · pp.968-987
<!-- /generated:derived -->
