---
type: api
title: UIMenu and UIAction
summary: "The menu building blocks behind context menus and pull-down buttons: inline groups, element sizes and deferred items."
aliases: [UIMenu, UIAction, .displayInline, UIMenu.ElementSize, UIDeferredMenuElement, Divider, inline menu, menu element size, deferred menu]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-context-menus p.833, ux-context-menus pp.837-839, ux-context-menus pp.846-849, ux-context-menus pp.851-854]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIMenu and UIAction

`UIMenu` holds children, and each `UIAction` is one row; context menus and pull-down buttons are built from the same API [@ux-context-menus p.833; @ux-context-menus p.838]. This page covers the three things the book builds with them in UIKit: inline groups, element sizes and deferred items. What belongs in a menu is on [Context menus](context-menus.md).

## When to use

- If a UIKit menu needs dividers → nest a `UIMenu` with the `.displayInline` option per group. SwiftUI uses `Divider()`, shown on [Context menus](context-menus.md). [@ux-context-menus pp.847-848]
- If the actions are icon-friendly and few, such as cut, copy and paste → set a smaller element size; the book finds it good in pull-down buttons and for logically grouped actions. [@ux-context-menus p.851]
- If the menu content needs asynchronous work → add a `UIDeferredMenuElement`, but avoid it if you can: menus are about quickness. [@ux-context-menus pp.853-854]
- If a title is wanted at all → pass it as `UIMenu`'s `title`; the book says not to default to one. [@ux-context-menus p.849]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIMenu(title:children:)` | initializer | A menu of actions or nested menus; an empty title is the book's default | [@ux-context-menus p.838; @ux-context-menus p.848] |
| `UIMenu(title:options:children:)` | initializer | Same with options | [@ux-context-menus p.848] |
| `.displayInline` | `UIMenu` option | Shows the menu's children inline as a group, which acts as a divider | [@ux-context-menus p.848] |
| `UIMenu(title:preferredElementSize:children:)` | initializer | Sets how compactly the children show; iOS 16 | [@ux-context-menus pp.851-852] |
| `UIMenu.ElementSize` | enum | `small`, `medium`, `large` | [@ux-context-menus p.851] |
| `UIAction(title:image:handler:)` | initializer | One row with an optional image and a handler closure | [@ux-context-menus p.838; @ux-context-menus p.848] |
| `attributes: .destructive` | `UIAction` argument | Marks the action as destructive, as the book's Delete | [@ux-context-menus p.848] |
| `UIMenuElement` | class | The element type; its icon shows in small and medium sizes | [@ux-context-menus pp.851-852] |
| `UIDeferredMenuElement` | class | Takes a closure with a `completion` handler that you call with the menu | [@ux-context-menus p.853] |
| `Divider()` | SwiftUI view | Splits a `.contextMenu` into groups | [@ux-context-menus pp.847-848] |

| Element size | Shows | Cap | Page |
|---|---|---|---|
| `small` | Icon only, side by side. Needs images everyone understands | Four items | [@ux-context-menus p.851] |
| `medium` | Icon and title, side by side | Three items | [@ux-context-menus p.851] |
| `large` | A list of rows; the default | not shown | [@ux-context-menus p.851] |

## Example

The cited pages show no SwiftUI code for sizes or deferred items. The SwiftUI `Divider()` sample is on [Context menus](context-menus.md).

### UIKit

Each inline `UIMenu` is one group, and the destructive action stands alone. The book prints the full sample as the UIKit twin of its SwiftUI dividers [@ux-context-menus p.848] ([full listing](../raw/chapters/ux-context-menus.md#p848)):

```swift
let topActions = [
    UIAction(title: "Mark as Favorite", image: nil, handler: { (_) in
    })
]
let divider = UIMenu(title: "", options: .displayInline, children: topActions)
let middleActions = [
    UIAction(title: "Edit", image: nil, handler: { (_) in
    }),
    UIAction(title: "Duplicate", image: nil, handler: { (_) in
    })
]
let secondDivider = UIMenu(title: "", options: .displayInline, children: middleActions)
let bottomAction = UIAction(title: "Delete", attributes: .destructive) { (_) in
}
let items = [divider, secondDivider, bottomAction]
let menu = UIMenu(title: "", children: items)
return menu
```

The same menu can show at all three sizes; a `size` argument carries the choice [@ux-context-menus pp.851-852] ([full listing](../raw/chapters/ux-context-menus.md#p851)):

```swift
// Adapted from [@ux-context-menus pp.851-852]
let topActions = [
    UIAction(title: "Cut", image: UIImage(systemName: "scissors"), handler: { (_) in
    }),
    // …
]
let bottomActions: [UIMenuElement] = [
    UIAction(title: "Charge", image: UIImage(systemName: "bolt.fill"), handler: { (_) in
    }),
    // …
]
let items: [UIMenuElement] = topActions + bottomActions

return UIMenu(title: "",  preferredElementSize: size, children: items)
```

For asynchronous items, the completion handler receives an array with the menu to show; an activity indicator shows meanwhile [@ux-context-menus p.853]:

```swift
UIDeferredMenuElement({ completion in
    data.fetch { info in
        let items = info.map { UIAction(title: info.title) { action in } }
        completion([UIMenu(title: "", options: .displayInline, children: items)])
    }
})
```

## Gotchas

- The inline groups above print "Mark as Favorite"; the SwiftUI sample on [Context menus](context-menus.md) prints "Make as Favorite". [@ux-context-menus pp.847-848]
- Stay near three groups. More feels overwhelming, and a menu is meant for quick, high-impact actions. [@ux-context-menus pp.848-849]
- Icons carry `small`, so choose images that are universally understood. [@ux-context-menus p.851]
- In the book's figure, the `small` menu shows the four top actions as an icon strip, the `medium` menu shows Cut, Copy and Paste in a strip with Edit below it as a row, and `large` lists every action. [@ux-context-menus p.853]
- The deferred sample maps over `info` but reads `info.title` inside the closure, where the element is probably meant. It stays as printed and is not compiled here. [@ux-context-menus p.853]
- **Not in the book:** where `size` comes from; the sample uses it without declaring it. It is in the sample project `ContextMenusFig4ViewController.swift`. [@ux-context-menus pp.851-852]
- **Not in the book:** what `data.fetch` is, or how long the indicator can run before the menu should give up. [@ux-context-menus p.853]
- **Not in the book:** pull-down button code; the cited pages say sizes suit it but print only menu construction. [@ux-context-menus p.851]

## Since the book

- **iOS 17:** `UIMenu.ElementSize` gained `automatic`, which lets the system pick the size for the context, and the initializer's default `preferredElementSize` is now `automatic` instead of `large`; set `large` yourself where you want the full list. The caps still hold: four items in the top row for `small`, three for `medium`, and any further items as full-size rows. ([Apple: UIMenu.ElementSize.automatic](https://developer.apple.com/documentation/uikit/uimenu/elementsize/automatic), [Apple: init(title:subtitle:image:identifier:options:preferredElementSize:children:)](https://developer.apple.com/documentation/uikit/uimenu/init(title:subtitle:image:identifier:options:preferredelementsize:children:)), [Apple: preferredElementSize](https://developer.apple.com/documentation/uikit/uimenu/preferredelementsize), checked 2026-12-01)
- **iOS 27:** `preferredImageVisibility` on a `UIMenuElement` (`UIMenuElement.ImageVisibility`: `automatic`, `visible`, `hidden`) sets whether an item shows its image; `automatic` lets the platform and context decide. ([Apple: preferredImageVisibility](https://developer.apple.com/documentation/uikit/uimenuelement/preferredimagevisibility), [Apple: UIMenuElement.ImageVisibility](https://developer.apple.com/documentation/uikit/uimenuelement/imagevisibility), [Apple: automatic](https://developer.apple.com/documentation/uikit/uimenuelement/imagevisibility/automatic), checked 2026-12-01)

## Related

- [Context menus](context-menus.md): what to put in a menu, and the SwiftUI `Divider()` form
- [Pull-down buttons](pull-down-buttons.md): the same menus shown from a button
- [UIKeyCommand and the menu builder](uikeycommand.md): key commands in the menu bar, built with an inline `UIMenu`
- [Context menu previews](context-menu-previews.md): the configuration that returns the menu, and previews
- [Custom actions in the text edit menu](edit-menu-custom-actions.md): adding your own actions to the text edit menu
