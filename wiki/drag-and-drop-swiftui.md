---
type: api
title: Drag and drop in SwiftUI
summary: "Make a view draggable with a Transferable value. Accept drops with dropDestination, or with onDrop and a DropDelegate when you need enter and exit events."
aliases: [draggable, onDrag, onDrop, DropDelegate, dropDestination, isTargeted]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-drag-and-drop pp.1122-1128]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Drag and drop in SwiftUI

SwiftUI sets drag and drop up with modifiers, so it takes far less code than UIKit. You provide the data as a `Transferable` value (preferred) or as an `NSItemProvider` [@tech-drag-and-drop p.1122]. Design rules are on [Drag and drop](drag-and-drop.md).

## When to use

- If the payload is a `Transferable` value (a `String`, a link, an image or your own model) → use `.draggable(_:)`. [@tech-drag-and-drop pp.1123-1124]
- If you must hand out an `NSItemProvider`, or build one with logic in a closure → use `.onDrag`. [@tech-drag-and-drop p.1124]
- If the drag image should differ from the view → pass a preview view in the trailing closure of `.draggable`. [@tech-drag-and-drop pp.1124-1125]
- If a drop only needs a `UTType` and a closure that loads from providers → method one, `onDrop(of:isTargeted:)`. [@tech-drag-and-drop pp.1125-1126]
- If you want enter, update and exit callbacks (to animate the zone) → method two, `onDrop(of:delegate:)` with a `DropDelegate`. [@tech-drag-and-drop p.1126]
- If you want the items already decoded, plus the drop location → method three, `dropDestination(for:)`, the most SwiftUI-style option. [@tech-drag-and-drop pp.1125-1128]
- If the drop target is a UIKit view, or the list is a table → [UIDragInteraction](uidraginteraction.md) or [table views](table-view-drag-and-drop.md). [@tech-drag-and-drop p.1122]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `draggable(_:)` | modifier | Makes the view a drag source for a `Transferable` value | [@tech-drag-and-drop pp.1123-1124] |
| `draggable(_:) { … }` | modifier | Same, with a trailing closure that returns a custom preview view | [@tech-drag-and-drop pp.1124-1125] |
| `onDrag(_:)` | modifier | A closure that returns an `NSItemProvider` | [@tech-drag-and-drop p.1124] |
| `onDrop(of:isTargeted:)` | modifier | Accepts the listed `UTType`s; the trailing closure gets the item providers and returns whether it handled them | [@tech-drag-and-drop p.1126] |
| `isTargeted` | `Binding<Bool>` parameter | The sample passes `$targeted`, a `@State` `Bool`, and never reads it; the book does not say what it reports | [@tech-drag-and-drop pp.1125-1126] |
| `onDrop(of:delegate:)` | modifier | Hands the drop to a `DropDelegate` | [@tech-drag-and-drop pp.1126-1127] |
| `DropDelegate` | protocol | `validateDrop`, `performDrop`, `dropEntered`, `dropUpdated`, `dropExited`; takes a `DropInfo` | [@tech-drag-and-drop p.1127] |
| `DropInfo` | type | `hasItemsConforming(to:)` and `itemProviders(for:)` | [@tech-drag-and-drop p.1127] |
| `DropProposal(operation:)` | type | Returned from `dropUpdated`, e.g. `.copy` | [@tech-drag-and-drop p.1127] |
| `loadTransferable(type:)` | method of `NSItemProvider` | Loads a `Transferable` value from the provider; its trailing closure gets a `Result` | [@tech-drag-and-drop p.1127] |
| `canLoadObject(ofClass:)` | method of `NSItemProvider` | Checks that a provider can deliver a class, e.g. `String` | [@tech-drag-and-drop p.1126] |
| `dropDestination(for:)` | modifier | Takes the type to accept; the closure gets the decoded items and a location | [@tech-drag-and-drop p.1128] |

## Example

One modifier makes a square draggable; its payload is the string. A trailing closure supplies a different preview, here a circle [@tech-drag-and-drop pp.1123-1125]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1123).

```swift
// Adapted from [@tech-drag-and-drop pp.1123-1125]
RoundedRectangle(cornerRadius: 10)
    // …
    .draggable("Drag Me") {
        Circle()
            .fill(Color.cyan)
            .frame(width: 100, height: 100)
            .overlay {
                Text("Drag in progress")
                    .font(.callout)
            }
    }
```

The same drag with an item provider [@tech-drag-and-drop p.1124]:

```swift
.onDrag {
    return .init(object: "Drag Me" as NSString)
}
```

Method two: a `DropDelegate` that checks the type, loads the text and animates the zone on enter and exit [@tech-drag-and-drop pp.1126-1128]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1126).

```swift
// Adapted from [@tech-drag-and-drop pp.1126-1127]
// …
.onDrop(of: [UTType.text], delegate: DropZoneDelegate(animate: $expandZoneTwo))

struct DropZoneDelegate: DropDelegate {
    @Binding var animate: Bool

    func validateDrop(info: DropInfo) -> Bool {
        return info.hasItemsConforming(to: [UTType.text])
    }

    func performDrop(info: DropInfo) -> Bool {
        if let textProvider = info.itemProviders(for: [UTType.text]).first {
            let _ = textProvider.loadTransferable(type: String.self) { result in
                // …
            }
        }
        animate = false
        return true
    }
```

```swift
    // Adapted from [@tech-drag-and-drop pp.1127-1128]
    func dropEntered(info: DropInfo) {
        animate = true
    }

    func dropUpdated(info: DropInfo) -> DropProposal? {
        return .init(operation: .copy)
    }

    func dropExited(info: DropInfo) {
        animate = false
    }
}
```

Method three skips the providers and gives you the items and where they landed [@tech-drag-and-drop p.1128]:

```swift
// Adapted from [@tech-drag-and-drop p.1128]
// …
.dropDestination(for: String.self) { items, location in
    let _ = items.first ?? ""
    return true
}
```

Method one is `onDrop(of: [UTType.text], isTargeted: $targeted) { providers in … }`, which checks `firstProvider.canLoadObject(ofClass: String.self)` and returns `true` [@tech-drag-and-drop p.1126]; [full listing](../raw/chapters/tech-drag-and-drop.md#p1125).

## Gotchas

- Apple's documentation, as the book quotes it, prefers `Transferable` items to `NSItemProvider` where possible. [@tech-drag-and-drop pp.1122-1123]
- The `.draggable` modifier takes `Transferable`; a `String` already conforms, so no extra work is needed. Your own types adopt it too. [@tech-drag-and-drop pp.1123-1124]
- A String dragged from SwiftUI is accepted by a UIKit drop view that looks for any text type. [@tech-drag-and-drop p.1123]
- Xcode shows four `draggable` and `onDrag` variants: two without and two with a custom preview. [@tech-drag-and-drop p.1124]
- In method one the book's loading step is only a comment (`// Load a String from the firstProvider`), so the sample shows the type check alone. **Not in the book:** the loading code for that closure. [@tech-drag-and-drop p.1126]
- Method two shows the loading in the `performDrop` of the delegate; the success and failure branches only print. [@tech-drag-and-drop p.1127]
- Method three's closure ignores `items` beyond the first and returns `true` without doing anything with it; the book prints no model update. **Not in the book:** what to do with `location`. [@tech-drag-and-drop p.1128]
- The book calls method one the simplest and method two the most flexible, with more callbacks during the drop; its example of that flexibility is animating the zone in `dropEntered` and `dropExited`. [@tech-drag-and-drop pp.1125-1126]

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks `dropDestination(for:action:isTargeted:)`, the form method three uses, deprecated. Use `dropDestination(for:isEnabled:action:)` (iOS 26): its action gets the items and a `DropSession` with the drop's `location`, `itemsCount` and `phase`. ([Apple: dropDestination(for:action:isTargeted:)](https://developer.apple.com/documentation/swiftui/view/dropdestination(for:action:istargeted:)), [Apple: DropSession](https://developer.apple.com/documentation/swiftui/dropsession), checked 2026-12-01)
- **iOS 27:** `onDropSessionUpdated(_:)` runs an action on each update of an ongoing drop, and `dropConfiguration(_:)` picks the drop operation (such as move or copy) from the session. `DropDelegate` and `onDrop(of:delegate:)` are not deprecated. ([Apple: onDropSessionUpdated(_:)](https://developer.apple.com/documentation/swiftui/view/ondropsessionupdated(_:)), [Apple: dropConfiguration(_:)](https://developer.apple.com/documentation/swiftui/view/dropconfiguration(_:)), checked 2026-12-01)
- **iOS 27:** Several items in one drag: wrap the views in `dragContainer(for:itemID:in:_:)` and mark each with `draggable(containerItemID:containerNamespace:)`; `dragConfiguration(_:)` declares copy, move or delete. SwiftUI updates list the container modifiers under June 2025; their symbol pages give iOS 27.0. ([Apple: dragContainer(for:itemID:in:_:)](https://developer.apple.com/documentation/swiftui/view/dragcontainer(for:itemid:in:_:)), [Apple: SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), [Apple: DragConfiguration](https://developer.apple.com/documentation/swiftui/dragconfiguration), checked 2026-12-01)
- **iOS 27:** Reorder by drag in lists, stacks, grids or custom layouts with `reorderContainer(for:isEnabled:move:)` on the container and `reorderable()` on its content; the `move` closure gets a `ReorderDifference`. ([Apple: reorderContainer(for:isEnabled:move:)](https://developer.apple.com/documentation/swiftui/view/reordercontainer(for:isenabled:move:)), checked 2026-12-01)

## Related

- [Drag and drop](drag-and-drop.md): when and why, drop-zone feedback, undo
- [Transferable](transferable.md): the protocol the modifiers prefer
- [UIDragInteraction and UIDropInteraction](uidraginteraction.md): the UIKit counterpart
