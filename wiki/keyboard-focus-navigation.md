---
type: topic
title: Keyboard focus and selection
summary: "Let selection follow focus in lists and move the open action to the primary-action callback. Tune or replace the focus halo where a control needs it."
aliases: [selectionFollowsFocus, performPrimaryActionForRowAt, focusEffect, didUpdateFocus, UIFocusDebugger.checkFocusability, focus halo, focus ring, debugging focus]
domains: [ux]
frameworks: [uikit]
platforms: [ipad]
sources: [ux-keyboards pp.886-887, ux-keyboards pp.893-897]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Keyboard focus and selection

With a hardware keyboard, people expect the up and down arrows to move through the app, and in table and collection views that runs through the focus system [@ux-keyboards p.886]. The book's closing point is that focus is tied to navigation, so a good keyboard experience depends on understanding it [@ux-keyboards p.897]. This is keyboard focus; the element VoiceOver or another assistive technology rests on is [Accessibility focus](accessibility-focus.md), set from SwiftUI with [AccessibilityFocusState](accessibilityfocusstate.md).

## Rules

- If a table or collection view should follow the arrow keys → set `allowsFocus` and `selectionFollowsFocus` to `true`. [@ux-keyboards p.886]
- If selection follows focus → move the code that opens an item out of `tableView(_:didSelectRowAt:)` and into `tableView(_:performPrimaryActionForRowAt:)`. Left in `didSelectRowAt`, it opens the first row as soon as the keyboard reaches it. [@ux-keyboards pp.886-887]
- Put the open logic in the primary-action callback once: it runs on a tap, and when the user presses the enter key on a row they selected with the keyboard. [@ux-keyboards p.887]
- If only some items should select as focus moves → return a `Bool` per index path from `collectionView(_:selectionFollowsFocusForItemAt:)`. [@ux-keyboards p.887]
- Know the default focus look before you change it: most views show a `UIFocusHaloEffect`, while table and collection view items use a highlighted effect. [@ux-keyboards p.893]
- If the halo should hug a view's shape (a 20-point corner radius) → assign a `UIFocusHaloEffect(roundedRect:cornerRadius:curve:)` to the view's `focusEffect`. [@ux-keyboards p.893]
- If a view needs a focus style of its own → set its `focusEffect` to `nil`, implement `didUpdateFocus` and restyle the view when `context.nextFocusedItem == self`. Views already adopt `UIFocusEnvironment`, so implementing the method is enough. [@ux-keyboards pp.893-894]
- If you can't tell what has focus, or why a view won't take it → ask `UIFocusDebugger` in LLDB, or turn on the focus overlay (see How to test). [@ux-keyboards pp.894-895]

## How it works

Normally a selected cell means "do something": tap a row, open a screen. With selection following focus that flips, because moving focus with the keyboard now selects rows [@ux-keyboards p.886]. The primary action takes over the job that selection used to do [@ux-keyboards pp.886-887]:

| Callback | When it runs, with selection following focus | Put here | Page |
|---|---|---|---|
| `tableView(_:didSelectRowAt:)` | As keyboard focus reaches a row | Nothing that navigates | [@ux-keyboards p.886] |
| `tableView(_:performPrimaryActionForRowAt:)` | On a tap, or the enter key on a selected row | The code that opens the item | [@ux-keyboards p.887] |

The focus looks the book names [@ux-keyboards pp.893-894]:

| Look | Default for | To change it |
|---|---|---|
| Halo (`UIFocusHaloEffect`) | Most views | Assign a new `UIFocusHaloEffect` to `focusEffect` |
| Highlighted effect | Table and collection view items | not shown |
| Your own style | Not a default | `focusEffect = nil`, then restyle in `didUpdateFocus` |

## Implementation

The chapter prints no SwiftUI code for keyboard focus.

### UIKit

Opt a table view in, as the book's `GlossaryViewController` does [@ux-keyboards p.886]:

```swift
tableView.allowsFocus = true
tableView.selectionFollowsFocus = true
```

Then open the chapter from the primary action [@ux-keyboards p.887] ([full listing](../raw/chapters/ux-keyboards.md#p887)):

```swift
// Adapted from [@ux-keyboards p.887]
func tableView(_ tableView: UITableView, performPrimaryActionForRowAt indexPath: IndexPath) {
    guard let chapter = datasource.itemIdentifier(for: indexPath) else {
        // …
        return
    }

    // Present it
    pushBookChapter(chapter: chapter, with: interfaceChoice)
}
```

Per-item control in a collection view; `someCondition` is the book's placeholder [@ux-keyboards p.887]:

```swift
func collectionView(_ collectionView: UICollectionView, selectionFollowsFocusForItemAt indexPath: IndexPath) -> Bool {
    return someCondition ? true : false
}
```

A halo that matches a view with a 20-point corner radius [@ux-keyboards p.893]:

```swift
myView.focusEffect = UIFocusHaloEffect(roundedRect: myView.bounds, cornerRadius: 20, curve: .continuous)
```

A custom focus style in two steps: drop the effect, then react to focus updates [@ux-keyboards p.894]:

```swift
init(frame: CGRect) {
   super.init(frame: frame)
   // 1
   self.focusEffect = nil
}

func didUpdateFocus(in context: UIFocusUpdateContext, withAnimationCoordinator coordinator: UIFocusAnimationCoordinator) {

    // 2
    if context.nextFocusedItem == self {
        // Here, it's focused - so customize the view however you see fit to convey focus
    }
}
```

## Pitfalls

- Selection following focus breaks the habit of opening items in `didSelectRowAt`: the first row the keyboard lands on opens at once. [@ux-keyboards p.886]
- The focus callback's second label does not match between prose and code on p.894: the prose writes `with coordinator:`, the sample `withAnimationCoordinator:`. The book does not say which one the SDK expects; nobody has compiled it here. [@ux-keyboards p.894]
- **Not in the book:** the custom-focus sample is a fragment: p.894 prints no view class around `init(frame:)` and the focus callback, and no code for the focused or unfocused look. [@ux-keyboards p.894]
- **Not in the book:** pp.886-887 print the primary-action callback for table views only; the collection view counterpart is not shown. [@ux-keyboards pp.886-887]

## How to test

- At a breakpoint, run `po UIFocusDebugger.checkFocusability(for:)` in LLDB: it says whether the item can take focus at all, and why or why not. [@ux-keyboards pp.894-895]
- Run `po UIFocusDebugger.checkFocusGroupTree(for:)` to list the item's focus groups, which shows why another part of the screen takes focus first. [@ux-keyboards p.895]
- Add the focus debugger launch argument to the scheme, then hold Option for an overlay of the tab order, or Option and Control for all focus groups. The book spells the argument two ways; see [Launch arguments](launch-arguments.md#usage). [@ux-keyboards p.895]
- Arrow through a list with a keyboard: the selection should move without opening anything until you press the enter key. [@ux-keyboards pp.886-887]

## Since the book

- **Book gap:** The collection view counterpart of the primary-action callback is `collectionView(_:performPrimaryActionForItemAt:)` (iOS 16). Apple gives the same split as the book: `didSelectItemAt` updates the screen's state, the primary action navigates. ([Apple: collectionView(_:performPrimaryActionForItemAt:)](https://developer.apple.com/documentation/uikit/uicollectionviewdelegate/collectionview(_:performprimaryactionforitemat:)), checked 2026-12-01)
- **Book gap:** Apple's documentation declares the focus callback as `didUpdateFocus(in:with:)`, with the parameters `context` and `coordinator`: the prose's label, not the sample's `withAnimationCoordinator:`. ([Apple: didUpdateFocus(in:with:)](https://developer.apple.com/documentation/uikit/uifocusenvironment/didupdatefocus(in:with:)), checked 2026-12-01)
- **Book gap:** `UIFocusDebugger` as Apple documents it offers `status()`, `checkFocusability(for:)`, `focusGroups(for:)`, `preferredFocusEnvironments(for:)` and `simulateFocusUpdateRequest(from:)`; it lists no `checkFocusGroupTree(for:)`, so use `focusGroups(for:)` to see an item's focus groups. Apple's focus debugging article also documents the launch argument `-UIFocusLoggingEnabled YES`, which logs every focus update to the console. ([Apple: UIFocusDebugger](https://developer.apple.com/documentation/uikit/uifocusdebugger), [Apple: Debugging focus issues in your app](https://developer.apple.com/documentation/uikit/debugging-focus-issues-in-your-app), checked 2026-12-01)

## Related

- [Hardware keyboard support](hardware-keyboard-support.md): shortcuts, the Command overlay and the key conventions this page builds on
- [Launch arguments](launch-arguments.md): the focus debugger argument, both spellings, and how to add it to a scheme
- [Accessibility focus](accessibility-focus.md): the focus of VoiceOver and other assistive technologies, a separate system
- [AccessibilityFocusState](accessibilityfocusstate.md): reading and moving accessibility focus in SwiftUI
- Playbooks and checklists that use this page: [iPad readiness checklist](ipad-readiness-checklist.md), [Polish an app for iPad](polish-for-ipad.md)
