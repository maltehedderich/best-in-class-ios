---
type: source
id: tech-extensions
title: "Share and Action Extensions"
book: tech
pages: [1308, 1325]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Share and Action Extensions

Raw text: [raw/chapters/tech-extensions.md](../raw/chapters/tech-extensions.md) · Digest: [meta/digests/tech-extensions.json](../meta/digests/tech-extensions.json)

## Summary

Share and action extensions are separate app targets that appear in the system share sheet and run in their own constrained process. The chapter explains how the two types differ, how to declare accepted data with `NSExtensionActivationRule`, how to read inputs through `NSExtensionContext` and `NSItemProvider`, and how to finish or cancel the request. The tips cover building the UI without storyboards or with SwiftUI through a hosting controller, sharing data via App Groups, the one-share-extension limit, tight memory limits, and teaching users that the extension exists. It assumes familiarity with view controllers and uniform type identifiers; item providers are covered in the Drag and Drop and AirDrop chapters.

## Three Key Takeaways

1. Share and action extensions let an app work on data or information outside its own target. [@tech-extensions p.1325]
2. Use them for quick, meaningful flows. [@tech-extensions p.1325]
3. Know the limits of each type, and give the single allowed share extension a high-value task. [@tech-extensions p.1325]

## Section map

| Section | Page |
|---|---|
| [How They Work](../raw/chapters/tech-extensions.md#p1311) | 1311 |
| [Tips](../raw/chapters/tech-extensions.md#p1318) | 1318 |
| › [Avoiding Storyboards in an Extension](../raw/chapters/tech-extensions.md#p1318) | 1318 |
| › [Using SwiftUI in Extensions](../raw/chapters/tech-extensions.md#p1319) | 1319 |
| › [Use Shared Defaults and App Groups](../raw/chapters/tech-extensions.md#p1320) | 1320 |
| › [Share Extension Limits](../raw/chapters/tech-extensions.md#p1321) | 1321 |
| › [Be Aware of Memory Limits](../raw/chapters/tech-extensions.md#p1322) | 1322 |
| › [Hint at Extensions](../raw/chapters/tech-extensions.md#p1323) | 1323 |
| [Three Key Takeaways](../raw/chapters/tech-extensions.md#p1325) | 1325 |

## Notes

- The prose says an `NSExtensionItem` holds an `items` array (and, a page later, an `item` array), but the code reads the `attachments` property. [@tech-extensions pp.1314-1315]
- The text names `UIApplication.sharedApplication` as unavailable in extensions; the digest keeps that spelling as printed. [@tech-extensions p.1312]
- The `BICActionExtension` demo ends with `completeRequest(returningItems: [])`, while the later prose says an action extension returns its items to the host app and only a share extension returns an empty array. [@tech-extensions pp.1316-1317]
- The `.currentContext` snippet assigns the value to `hostingController` itself instead of a property of it, so the snippet is incomplete as printed. [@tech-extensions p.1320]

## Derived pages

<!-- generated:derived -->
- [Image decoding and downsampling](../wiki/image-downsampling.md) · topic · pp.1322-1323
- [Share and action extensions](../wiki/share-and-action-extensions.md) (updated) · topic · pp.1308-1312, pp.1316-1320, pp.1321-1325
- [App Groups](../wiki/app-groups.md) · api · pp.1320-1321
- [Extension activation rules and input handling](../wiki/nsextensioncontext.md) (updated) · api · pp.1312-1317
- [NSItemProvider](../wiki/nsitemprovider.md) (updated) · api · pp.1315-1316
- [Let people share and export content](../wiki/share-content.md) (updated) · playbook · pp.1308-1324
<!-- /generated:derived -->
