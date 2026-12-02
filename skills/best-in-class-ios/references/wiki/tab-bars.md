---
type: topic
title: Tab bars
summary: "Each tab is one mode of the app, with an image and a title. Use tabs for peer categories, and do not add a toolbar unless it is an input accessory."
aliases: [tab bar, tab bar items, bottom tabs, tab badge]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-bars pp.475-477, design-bars p.488, design-navigation pp.454-455]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Tab bars

A tab bar drives navigation, as a navigation bar or a sidebar does. Each tab stands for one mode of the app, and tapping it shows that mode's content [@design-bars p.475]. The tab bar has one place, the bottom of the screen [@design-bars p.475]. It is the usual way to build flat navigation, with each tab a path through the app [@design-navigation p.455].

## Rules

- Use tabs when the app has distinct content categories that would make little sense bunched together (flat navigation). If the app has one central kind of content, hierarchical navigation fits better ([Navigation structure](navigation-structure.md)). [@design-navigation pp.454-455]
- Give every tab bar item an image and a title. Items with only a title do not use the space well. [@design-bars p.475]
- Consider SF Symbols for the images: the book calls them a perfect complement to tab bar titles ([SF Symbols](sf-symbols.md)). [@design-bars p.475]
- Aim for fewer than five items. Past the limit a More button appears, which usually means you should rethink what matters most at the top level, or restructure the navigation. [@design-bars pp.475-476]
- On iPadOS a sidebar probably makes more sense. Swap the tab bar and the sidebar as the size class changes: with multitasking, an iPad can be compact ([Sidebars](sidebars.md), [Navigation on iPad](navigation-on-ipad.md)). [@design-bars p.476]
- Once you commit to a tab bar, keep its modes stable: no tabs that disappear, change or move between sessions. That disorients people. [@design-bars p.476]
- Don't disable a tab either. If its content is unavailable or out of reach, say so in the content view, with a text control or similar, or in an alert. [@design-bars p.477]
- Show a badge only when the tab has something important for the user. People cannot turn badges off at the tab bar level, so overusing them annoys. [@design-bars p.477]
- Don't add a toolbar to a view that has a tab bar, unless the toolbar is an input accessory above the keyboard ([Choosing the right bar](choosing-a-bar.md)). [@design-bars p.488]

## How it works

- A tab bar is made of tab bar items, and an item usually carries an image and a title. [@design-bars p.475]
- A badge is a number shown above a tab. The book compares badges to notifications that the user cannot switch off. [@design-bars p.477]
- Tab bars and sidebars share one job, navigation by content mode, and either can appear as the size class changes. [@design-bars p.476]
- In flat navigation each tab is a separate path from the root, and the tabs may have nothing in common except the app they live in. [@design-navigation p.455]
- Both the tab bar and the toolbar sit at the bottom, one for navigation and one for actions, which is why the two do not belong in one view. [@design-bars p.488]

When the tab bar shows its background material, and how to change it: [Bar materials and appearance](bar-material-appearance.md). Making a hand-built tab bar work with VoiceOver: [Accessible custom tab bars](custom-tab-bar-accessibility.md).

## Examples

- **Apple News:** five items, each an icon above a title, with Today selected. [@design-bars p.475]
- **News in iOS 15.3:** five distinct experiences, Today, News+, Audio, Following and Search, the book's case for flat navigation. [@design-navigation pp.454-455]
- **Photos on iPad:** a sidebar in the full-width window; a tab bar (All Photos, For You, Albums, Search) in Slide Over. [@design-bars p.476]
- **A social media app** whose tabs differ from one day to the next: the book's example of a disorienting tab bar. [@design-bars p.476]

## Pitfalls

- The limit is fewer than five items, yet the chapter's own example, Apple News, shows five, and the navigation chapter lists News's five experiences without comment. The text gives the limit. [@design-bars p.475; @design-navigation pp.454-455]
- **Not in the book:** the cited pages name no tab bar API and print no code for tab items, badges or the More button. [@design-bars pp.475-477] The UIKit split view that falls back to a tab bar controller at compact width is on [Navigation on iPad](navigation-on-ipad.md), the SwiftUI size-class switch on [Adapt with size classes](size-classes.md).
- **Not in the book:** what the More button holds, and how people reach the items past the limit. [@design-bars pp.475-476]

## Since the book

- **iOS 26:** On iPhone the tab bar floats above the content at the bottom, on Liquid Glass. It can minimize on scroll and move an attached accessory, such as Music's MiniPlayer, inline with it (`tabBarMinimizeBehavior(_:)` and `tabViewBottomAccessory(content:)` in SwiftUI, `tabBarMinimizeBehavior` and `bottomAccessory` on `UITabBarController`). A dedicated search tab sits at the trailing end. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: tabViewBottomAccessory(content:)](https://developer.apple.com/documentation/swiftui/view/tabviewbottomaccessory(content:)), [Apple: UITabBarController.bottomAccessory](https://developer.apple.com/documentation/uikit/uitabbarcontroller/bottomaccessory), checked 2026-12-01)
- **iOS 27:** The `prominent` tab role gives one tab a separate, trailing position in the tab bar; without one, a search tab may get that treatment. ([Apple: TabRole.prominent](https://developer.apple.com/documentation/swiftui/tabrole/prominent), [Apple: SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), checked 2026-12-01)
- **iPadOS 18:** The iPad tab bar sits near the top, shares space with the navigation bar, and can turn into a sidebar (`sidebarAdaptable`, `UITabBarController.Mode.tabSidebar`). The HIG now says to prefer a tab bar for navigation on iPad and offer the sidebar form for complex apps, which runs against the advice above that a sidebar probably makes more sense there. If people can customize the tabs (`TabViewCustomization`, `UITab.Placement`), aim for a default of five or fewer. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **Book gap:** The HIG gives no item count, but still says to avoid overflow, where the trailing tab becomes a More tab. A `UITabBarController` with six or more view controllers shows the first four and a More item, which opens a list of the rest with an Edit button for rearranging them. Apple's article on the iPad tab bar says it takes any number of tabs and lets people scroll through those that do not fit, and still suggests keeping to the tabs that fit. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: UITabBarController](https://developer.apple.com/documentation/uikit/uitabbarcontroller), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **Book gap:** In SwiftUI, build tabs with `Tab` inside a `TabView` and badge them with `badge(_:)`. In UIKit, set `tabs` on `UITabBarController` to `UITab` objects, or give each view controller a `UITabBarItem` and badge it with `badgeValue`. ([Apple: Tab](https://developer.apple.com/documentation/swiftui/tab), [Apple: badge(_:)](https://developer.apple.com/documentation/swiftui/tabcontent/badge(_:)), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), [Apple: UITabBarItem.badgeValue](https://developer.apple.com/documentation/uikit/uitabbaritem/badgevalue), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `tabItem(_:)` deprecated in favor of `Tab`. ([Apple: tabItem](https://developer.apple.com/documentation/swiftui/view/tabitem%28_:%29), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo the tab bar joins the toolbar in a vertical bar at the side (outer display, and inner display in landscape). When space runs short, toolbar items go to the overflow menu first so the tabs stay; for a task-focused view, minimize the tab bar instead with `ToolbarVerticalCompressionBehavior` (SwiftUI) or `UIVerticalBarCompressionBehavior` (UIKit). ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: ToolbarVerticalCompressionBehavior](https://developer.apple.com/documentation/swiftui/toolbarverticalcompressionbehavior), [Apple: UIVerticalBarCompressionBehavior](https://developer.apple.com/documentation/uikit/uiverticalbarcompressionbehavior), checked 2026-12-02)

## Related

- [Choosing the right bar](choosing-a-bar.md): tab bar, sidebar or toolbar, and why a toolbar and a tab bar do not mix
- [Navigation structure](navigation-structure.md): flat navigation and when it beats a hierarchy
- [Sidebars](sidebars.md): the larger-screen counterpart that replaces the tab bar at regular widths
- [Navigation on iPad](navigation-on-ipad.md): swapping the tab bar for a split view as the size class changes
- [SF Symbols](sf-symbols.md): the images for tab bar items
- [Accessible custom tab bars](custom-tab-bar-accessibility.md): what a hand-built tab bar needs for VoiceOver
- [Bar materials and appearance](bar-material-appearance.md): the tab bar's background material and how to restyle it
- [Toolbars](toolbars.md): the other bar at the bottom, for actions
- [Search](search.md): when a tab-based app should give search a tab of its own
- [Labels, hints and values](accessibility-labels-hints-values.md): the accessibility label an image-only button needs
- [Tint and accent color](tint-and-accent-color.md): where iOS applies the app's tint, such as the back button, and the brand color as a likely fit for it
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
