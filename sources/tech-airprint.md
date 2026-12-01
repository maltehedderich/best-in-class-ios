---
type: source
id: tech-airprint
title: "AirPrint"
book: tech
pages: [1031, 1042]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# AirPrint

Raw text: [raw/chapters/tech-airprint.md](../raw/chapters/tech-airprint.md) · Digest: [meta/digests/tech-airprint.json](../meta/digests/tech-airprint.json)

## Summary

AirPrint is the system printing technology that most printers support, and the way an iOS app prints anything. The chapter centers on `UIPrintInteractionController`: assigning a ready-to-print item (`printingItem`), describing the job with `UIPrintInfo`, and using print formatters for text, markup and view content. Tips cover custom PDF rendering, the Cmd+P print command, the iPhone and iPad presentation split, and calling the UIKit-only API from SwiftUI. It assumes basic UIKit and attributed-string knowledge.

## Three Key Takeaways

1. AirPrint is the standard way to handle any print job in an iOS app, since most printers support it. [@tech-airprint p.1042]
2. The API is UIKit only, but bridging it into SwiftUI is not hard. [@tech-airprint p.1042]
3. Use the more powerful features, such as formatters and renderers, to customize what the app prints. [@tech-airprint p.1042]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-airprint.md#p1032) | 1032 |
| [Printing Info](../raw/chapters/tech-airprint.md#p1035) | 1035 |
| [Print Formatters](../raw/chapters/tech-airprint.md#p1036) | 1036 |
| [Tips](../raw/chapters/tech-airprint.md#p1038) | 1038 |
| › [Custom Rendering](../raw/chapters/tech-airprint.md#p1038) | 1038 |
| › [Print Command](../raw/chapters/tech-airprint.md#p1038) | 1038 |
| › [Presentation Quirks](../raw/chapters/tech-airprint.md#p1039) | 1039 |
| › [SwiftUI Printing](../raw/chapters/tech-airprint.md#p1040) | 1040 |
| [Three Key Takeaways](../raw/chapters/tech-airprint.md#p1042) | 1042 |

## Notes

- The Custom Rendering tip says `printItem` handles PDF data and names `UIGraphicsPDFRendererFormat`, while the property is `printingItem` and its code uses `UIGraphicsPDFRenderer`. [@tech-airprint p.1038]
- The text list sample sets `outputType` to `.photo`, while the SwiftUI sample uses `.general`. [@tech-airprint pp.1037-1041]
- The SwiftUI sample calls `generateShoppingList()` and `printList()`, but the UIKit sample's helper is `generateListText()`. [@tech-airprint pp.1036-1041]

## Derived pages

<!-- generated:derived -->
- [AirPrint](../wiki/airprint.md) (updated) · topic · pp.1031-1036, pp.1038-1042
- [UIPrintInteractionController](../wiki/uiprintinteractioncontroller.md) (updated) · api · pp.1033-1038, pp.1039-1041
- [Let people share and export content](../wiki/share-content.md) (updated) · playbook · pp.1031-1034
<!-- /generated:derived -->
