---
type: topic
title: Undo and redo
summary: "Support the system entry points (shake, three-finger swipe, keyboard, edit menu), name each action, show what an undo changed, and consider undo and redo buttons."
aliases: [shake to undo, three-finger swipe undo, undo button, redo, canBecomeFirstResponder, editingInteractionConfiguration, undo alert]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-undo pp.812-817, ux-undo pp.823-831, design-feedback pp.515-517, tech-drag-and-drop pp.1139-1140]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Undo and redo

Every user changes their mind or makes a mistake at some point; undo and redo let them recover, and the safety net makes a new app less stressful to explore [@ux-undo pp.812-813]. iOS has had system undo and redo since iOS 3, and every entry point (the shake, the three-finger swipe, keyboard shortcuts, the edit menu, the text controls) runs through `UndoManager` [@ux-undo p.813; @ux-undo p.817]. This page covers what to support and how to present it; the API is on [UndoManager](undomanager.md).

## Rules

- Support undo and redo in every version you ship; the book calls it table stakes, not an option. The APIs show their age, but implement them anyway, next to Apple's newer technologies. [@ux-undo p.831]
- Register your undo actions with `UndoManager`. The system entry points then mostly come for free, keyboard shortcuts included, with nothing to add by hand. [@ux-undo p.813; @ux-undo p.816]
- If the screen edits text in `TextField`, `TextEditor`, `UITextField` or `UITextView` → undo is built in. Only text drawn deeper in the stack, on something like `CoreText`, needs your own work. [@ux-undo p.817]
- Make every operation of the screen's main task undoable: editing the photo, building the recipe, writing the post. One manager can mix adds, renames and edits. The book would rather you have undo and not need it than the reverse. [@ux-undo p.827]
- Before an undo or redo runs, check that its target still exists and that the change still makes sense; a sync service or another change may have touched it since. [@ux-undo p.827]
- Decide what is undoable so that people can predict the result of each undo and redo before they trigger it. [@ux-undo p.831]
- Name each action, so the alert and the edit menu say what will happen ("Undo Add Pizza" instead of "Undo"). The calls are on [UndoManager](undomanager.md#example). [@ux-undo pp.823-824]
- Point out what an undo or redo changed: highlight the row, scroll to the text, pop the photo. [@ux-undo p.825]
- For the shake alert, let the view controller become first responder: on a shake, the first object in the responder chain that can become first responder handles it. In SwiftUI, wrap the view in a view controller representable that overrides the same property. [@ux-undo p.826]
- Tell people undo exists after an action they may want to reverse. Few people outside the tech industry know the shake and the gestures. Options: a coaching overlay for the gestures, as in Procreate; an alert such as "You can shake to undo actions."; or buttons that stay on screen, as in the Apple Pencil tool picker. [@design-feedback pp.515-517]
- Consider undo and redo buttons, especially when the actions have high impact. Apple says to include them only when necessary, while photo editors show them front and center and PencilKit by default. The book's own case for them: many people don't know the gestures or the shake. [@ux-undo pp.827-828]
- If you add buttons → use the SF Symbols for undo and redo, nothing fancy, and put them in familiar spots, ideally a navigation bar or toolbar. [@ux-undo p.828]
- Enable the buttons from the undo manager's `canUndo` and `canRedo`, not from your data model; an enabled button that does nothing confuses people. Details on [UndoManager](undomanager.md#gotchas). [@ux-undo pp.828-829]
- Also give people a way back from deletion, however you build it: an archive, a list of recently deleted items, or a grace period before items are gone for good, as Photos does. The other kinds of reversible feedback are on [Feedback and reinforcement](feedback-and-reinforcement.md). [@design-feedback p.517]
- After a drag and drop → consider a banner such as "X moved to Y" with an undo button, because how to undo a drop is not obvious. Keep supporting system undo as well; see [Drag and drop](drag-and-drop.md). [@tech-drag-and-drop p.1139]
- Don't turn off the system's three-finger editing gestures unless the interaction demands it, as in a game or another unusual interaction. [@ux-undo pp.829-830]

## How it works

The system entry points, all driven by `UndoManager` [@ux-undo pp.813-817]:

| Entry point | What the user does | What iOS shows | Page |
|---|---|---|---|
| Shake | Shakes the iPhone; the oldest and best-known way | An alert, such as "Undo Typing" with Cancel and Undo; with something to redo, Undo, Redo Typing and Cancel | [@ux-undo pp.813-815] |
| Three-finger swipe | Swipes from the leading to the trailing edge to undo, the other way to redo | A small banner that names the action, such as "Redo" | [@ux-undo pp.815-816] |
| Keyboard | Presses `⌘+Z` to undo, `⌘+R` to redo (as printed; see Pitfalls) | not shown | [@ux-undo p.816] |
| Edit menu | Opens the edit menu | Undo and Redo items, by default | [@ux-undo p.816] |
| Text controls | Edits text in a stock text control | Undo and redo with no work on your part | [@ux-undo p.817] |

## Implementation

### SwiftUI

After a redo, the book briefly highlights the row the redo put back, then clears the highlight when the animation ends [@ux-undo pp.825-826] ([full listing](../raw/chapters/ux-undo.md#p825)):

```swift
// Adapted from [@ux-undo pp.825-826]
@State private var readdedFood: Food? = nil
List(store.foods) { food in
    Text(food.name)
        .listRowBackground(food == readdedFood ? Color.gray.opacity(0.25) : nil)
}

Button {
    withAnimation {
        store.undoManager.redo()
    }
    let animationDuration = 0.25
    withAnimation(.easeOut(duration: animationDuration)) {
        readdedFood = store.foods.last!
    }
    DispatchQueue.main.asyncAfter(deadline: .now() + animationDuration) {
        readdedFood = nil
    }
} label: { /* View code }
```

### UIKit

The view controller that should show the shake alert overrides `canBecomeFirstResponder` [@ux-undo p.826]:

```swift
override var canBecomeFirstResponder: Bool {
    true
}
```

To opt a responder out of the three-finger editing gestures, return `.none` [@ux-undo p.829]:

```swift
override var editingInteractionConfiguration: UIEditingInteractionConfiguration {
    return .none
}
```

## Pitfalls

- You cannot show the system undo alert yourself. Detecting the shake through a notification is not enough, though you could show an undo alert of your own. [@ux-undo p.826]
- **Not in the book:** the SwiftUI wrapper for the shake alert, a view controller representable that overrides `canBecomeFirstResponder`, is described but not printed. [@ux-undo p.826]
- Returning `.none` from `editingInteractionConfiguration` turns off all of the system's three-finger editing gestures, not only undo and redo, and opts users out of any that Apple adds later. [@ux-undo pp.829-830]
- The redo shortcut is printed as `⌘+R`. This page records it as printed; it was not checked on a device. [@ux-undo p.816]
- **Not in the book:** the name of a redo symbol. The text says to search the SF Symbols app for "Undo" and "Redo", but the figure shows only the six `arrow.uturn.backward` results for "undo". [@ux-undo p.828]
- The highlight sample ends in `label: { /* View code }`, the book's shorthand for the omitted button label; as printed, the comment is never closed. [@ux-undo pp.825-826]

## How to test

- Shake the device after an action: the alert should name it, such as "Undo Add Fries", and offer Undo. [@ux-undo p.824]
- Swipe with three fingers in both directions: a banner should name the undo or the redo. [@ux-undo pp.815-816]
- With a hardware keyboard attached, press the undo and redo shortcuts. [@ux-undo p.816]
- If you show buttons, empty the undo and the redo stack in turn: each button should be disabled while it has nothing to do. [@ux-undo pp.828-829]

## Since the book

- **iOS 27:** Apple's iPhone User Guide for iOS 27 describes the gesture differently from the table above: swipe left with three fingers, then tap the Undo button or Undo at the top of the screen; swipe right, then Redo, to redo. Test with the direction Apple documents. ([Apple Support: Select, edit, and move text on iPhone](https://support.apple.com/guide/iphone/select-edit-and-move-text-iph1a9cae52c/ios), checked 2026-12-01)
- **HIG, 2025-06:** The HIG's standard keyboard shortcuts list Command-Z for Undo and Shift-Command-Z for Redo; they have no Command-R for redo. ([Apple: Keyboards](https://developer.apple.com/design/human-interface-guidelines/keyboards), [Apple: Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo), checked 2026-12-01)
- **iOS 26:** Toolbars, including the top toolbar that iOS sometimes calls a navigation bar, take on a Liquid Glass appearance. The HIG still says to provide undo and redo buttons only when necessary, with the standard system symbols, in a toolbar. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo), checked 2026-12-01)
- **HIG, 2025-06:** The HIG's table of symbols for common actions gives `arrow.uturn.backward` for Undo and `arrow.uturn.forward` for Redo. ([Apple: Icons](https://developer.apple.com/design/human-interface-guidelines/icons), checked 2026-12-01)
- **Book gap:** People can turn Shake to Undo off; read the setting with `UIAccessibility.isShakeToUndoEnabled`, which strengthens the case for visible buttons. An app turns the shake alert off with `applicationSupportsShakeToEdit` on `UIApplication` (default `true`). ([Apple: isShakeToUndoEnabled](https://developer.apple.com/documentation/uikit/uiaccessibility/isshaketoundoenabled), [Apple: applicationSupportsShakeToEdit](https://developer.apple.com/documentation/uikit/uiapplication/applicationsupportsshaketoedit), checked 2026-12-01)
- **iOS 26:** App Intents adds `UndoableIntent`, which gives an intent an `UndoManager` so people can undo from the app's interface what the intent did. The API changes to `UndoManager` itself are on [UndoManager](undomanager.md#since-the-book). ([Apple: UndoableIntent](https://developer.apple.com/documentation/appintents/undoableintent), checked 2026-12-01)

## Related

- [UndoManager](undomanager.md): registering undo actions, grouping for Undo All, action names, `canUndo` and `canRedo`
- [Feedback and reinforcement](feedback-and-reinforcement.md): reversible feedback, one of the four kinds of feedback
- [Hardware keyboard support](hardware-keyboard-support.md): keyboard shortcuts beyond undo and redo
- [Drag and drop](drag-and-drop.md): the drop flows that the undo banner covers
- [Gesture design](gesture-design.md): gestures as shortcuts, never as the only way to an action
