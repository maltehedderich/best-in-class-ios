---
type: topic
title: Context menus
summary: "Put a few high-value actions in a context menu, as shortcuts to actions people can also reach elsewhere. Offer it wherever the item appears, with one submenu level and about three groups."
aliases: [".contextMenu", long press menu, Haptic Touch menu, right-click menu, menu contents, submenus, menu titles]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-context-menus pp.831-836, ux-context-menus pp.840-841, ux-context-menus pp.843-850]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Context menus

A context menu offers more actions for an element. People touch and hold the element (Apple's "Haptic Touch", since the iPhone XR), or right-click it on an iPad with a mouse attached [@ux-context-menus pp.831-832]. The menu inherits part of 3D Touch's peek and pop: it can also preview the destination the element leads to [@ux-context-menus p.831; @ux-context-menus p.836]. [Pull-down buttons](pull-down-buttons.md) show the same kind of menu from a button; the two share an API but serve different purposes [@ux-context-menus pp.832-833].

## Rules

- If an item holds data that can be changed, edited or otherwise acted on → give it a context menu, on every screen where it appears. A rich menu on one list and none on the same items one screen later frustrates people. [@ux-context-menus pp.840-841]
- If the item has nothing to act on, such as rows of version information → leave the menu out; nobody expects one. [@ux-context-menus pp.840-841]
- Fill the menu with a few high-value, mission-critical actions, not a list of everything possible. The book's warning image is a kitchen junk drawer. [@ux-context-menus pp.843-844]
- Don't default to actions that live only in the menu: menu items should be shortcuts to actions people can also reach by other means, so try not to hide things away in a menu. In Mail, the toolbar has most of a message's menu actions too. [@ux-context-menus pp.844-845]
- Nest at most one submenu. Needing a second level means the menu carries too much, and its actions probably no longer belong to the item. [@ux-context-menus pp.845-846]
- Sort the actions into buckets of similar patterns, divide the menu along them, and stay at about three sections. A divider gives the menu a visual hierarchy that people can scan quickly, since each new group signals a switch of context. [@ux-context-menus pp.846-849]
- Give the destructive action its own section and mark it as destructive, as the book's Delete is. [@ux-context-menus pp.847-848]
- Leave the menu title empty by default; the element the menu came from supplies the context. [@ux-context-menus p.849]
- If the menu acts on several selected items, or is a submenu whose parent row it now covers → a title can help, such as Mail's "3 messages selected". [@ux-context-menus p.849]
- If people create data in the app → offer "Add New …" from a long press or right-click on blank space, as Files does with New Folder; especially on iPad. [@ux-context-menus pp.849-850]
- If the item leads somewhere → let the menu preview the destination; the API is on [Context menu previews](context-menu-previews.md). [@ux-context-menus p.836]
- If the lifted preview looks wrong, such as a square around a cell with rounded corners → clip it with a targeted preview, on [Context menu previews](context-menu-previews.md). [@ux-context-menus p.850]
- Consider a one-time alert along the lines of "Tap and hold on any (item/note/tag/etc) to (copy/paste/etc) and more." Skip it if your audience already knows menus, as with a developer tool. Once is probably enough, as long as menus work the same everywhere. [@ux-context-menus p.841]

## How it works

The book separates the two kinds of menu by what they act on and where they come from [@ux-context-menus pp.832-834; @ux-context-menus p.836]:

| | Context menu | Pull-down button | Page |
|---|---|---|---|
| Shown from | The element it acts on, by touch and hold or right-click | A button, often the three-dot more button | [@ux-context-menus pp.832-835] |
| Acts on | That element, like a right-click | The button's own element, or the whole screen | [@ux-context-menus pp.833-834] |
| Previews a destination | Yes | No: previews are specific to context menus | [@ux-context-menus pp.833-836] |
| API | The same menu API | The same menu API | [@ux-context-menus p.833] |

- Before menus, a row's extra actions lived in leading and trailing swipe actions. Swipe actions still work, but their actions nearly always appear in a context menu too, which the book reads as the direction iOS is heading. [@ux-context-menus pp.835-836]
- The food list in the book's samples sorts its actions into three patterns: Mark as Favorite is data specific, Edit and Duplicate are editing, Delete is destructive. That gives two dividers. [@ux-context-menus p.847]
- Why keep menus short: they are quick shortcuts to high-impact actions, and nobody should spend three to five seconds reading a table of contents. [@ux-context-menus pp.848-849]

## Implementation

### SwiftUI

Dividers split a `.contextMenu` into the three groups, and `role: .destructive` marks Delete [@ux-context-menus pp.847-848] ([full listing](../raw/chapters/ux-context-menus.md#p847)). The variant with a destination preview is on [Context menu previews](context-menu-previews.md).

```swift
.contextMenu {
    Button { } label: { Text("Make as Favorite") }
    Divider()
    Button { } label: { Text("Edit") }
    Button { } label: { Text("Duplicate") }
    Divider()
    Button(role: .destructive) { } label: { Text("Delete") }
}
```

### UIKit

UIKit builds the same groups from one `UIMenu` with the `.displayInline` option per group, plus a `UIAction` with `attributes: .destructive` for Delete [@ux-context-menus p.848]. The listing is on [UIMenu and UIAction](uimenu.md); returning the menu from a table or collection view is on [Context menu previews](context-menu-previews.md).

## Pitfalls

- The SwiftUI sample labels the first action "Make as Favorite", while the list and table above it say "Mark as Favorite". The snippet keeps the printed label; it is a string, not an API name. [@ux-context-menus p.847]
- Three dividers or three sections? The heading says to limit dividers to three, the text says to stay at about three sections, and the sample has two dividers, which make three sections. [@ux-context-menus pp.846-849]
- Many people don't know context menus exist, so an action that lives only in one is lost to them. [@ux-context-menus p.841; @ux-context-menus pp.844-845]
- **Not in the book:** how to show a menu from blank space; the add-new tip points to Files but prints no code. [@ux-context-menus pp.849-850]

## How to test

- Touch and hold, and on iPad right-click, each kind of item that holds data, on every screen where it appears: each should offer its menu. [@ux-context-menus p.832; @ux-context-menus pp.840-841]
- For each action in a menu, look for another route to it in the interface; an action found only in the menu is hidden away. [@ux-context-menus pp.844-845]

## Since the book

- **iOS 26:** Menus have a refreshed look on Liquid Glass, and items for common actions show icons; use the standard selectors for actions such as Cut, Copy and Paste so the system applies its icons. Apple also says to make the actions at the top of an item's context menu match the swipe actions of the same item. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **HIG, 2026-06:** Use menu item icons sparingly, only where an icon clearly represents the item, and give every item of a group an icon or none of them. ([Apple: Menus](https://developer.apple.com/design/human-interface-guidelines/menus), checked 2026-12-01)
- **HIG, 2023-12:** Hide context menu items that are unavailable instead of dimming them; a context menu shows only what applies to the item. The HIG's other context menu advice still matches the rules above: few items, one submenu level, about three groups, destructive items marked, a title only when it clarifies. ([Apple: Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus), checked 2026-12-01)
- **Book gap:** For a menu on blank space, a collection view's `collectionView(_:contextMenuConfigurationForItemsAt:point:)` receives an empty array of index paths when people open the menu on empty space, and SwiftUI's `contextMenu(forSelectionType:menu:primaryAction:)` on a `List` or `Table` receives an empty set; return the "New …" menu for that case. ([Apple: collectionView(_:contextMenuConfigurationForItemsAt:point:)](https://developer.apple.com/documentation/uikit/uicollectionviewdelegate/collectionview(_:contextmenuconfigurationforitemsat:point:)), [Apple: contextMenu(forSelectionType:menu:primaryAction:)](https://developer.apple.com/documentation/swiftui/view/contextmenu(forselectiontype:menu:primaryaction:)), checked 2026-12-01)

## Related

- [Context menu previews](context-menu-previews.md): destination previews, the UIKit configuration, the optional delay before you navigate, and clipped previews
- [UIMenu and UIAction](uimenu.md): inline groups, menu element sizes and deferred items
- [Pull-down buttons](pull-down-buttons.md): the same menus shown from a button, for the button's element or the whole screen
- [Gesture design](gesture-design.md): touch and hold, and gestures as shortcuts to actions that also have a visible control
- [Multiple windows](multiple-windows.md): windows on iPad, and ways to open one
- [Clarity, deference and depth](ios-design-themes.md): clarity, deference and depth
- [Search tokens, scopes, suggestions and filters](search-refinements.md): tokens, scopes, suggestions and filters
- Playbooks that use this page: [Polish a list screen](polish-a-list-screen.md)
