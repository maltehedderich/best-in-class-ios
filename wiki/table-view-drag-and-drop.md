---
type: api
title: Drag and drop in table and collection views
summary: "Lists get their own drag and drop delegates in index-path terms. Reordering with a diffable data source needs a subclass that moves items in the snapshot."
aliases: [UITableViewDiffableDataSource, UITableViewDragDelegate, UITableViewDropDelegate, reorder rows, collection view drag and drop, rearrange rows]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-drag-and-drop pp.1128-1133]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Drag and drop in table and collection views

Table and collection views expose the same drag and drop concepts as [UIDragInteraction and UIDropInteraction](uidraginteraction.md), expressed in index paths, with dedicated delegate protocols. The book shows a `UITableView`; collection views work the same, only the names differ [@tech-drag-and-drop pp.1128-1129]. Reordering is easy with a diffable data source and these protocols [@tech-drag-and-drop p.1129].

## When to use

- If a table or collection view should support drag, drop or reorder → adopt its drag and drop delegates, not a hand-built interaction. [@tech-drag-and-drop pp.1128-1129]
- If rows should be reordered with a diffable data source → subclass the data source; that is where the move methods are exposed. [@tech-drag-and-drop p.1132]
- If you do not use a diffable data source → reconcile your own data store in `performDropWith`. [@tech-drag-and-drop p.1132]
- If the drag image of a row should have rounded corners → see the preview parameters on [UIDragInteraction and UIDropInteraction](uidraginteraction.md). [@tech-drag-and-drop pp.1131-1132]

## Setup

- Assign `dragDelegate` and `dropDelegate` on the table view and set `dragInteractionEnabled` to `true`. [@tech-drag-and-drop pp.1131-1132]
- Implement the required methods of `UITableViewDragDelegate` and `UITableViewDropDelegate`. [@tech-drag-and-drop p.1132]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UITableViewDiffableDataSource` | class | Subclass it to enable reordering | [@tech-drag-and-drop pp.1129-1130] |
| `tableView(_:canMoveRowAt:)` | data source method | Return `true` for rows that can move | [@tech-drag-and-drop p.1129] |
| `tableView(_:moveRowAt:to:)` | data source method | Moves the item in a snapshot and applies it | [@tech-drag-and-drop pp.1129-1130] |
| `dragDelegate`, `dropDelegate` | properties of `UITableView` | Where the two delegates plug in | [@tech-drag-and-drop p.1131] |
| `dragInteractionEnabled` | property of `UITableView` | Must be `true` | [@tech-drag-and-drop p.1131] |
| `UITableViewDragDelegate` | protocol | `tableView(_:itemsForBeginning:at:)` returns the `UIDragItem`s for a row | [@tech-drag-and-drop p.1131] |
| `UITableViewDropDelegate` | protocol | The sample implements `dropSessionDidUpdate` and `performDropWith`; the book says to implement the required methods but does not name them | [@tech-drag-and-drop p.1132] |
| `UITableViewDropProposal(operation:intent:)` | class | The proposal: `.move` with `.insertAtDestinationIndexPath` for reordering | [@tech-drag-and-drop p.1132] |
| `UITableViewDropCoordinator` | class | Passed to `performDropWith` | [@tech-drag-and-drop p.1132] |

## Example

The diffable data source subclass does the reordering. It deletes the item from a snapshot, inserts it before or after the destination item, and applies the snapshot [@tech-drag-and-drop pp.1129-1130]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1129).

```swift
// Adapted from [@tech-drag-and-drop pp.1129-1130]
// MassEffectTableDataSource: UITableViewDiffableDataSource<Int, MassEffectGame>
override func tableView(_ tableView: UITableView, canMoveRowAt indexPath: IndexPath) -> Bool {
    return true
}
```

```swift
// Adapted from [@tech-drag-and-drop pp.1129-1130]
override func tableView(_ tableView: UITableView, moveRowAt sourceIndexPath: IndexPath, to destinationIndexPath: IndexPath) {
    guard let fromGame = itemIdentifier(for: sourceIndexPath),
          sourceIndexPath != destinationIndexPath else { return }
    var snap = snapshot()
    snap.deleteItems([fromGame])
    if let toGame = itemIdentifier(for: destinationIndexPath) {
        let isAfter = destinationIndexPath.row > sourceIndexPath.row
        if isAfter {
            snap.insertItems([fromGame], afterItem: toGame)
        } else {
            snap.insertItems([fromGame], beforeItem: toGame)
        }
    } else {
        snap.appendItems([fromGame], toSection: sourceIndexPath.section)
    }
    apply(snap, animatingDifferences: false)
}
```

The view controller turns it on, and the two delegates supply the drag item and the proposal [@tech-drag-and-drop pp.1131-1132]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1131).

```swift
// Adapted from [@tech-drag-and-drop pp.1131-1132]
tableView.dragDelegate = self
tableView.dropDelegate = self
tableView.dragInteractionEnabled = true

extension DragDropFig1ViewController: UITableViewDragDelegate {
    func tableView(_ tableView: UITableView, itemsForBeginning session: UIDragSession, at indexPath: IndexPath) -> [UIDragItem] {
        guard let item = datasource.itemIdentifier(for: indexPath) else { return [] }
        let itemProvider = NSItemProvider(object: item.id.uuidString as NSString)
        let dragItem = UIDragItem(itemProvider: itemProvider)
        dragItem.localObject = item
        // …
        return [dragItem]
    }
}
```

```swift
// Adapted from [@tech-drag-and-drop p.1132]
extension DragDropFig1ViewController: UITableViewDropDelegate {
    func tableView(_ tableView: UITableView, dropSessionDidUpdate session: UIDropSession, withDestinationIndexPath destinationIndexPath: IndexPath?) -> UITableViewDropProposal {
        return UITableViewDropProposal(operation: .move, intent: .insertAtDestinationIndexPath)
    }

    func tableView(_ tableView: UITableView, performDropWith coordinator: UITableViewDropCoordinator) {
        // …
    }
}
```

## Gotchas

- You must subclass the diffable data source for reordering to work; this is not obvious. [@tech-drag-and-drop p.1132]
- The drop delegate in the book leaves `performDropWith` empty: reordering happens in the data source subclass, which is why the book says a non-diffable setup has to reconcile its data there. [@tech-drag-and-drop p.1132]
- The `moveRowAt` sample re-applies the snapshot without animation (`animatingDifferences: false`). [@tech-drag-and-drop p.1130]
- The book's sample sets the drag item's `localObject` and an NSString of the item's id as the payload. **Not in the book:** how a drop from another app would be consumed in this table. [@tech-drag-and-drop p.1131]
- The prose says collection views work the same with different naming, but prints no collection view code or names. **Not in the book:** the collection view protocol names. [@tech-drag-and-drop p.1129]

## Since the book

- **iOS 14:** A diffable collection view can reorder without a subclass: set the data source's `reorderingHandlers` (`canReorderItem`, `willReorder`, `didReorder`). `UITableViewDiffableDataSource` documents no such handlers, so tables still use the move methods in a subclass. ([Apple: UICollectionViewDiffableDataSource.ReorderingHandlers](https://developer.apple.com/documentation/uikit/uicollectionviewdiffabledatasource-9tqpa/reorderinghandlers-swift.struct), [Apple: UITableViewDiffableDataSource](https://developer.apple.com/documentation/uikit/uitableviewdiffabledatasource-2euir), checked 2026-12-01)
- **iOS 15:** `dragInteractionEnabled` defaults to `true` on iPhone and iPad. Through iOS 14 it defaulted to `false` on iPhone, and iPhone could not drag to other apps. ([Apple: dragInteractionEnabled](https://developer.apple.com/documentation/uikit/uitableview/draginteractionenabled), checked 2026-12-01)
- **Book gap:** Collection views use `UICollectionViewDragDelegate` (required: `collectionView(_:itemsForBeginning:at:)`) and `UICollectionViewDropDelegate` (required: `collectionView(_:performDropWith:)`). The only required table drop method is `tableView(_:performDropWith:)`. ([Apple: UICollectionViewDragDelegate](https://developer.apple.com/documentation/uikit/uicollectionviewdragdelegate), [Apple: UICollectionViewDropDelegate](https://developer.apple.com/documentation/uikit/uicollectionviewdropdelegate), [Apple: UITableViewDropDelegate](https://developer.apple.com/documentation/uikit/uitableviewdropdelegate), checked 2026-12-01)
- **Book gap:** To take a drop from another app, iterate the coordinator's `items` in `tableView(_:performDropWith:)`, load each drag item's data, and insert placeholder rows with `drop(_:toPlaceholderInsertedAt:withReuseIdentifier:rowHeight:cellUpdateHandler:)` while it loads; a drag item's `localObject` serves drags from your own app. ([Apple: tableView(_:performDropWith:)](https://developer.apple.com/documentation/uikit/uitableviewdropdelegate/tableview(_:performdropwith:)), checked 2026-12-01)

## Related

- [Drag and drop](drag-and-drop.md): move, copy and reorder in general
- [UIDragInteraction and UIDropInteraction](uidraginteraction.md): the building blocks these delegates express in index paths, and the preview parameters
- [Animating list updates](animated-list-updates.md): applying snapshots with and without animation
- [Accessible drag and drop](accessible-drag-and-drop.md): naming drag sources and drop points for VoiceOver
