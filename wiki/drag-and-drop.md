---
type: topic
title: Drag and drop
summary: "Support move, copy and reorder. Show clearly where a drop will land, allow several items in one drag, and offer undo after a drop."
aliases: [drag source, drop target, drop zone, flocking, multi-item drag, move copy reorder]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-drag-and-drop pp.1115-1118, tech-drag-and-drop pp.1133-1134, tech-drag-and-drop pp.1135-1137, tech-drag-and-drop pp.1139-1140, tech-scenes pp.1220-1221]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Drag and drop

Drag and drop gives people three flows: move a thing from here to there, copy data somewhere else, and reorder items within a container [@tech-drag-and-drop p.1115]. Each flow has two parts, a drag source and a drop destination, in UIKit and in SwiftUI alike, though the two frameworks' APIs have little in common [@tech-drag-and-drop pp.1116-1117]. The book calls it a critical feature to support [@tech-drag-and-drop p.1115].

## Rules

- Look at every design for places where move, copy or reorder fit, and support as many drag and drop interactions as you can. [@tech-drag-and-drop p.1140]
- Make the outcome of a drop obvious: it should never surprise. [@tech-drag-and-drop p.1140]
- Make drag sources reliable, informative and smooth; make drop destinations obvious and lenient, and have them give feedback. [@tech-drag-and-drop p.1116]
- Allow drops, and drags, on any control that holds data people can edit: a profile photo control accepts a dropped photo, a text control accepts text, and so on for URLs. [@tech-scenes p.1220]
- On iPad, expect people to drag data between two windows of your app, or from another app onto your interface. [@tech-scenes p.1220; @tech-drag-and-drop p.1116]
- If a drag carries a custom model in UIKit → it needs the item provider protocols on [NSItemProvider](nsitemprovider.md). Strings, URLs, colors, images and attributed strings work without them. [@tech-drag-and-drop p.1118]
- Support multi-item drags (flocking): let people tap more items with a free finger to add them to a running drag. There is no limit on the count. [@tech-drag-and-drop p.1133]
- Make drop zones obvious, above all outside lists: change the view when a drag enters, undo it when the drag leaves, and reset it as the drop lands. [@tech-drag-and-drop pp.1135-1137]
- After a drop, consider a banner that says what happened ("X moved to Y") with an undo button: accidental drops happen, and how to undo one is not obvious. Keep the system's undo and redo working too. [@tech-drag-and-drop p.1139]
- Let spring loading work during a drag, so people can still navigate; see [Spring loading](spring-loading.md). [@tech-drag-and-drop p.1134]

## How it works

The item provider (`NSItemProvider`) is the one API both frameworks share. It travels with the drag and describes what is dragged through uniform type identifiers [@tech-drag-and-drop p.1117]. The identifiers are hierarchical: a photo can be offered as .raw for an editing app and as .png or .jpeg for Messages, and each receiver chooses [@tech-drag-and-drop p.1117]. Nothing happens to the file when the drag starts; the provider promises formats it will deliver when the drop happens [@tech-drag-and-drop p.1117].

| Part | UIKit | SwiftUI | Page |
|---|---|---|---|
| Shared payload | `NSItemProvider` in a `UIDragItem` | `NSItemProvider` | [@tech-drag-and-drop pp.1117-1118] |
| Drag source | a view whose `UIDragInteractionDelegate` builds the drag items | see [Drag and drop in SwiftUI](drag-and-drop-swiftui.md) | [@tech-drag-and-drop p.1118] |
| Drop destination | a view that implements `UIDropInteractionDelegate` | see [Drag and drop in SwiftUI](drag-and-drop-swiftui.md) | [@tech-drag-and-drop p.1118] |
| Scope | a lot of API, flexible and powerful | as of iOS 16 less to offer, but simpler | [@tech-drag-and-drop p.1117] |

The SwiftUI modifiers are on [Drag and drop in SwiftUI](drag-and-drop-swiftui.md), the UIKit interactions on [UIDragInteraction and UIDropInteraction](uidraginteraction.md), and list reordering on [Drag and drop in table and collection views](table-view-drag-and-drop.md). The drop side of a multi-item drag stays the same, except that it receives an array of items [@tech-drag-and-drop p.1134]. Drag and drop for VoiceOver users is on [Accessible drag and drop](accessible-drag-and-drop.md).

## Implementation

The cited pages show no SwiftUI code. The book gets the same drop-zone feedback in SwiftUI from a `DropDelegate` [@tech-drag-and-drop p.1137], shown on [Drag and drop in SwiftUI](drag-and-drop-swiftui.md).

### UIKit

The drop view grows and gets a border when a drag enters, and goes back when it leaves [@tech-drag-and-drop p.1136] ([full listing](../raw/chapters/tech-drag-and-drop.md#p1136)):

```swift
// Adapted from [@tech-drag-and-drop p.1136]
func dropInteraction(_ interaction: UIDropInteraction, sessionDidEnter session: UIDropSession) {
    UIView.animate(withDuration: 0.25) {
        self.transform = .init(scaleX: 1.4, y: 1.4)
        self.layer.borderColor = UIColor.blue.cgColor
        self.layer.borderWidth = 8
    }
}

func dropInteraction(_ interaction: UIDropInteraction, sessionDidExit session: UIDropSession) {
    UIView.animate(withDuration: 0.25) {
        self.transform = .identity
        self.layer.borderWidth = 0
    }
}
```

The same reset runs alongside the drop itself [@tech-drag-and-drop pp.1136-1137]:

```swift
// Adapted from [@tech-drag-and-drop p.1136]
func dropInteraction(_ interaction: UIDropInteraction, item: UIDragItem, willAnimateDropWith animator: UIDragAnimating) {
    animator.addAnimations {
        self.transform = .identity
        self.layer.borderWidth = 0
    }
}
```

Flocking is one more drag delegate method, which returns the items to add for a touch [@tech-drag-and-drop p.1133]; the full delegate is on [UIDragInteraction and UIDropInteraction](uidraginteraction.md):

```swift
// Adapted from [@tech-drag-and-drop p.1133]
// …
func dragInteraction(_ interaction: UIDragInteraction, itemsForAddingTo session: UIDragSession, withTouchAt point: CGPoint) -> [UIDragItem] {
    return [UIDragItem(itemProvider: .init(object: "" as NSString))]
}
```

## Pitfalls

- The prose on p.1118 spells `NSSting` for `NSString`. [@tech-drag-and-drop p.1118]
- **Not in the book:** the undo banner after a drop, and how the drop registers with the system's undo. No code is printed; [Undo and redo](undo-and-redo.md) covers undo in general. [@tech-drag-and-drop p.1139]

## How to test

- Start a drag in Photos, go home, open Messages and drop into a chat: the book's example of a drag that crosses apps. Try the same between your app and others. [@tech-drag-and-drop p.1116]
- While dragging one item, tap others with a free finger: each should join the drag. [@tech-drag-and-drop p.1133]

## Since the book

- **iOS 26, iOS 27:** SwiftUI drag and drop has grown past the iOS 16 comparison in the table above: drops report a `DropSession` (iOS 26), and iOS 27 adds multi-item drag containers, drag and drop configurations for move, copy and delete, and reordering in lists, stacks, grids and custom layouts. The modifiers are on [Drag and drop in SwiftUI](drag-and-drop-swiftui.md). ([Apple: SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), [Apple: Drag and drop](https://developer.apple.com/documentation/swiftui/drag-and-drop), checked 2026-12-01)
- **Book gap:** To make a drop undoable, register its reverse with an `UndoManager` through `registerUndo(withTarget:handler:)`. The HIG says to prefer letting people undo a drag and drop, and that asking for confirmation before a drop that can't be undone might help avoid mistakes. ([Apple: registerUndo(withTarget:handler:)](https://developer.apple.com/documentation/foundation/undomanager/registerundo(withtarget:handler:)), [Apple: Drag and drop (HIG)](https://developer.apple.com/design/human-interface-guidelines/drag-and-drop), checked 2026-12-01)

## Related

- [UIDragInteraction and UIDropInteraction](uidraginteraction.md): the UIKit drag and drop delegates, sessions and drag previews
- [Drag and drop in SwiftUI](drag-and-drop-swiftui.md): `draggable`, `onDrop`, `DropDelegate` and `dropDestination`
- [Drag and drop in table and collection views](table-view-drag-and-drop.md): reordering rows with a diffable data source
- [NSItemProvider](nsitemprovider.md): the promise of data in several type identifiers
- [Transferable](transferable.md): the SwiftUI way to describe what is dragged
- [Spring loading](spring-loading.md): activating controls by holding a drag over them
- [Accessible drag and drop](accessible-drag-and-drop.md): drag and drop for VoiceOver users
- [Undo and redo](undo-and-redo.md): the system undo a drop should support
- [Breaking conventions tactfully](breaking-conventions.md): when departing from a standard iOS pattern is acceptable
- [Data import and export](data-import-and-export.md): where import and export go, progress and supported formats
- [Gesture design](gesture-design.md): gestures as shortcuts, never as the only way to an action
- [Multiple windows](multiple-windows.md): per-window state and adaptive layout when the app has several windows
- Playbooks and checklists that use this page: [iPad readiness checklist](ipad-readiness-checklist.md), [Polish an app for iPad](polish-for-ipad.md), [Let people share and export content](share-content.md)
