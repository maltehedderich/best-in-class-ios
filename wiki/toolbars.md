---
type: topic
title: Toolbars
summary: "A toolbar holds the high-impact actions for what is on screen, not navigation. Above the keyboard it can carry Done or next-step buttons."
aliases: [".toolbar", toolbar, input accessory toolbar, keyboard toolbar, accessory input view]
domains: [design]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-bars pp.470-471, design-bars pp.480-481, design-bars pp.487-488]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Toolbars

A toolbar looks much like a tab bar, but its job is to bring the common actions of the current context forward. It promotes interaction, not navigation [@design-bars p.480]. A toolbar can also sit right above the keyboard while people type, as an input accessory [@design-bars pp.487-488].

## Rules

- If the bar offers actions → a toolbar. If it offers navigation → a tab bar or a sidebar ([Choosing the right bar](choosing-a-bar.md)). [@design-bars p.481]
- Put only the high-impact actions for what is showing right now in a toolbar. [@design-bars p.481]
- Follow the rules for the other bars with items: don't mix titles and glyphs, and don't put too many items in it. [@design-bars p.481]
- Avoid controls such as a segmented control in a toolbar. Add one only if it filters the data of the current context. [@design-bars p.481]
- At regular size classes → put the actions in the navigation bar instead ([Navigation bars](navigation-bars.md)). [@design-bars p.481]
- At compact size classes → a toolbar is a good place for actions. [@design-bars p.481]
- When people enter data in a text control → consider a toolbar with custom items right above the keyboard, to dismiss the keyboard or to work with the focused data. [@design-bars p.487]
- A keyboard toolbar can be as small as one Done button that ends editing, or a button for the next step. [@design-bars p.488]
- Don't show a toolbar in a view that has a tab bar, unless the toolbar is an input accessory ([Choosing the right bar](choosing-a-bar.md)). [@design-bars p.488]

## How it works

The two uses of a toolbar in the chapter:

| Use | Position | Holds | Page |
|---|---|---|---|
| Actions on the current content | Bottom of the screen | Bar items for the high-impact actions; another control only if it filters the current data | [@design-bars pp.480-481; @design-bars p.488] |
| Input accessory | Right above the keyboard | Custom items, such as Done or a next-step action | [@design-bars pp.487-488] |

Why the size class decides. On regular size classes, large iPads for example, the navigation bar sits at the top, is easier to use and stands out more [@design-bars p.481]. On compact size classes a toolbar is within easy reach and catches the eye enough that people are unlikely to skim past it, which they might do on a larger screen [@design-bars p.481].

A toolbar and a tab bar both sit at the bottom of the screen, one for actions and one for navigation; in one view the two could confuse [@design-bars p.488]. A toolbar can hold more than bar button items, which is what makes a segmented control tempting [@design-bars p.481].

The chapter's API names belong to the navigation bar: its leading and trailing items come from `UIBarButtonItem` in UIKit or `.toolbar` in SwiftUI [@design-bars pp.470-471].

## Examples

- **Photos, editing a photo:** Cancel, three tool icons and Done along the bottom. All of it is action, none of it navigation. [@design-bars pp.480-481]
- **Messages:** the input row above the keyboard (camera, apps, the Message field, audio), which the book says can be built as an accessory input view. [@design-bars p.488]
- **Photos in iOS 15:** changes the position of its bar items with the size class, and uses a toolbar for them in some cases. The book does not show it. [@design-bars p.487]

## Pitfalls

- **Not in the book:** the Bars chapter prints no toolbar code. It names no API for a toolbar at the bottom of the screen or above the keyboard; `.toolbar` appears only as the SwiftUI route to navigation bar items, and the Messages caption says "accessory input view" without naming a property. [@design-bars pp.470-471; @design-bars pp.487-488]
- **Not in the book:** how many items a toolbar may hold; the chapter only says not too many. The item counts on [Choosing the right bar](choosing-a-bar.md) are for navigation bars. [@design-bars p.481]

## Since the book

- **iOS 26:** The HIG's Toolbars page now covers toolbars at the top and at the bottom of the view; a top toolbar with navigation controls is "sometimes called a navigation bar", and either one can hold search. Toolbars sit on Liquid Glass and group their items; separate groups with `ToolbarSpacer` or `fixedSpace(_:)`, give one key action such as Done the `.prominent` style (`UIBarButtonItem.Style.prominent`) on the trailing side, and keep custom backgrounds and tints to a minimum. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)
- **iPadOS 18:** The iPad tab bar sits at the top and shares space with the navigation bar, and the HIG suggests considering a toolbar and a tab bar in the same horizontal space at the top of an iPad view, which runs against the rule above for iPad. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **iOS 26:** The HIG still gives no item count for a toolbar. It says to avoid overcrowding, to decide which items move to the overflow menu as the toolbar narrows, to put less important actions in a More menu only if needed, and to aim for at most three groups. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), checked 2026-12-01)
- **Book gap:** In SwiftUI, `toolbar(content:)` with a `ToolbarItem` in the `bottomBar` placement puts items in the bottom toolbar, and the `keyboard` placement puts them above the software keyboard (at the bottom of the screen with a hardware keyboard). In UIKit, use `UIToolbar`, and `inputAccessoryView` for a bar above the keyboard of a text field or text view. ([Apple: keyboard](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/keyboard), [Apple: bottomBar](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/bottombar), [Apple: inputAccessoryView](https://developer.apple.com/documentation/uikit/uiresponder/inputaccessoryview), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo the system moves the toolbar, navigation bar and tab bar to a vertical bar at the side, on the outer display and on the inner display in landscape. Only bars from navigation containers move: use `toolbar(content:)` on a `NavigationStack` or `NavigationSplitView`, or items on a view controller inside a navigation controller, not a custom `UIToolbar`; the HIG says not to override the default placement in general. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), checked 2026-12-02)
- **iOS 27.1:** Give each item a symbol and a title: a vertical bar shows icons only, and an item with only a title or a custom view stays out of it. Group items with `ToolbarItemGroup` or `UIBarButtonItemGroup` instead of fixed spacing, order overflow with `visibilityPriority(_:)` (UIKit: `visibilityPriority`), move your own overflow menu into the system one (`ToolbarOverflowMenu`, `additionalOverflowItems`), and keep an item out of the vertical bar with `axisBehavior(_:)` (UIKit: `axisBehavior`). ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), [Apple: axisBehavior(_:)](https://developer.apple.com/documentation/swiftui/toolbarcontent/axisbehavior(_:)), checked 2026-12-02)

## Related

- [Choosing the right bar](choosing-a-bar.md): actions or navigation, and why a toolbar and a tab bar do not share a view
- [Tab bars](tab-bars.md): the other bar at the bottom of the screen, for navigation
- [Navigation bars](navigation-bars.md): where actions go at regular size classes, and the trailing items
- [Navigation structure](navigation-structure.md): the navigation chapter's version of the toolbar rule, and why a toolbar action may still present a modal view
- [Pull-down buttons](pull-down-buttons.md): pull-down buttons for actions on an item or a screen
- [Labels, hints and values](accessibility-labels-hints-values.md): the accessibility label an image-only button needs
- [Tint and accent color](tint-and-accent-color.md): where iOS applies the app's tint, such as the back button, and the brand color as a likely fit for it
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
