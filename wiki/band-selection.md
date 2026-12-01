---
type: api
title: Band selection
summary: "Dragging a rectangle to select many items is free in collection views that are not lists and support the bulk selection gesture. For a custom view, add UIBandSelectionInteraction."
aliases: [UIBandSelectionInteraction, shouldBeginMultipleSelectionInteractionAt, multi band selection, drag to select, rubber band selection]
domains: [ux]
frameworks: [uikit]
platforms: [ipad]
sources: [ux-pointer pp.908-909]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Band selection

With a pointer, people drag a rectangle over items to select several at once, as on macOS. It arrived in iOS 15 and grew in iOS 16 [@ux-pointer p.908]. Rules and context: [Pointer support](pointer-support.md).

## When to use

- If the view is a collection view that does not use a list configuration → implement the bulk selection delegate method; band selection then works with no more code. [@ux-pointer p.908]
- If the view is a custom grid → add a `UIBandSelectionInteraction` yourself. [@ux-pointer p.909]
- If the screen is SwiftUI → the book does not know of a way; as far as the author knows it is not available. [@ux-pointer p.909]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `collectionView(_:shouldBeginMultipleSelectionInteractionAt:)` | `UICollectionViewDelegate` method | Returning `true` turns on the two-finger bulk selection, and with it band selection | [@ux-pointer pp.908-909] |
| `UIBandSelectionInteraction { … }` | initializer with a closure | A custom interaction; the closure receives the interaction | [@ux-pointer p.909] |
| `interaction.state` | property | `.began`, `.selecting`, `.ended` | [@ux-pointer p.909] |
| `addInteraction(_:)` | view method | Attaches it, as with a pointer effect | [@ux-pointer p.909] |

## Example

The free route: a collection view that is not a list says yes to bulk selection [@ux-pointer pp.908-909]; [full listing](../raw/chapters/ux-pointer.md#p908).

```swift
func collectionView(_ collectionView: UICollectionView, shouldBeginMultipleSelectionInteractionAt indexPath: IndexPath) -> Bool {
    return true
}
```

A custom grid adopts the interaction itself [@ux-pointer p.909]:

```swift
// Create a UIBandSelectionInteraction object.
let bandInteraction = UIBandSelectionInteraction { [weak self] interaction in
    switch interaction.state {
    case .began:
        // Change any state you might need to reflect the
        // Bulk selections
    case .selecting:
        // Handle selections, query modifier flags
    case .ended:
        // It's over, so commit the selections
    }
}

// Add the interaction as we did with pointer effect
myCustomGridView.addInteraction(bandInteraction)
```

## Gotchas

- The text points to `CursorFig4ViewController.swift`, but the listing is headed `CursorFig5ViewController.swift`. [@ux-pointer p.908]
- The closure's case bodies are comments only, so the sample does not compile as printed (`switch` cases need a statement) and `[weak self]` captures nothing. Not compiled here. [@ux-pointer p.909]
- **Not in the book:** how selection is applied to items in the custom case, and how to read the modifier flags the `.selecting` comment mentions. [@ux-pointer p.909]
- **Not in the book:** what "the bulk selection gesture" requires beyond this delegate method; the sample calls it the two-finger gesture. [@ux-pointer pp.908-909]

## Since the book

- **Book gap:** In a custom view, read `selectionRect` in the handler to find the items under the band, and `initialModifierFlags` for keys held when the drag began; Apple's sample extends the selection when Shift is held and replaces it otherwise. `shouldBeginHandler` decides whether a band may start at a point. ([Apple: UIBandSelectionInteraction](https://developer.apple.com/documentation/uikit/uibandselectioninteraction), checked 2026-12-01)
- **Book gap:** The bulk selection gesture is a two-finger pan; returning `true` from `collectionView(_:shouldBeginMultipleSelectionInteractionAt:)` allows it. Collection views that scroll both horizontally and vertically never recognize it, and without the method the system falls back to `allowsMultipleSelectionDuringEditing`. ([Apple: collectionView(_:shouldBeginMultipleSelectionInteractionAt:)](https://developer.apple.com/documentation/uikit/uicollectionviewdelegate/collectionview(_:shouldbeginmultipleselectioninteractionat:)), checked 2026-12-01)

## Related

- [Pointer support](pointer-support.md): when to support it, and the other pointer rules
- [UIPointerInteraction](uipointerinteraction.md): pointer effects and shapes, added the same way with `addInteraction(_:)`
