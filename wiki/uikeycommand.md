---
type: api
title: UIKeyCommand and the menu builder
summary: "Put UIKeyCommand items into UIMenu objects in buildMenu so they show up, grouped, in the shortcut overlay. Override the standard edit actions for cut, copy and paste."
aliases: [UIKeyCommand, UIMenuBuilder, buildMenu, UIResponderStandardEditActions, pressesBegan, wantsPriorityOverSystemBehavior, discoverabilityTitle, canPerformAction, key commands, raw key presses]
domains: [ux]
frameworks: [uikit]
platforms: [ipad]
sources: [ux-keyboards pp.878-881, ux-keyboards pp.887-893]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIKeyCommand and the menu builder

`UIKeyCommand` is UIKit's keyboard shortcut. The book prefers to hand it to the menu builder, which files each shortcut under a menu in the Command-key overlay, over the older `keyCommands` override [@ux-keyboards pp.878-881]. Rules and conventions are on [Hardware keyboard support](hardware-keyboard-support.md); SwiftUI uses [keyboardShortcut](keyboardshortcut.md).

## When to use

- If you add shortcuts to a UIKit app → create `UIKeyCommand` items inside `UIMenu` objects and insert them in the app delegate's `buildMenu(with:)`. [@ux-keyboards p.880]
- If a standard edit command is all you need (cut, copy, paste, bold) → override the `UIResponderStandardEditActions` method; no `UIKeyCommand` required. [@ux-keyboards p.887]
- If you must react to single keys, such as arrow keys that nudge an element → override `pressesBegan` and `pressesEnded` on `UIResponder`. [@ux-keyboards p.889]
- If the stock menus do not fit → insert your own titled `UIMenu`. [@ux-keyboards p.891]
- If a shortcut has an existing `keyCommands` override → it still works but shows uncategorized; move to the menu builder. [@ux-keyboards pp.878-880]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIKeyCommand(title:action:input:)` | initializer | One shortcut; the book's samples bind `" "` (space) | [@ux-keyboards p.879; @ux-keyboards p.881] |
| `UIKeyCommand(title:action:input:discoverabilityTitle:)` | initializer | Same, with the title the overlay shows instead | [@ux-keyboards p.892] |
| `keyCommands` | property of a view controller | The older route: needs `canBecomeFirstResponder` and `becomeFirstResponder()`, shows uncategorized | [@ux-keyboards pp.878-880] |
| `buildMenu(with:)` | app delegate method | Where menus are added to the `UIMenuBuilder` | [@ux-keyboards p.880] |
| `builder.system == .main` | check | Guard so you modify the main menu only | [@ux-keyboards p.881] |
| `insertChild(_:atStartOfMenu:)` | method | Adds a menu inside a stock menu such as `.edit` | [@ux-keyboards p.881] |
| `insertSibling(_:afterMenu:)` | method | Adds a menu next to a stock one, such as `.view` | [@ux-keyboards p.891] |
| `insertChild(_:atEndOfMenu:)` | method | Adds more to a custom menu, by its `identifier` | [@ux-keyboards p.891] |
| `UIResponderStandardEditActions` | protocol | Any `UIView` or `UIViewController` can override these, since each is a `UIResponder`: ⌘X `cut(_:)`, ⌘C `copy(_:)`, ⌘V `paste(_:)`, ⌘A `selectAll(_:)`, ⌘B `toggleBoldface(_:)`, ⌘I `toggleItalics(_:)`, ⌘U `toggleUnderline(_:)`, ⌘+ `increaseSize(_:)`, ⌘- `decreaseSize(_:)` | [@ux-keyboards pp.887-888] |
| `pressesBegan`, `pressesEnded` | `UIResponder` methods | Raw key presses, read from `press.key?.keyCode` | [@ux-keyboards pp.889-890] |
| `wantsPriorityOverSystemBehavior` | `UIKeyCommand` property | Overrides system behavior for a key | [@ux-keyboards p.891] |
| `discoverabilityTitle` | `UIKeyCommand` property | The overlay title | [@ux-keyboards p.892] |
| `canPerformAction(_:withSender:)` | responder method | Returning `false` dims the shortcut in the overlay | [@ux-keyboards pp.892-893] |
| `validate(_:)` | responder method | Change `command.title` from app state | [@ux-keyboards p.893] |

## Example

A shortcut in the Edit menu. The view controller needs only the action method, because first responder status follows focus since iOS 15 [@ux-keyboards pp.880-881]; [full listing](../raw/chapters/ux-keyboards.md#p880).

```swift
// Adapted from [@ux-keyboards pp.880-881]
override func buildMenu(with builder: UIMenuBuilder) {
    super.buildMenu(with: builder)
    guard builder.system == .main else { return }
    let demoMenu = UIMenu(options: .displayInline, children: [
        UIKeyCommand(title: "Change Background",
                     action: #selector(KeyboardFig2ViewController.changeBackground),
                     input: " ")
    ])
    builder.insertChild(demoMenu, atStartOfMenu: .edit)
}
```

Raw key presses: handle the keys you want and pass the rest to `super`. `pressesEnded` has the same shape [@ux-keyboards pp.889-890]; [full listing](../raw/chapters/ux-keyboards.md#p889).

```swift
override func pressesBegan(_ presses: Set<UIPress>, with event: UIPressesEvent?) {
    for press in presses {
        guard let key = press.key else { continue }
        switch key.keyCode {
        case .keyboardUpArrow: textLabel.text = "Key Up"
        case .keyboardDownArrow: textLabel.text = "Key Down"
        default: super.pressesBegan(presses, with: event)
        }
    }
}
```

A custom category, then more items inside it [@ux-keyboards p.891]. The first line is printed with an unclosed string literal (see Gotchas).

```swift
let favoriteSamplesMenu = UIMenu(title:"Favorite Samples,
                           children: [/*Menu Items*/])
builder.insertSibling(favoriteSamplesMenu, afterMenu: .view)

let createNewSampleFolderMenu = UIMenu(/*Code with new menu */)
builder.insertChild(createNewSampleFolderMenu,
                    atEndOfMenu: favoriteSamplesMenu.identifier)
```

A title for the overlay, and a dimmed shortcut [@ux-keyboards pp.892-893]; [full listing](../raw/chapters/ux-keyboards.md#p892).

```swift
UIKeyCommand(title: "Change Background",
             action: #selector(KeyboardFig2ViewController.changeBackground),
             input: " ",
            discoverabilityTitle: "Toggle background")

override func canPerformAction(_ action: Selector, withSender sender: Any?) -> Bool {
    if action == #selector(changeBackground) { return false }
    return super.canPerformAction(action, withSender: sender)
}
```

The `cut(_:)` override is one method: `override func cut(_ sender: Any?)` that sets `textLabel.text = "Cut Text"` [@ux-keyboards p.889]. It also answers the editing gestures, not only the shortcut [@ux-keyboards p.889].

## Gotchas

- Actions from a menu need no `canBecomeFirstResponder` override and no `becomeFirstResponder()`; the `keyCommands` route needs both. [@ux-keyboards p.879; @ux-keyboards p.881]
- If an edit action does nothing → the control is probably not first responder, or another responder implements the action first. The responder chain decides. [@ux-keyboards p.889]
- Call `super` for every key you do not handle, so system behavior keeps working. [@ux-keyboards p.890]
- `wantsPriorityOverSystemBehavior` takes keys from the system. The author can't think of a good reason to use it. [@ux-keyboards p.891]
- Dim a shortcut instead of removing it: people learn that the action exists. [@ux-keyboards p.892]
- The prose says "Toggle Background" shows, while the code prints `"Toggle background"`. [@ux-keyboards p.892]
- The category sample prints `UIMenu(title:"Favorite Samples,` with no closing quote, so it does not compile as printed. [@ux-keyboards p.891]
- The `validate(_:)` sample reads `isShowingWhiteBackground`, which the earlier samples never define; they use `showGreenBackground`. [@ux-keyboards p.893; @ux-keyboards p.879]
- **Not in the book:** every sample binds the bare space bar, so the pages do not show how to add modifier flags such as Command. [@ux-keyboards pp.879-881]
- **Not in the book:** the listing of `KeyboardFig2ViewController`, whose `changeBackground` the menu route's selector names. p.881 says you only have to define the function to be called; the `keyCommands` sample declares its action as `@objc func changeBackground()`. [@ux-keyboards p.879; @ux-keyboards p.881]

## Since the book

- **iPadOS 26:** The menus you insert in `buildMenu(with:)` also make up the iPad menu bar, which people reveal by swiping down from the top edge or moving the pointer there. `UIMainMenuSystem` configures that main menu: `setBuildConfiguration(_:buildHandler:)` on its `shared` instance takes a `UIMainMenuSystem.Configuration`, which sets which standard elements (find, printing, sidebar, toolbar and others) appear, and a builder handler. Neither `buildMenu(with:)` nor `keyCommands` is deprecated. ([Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: UIMainMenuSystem](https://developer.apple.com/documentation/uikit/uimainmenusystem), [Apple: UIMainMenuSystem.Configuration](https://developer.apple.com/documentation/uikit/uimainmenusystem/configuration), [Apple: The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar), [Apple: buildMenu(with:)](https://developer.apple.com/documentation/uikit/uiresponder/buildmenu(with:)), [Apple: keyCommands](https://developer.apple.com/documentation/uikit/uiresponder/keycommands), checked 2026-12-01)
- **Book gap:** To bind Command or another modifier, pass `modifierFlags:` with `UIKeyModifierFlags` values such as `.command`, `.shift`, `.alternate` (Option) and `.control`; Apple's menu sample binds Command-O with `input: "o"` and `modifierFlags: .command`. ([Apple: UIKeyCommand.modifierFlags](https://developer.apple.com/documentation/uikit/uikeycommand/modifierflags), [Apple: UIKeyModifierFlags](https://developer.apple.com/documentation/uikit/uikeymodifierflags), [Apple: Adding menus and shortcuts to the menu bar and user interface](https://developer.apple.com/documentation/uikit/adding-menus-and-shortcuts-to-the-menu-bar-and-user-interface), checked 2026-12-01)
- **Book gap:** Since iOS 15 the system offers hardware key presses to text input and the focus system first, and only then to key commands; `wantsPriorityOverSystemBehavior` reverses that order. A key that a text field or the focus system handles never reaches your command. ([Apple: wantsPriorityOverSystemBehavior](https://developer.apple.com/documentation/uikit/uikeycommand/wantspriorityoversystembehavior), checked 2026-12-01)

## Related

- [Hardware keyboard support](hardware-keyboard-support.md): when and why, the overlay, key conventions
- [keyboardShortcut](keyboardshortcut.md): the SwiftUI side
- [UIMenu and UIAction](uimenu.md): the menu type the shortcuts live in
- [Custom actions in the text edit menu](edit-menu-custom-actions.md): adding your own actions to the edit menu
- [Polish an app for iPad](polish-for-ipad.md): the whole iPad pass, of which keyboard shortcuts are one step
