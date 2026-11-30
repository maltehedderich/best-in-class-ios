---
type: source
id: tech-airdrop
title: "AirDrop"
book: tech
pages: [1042, 1055]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# AirDrop

Raw text: [raw/chapters/tech-airdrop.md](../raw/chapters/tech-airdrop.md) · Digest: [meta/digests/tech-airdrop.json](../meta/digests/tech-airdrop.json)

## Summary

AirDrop has no framework of its own; apps reach it through the share sheet. Text, images and URLs show AirDrop automatically in `ShareLink` (SwiftUI) and `UIActivityViewController` (UIKit), and an app can opt out through `excludedActivityTypes`. Custom models need a custom `UTType`: export it and register it as an openable document type in the target's Info settings, link the model to it with `Transferable` and `CodableRepresentation` (SwiftUI) or a `UIActivityItemSource` wrapper object (UIKit), and decode the incoming file URL through `onOpenURL` or the scene delegate. The chapter assumes familiarity with the share sheet, `Codable` and scene-based URL handling.

## Three Key Takeaways

1. AirDrop gives frictionless sharing between apps, with no framework to import. [@tech-airdrop p.1055]
2. Text, images and URLs can be shared over AirDrop with no extra work. [@tech-airdrop p.1055]
3. Sharing a custom type over AirDrop requires defining a custom Uniform Type Identifier for it. [@tech-airdrop p.1055]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-airdrop.md#p1043) | 1043 |
| › [Sharing Simple Types](../raw/chapters/tech-airdrop.md#p1043) | 1043 |
| › [Sharing Custom Data Models via AirDrop](../raw/chapters/tech-airdrop.md#p1045) | 1045 |
| [Tips](../raw/chapters/tech-airdrop.md#p1053) | 1053 |
| › [Make Types Conform to Codable](../raw/chapters/tech-airdrop.md#p1053) | 1053 |
| › [Create a Custom a UIActivityItemSource](../raw/chapters/tech-airdrop.md#p1054) | 1054 |
| [Three Key Takeaways](../raw/chapters/tech-airdrop.md#p1055) | 1055 |

## Notes

- The UIKit sample returns the `BookChapter` struct from the item source method but decodes `BookChapterContainer` on the receiving side, so the shared payload and the decoded type differ in the printed code. [@tech-airdrop pp.1051-1052]
- The SwiftUI `onOpenURL` sample decodes a placeholder type named `Model`, not the chapter's `BookChapter`. [@tech-airdrop p.1050]

## Derived pages

<!-- generated:derived -->
_No wiki page cites this chapter yet._
<!-- /generated:derived -->
