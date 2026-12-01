---
type: source
id: tech-drag-and-drop
title: "Drag and Drop"
book: tech
pages: [1115, 1140]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Drag and Drop

Raw text: [raw/chapters/tech-drag-and-drop.md](../raw/chapters/tech-drag-and-drop.md) · Digest: [meta/digests/tech-drag-and-drop.json](../meta/digests/tech-drag-and-drop.json)

## Summary

Drag and drop gives people three flows (move, copy, reorder) through a drag source and a drop destination. Both frameworks share `NSItemProvider` and uniform type identifiers, which promise data in several formats and deliver it only at drop time. UIKit builds this from `UIDragInteraction`, `UIDropInteraction`, their delegates and session objects, while SwiftUI uses `draggable`, `onDrag`, `onDrop` and `dropDestination` and prefers `Transferable`. The tips cover table and collection view reordering with a diffable data source, multi-item drags, spring loading, drop-zone feedback, custom drag previews and undo. It assumes familiarity with UIKit views and interactions and with `Transferable` from the AirDrop chapter.

## Three Key Takeaways

1. Support as many drag and drop interactions as the app can; more is better. [@tech-drag-and-drop p.1140]
2. Design drag and drop to be obvious, so that a drop never has a surprising outcome. [@tech-drag-and-drop p.1140]
3. Check each design for places where the three core flows (copy, move, reorder) fit. [@tech-drag-and-drop p.1140]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-drag-and-drop.md#p1117) | 1117 |
| [Tips](../raw/chapters/tech-drag-and-drop.md#p1128) | 1128 |
| › [Collection and Table View Drag and Drop Support](../raw/chapters/tech-drag-and-drop.md#p1128) | 1128 |
| › [Supporting Multiple Item Drags](../raw/chapters/tech-drag-and-drop.md#p1133) | 1133 |
| › [Support Spring Loading](../raw/chapters/tech-drag-and-drop.md#p1134) | 1134 |
| › [Add Clarity to Drop Zones](../raw/chapters/tech-drag-and-drop.md#p1135) | 1135 |
| › [Customize Drag Sources in UIKit](../raw/chapters/tech-drag-and-drop.md#p1137) | 1137 |
| › [Offer Undo and Redo](../raw/chapters/tech-drag-and-drop.md#p1139) | 1139 |
| [Three Key Takeaways](../raw/chapters/tech-drag-and-drop.md#p1140) | 1140 |

## Notes

- The prose names `NSSting` where `NSString` is meant. [@tech-drag-and-drop p.1118]
- The prose lists `sessionDidUpdate` and `performDrop` as the minimum for a UIKit drop view, but the sample also implements `canHandle`, and the text afterwards counts three delegate methods. [@tech-drag-and-drop pp.1120-1122]
- In SwiftUI method one the loading step is only a comment, so the sample shows the type check alone. [@tech-drag-and-drop p.1126]
- The spring-loading sample file (`DragDropFig3ViewController.swift`) is not printed; the image only shows the highlight shape that appears around the back button. [@tech-drag-and-drop p.1135]

## Derived pages

<!-- generated:derived -->
- [Drag and drop](../wiki/drag-and-drop.md) (updated) · topic · pp.1115-1118, pp.1133-1134, pp.1135-1137, pp.1139-1140
- [Spring loading](../wiki/spring-loading.md) · topic · pp.1134-1135
- [Undo and redo](../wiki/undo-and-redo.md) (updated) · topic · pp.1139-1140
- [Drag and drop in SwiftUI](../wiki/drag-and-drop-swiftui.md) (updated) · api · pp.1122-1128
- [Drag and drop in table and collection views](../wiki/table-view-drag-and-drop.md) (updated) · api · pp.1128-1133
- [NSItemProvider](../wiki/nsitemprovider.md) (updated) · api · pp.1117-1119
- [Transferable](../wiki/transferable.md) (updated) · api · pp.1122-1124
- [UIDragInteraction and UIDropInteraction](../wiki/uidraginteraction.md) (updated) · api · pp.1117-1122, pp.1133-1134, pp.1137-1139
- [Let people share and export content](../wiki/share-content.md) (updated) · playbook · pp.1115-1117
- [Polish an app for iPad](../wiki/polish-for-ipad.md) (updated) · playbook · pp.1115-1123
<!-- /generated:derived -->
