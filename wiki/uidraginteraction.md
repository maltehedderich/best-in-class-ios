---
type: api
title: UIDragInteraction and UIDropInteraction
summary: "A drag interaction's delegate returns drag items. A drop interaction's delegate says what it accepts, proposes an operation and loads the data."
aliases: [UIDragInteraction, UIDragInteractionDelegate, UIDragItem, UIDropInteraction, UIDropInteractionDelegate, UIDropSession, UIDragPreviewParameters, drag preview, drop session]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-drag-and-drop pp.1117-1122, tech-drag-and-drop pp.1133-1134, tech-drag-and-drop pp.1137-1139]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIDragInteraction and UIDropInteraction

The UIKit pair for drag and drop on any `UIView`. When a drag begins, UIKit builds a `UIDragItem`; the object that supplies it is the `UIDragInteractionDelegate`. The drop side is a `UIDropInteractionDelegate` that decides whether and how to take the data. An "interaction" is the whole operation from start to finish [@tech-drag-and-drop p.1118]. The rules and design advice are on [Drag and drop](drag-and-drop.md); table and collection views have their own delegates, on [Drag and drop in table and collection views](table-view-drag-and-drop.md).

## When to use

- If a custom view should be draggable → install a `UIDragInteraction` and return a `UIDragItem` that wraps an `NSItemProvider`. [@tech-drag-and-drop pp.1118-1119]
- If a custom view should accept drops → install a `UIDropInteraction` and adopt its delegate. [@tech-drag-and-drop p.1120]
- If a drag should carry several items → implement one more drag delegate method, `itemsForAddingTo`. [@tech-drag-and-drop p.1133]
- If the drag image should look different (rounded corners, another view) → return preview parameters from the drag item's `previewProvider`. [@tech-drag-and-drop pp.1137-1139]
- If the screen is SwiftUI → use [Drag and drop in SwiftUI](drag-and-drop-swiftui.md). [@tech-drag-and-drop p.1122]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIDragInteraction(delegate:)` | class | Makes a view a drag source; add it with `addInteraction` | [@tech-drag-and-drop p.1119] |
| `UIDragInteractionDelegate` | protocol | Supplies the drag items | [@tech-drag-and-drop p.1118] |
| `dragInteraction(_:itemsForBeginning:)` | delegate method | Returns the `[UIDragItem]` when the drag starts | [@tech-drag-and-drop p.1119; @tech-drag-and-drop p.1120] |
| `dragInteraction(_:itemsForAddingTo:withTouchAt:)` | delegate method | Returns more items to add to a running drag for a touch point; no item limit | [@tech-drag-and-drop p.1133] |
| `UIDragItem(itemProvider:)` | class | Wraps the item provider that holds the promise | [@tech-drag-and-drop p.1119] |
| `UIDragItem.previewProvider` | property | A closure that returns the `UIDragPreview` | [@tech-drag-and-drop p.1138] |
| `UIDragItem.localObject` | property | Set to the model item in the book's table sample | [@tech-drag-and-drop p.1137] |
| `UIDropInteraction(delegate:)` | class | Makes a view a drop destination | [@tech-drag-and-drop p.1121] |
| `UIDropInteractionDelegate` | protocol | Decides what can be dropped, proposes an operation, loads the data | [@tech-drag-and-drop pp.1118-1121] |
| `dropInteraction(_:canHandle:)` | delegate method | Whether the view accepts this session | [@tech-drag-and-drop p.1121] |
| `dropInteraction(_:sessionDidUpdate:)` | delegate method | Returns a `UIDropProposal`, e.g. `.copy`; a copy shows the green plus | [@tech-drag-and-drop pp.1121-1122] |
| `dropInteraction(_:performDrop:)` | delegate method | Loads the dropped objects with `loadObjects(ofClass:)` | [@tech-drag-and-drop p.1121] |
| `UIDragPreviewParameters` | class | Appearance and shape of the drag item; a `UIBezierPath` rounds the corners | [@tech-drag-and-drop pp.1137-1138] |
| `UIDragPreview` | class | Holds the parameters and names the view to preview | [@tech-drag-and-drop p.1138] |
| `UIDragPreviewTarget` | class | The source or destination of a drag item, in coordinates, for animations | [@tech-drag-and-drop p.1138] |
| `UITargetedDragPreview` | class | A preview packaged with its target, optionally with parameters | [@tech-drag-and-drop p.1138] |

## Example

A view that is its own drag delegate. The item provider is the promise; the interaction is installed once [@tech-drag-and-drop pp.1118-1119]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1118).

```swift
// Adapted from [@tech-drag-and-drop pp.1118-1119]
class NumberDragView: UIView {
    // …
    private let itemProvider: NSItemProvider = .init(object: textNumber as NSString)
    // …
    private func installDragInteraction() {
        let dragInteraction = UIDragInteraction(delegate: self)
        addInteraction(dragInteraction)
    }
}

extension NumberDragView: UIDragInteractionDelegate {
    func dragInteraction(_ interaction: UIDragInteraction, itemsForBeginning session: UIDragSession) -> [UIDragItem] {
        return [UIDragItem(itemProvider: itemProvider)]
    }
}
```

The matching drop view. It says it takes strings, proposes a copy, and loads the string when the drop lands [@tech-drag-and-drop pp.1121-1122]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1121). Drop-zone feedback during the drag is on [Drag and drop](drag-and-drop.md).

```swift
// Adapted from [@tech-drag-and-drop pp.1121-1122]
private func installDropInteraction() {
    let dropInteraction = UIDropInteraction(delegate: self)
    addInteraction(dropInteraction)
}

extension NumberDropView: UIDropInteractionDelegate {
    func dropInteraction(_ interaction: UIDropInteraction, canHandle session: UIDropSession) -> Bool {
        return session.canLoadObjects(ofClass: String.self)
    }

    func dropInteraction(_ interaction: UIDropInteraction, sessionDidUpdate session: UIDropSession) -> UIDropProposal {
        return UIDropProposal(operation: .copy)
    }
}
```

```swift
// Adapted from [@tech-drag-and-drop pp.1121-1122]
extension NumberDropView: UIDropInteractionDelegate {
    func dropInteraction(_ interaction: UIDropInteraction, performDrop session: UIDropSession) {
        let _ = session.loadObjects(ofClass: String.self) { textItems in
            guard let firstString = textItems.first else { return }
            self.numberLabel.text = "Dropped\n\(firstString)"
        }
    }
}
```

For several items per drag, add the second method next to `itemsForBeginning`. The drop code stays the same, except that it gets an array [@tech-drag-and-drop pp.1133-1134]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1133).

```swift
extension DragDropFig2ViewController: UIDragInteractionDelegate {
    func dragInteraction(_ interaction: UIDragInteraction, itemsForBeginning session: UIDragSession) -> [UIDragItem] {
        return [UIDragItem(itemProvider: .init(object: "" as NSString))]
    }

    // This adds items to an existing drag interaction
    func dragInteraction(_ interaction: UIDragInteraction, itemsForAddingTo session: UIDragSession, withTouchAt point: CGPoint) -> [UIDragItem] {
        return [UIDragItem(itemProvider: .init(object: "" as NSString))]
    }
}
```

Round the corners of the drag image from the item's `previewProvider` [@tech-drag-and-drop pp.1137-1138]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1137).

```swift
// Adapted from [@tech-drag-and-drop pp.1137-1138]
// …
let cellInsetContents = cell.contentView.bounds.insetBy(dx: 2.0, dy: 2.0)

dragItem.previewProvider = {
    let dragPreviewParams = UIDragPreviewParameters()
    dragPreviewParams.visiblePath = UIBezierPath(roundedRect:cellInsetContents, cornerRadius: 8.0)
    return UIDragPreview(view: cell.contentView, parameters: dragPreviewParams)
}

return [dragItem]
```

## Gotchas

- A `UIDragSession` starts when the system's gesture recognizer begins the drag; a `UIDropSession` lets the system ask your delegate how to handle the drop. Drops are consumed asynchronously, and the item provider only promises data until then. [@tech-drag-and-drop p.1117; @tech-drag-and-drop pp.1120-1122]
- `NSString`, `NSURL`, `UIColor`, `UIImage` and `NSAttributedString` need no extra work as providers; custom models need `NSItemProviderWriting` and maybe `NSItemProviderReading`. See [NSItemProvider](nsitemprovider.md). [@tech-drag-and-drop p.1118]
- The prose prints `NSSting` where `NSString` is meant. [@tech-drag-and-drop p.1118]
- The prose names `sessionDidUpdate` and `performDrop` as the minimum for a drop view, but the sample also implements `canHandle`, and the text then counts three methods. [@tech-drag-and-drop pp.1120-1122]
- The prose writes the signatures as `dropInteraction(interaction:, sessionDidUpdate session)` and `dropInteraction(_ interaction:, performDrop session)`; the samples print the full ones used above. [@tech-drag-and-drop p.1120]
- `textNumber` is a `private static let` and the instance property `itemProvider` uses it unqualified. Probably this needs a `Self.` prefix; not compiled here, so the Example keeps the book's code. [@tech-drag-and-drop pp.1119-1120]
- The flocking sample returns an empty-string provider for every touch. **Not in the book:** what a real model returns there. [@tech-drag-and-drop p.1133]
- The book names four preview types but only prints `UIDragPreviewParameters` and `UIDragPreview` in code. **Not in the book:** a sample for `UIDragPreviewTarget` or `UITargetedDragPreview`. [@tech-drag-and-drop p.1138]

## Since the book

- **Book gap:** A `UITargetedDragPreview` is what the delegates return for the lift, cancel and drop animations: `dragInteraction(_:previewForLifting:session:)` (return `nil` to skip the lift animation), `dragInteraction(_:previewForCancelling:withDefault:)` and `dropInteraction(_:previewForDropping:withDefault:)`. The last two can return the default preview, a new one, the default moved with `retargetedPreview(with:)`, or `nil` to fade the preview. ([Apple: dragInteraction(_:previewForLifting:session:)](https://developer.apple.com/documentation/uikit/uidraginteractiondelegate/draginteraction(_:previewforlifting:session:)), [Apple: dropInteraction(_:previewForDropping:withDefault:)](https://developer.apple.com/documentation/uikit/uidropinteractiondelegate/dropinteraction(_:previewfordropping:withdefault:)), [Apple: UITargetedDragPreview](https://developer.apple.com/documentation/uikit/uitargeteddragpreview), checked 2026-12-01)
- **iOS 27:** `UIDragInteraction.allowsPointerDragBeforeLiftDelay` controls whether a pointer-initiated drag can begin before the lift delay elapses (default `true` on iOS). Apple says to set it to `false` in gesture-rich views, such as a canvas, so pointer and touch drags start the same way. ([Apple: allowsPointerDragBeforeLiftDelay](https://developer.apple.com/documentation/uikit/uidraginteraction/allowspointerdragbeforeliftdelay), checked 2026-12-01)

## Related

- [Drag and drop](drag-and-drop.md): move, copy and reorder, drop-zone feedback, undo; [Accessible drag and drop](accessible-drag-and-drop.md) names drag sources and drop points for VoiceOver
- [NSItemProvider](nsitemprovider.md): the promise inside every `UIDragItem`
- [Drag and drop in table and collection views](table-view-drag-and-drop.md): the index-path versions of these delegates
- [Drag and drop in SwiftUI](drag-and-drop-swiftui.md): the SwiftUI side
