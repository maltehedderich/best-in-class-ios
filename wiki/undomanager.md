---
type: api
title: UndoManager
summary: "Register the inverse of each action as its undo. Group actions for an undo-all, set action names, and drive button state from canUndo and canRedo."
aliases: [UndoManager, registerUndo, undoManager, beginUndoGrouping, endUndoGrouping, groupsByEvent, setActionName, redoMenuTitle, canUndo, canRedo, NSUndoManagerCheckpoint, undo stack, Undo All]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-undo pp.817-824, ux-undo pp.828-829]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# UndoManager

`UndoManager` is the API that every system undo and redo route on iOS uses, and nearly all you need to learn to support them [@ux-undo p.817]. Think of it as a stack: each action you register goes onto the undo stack, and an undo pops the step off and pushes it onto the redo stack [@ux-undo pp.817-818]. What to make undoable, and how to present it, is on [Undo and redo](undo-and-redo.md).

## When to use

- If the user changes data → register the inverse of the change as its undo, at the moment the change runs. Adding a food registers its removal; removing it registers adding it back. [@ux-undo pp.818-820]
- If the change happens in a stock text control (`TextField`, `TextEditor`, `UITextField`, `UITextView`) → nothing to do; undo is built in. [@ux-undo p.817]
- If one tap should undo a whole series of actions ("Undo All") → group them by hand. [@ux-undo pp.822-823]
- If you show undo and redo buttons → drive their enabled state from `canUndo` and `canRedo`. [@ux-undo pp.828-829]
- If you need to react when an undo, a redo or a group happens → observe the manager's notifications. [@ux-undo pp.821-822]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UndoManager` | class | The stack behind the shake, the swipe, keyboard shortcuts and the edit menu | [@ux-undo p.817] |
| `undoManager` | property of `UIViewController`, optional | Every view controller already has one | [@ux-undo p.820] |
| `registerUndo(withTarget:) { … }` | method | Registers a closure that undoes the action; the form the book prefers | [@ux-undo p.818] |
| `registerUndo(withTarget:selector:object:)` | method | The target-action form, a relic of Objective-C selectors | [@ux-undo p.818] |
| `setActionName(_:)` | method | Names the action, so the alert reads "Undo Add Pizza" | [@ux-undo pp.823-824] |
| `redoMenuTitle(forUndoActionName:)` | method | Changes the title the edit menu shows for an action | [@ux-undo p.824] |
| `undo()` | method | Performs an undo | [@ux-undo p.823] |
| `groupsByEvent` | property, `true` by default | The manager groups actions for you, which gives the standard undo and redo | [@ux-undo p.822] |
| `beginUndoGrouping()` | method | Opens a group of actions to undo together | [@ux-undo pp.821-822] |
| `endUndoGrouping()` | method | Closes the group | [@ux-undo pp.821-822] |
| `canUndo`, `canRedo` | properties | Whether anything is on the undo or the redo stack | [@ux-undo p.829] |
| `NSUndoManagerCheckpoint` | notification | Posted when a group opens or closes, or when the redo stack is queried | [@ux-undo p.821] |
| `NSUndoManagerDidOpenUndoGroup` | notification | A group opened with `beginUndoGrouping()` | [@ux-undo p.821] |
| `NSUndoManagerWillCloseUndoGroup`, `NSUndoManagerDidCloseUndoGroup` | notifications | Before and after a group closes with `endUndoGrouping()` | [@ux-undo p.821] |
| `NSUndoManagerWillUndoChange`, `NSUndoManagerDidUndoChange` | notifications | Before and after an undo | [@ux-undo p.821] |
| `NSUndoManagerWillRedoChange`, `NSUndoManagerDidRedoChange` | notifications | Before and after a redo | [@ux-undo p.821] |

## Example

### SwiftUI

The book keeps the manager on the data store. Adding and removing each register the other as their undo [@ux-undo pp.819-820] ([full listing](../raw/chapters/ux-undo.md#p819)):

```swift
// Adapted from [@ux-undo pp.819-820]
func add(food:Food) {
    undoManager.registerUndo(withTarget: self) { [weak self] target in
        self?.remove(food: food)
    }
    foods.append(food)
}

func remove(food:Food) {
    undoManager.registerUndo(withTarget: self) { [weak self] target in
        self?.add(food: food)
    }
    guard let foodIndex = foods.firstIndex(of: food) else {
        return
    }
    foods.remove(at: foodIndex)
}
```

For "Undo All", the view begins grouping when it appears. The button closes the group, turns event grouping back on, undoes everything in the group and opens a new one [@ux-undo pp.822-823] ([full listing](../raw/chapters/ux-undo.md#p823)):

```swift
// Adapted from [@ux-undo pp.822-823]
.task {
    beginGroupingUndoActions()
}

withAnimation {
    store.undoManager.endUndoGrouping()
    store.undoManager.groupsByEvent = true
    store.undoManager.undo()

    beginGroupingUndoActions()
}
```

A redo button that is enabled only while there is something to redo [@ux-undo p.829]:

```swift
.disabled(!store.undoManager.canRedo)
```

### UIKit

In UIKit the function lives in the view controller and uses its own `undoManager`; the first line names the action [@ux-undo pp.823-824] ([full listing](../raw/chapters/ux-undo.md#p823)):

```swift
// Adapted from [@ux-undo pp.823-824]
private func add(food:Food) {
    // Set a name for the action
    undoManager?.setActionName("Add \(food.name)")
    undoManager?.registerUndo(withTarget: self) { [weak self] target in
        self?.remove(food: food)
    }
    var snap = self.datasource.snapshot()
    snap.appendItems([food])
    self.datasource.apply(snap)
    updateBarItemState()
}
```

## Gotchas

- Balance every `beginUndoGrouping()` with an `endUndoGrouping()`, or the system throws an `NSInternalInconsistencyException`. [@ux-undo p.822]
- **Not in the book:** `beginGroupingUndoActions()` is the sample's own helper and its body is not printed, so you cannot see where, or whether, `groupsByEvent` is set to `false` before the sample sets it back to `true`. [@ux-undo pp.822-823]
- **Not in the book:** how the SwiftUI data store gets its `UndoManager`; the sample only uses the store's `undoManager`. [@ux-undo p.819]
- `undoManager` on a view controller is optional, hence `undoManager?` in the UIKit samples; the SwiftUI store sample calls its manager without `?`. [@ux-undo pp.819-820]
- `setActionName(_:)` names the action in the shake alert; the edit menu's titles have their own functions, such as `redoMenuTitle(forUndoActionName:)`, which the book calls as a statement. The UIKit sample calls `setActionName(_:)` before `registerUndo`. [@ux-undo pp.823-824]
- Bind buttons to the manager, not your data. What can be undone lives in the undo manager, not in your store. [@ux-undo p.829]
- The book's "tempting" sample, `.disabled(!store.foods.isEmpty)`, is not only discouraged; it also looks inverted. Its prose reasons that an empty list has nothing to undo, but the `!` disables the button while the list has foods. [@ux-undo pp.828-829]
- p.829 prints only the redo button's binding; the prose names `canUndo` for the undo button. [@ux-undo p.829]
- A notification's object is the undo manager that caused it. In Swift, write the name out in full: `Notification.Name.NSUndoManagerCheckpoint`. [@ux-undo pp.821-822]
- Most of the notifications carry no user info. The will-close notification may carry a key, printed as `NSUndoManagerWillCloseUndoGroupNotification`, with an `NSNumber` Boolean when the group is discardable. [@ux-undo p.821]
- The target-action sample passes `#selector(remove())` and `object: self`. The book prefers closures and uses only them from then on. Not compiled here. [@ux-undo p.818]

## Since the book

- **iOS 26:** `UndoManager` is `@MainActor`, and so is the handler closure of `registerUndo(withTarget:handler:)`. Its notifications have typed message counterparts (`UndoManager.CheckpointMessage`, `UndoManager.WillUndoChangeMessage` and the rest) that you observe with `NotificationCenter`'s `addObserver(of:for:using:)`; they interoperate with the `NSUndoManager…` notification names. A `setActionName(_:)` variant takes a `LocalizedStringResource`. ([Apple: UndoManager](https://developer.apple.com/documentation/foundation/undomanager), [Apple: CheckpointMessage](https://developer.apple.com/documentation/foundation/undomanager/checkpointmessage), [Apple: Foundation updates](https://developer.apple.com/documentation/updates/foundation), checked 2026-12-01)
- **iOS 17.4, iOS 18:** `undoCount` and `redoCount` give the size of each stack (iOS 17.4), and `setActionUserInfoValue(_:forKey:)` attaches user info to an action, such as a timestamp or an icon for the action name (iOS 18). ([Apple: undoCount](https://developer.apple.com/documentation/foundation/undomanager/undocount), [Apple: setActionUserInfoValue(_:forKey:)](https://developer.apple.com/documentation/foundation/undomanager/setactionuserinfovalue(_:forkey:)), [Apple: Foundation updates](https://developer.apple.com/documentation/updates/foundation), checked 2026-12-01)
- **Book gap:** SwiftUI passes views an undo manager in the environment, `undoManager`; it is optional and `nil` where the context does not support undo, in which case you skip registration. In UIKit, `undoManager` on a responder returns the nearest shared manager in the responder chain; each window has one by default. ([Apple: EnvironmentValues.undoManager](https://developer.apple.com/documentation/swiftui/environmentvalues/undomanager), [Apple: UIResponder.undoManager](https://developer.apple.com/documentation/uikit/uiresponder/undomanager), checked 2026-12-01)

## Related

- [Undo and redo](undo-and-redo.md): the system entry points, what to make undoable, the shake alert, and undo and redo buttons
- [PKCanvasView and PKToolPicker](pkcanvasview.md): the PencilKit canvas and the undo and redo buttons it needs in compact size classes
