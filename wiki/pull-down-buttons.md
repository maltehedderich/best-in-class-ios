---
type: topic
title: Pull-down buttons
summary: "A pull-down button lists actions for itself or for the screen. Consider one instead of a new view for lightweight choices that relate to the view already showing."
aliases: [pull-down menu, more button, ellipsis menu, menu button]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-context-menus pp.832-835, ux-context-menus pp.854-856]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Pull-down buttons

A pull-down button is a button that opens a menu. It is built on the same API as a [context menu](context-menus.md), but its purpose differs: its actions belong to the button's own element or to the screen as a whole [@ux-context-menus pp.832-834]. In several places, iOS now shows one where it used to present a whole view or view controller [@ux-context-menus p.832].

## Rules

- Use a pull-down button for actions on the button's own element or on the whole screen, as Notes does with its more button for the open note. [@ux-context-menus pp.834-835; @ux-context-menus p.856]
- For actions on an item that people press and hold, use a [context menu](context-menus.md) instead. [@ux-context-menus pp.833-834]
- If the choices are lightweight and belong to the view that is already showing → consider a pull-down menu before you present another view or view controller. For most other cases, presenting a view stays the right call. [@ux-context-menus p.854]
- Use menus with restraint across the app. They are the system's way to offer flexible options that would otherwise clutter the interface. [@ux-context-menus p.856]

## How it works

- The book notes in passing that the more button (three dots) is a common pattern for presenting pull-down menus; Notes uses one. [@ux-context-menus p.854]
- The book covers pull-down buttons in its context menu chapter because the two use the same API, and because menus are fairly new to iOS but already used heavily. Even the chapter's title is a slight misnomer. [@ux-context-menus p.833]
- How the two kinds of menu differ (where they come from, what they act on, previews) is in the table on [Context menus](context-menus.md#how-it-works). Contents, submenus, groups and titles are on that page too.
- The menu itself, its inline groups and its element sizes are built from [UIMenu and UIAction](uimenu.md).

## Examples

- Photos: the three-dot button on a photo opens a menu of actions for that photo, from Copy, Duplicate and Hide to Slideshow, Add to Album and the date and location adjustments. [@ux-context-menus p.833]
- Notes: the three-dot button on a note lists actions for the whole note (Scan, Unpin, Remove, Find in Note, Move Note, Lines & Grids, and Delete in red) instead of opening another view controller. [@ux-context-menus pp.834-835; @ux-context-menus p.854]

## Pitfalls

- The two menus look alike and share an API, which makes them easy to confuse. Decide by what the actions act on: the pressed item, or the button's element and the screen. [@ux-context-menus pp.833-834]
- Habit pulls toward presenting a new view for every different context; check first whether a menu would do. [@ux-context-menus p.854]
- **Not in the book:** code for a pull-down button. The context menu chapter prints neither a UIKit button that shows a menu nor a SwiftUI control for it; the menu building blocks are on [UIMenu and UIAction](uimenu.md). [@ux-context-menus pp.832-835; @ux-context-menus pp.854-856] The nearest sample elsewhere is a SwiftUI `Menu` inside a `.toolbar`, which the PencilKit chapter calls the top menu in the navigation bar, not a pull-down button: see [PencilKit](pencilkit.md) and its [full listing](../raw/chapters/tech-pencilkit.md#p1251).

## Since the book

- **iOS 26:** Menus have a refreshed look on Liquid Glass, and buttons morph into the menus they open. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 27:** In a SwiftUI toolbar, actions inside a `ToolbarOverflowMenu` always go to the toolbar's overflow menu, which on iOS sits in the navigation bar, whatever the toolbar's mode or customization. ([Apple: ToolbarOverflowMenu](https://developer.apple.com/documentation/swiftui/toolbaroverflowmenu), checked 2026-12-01)
- **Book gap:** In UIKit, give a `UIButton` a `menu` and set `showsMenuAsPrimaryAction` to `true`, so that a tap opens the menu; in SwiftUI, use `Menu`. ([Apple: UIButton.menu](https://developer.apple.com/documentation/uikit/uibutton/menu), [Apple: showsMenuAsPrimaryAction](https://developer.apple.com/documentation/uikit/uicontrol/showsmenuasprimaryaction), [Apple: Menu](https://developer.apple.com/documentation/swiftui/menu), checked 2026-12-01)

## Related

- [Context menus](context-menus.md): the comparison with pull-down buttons, and the rules for menu contents, submenus, groups and titles
- [UIMenu and UIAction](uimenu.md): building the menu, with inline groups and element sizes
- [Toolbars](toolbars.md): the bar that holds the high-impact actions for what is on screen
