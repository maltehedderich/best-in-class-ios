---
type: topic
title: Choosing the right bar
summary: "Navigation goes in a navigation bar, tab bar or sidebar, actions on the current screen in a toolbar, filtering in a search bar. Keep each bar sparse and consistent."
aliases: [bars, which bar, bar item count, bar crowding, toolbar versus tab bar]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-bars pp.469-470, design-bars p.475, design-bars p.477, design-bars pp.480-481, design-bars p.483, design-bars pp.485-486, design-bars p.488]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Choosing the right bar

Whatever kind of bar a screen needs, iOS probably has one: navigation bars, tab bars, sidebars, toolbars, status bars and more [@design-bars p.469]. Bars split information into segments, give the interface structure and set its visual hierarchy, and each one's purpose is fixed [@design-bars p.469]. Pick the bar by the job it has to do, then keep it sparse.

## Rules

- Ask one question first: does this bar offer actions or navigation? Actions → a toolbar. Navigation → a tab bar or a sidebar. [@design-bars p.481]
- If people move through a hierarchy and need to know where they are → a navigation bar at the top ([Navigation bars](navigation-bars.md)). [@design-bars p.469; @design-bars p.470]
- If the app splits its content into modes → a tab bar ([Tab bars](tab-bars.md)). On larger screens a sidebar does nearly the same job and makes better use of the space ([Sidebars](sidebars.md)). [@design-bars p.469; @design-bars p.475; @design-bars p.477]
- If people sift through the data in the current context → a search bar ([Search](search.md)). [@design-bars p.481]
- If a screen's actions need a bar → at regular size classes, put them in the navigation bar; at compact size classes, a toolbar works well ([Toolbars](toolbars.md)). [@design-bars p.481]
- Leave the status bar alone ([The status bar and home indicator in design](status-bar.md)). [@design-bars p.483]
- Don't show a toolbar and a tab bar in the same view. The one exception is a toolbar that serves as an input accessory above the keyboard. [@design-bars p.488]
- Keep navigation bars and toolbars uncrowded: with too many items they become unwieldy and distracting. [@design-bars p.485]
- If a navigation bar shows a back button → add no other leading item. If you need that item, consider a toolbar for it. [@design-bars p.485]
- Trailing items in a navigation bar: the author stays at three or fewer in a compact horizontal size class, and four in a regular one. [@design-bars p.485]
- Strive for glyph items or text items in one bar, not a mix: mixing them typically doesn't work visually. [@design-bars p.485] The toolbar version of this rule is on [Toolbars](toolbars.md).
- Use glyphs with some caution: they command more attention than text. [@design-bars p.485]

## How it works

Each bar's job and place, as the chapter describes them:

| Bar | Job | Where | Page |
|---|---|---|---|
| Navigation bar | Shows where the user is; carries hierarchical navigation, or stands alone (in a modal, for example) | Top, right below the status bar | [@design-bars p.470] |
| Tab bar | Switches between the app's modes | Bottom | [@design-bars p.475] |
| Sidebar | The tab bar's role, laid out vertically inside a split view, for larger screens | A vertical column of the split view | [@design-bars p.477] |
| Toolbar | Common, high-impact actions for what is on screen; interaction, not navigation | Bottom | [@design-bars pp.480-481; @design-bars p.488] |
| Search bar | Sifting through the data of the current context | Usually right below a navigation bar | [@design-bars p.481] |
| Status bar | System information people are used to seeing | Top of the screen | [@design-bars p.483] |

The reasons behind the limits. With a back button and another leading item, people easily miss the one they aim for [@design-bars p.485]. A toolbar and a tab bar both sit at the bottom of the screen and do different jobs, one navigation and one actions on the current context, so the two together could confuse [@design-bars p.488]. A toolbar also looks much like a tab bar [@design-bars p.480].

Wallet shows the sparse end of the scale: a title and one bold add item in the trailing slot ([Navigation bars](navigation-bars.md#examples)) [@design-bars pp.485-486].

## Pitfalls

- **Not in the book:** the chapter recommends a toolbar for actions at compact size classes and forbids a toolbar next to a tab bar, but does not say where the actions go on a compact screen that has a tab bar. [@design-bars p.481; @design-bars p.488]
- **Not in the book:** the item counts above are for navigation bars only. For toolbars the chapter says only "not too many" and gives no number. Tab bars get their own limit, fewer than five ([Tab bars](tab-bars.md)). [@design-bars p.475; @design-bars p.481; @design-bars p.485]

## Since the book

- **iOS 26:** Bars now float above the content on Liquid Glass. The HIG covers the bar at the top on its Toolbars page (a navigation-specific toolbar is "sometimes called a navigation bar"), and the tab bar floats at the bottom of an iPhone screen. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), checked 2026-12-01)
- **iPadOS 18:** On iPad the tab bar sits near the top and can turn into a sidebar (`sidebarAdaptable`, `UITabBarController.Mode.tabSidebar`). The HIG now suggests considering this tab bar first, and its sidebar form when the app has more areas than fit in a tab bar. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **iPadOS 18:** The iPad tab bar shares space with the navigation bar, and the HIG suggests considering a toolbar and a tab bar in the same horizontal space at the top of an iPad view, which runs against the rule above for iPad. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **iOS 26:** The HIG gives search new places: a tab in the tab bar, a toolbar at the bottom (preferred when there is room) or at the top, or a field inline with the content it searches. Details are on [Search](search.md). ([Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)
- **iOS 26:** The HIG prefers simple symbols over text for toolbar items, except for actions such as Edit that symbols do not represent well, which runs against the caution about glyphs above. It still says not to mix text and icons among items that share a background, and to aim for at most three groups of items. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 27.1:** On devices that support it, bar content and the status bar can move to a vertical bar at the side of the screen. Opt a screen out with `preferredVerticalBarBehavior` in UIKit or `toolbarVerticalBehavior(_:)` in SwiftUI, only where horizontal bars serve it better. ([Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), [Apple: preferredVerticalBarBehavior](https://developer.apple.com/documentation/uikit/uiviewcontroller/preferredverticalbarbehavior), [Apple: toolbarVerticalBehavior(_:)](https://developer.apple.com/documentation/swiftui/view/toolbarverticalbehavior(_:)), checked 2026-12-01)

## Related

- [Navigation bars](navigation-bars.md): the leading items, title view and trailing items, and where Done goes
- [Tab bars](tab-bars.md): one tab per mode, item images and titles, badges and the item limit
- [Sidebars](sidebars.md): the large-screen counterpart of the tab bar
- [Toolbars](toolbars.md): high-impact actions, and toolbars above the keyboard
- [Search](search.md): the search bar, its placement and its parts
- [The status bar and home indicator in design](status-bar.md): when hiding it is fine, and keeping it legible
- [Bar materials and appearance](bar-material-appearance.md): when a bar shows its background, and how to restyle it
- [Navigation structure](navigation-structure.md): hierarchical, flat or experience-driven navigation, the choice that comes before the bars
- [Choose navigation and bars for an app](choose-navigation-and-bars.md): the whole decision in order, from structure to bars to iPad
- Checklists that use this page: [Design review checklist](design-review-checklist.md)
