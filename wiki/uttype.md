---
type: api
title: Content types and custom UTTypes
summary: "A uniform type identifier tells other apps what kind of data you send. To share a custom model wholesale, you can give it its own type, exported and claimed in the target's Info settings."
aliases: [UTType, Uniform Type Identifiers, UTI, custom file type, Exported Type Identifiers, Document Types, content type]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-data-io pp.970-975, tech-airdrop pp.1046-1049, tech-spotlight pp.1333-1334]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Content types and custom UTTypes

A content type, driven by the Uniform Type Identifiers framework ("UT Types"), describes what kind of data an app sends or receives. Other apps and processes read it to decide whether they can take the data [@ux-data-io p.970]. Types are hierarchical, from something general (a picture) down to something specific (a .png) [@ux-data-io p.970].

## When to use

- If you share basic types such as text, images or media → use the system's types; iOS does most of the work. [@ux-data-io p.970]
- If you want to share a custom model as a whole → you can create a custom type for it; the book's AirDrop walkthrough declares one. [@ux-data-io p.970; @tech-airdrop p.1046]
- If the model is `Codable` and serialized to .json → declare that it conforms to `public.data` and `public.json`. [@tech-airdrop p.1046]
- If your app should open the type it owns (the book's AirDrop example) → also add the type under Document Types, with handler rank Owner. [@tech-airdrop p.1047]
- Spotlight's attribute set takes a content type too; which one to pass without a custom type is on [Core Spotlight indexing](cssearchableindex.md). [@tech-spotlight p.1334]

## Setup

Open the target's Info tab. Two sections matter; the text explains the fields and screenshots show the values [@tech-airdrop pp.1046-1048]:

| Section | Field | Value in the book's example | Page |
|---|---|---|---|
| Exported Type Identifiers | Description | Shown in the UI for file operations; keep it short | [@tech-airdrop pp.1046-1047] |
| Exported Type Identifiers | Identifier | A reverse-DNS identifier; usually the target's bundle identifier | [@tech-airdrop pp.1046-1047] |
| Exported Type Identifiers | Conforms To | Existing types the new one is compatible with: `public.data` and `public.json` | [@tech-airdrop pp.1046-1047] |
| Exported Type Identifiers | Extensions | The file extension for files of this type; it can be descriptive (`.bestinclass`) | [@tech-airdrop pp.1046-1047] |
| Document Types | Types | The same identifier as above; this is how iOS matches the two | [@tech-airdrop pp.1047-1048] |
| Document Types | Handler Rank | Owner, when you created the format: the system gives you first dibs on importing it | [@tech-airdrop pp.1047-1048] |

- Exporting the type says what your model is. Adding it under Document Types tells iOS your app can open it. [@tech-airdrop pp.1046-1047]
- In the Info.plist, set "Supports opening documents in place" to YES. If Xcode keeps warning, close and reopen it. [@tech-airdrop p.1048]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UTType` | type | A uniform type identifier, from the Uniform Type Identifiers framework | [@ux-data-io p.970] |
| `UTType(exportedAs:)` | initializer | Creates the type you exported in the Info tab, from its identifier string | [@tech-airdrop p.1048] |
| `.text` | static property | A system type for text; `Transferable` uses it as a fallback | [@ux-data-io p.975] |
| `.content` | static property | Generalized user content from your app, for search attribute sets | [@tech-spotlight p.1334] |
| `CSSearchableItemAttributeSet(contentType:)` | initializer | Ties search metadata to a type | [@tech-spotlight p.1334] |

## Example

Wrap the exported type in a static property so call sites are easier and less error-prone to write, then pass it to the model's representation [@tech-airdrop pp.1048-1049]; [full listing](../raw/chapters/tech-airdrop.md#p1048).

```swift
extension UTType {
    public static let bestInClassChapter = UTType(exportedAs: "com.bicBookSeries2023.A-Best-in-Class-Tour")
}

extension BookChapter: Transferable {
    static var transferRepresentation: some TransferRepresentation {
        CodableRepresentation(contentType: .bestInClassChapter)
    }
}
```

This is how the model and the type become linked. [@tech-airdrop pp.1048-1049] For search, the same static property goes into the attribute set [@tech-spotlight p.1334]:

```swift
let attributeSet = CSSearchableItemAttributeSet(contentType: .bestInClassChapter)
```

## Gotchas

- The extension field's three-letter limit is not enforced by any major operating system vendor, so a descriptive extension is fine. [@tech-airdrop p.1046]
- Receivers use the first type in your `Transferable` list that they support. The book's example puts the custom type first, and says you can start general or specific, depending on the use case. [@ux-data-io pp.974-975]
- The Info tab steps are shown as screenshots; the exported identifier in them is `com.bicBookSeries2023.A-Best-in-Class-Tour`. [@tech-airdrop pp.1047-1048]
- **Not in the book:** the p.975 `Transferable` sample uses a `.blogPost` type that the book never declares; the prose only says a custom type can be created. [@ux-data-io p.975]

## Since the book

- **iOS 17:** People can drop supported files onto the app's icon on the Home Screen to open them in the app; the file types come from the document types the `Info.plist` declares (`CFBundleDocumentTypes`). ([Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **Book gap:** The Info tab writes `Info.plist` keys: exported types go in `UTExportedTypeDeclarations` (`UTTypeIdentifier`, `UTTypeConformsTo`, `UTTypeDescription`, `UTTypeTagSpecification` with `public.filename-extension`), document types in `CFBundleDocumentTypes` (`LSItemContentTypes`, `LSHandlerRank`). Apple adds: never prefix your own identifier with `public`, `dyn` or `com.apple`. ([Apple: Defining file and data types for your app](https://developer.apple.com/documentation/uniformtypeidentifiers/defining-file-and-data-types-for-your-app), [Apple: CFBundleDocumentTypes](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundledocumenttypes), checked 2026-12-01)

## Related

- [Data import and export](data-import-and-export.md): why and where to offer export, and when a custom model gets its own content type
- [Transferable](transferable.md): the representations that use the content type
- [AirDrop](airdrop.md): the whole flow from declaring the type to opening the file
- [NSItemProvider](nsitemprovider.md): providers list their promised types as identifiers
- [Core Spotlight indexing](cssearchableindex.md): where the book uses a content type for search metadata
- [Custom URL schemes](custom-url-schemes.md): registering a scheme, opening other apps and validating incoming URLs
- [Extension activation rules and input handling](nsextensioncontext.md): activation rules and reading an extension's input
- [Quick Look](quick-look.md): previewing files the app cannot show itself
- [UIActivityItemSource](uiactivityitemsource.md): sharing a custom model type from UIKit
- Playbooks that use this page: [Let people share and export content](share-content.md)
