---
type: source
id: ux-undo
title: "Undo and Redo"
book: ux
pages: [812, 831]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Undo and Redo

Raw text: [raw/chapters/ux-undo.md](../raw/chapters/ux-undo.md) · Digest: [meta/digests/ux-undo.json](../meta/digests/ux-undo.json)

## Summary

Undo and redo on iOS: the shake alert, the three-finger swipe, keyboard shortcuts, the edit menu and the built-in text controls all run through `UndoManager`, a stack where each registered action moves from the undo stack to the redo stack when performed. The chapter shows how to register undo actions with closures in SwiftUI and UIKit samples, observe the manager's notifications, group actions for an "Undo All", and name actions so system alerts and menus say what will happen. It adds guidance on what belongs on the stack, how to make the result of an undo visible, when to add undo and redo buttons and how to drive their enabled state from `canUndo` and `canRedo`, how to make the shake alert appear, and how to turn off the system editing gestures. It assumes working knowledge of SwiftUI and UIKit view controllers, the responder chain and `NotificationCenter`.

## Three Key Takeaways

1. Undo and redo support is mandatory in every version of the app that ships. [@ux-undo p.831]
2. Decide carefully what can be undone and redone, because users must be able to predict the result before they trigger it. [@ux-undo p.831]
3. The undo and redo APIs look dated, but implement them anyway, alongside Apple's newer technologies. [@ux-undo p.831]

## Section map

| Section | Page |
|---|---|
| [System Undo and Redo](../raw/chapters/ux-undo.md#p813) | 813 |
| › [The Shake](../raw/chapters/ux-undo.md#p813) | 813 |
| › [Three Finger Swipe](../raw/chapters/ux-undo.md#p815) | 815 |
| › [Keyboard](../raw/chapters/ux-undo.md#p816) | 816 |
| › [Edit Menu](../raw/chapters/ux-undo.md#p816) | 816 |
| › [Bonus: Text Controls](../raw/chapters/ux-undo.md#p817) | 817 |
| [Meet UndoManager](../raw/chapters/ux-undo.md#p817) | 817 |
| [Tips](../raw/chapters/ux-undo.md#p822) | 822 |
| › [Grouping Operations for “Undo All”](../raw/chapters/ux-undo.md#p822) | 822 |
| › [Making Undo and Redo Predictable and Understandable](../raw/chapters/ux-undo.md#p823) | 823 |
| › [Responding to the System Undo Redo Shake](../raw/chapters/ux-undo.md#p826) | 826 |
| › [How Do You Decide What To Undo and Redo?](../raw/chapters/ux-undo.md#p827) | 827 |
| › [Using Interface Adornments](../raw/chapters/ux-undo.md#p827) | 827 |
| › [Binding State to UndoManager](../raw/chapters/ux-undo.md#p828) | 828 |
| › [Disabling System Undo and Redo Gestures](../raw/chapters/ux-undo.md#p829) | 829 |
| [Three Key Takeaways](../raw/chapters/ux-undo.md#p831) | 831 |

## Notes

- The UIKit sample on p.820 carries a path comment that says "SwiftUI", and the printed file name on p.819 is misspelled (`UndoReoFig1ViewController.swift`). [@ux-undo pp.819-820]
- The "Undo All" sample calls a helper, `beginGroupingUndoActions()`, whose body is not shown; the prose only says grouping is begun. [@ux-undo pp.822-823]
- The redo keyboard shortcut is printed as `⌘+R`; recorded as printed. [@ux-undo p.816]
- The sample that disables a button when `store.foods` is non-empty is the discouraged approach; the recommended sample binds only to `canRedo`, although the text names `canUndo` and `canRedo`. [@ux-undo pp.828-829]
- The SF Symbols image shows only the six `arrow.uturn.backward` results for "undo", while the text says to search for both "Undo" and "Redo". [@ux-undo p.828]

## Derived pages

<!-- generated:derived -->
- [Undo and redo](../wiki/undo-and-redo.md) (updated) · topic · pp.812-817, pp.823-831
- [UndoManager](../wiki/undomanager.md) (updated) · api · pp.817-824, pp.828-829
<!-- /generated:derived -->
