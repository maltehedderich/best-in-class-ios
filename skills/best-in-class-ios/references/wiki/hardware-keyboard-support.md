---
type: topic
title: Hardware keyboard support
summary: "Two goals: shortcuts people can discover in the Command-key overlay, grouped and titled, and navigation that follows the focus system and the usual key conventions."
aliases: [keyboard shortcuts, hardware keyboard, external keyboard, discoverability overlay, hold Command, hotkeys, keyboard navigation]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [ipad]
sources: [ux-keyboards pp.877-885, ux-keyboards pp.890-893]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Hardware keyboard support

Apple made the hardware keyboard a first-class input on iPadOS around iOS 13.4, and stock APIs give a good baseline for free [@ux-keyboards p.877]. The book names two goals beyond that baseline: strong keyboard shortcuts, and navigation that works with the focus system [@ux-keyboards p.878]. People with a keyboard attached are often power users who move through the app with keys alone and lean on shortcuts [@ux-keyboards p.878]. The pointer is a separate topic: [Pointer support](pointer-support.md).

## Rules

- Add keyboard shortcuts; the book counts them among the things every app should have. People find them mainly in the overlay that appears while they hold Command. [@ux-keyboards pp.879-881]
- In UIKit, build shortcuts as `UIKeyCommand` items inside `UIMenu` objects that the app delegate inserts in `buildMenu(with:)`. Don't start with the older `keyCommands` override on a view controller; move away from it if you use it. Details: [UIKeyCommand and the menu builder](uikeycommand.md). [@ux-keyboards pp.878-881]
- If the shortcuts come from the menu builder → skip `canBecomeFirstResponder` and `becomeFirstResponder()`. Since iOS 15 the focused item is also first responder, so the view controller only needs the action method. [@ux-keyboards p.881]
- In SwiftUI, attach `.keyboardShortcut` to a control that already performs an action, in practice a `Button`; the modifier takes no closure of its own. Details: [keyboardShortcut](keyboardshortcut.md). [@ux-keyboards pp.881-883]
- If a SwiftUI shortcut should be a key on its own → pass `modifiers: []`. Without the argument SwiftUI adds Command, and Command-Space is already the system's search shortcut. [@ux-keyboards p.883]
- Put every shortcut in a category; a long uncategorized list is what the menu builder avoids. If the stock menus (`.edit`, `.view`, `.file` and so on) don't fit → insert your own titled `UIMenu` next to them. [@ux-keyboards p.880; @ux-keyboards p.891]
- Write the title people read in the overlay. In UIKit, `discoverabilityTitle` replaces the command's title there; in SwiftUI the overlay shows the button's text. [@ux-keyboards p.883; @ux-keyboards p.892]
- If an action is unavailable in the current state → dim its shortcut instead of removing it, by returning `false` from `canPerformAction(_:withSender:)`; people still learn that it exists. To retitle a command from app state, override `validate(_:)`. [@ux-keyboards pp.892-893]
- If you handle key presses yourself → keep the platform conventions in the table below, and pass every key you don't handle on to `super` so system behavior keeps working. [@ux-keyboards p.890]
- If you think you need `wantsPriorityOverSystemBehavior` on a `UIKeyCommand` to take a key from the system → the author can't think of a great reason to, and would try to offer the feature another way. [@ux-keyboards p.891]
- Make elements focusable: focus is what lets them take part in keyboard shortcuts and keyboard navigation. List and focus specifics: [Keyboard focus and selection](keyboard-focus-navigation.md). [@ux-keyboards p.885]

## How it works

The overlay (the book's "discoverability interface") opens while the user holds Command with a keyboard connected. It lists what the app can do, grouped by menu, and lets the user run a shortcut from it; in Photos it shows File, Edit and View tabs [@ux-keyboards pp.879-880].

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Define a shortcut | `UIKeyCommand(title:action:input:)` in a `UIMenu`, inserted in `buildMenu(with:)` | `.keyboardShortcut` on a `Button`, such as `.keyboardShortcut(.space, modifiers: [])` | [@ux-keyboards pp.880-883] |
| Modifier keys | not shown | Command unless `modifiers:` says otherwise | [@ux-keyboards p.883] |
| Semantic key | not shown | `.defaultAction`, resolved from keyboard and localization (Return in US English) | [@ux-keyboards p.885] |
| Title in the overlay | `title`, or `discoverabilityTitle` | the button's text | [@ux-keyboards p.883; @ux-keyboards p.892] |
| Category in the overlay | the stock menu you insert into, or your own `UIMenu` | not shown | [@ux-keyboards p.881; @ux-keyboards p.891] |
| Dimmed when unavailable | `canPerformAction(_:withSender:)` returns `false` | not shown | [@ux-keyboards pp.892-893] |
| Legacy route | `keyCommands` on a view controller that is first responder; shortcuts show uncategorized | not shown | [@ux-keyboards pp.878-879] |

The key conventions to keep when you handle presses [@ux-keyboards p.890]:

| Key | Expected behavior |
|---|---|
| Tab | Moves between groups of the interface |
| Arrow keys | Move within the focused area |
| Return or Space | Selects |

Sidebars, text fields and text views follow these conventions without extra code [@ux-keyboards p.890]. Focus usually moves through a screen as people expect when they press Tab, because UIKit and SwiftUI do most of the work [@ux-keyboards p.885].

## Pitfalls

- The `keyCommands` route still works, so nothing fails at runtime. The cost shows in the overlay: one long uncategorized list, which is the main place people find shortcuts. [@ux-keyboards pp.879-880]
- `.keyboardShortcut(.return)` maps to Command-Return, not Return alone. For Return without Command the book uses `.defaultAction`, which it reports as Return for US English. [@ux-keyboards p.883; @ux-keyboards p.885]
- A UIKit shortcut on the legacy route needs two extra steps before it works: report that the controller can become first responder, then make it first responder. [@ux-keyboards pp.878-879]
- **Not in the book:** a SwiftUI way to group, dim or retitle shortcuts in the overlay; see [keyboardShortcut](keyboardshortcut.md#gotchas). [@ux-keyboards pp.881-885]
- **Not in the book:** the UIKit samples bind the bare space bar (`input: " "`) and pass no modifier flags, so the pages do not show how to bind Command plus a key. [@ux-keyboards pp.880-881]

## How to test

- Connect a hardware keyboard and hold Command: every shortcut should appear, under a category, with the title you chose. Shortcuts that are unavailable right now should be dimmed, not missing. [@ux-keyboards pp.879-880; @ux-keyboards pp.892-893]
- Press each shortcut and check that it runs; the book's sample toggles the background with the space bar. [@ux-keyboards p.881]
- Press Tab, the arrow keys, Return and Space through each screen and compare with the conventions table. [@ux-keyboards p.885; @ux-keyboards p.890]

When focus lands in the wrong place, the focus debugger on [Keyboard focus and selection](keyboard-focus-navigation.md) shows why.

## Since the book

- **iPadOS 26:** iPad apps get a menu bar, revealed by swiping down from the top edge or moving the pointer there. It holds the main menu you build in `buildMenu(with:)` (configure its standard menus with `UIMainMenuSystem`) and is another place people discover shortcuts. The HIG asks for the Mac's menu order, for unavailable items to be disabled rather than hidden, and for every function to stay reachable in the app's own UI, because the menu bar is hidden until revealed. ([Apple: The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: UIMenuBuilder](https://developer.apple.com/documentation/uikit/uimenubuilder), checked 2026-12-01)
- **Book gap:** The HIG narrows the rule to make elements focusable: on iPad, support focus for content elements such as list items, text fields and search fields, not for controls such as buttons, segmented controls, sliders and switches; people reach those with Full Keyboard Access. ([Apple: Keyboards](https://developer.apple.com/design/human-interface-guidelines/keyboards), [Apple: Focus and selection](https://developer.apple.com/design/human-interface-guidelines/focus-and-selection), checked 2026-12-01)
- **Book gap:** For custom shortcuts the HIG prefers Command as the main modifier, Shift as a secondary one and Option sparingly, and says to avoid Control and to leave standard shortcuts (Command-Space, Command-Z and the rest) with their usual actions. ([Apple: Keyboards](https://developer.apple.com/design/human-interface-guidelines/keyboards), checked 2026-12-01)
- **Book gap:** SwiftUI's counterpart to `pressesBegan` is `onKeyPress(_:action:)` (iOS 17) on a view that has focus; the action returns whether it handled the key. ([Apple: onKeyPress(_:action:)](https://developer.apple.com/documentation/swiftui/view/onkeypress(_:action:)), checked 2026-12-01)

## Related

- [UIKeyCommand and the menu builder](uikeycommand.md): the UIKit code, standard edit actions, raw key presses and custom categories
- [keyboardShortcut](keyboardshortcut.md): the SwiftUI modifier, its key constants and semantic keys
- [Keyboard focus and selection](keyboard-focus-navigation.md): arrow-key navigation in lists, the focus halo and focus debugging
- [Pointer support](pointer-support.md): the other half of iPad input with a Magic Keyboard or trackpad
- [Polish an app for iPad](polish-for-ipad.md): where keyboard support fits in the iPad routine
- [What the book covers and what it leaves out](book-scope.md): what the book covers and the frameworks it leaves out
- [Undo and redo](undo-and-redo.md): the system's undo entry points, action names and undo history
- Checklists that use this page: [iPad readiness checklist](ipad-readiness-checklist.md)
