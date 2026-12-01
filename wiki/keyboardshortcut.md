---
type: api
title: keyboardShortcut
summary: "Attach keyboardShortcut to a SwiftUI Button with a key and modifiers, or with a semantic key such as defaultAction."
aliases: [keyboardShortcut, KeyEquivalent, defaultAction, key equivalents, SwiftUI keyboard shortcut]
domains: [ux]
frameworks: [swiftui]
platforms: [ipad]
sources: [ux-keyboards pp.881-886]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# keyboardShortcut

The SwiftUI modifier for keyboard shortcuts. You attach it to a control that already performs an action, in practice a `Button`; it takes no closure of its own [@ux-keyboards pp.881-882]. UIKit uses [UIKeyCommand](uikeycommand.md) instead.

## When to use

- If a SwiftUI control already runs an action → add `.keyboardShortcut` to it. [@ux-keyboards pp.881-883]
- If the shortcut should be one key with no Command → pass `modifiers: []`. [@ux-keyboards p.883]
- If you want the platform's usual key for "the default thing" → use the semantic key `.defaultAction`. [@ux-keyboards p.885]
- If you need categories, dimming or a different overlay title → this page has no answer; see the first Not in the book bullet. [@ux-keyboards pp.881-885]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `.keyboardShortcut(_:modifiers:)` | view modifier | Binds a key to the button's action; with no `modifiers:` the shortcut gets Command | [@ux-keyboards p.882; @ux-keyboards p.883] |
| `.keyboardShortcut(.return)` | single-key form | Shows as Command-Return | [@ux-keyboards p.883] |
| `.keyboardShortcut(.defaultAction)` | semantic key | The system picks the key from the hardware and localization; Return for American localizations, with no Command | [@ux-keyboards p.885] |
| `KeyEquivalent` | type | The key; `public static let` constants listed in the next table | [@ux-keyboards pp.883-884] |

The `KeyEquivalent` constants the book lists [@ux-keyboards pp.883-884]:

| Group | Constants |
|---|---|
| Arrows | `upArrow`, `downArrow`, `leftArrow`, `rightArrow` |
| Editing | `delete`, `deleteForward`, `clear` |
| Navigation | `home`, `end`, `pageUp`, `pageDown`, `tab` |
| Other | `escape`, `space`, `return` |

## Example

A button that toggles the background with the space bar alone [@ux-keyboards p.882]; [full listing](../raw/chapters/ux-keyboards.md#p882).

```swift
// Adapted from [@ux-keyboards p.882]
@State private var showGreenBackground: Bool = false
@State private var bgColor: Color = Color(uiColor: .systemBackground)

ZStack {
    bgColor
    VStack {
        Text("Bring up keyboard shortcuts to change the background color.")
            .padding()
        Button("Toggle Background") {
            toggleBackgroundColor()
        }
        .keyboardShortcut(.space, modifiers: [])
    }
}
// …
```

The two variants change only the modifier [@ux-keyboards pp.883-885]:

```swift
.keyboardShortcut(.return)

.keyboardShortcut(.defaultAction)
```

The first is Command-Return; the second is Return on an American keyboard setup, which the overlay shows [@ux-keyboards p.883; @ux-keyboards p.885].

## Gotchas

- Without `modifiers:` SwiftUI pairs the key with Command. A bare space becomes Command-Space, which is already the system search shortcut. [@ux-keyboards p.883]
- The overlay title is the button's text. [@ux-keyboards p.883]
- The prose on p.883 calls the modifier `.keyboardModifier` where it means `.keyboardShortcut`. [@ux-keyboards p.883]
- The sample's `toggleBackgroundColor()`, which toggles `showGreenBackground` and sets `bgColor` with animation, is in the same listing, cut from the Example above. [@ux-keyboards p.882]
- **Not in the book:** pp.881-885 print no SwiftUI way to put a shortcut in a named overlay category, to dim it when unavailable, or to give it a title other than the button's text. [@ux-keyboards pp.881-885]
- **Not in the book:** the pages do not list the modifier values (such as which constants `modifiers:` accepts beyond the empty array). [@ux-keyboards pp.882-883]
- **Not in the book:** `.defaultAction` is reported only for American localizations; other localizations and keyboards are not shown. [@ux-keyboards p.885]

## Since the book

- **Book gap:** To file SwiftUI shortcuts under a named category, put the buttons in a `CommandMenu` inside the scene's `commands(content:)`; on iPadOS, commands that have a keyboard shortcut appear in the HUD people see while they hold Command, and the button's title is the command's name. Apple's pages say nothing about dimming an unavailable SwiftUI command there. ([Apple: commands(content:)](https://developer.apple.com/documentation/swiftui/scene/commands(content:)), [Apple: CommandMenu](https://developer.apple.com/documentation/swiftui/commandmenu), checked 2026-12-01)
- **Book gap:** `modifiers:` takes `EventModifiers` (`.command` by default, also `.shift`, `.option`, `.control` and others). `keyboardShortcut(_:modifiers:localization:)` (iOS 15) sets how the system adapts a shortcut to other keyboard layouts and to right-to-left layouts; the default is `automatic`. Apple documents `defaultAction` as Return with no modifiers and names no layout that maps it differently. ([Apple: keyboardShortcut(_:modifiers:)](https://developer.apple.com/documentation/swiftui/view/keyboardshortcut(_:modifiers:)), [Apple: keyboardShortcut(_:modifiers:localization:)](https://developer.apple.com/documentation/swiftui/view/keyboardshortcut(_:modifiers:localization:)), [Apple: defaultAction](https://developer.apple.com/documentation/swiftui/keyboardshortcut/defaultaction), [Apple: EventModifiers](https://developer.apple.com/documentation/swiftui/eventmodifiers), checked 2026-12-01)

## Related

- [Hardware keyboard support](hardware-keyboard-support.md): the rules and the UIKit-versus-SwiftUI table
- [UIKeyCommand and the menu builder](uikeycommand.md): the UIKit route, with categories and dimming
- [Polish an app for iPad](polish-for-ipad.md): the whole iPad pass, of which keyboard shortcuts are one step
