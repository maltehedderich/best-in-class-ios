---
type: topic
title: Sidebars
summary: "A sidebar is the navigation list of a split view on large screens. It can be toggled, nest levels and hold any view, and it cuts the taps to high-impact flows."
aliases: [sidebar, split view sidebar, flatten navigation, side bar]
domains: [design]
frameworks: []
platforms: [ipad]
sources: [design-bars pp.477-480, design-devices pp.583-585]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Sidebars

A sidebar does nearly the same job as a tab bar, navigation between the app's content modes, but makes better use of a large screen [@design-bars p.477]. It lives in a split view, which gives top-level hierarchical navigation like a navigation controller and suits larger screens [@design-bars p.477]. On iPad, the book recommends them for flattening the hierarchy [@design-devices p.583]. How a split view swaps its sidebar for a tab bar at compact width is on [Navigation on iPad](navigation-on-ipad.md).

## Rules

- Use a sidebar for the job of a tab bar, navigation between content modes, where the screen has room for it. [@design-bars p.477]
- Nearly always let people show and hide the sidebar, with the system toggle control. Hiding a tab bar or navigation bar on scroll is a situational choice; a sidebar toggle is not. [@design-bars pp.478-479]
- Consider nesting: a sidebar can go up to two levels deep, three counting the detail view, which combines hierarchical and flat navigation in one efficient flow. [@design-bars pp.479-480]
- Consider power-user flows, such as letting people customize which shortcuts or actions the sidebar shows. A sidebar holds generic views you supply, not tab bar items. [@design-bars p.480]
- Use sidebars on iPad to flatten the hierarchy: put the highest-impact flows within reach without extra work. [@design-devices p.583]
- Flattening does not mean putting a mountain of information on screen. [@design-devices p.583]
- Whether with a sidebar or another design, make getting around on iPad easier; the book counts saving taps among the highest-impact tweaks in design. [@design-devices pp.583-584]

## How it works

| | Sidebar | Tab bar | Page |
|---|---|---|---|
| Layout | Vertical | Horizontal | [@design-bars p.477] |
| Built from | Generic views you supply | Tab bar items | [@design-bars p.480] |
| Depth | Up to two levels, three with the detail view | not shown | [@design-bars p.479] |
| Hiding | A toggle, offered nearly always | Hides on scroll, situationally | [@design-bars p.478] |

Nesting lets one sidebar use flat and hierarchical navigation together, as Mail does with its accounts and their mailboxes [@design-bars pp.479-480]. The book defines "easier" navigation almost entirely as fewer taps to reach a destination, because every tap spent on navigation is work and attention taken from the task [@design-devices p.584]. The deeper navigation tips are in the Navigation chapter ([Navigation structure](navigation-structure.md)) [@design-devices p.584].

## Examples

- **Files on iPad:** a vertical sidebar (Recents, then Locations and Tags) beside the Recents column. [@design-bars p.478]
- **Files, close up:** the system sidebar toggle at the top left of the sidebar, called out. [@design-bars p.479]
- **Mail in three columns:** Mailboxes with the iCloud account expanded (Sent selected) and Yahoo! collapsed, the Sent list, and the message. [@design-bars p.479]
- **"Sidebars in Apple Apps":** Photos, Files, Home, Mail and Music, each with its sidebar. [@design-devices p.584]

## Pitfalls

- **Not in the book:** the cited pages print no code and name no API for a sidebar, its toggle or its nested levels. [@design-bars pp.477-480; @design-devices pp.583-584]
- **Not in the book:** how to let people customize the sidebar's shortcuts; the book only suggests it. [@design-bars p.480]

## How to test

- Count the taps it takes to reach each high-impact flow. Fewer taps is the book's measure of easier navigation. [@design-devices p.584]

## Since the book

- **iPadOS 18:** The tab bar can turn into a sidebar (`sidebarAdaptable` in SwiftUI, `UITabBarController.Mode.tabSidebar` in UIKit), and people switch between the two with a button. The HIG now says to consider a tab bar first and use its sidebar form when the app has more areas than fit in a tab bar; for a sidebar alone, use `NavigationSplitView` or `UISplitViewController`. The HIG still advises no more than two levels of hierarchy in a sidebar. ([Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **iOS 26:** Sidebars float above the content in the Liquid Glass layer. Extend visually rich content beneath them, by letting it scroll horizontally or with a background extension effect (`backgroundExtensionEffect()` in SwiftUI, `UIBackgroundExtensionView` in UIKit). ([Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **Book gap:** On some platforms, `NavigationSplitView` adds a `sidebarToggle` toolbar item by default; it takes a `columnVisibility` binding; `UISplitViewController` shows a sidebar toggle button while `presentsWithGesture` is `true`, and exposes it as `displayModeButtonItem`. The HIG adds that people on iPad expect the built-in edge swipe to show and hide a sidebar, and says to avoid hiding the sidebar by default. ([Apple: NavigationSplitView](https://developer.apple.com/documentation/swiftui/navigationsplitview), [Apple: UISplitViewController](https://developer.apple.com/documentation/uikit/uisplitviewcontroller), [Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), checked 2026-12-01)
- **Book gap:** In a tab view that adapts to a sidebar, `TabSection` (SwiftUI) or `UITabGroup` (UIKit) nests items, and `tabViewCustomization(_:)` with `TabViewCustomization`, or `UITab.Placement`, lets people choose which items appear. ([Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), [Apple: TabSection](https://developer.apple.com/documentation/swiftui/tabsection), [Apple: TabViewCustomization](https://developer.apple.com/documentation/swiftui/tabviewcustomization), checked 2026-12-01)

## Related

- [Navigation on iPad](navigation-on-ipad.md): the split view that holds the sidebar, and the tab bar it falls back to at compact width
- [Tab bars](tab-bars.md): the horizontal counterpart for compact widths
- [Choosing the right bar](choosing-a-bar.md): sidebars among the other bars
- [Designing for iPad](ipad-design.md): iPad as its own design, not an enlarged iPhone
- [Navigation structure](navigation-structure.md): hierarchical and flat navigation, which a nested sidebar combines
- [Reducing modality on iPad](reducing-modality-on-ipad.md): inline editing instead of modals on iPad
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md), [Polish an app for iPad](polish-for-ipad.md)
