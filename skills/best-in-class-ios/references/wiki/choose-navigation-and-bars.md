---
type: playbook
title: Choose navigation and bars for an app
summary: "From the shape of the content to a structure: navigation type, the bar for each job, the item limits, then the iPad layout."
aliases: [plan app navigation, app information architecture, tab bar or sidebar]
domains: [design]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-navigation pp.450-469, design-bars pp.469-492, design-devices pp.583-585]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Choose navigation and bars for an app

When this playbook is done, the app has a navigation structure that follows from its content, each job sits in the bar built for it, the bars stay sparse, and iPad gets a layout of its own. The book's measure is that navigation stays in the background: people notice it only when it is bad [@design-navigation p.451]. Run it after the flow sketches of [Start an app design from nothing](start-an-app-design.md), and again when a new kind of content joins the app.

## Before you start

- If the content is one central type that builds on itself, like Settings or Mail → step 1 lands on hierarchical navigation; skip step 5. [@design-navigation p.454; @design-navigation p.466]
- If the content splits into distinct experiences, like News → step 1 lands on flat navigation; step 5 gives it a tab bar, and step 11 swaps that for a sidebar at regular width. [@design-navigation pp.454-455; @design-navigation p.462]
- If the app is a game, an IDE or another app whose experience sets the path → step 1 lands on experience-driven navigation, and the book has no further route for it than the three goals under Done when; use the bar steps only where the app shows stock bars. [@design-navigation p.456; @design-navigation p.458; @design-navigation p.466]
- If the app runs on iPad → do step 11 after step 10. [@design-navigation pp.461-462]

## Steps

1. **Derive the structure from the content.** Ask how different each chunk of content is from the others. Several unique experiences point to flat navigation; centralized ideas that build on each other point to hierarchical navigation; games and IDEs point to experience-driven navigation. Combining them is expected, for example hierarchical navigation inside one tab of a flat app. [@design-navigation pp.452-457; @design-navigation p.466] See [Navigation structure](navigation-structure.md).
2. **Build it from the stock controls.** In left-to-right locales a pushed screen slides in from the right; the stock controls of UIKit and SwiftUI make it nearly impossible to get wrong, and pick up new features such as the long press on the back button for free. Do not reinvent navigation. [@design-navigation pp.459-461] **Not in the book:** which SwiftUI container builds each structure; see the bullet on [Navigation structure](navigation-structure.md).
3. **Give each bar one job.** Navigating between parts of the app goes in a navigation bar, tab bar or sidebar; actions on what is showing right now go in a toolbar; sifting through the current data goes in a search bar. When in doubt, ask whether you are offering actions or navigation. [@design-bars p.469; @design-bars pp.480-481] See [Choosing the right bar](choosing-a-bar.md).
4. **Lay out the navigation bar.** It sits at the top, below the status bar, and tells people where they are. It holds leading items, a title view and trailing items: `UIBarButtonItem` in UIKit, `.toolbar` in SwiftUI. More than one level deep, the first leading item is the back button; name the title as you would name the screen if it were a book, and use trailing items for the screen's critical actions; in a modal, the trailing item should probably be Done. [@design-bars pp.470-473] **Not in the book:** code for the items and any API for the title view, large title or prompt; see [Navigation bars](navigation-bars.md).
5. **If the structure is flat → add a tab bar.** Each tab is one mode of the app, at the bottom of the screen, with both an image and a title. Aim for fewer than five tabs: more brings up a More button, a sign to rethink the top level. Keep the set and order of tabs stable from one launch to the next. [@design-bars pp.475-476] **Not in the book:** a tab bar API, and what the More button holds; see [Tab bars](tab-bars.md).
6. **Place the screen's actions by size class.** At compact width, a toolbar is easy to reach and hard to miss; at regular width, put the actions in the navigation bar, which is more prominent there. Never show a toolbar together with a tab bar, unless the toolbar is a keyboard input accessory. [@design-bars p.481; @design-bars p.488] **Not in the book:** where the actions go on a compact screen that has a tab bar; see the bullet on [Choosing the right bar](choosing-a-bar.md). Toolbar content is on [Toolbars](toolbars.md).
7. **Keep the bars sparse.** Next to a back button, add no other leading item; if you need that item, consider a toolbar instead. The author keeps trailing items to three at compact width and four at regular width. Strive for glyphs or text, not a mix, and use glyphs with care, since they draw more attention. [@design-bars pp.485-486] **Not in the book:** an item limit for toolbars; see the bullet on [Choosing the right bar](choosing-a-bar.md).
8. **Give search a search bar.** If anything in the app is searchable, use a search bar, usually right below the navigation bar, not a plain text field. It can be pinned or collapsed, carry clear and cancel buttons and a placeholder, and show a results view of its own once focused. [@design-bars pp.481-483] See [Search](search.md).
9. **Mark what a tap will do.** Show a right chevron on a row only when it pushes a screen, never when it presents one modally. Segmented controls and toolbars look like navigation but organize, filter or act on the current context. [@design-navigation pp.467-468] See [Navigation structure](navigation-structure.md). When a modal is the right choice is on [Modality](modality.md).
10. **Keep the tapped row selected until the pop (UIKit).** Leave the row highlighted while its detail is on screen, and let the highlight fade as people come back. Table and collection view controllers and SwiftUI's `List` do this for you; for a table view you added yourself, the book prints `animateDeselectionOfSelectedRow(in:)`. [@design-navigation pp.464-466] **Not in the book:** where to call it, and a collection view version; see [Keeping the selected row highlighted](row-selection-on-pop.md).
11. **Consider rethinking the structure for iPad.** Design for "a lot of space" and "limited space", not for devices, and branch on the horizontal size class, not on `userInterfaceIdiom`, which would fire the large-screen navigation even in the small Slide Over window. At regular width a split view with a sidebar keeps a flat structure and saves taps; at compact width the tab bar returns. UIKit: `UISplitViewController` with `setViewController(_:for:)`, including a `UITabBarController` for `.compact`. SwiftUI: read `horizontalSizeClass` from the environment. [@design-navigation pp.461-464; @design-devices pp.583-584] **Not in the book:** the SwiftUI sample's `SplitView()` is never defined, and the compact tab bar's tabs are not wired up; see [Navigation on iPad](navigation-on-ipad.md). No sidebar API is named; see [Sidebars](sidebars.md). The size-class checks are on [Adapt with size classes, not device checks](size-classes.md).

## Done when

- Nobody has to guess: titles say where people are, and there is always a clear way back. [@design-navigation p.458]
- Each bar does one job, and no screen shows a toolbar next to a tab bar, except as an input accessory. [@design-bars p.481; @design-bars p.488]
- Each tab, if there is a tab bar, has an image and a title, and the count stays under five where it can, as the book aims. [@design-bars p.475]
- In a Slide Over window on iPad, the app shows its compact navigation. [@design-navigation p.464]
- The screens pass [Design review checklist](design-review-checklist.md).

## Since the book

- **iOS 26:** The bars of steps 3 and 4 float above the content on Liquid Glass. The HIG covers the navigation bar on its Toolbars page (a navigation-specific toolbar is "sometimes called a navigation bar"), prefers the standard Back and Close symbols to text labels, and still recommends large titles (`prefersLargeTitles`); see [Navigation bars](navigation-bars.md). ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), checked 2026-12-01)
- **HIG, 2026-03:** Step 4's Done in a modal now has a set place: in a single-view sheet, Cancel goes on the leading edge of the top toolbar and Done on the trailing edge, and a Done button always comes with Cancel or Back. The Toolbars page gives one key action such as Done the `.prominent` style (`UIBarButtonItem.Style.prominent`, iOS 26) on the trailing side; see [Modality](modality.md). ([Apple: Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), [Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: UIBarButtonItem.Style.prominent](https://developer.apple.com/documentation/uikit/uibarbuttonitem/style-swift.enum/prominent), checked 2026-12-01)
- **iOS 26:** Step 5's tab bar floats above the content at the bottom of an iPhone screen; it can minimize on scroll with an attached accessory (`TabBarMinimizeBehavior`, `UITabBarController.MinimizeBehavior`) and hold a dedicated search tab at the trailing end. The HIG still says to avoid overflow, where the trailing tab becomes a More tab; see [Tab bars](tab-bars.md). ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), checked 2026-12-01)
- **iPadOS 18:** On iPad the tab bar sits near the top, shares space with the navigation bar, and can turn into a sidebar (`sidebarAdaptable`, `UITabBarController.Mode.tabSidebar`). For step 11, the HIG now suggests considering this tab bar first, and its sidebar form when the app has more areas than fit in a tab bar; see [Navigation on iPad](navigation-on-ipad.md) and [Sidebars](sidebars.md). ([Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **iPadOS 18:** The iPad tab bar shares space with the navigation bar, and the HIG suggests considering a toolbar and a tab bar in the same horizontal space at the top of an iPad view, which runs against step 6's rule (and the Done when bullet) for iPad; see [Choosing the right bar](choosing-a-bar.md). ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **iOS 26:** For step 7, the HIG prefers simple symbols over text for toolbar items, except for actions such as Edit that symbols do not represent well, which runs against the caution about glyphs. Apple still says not to mix text and icons across items that share a background, and to aim for at most three groups of items; see [Choosing the right bar](choosing-a-bar.md). ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 26:** For step 8's search bar below the navigation bar, the HIG now lists three places for search on iPhone: a tab of the tab bar, a toolbar at the bottom (preferred when there is room) or at the top, where it appears as a button, or a field inline with the content it searches; see [Search](search.md). ([Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)
- **iPadOS 26:** For step 11 and the Slide Over check, the HIG now describes full-screen and windowed apps; windows resize freely, and apps get no indication of the configuration people choose. The system sets size classes from the window configuration and multitasking state, and the HIG still says to decide the layout by size class, not device type; see [Adapt with size classes, not device checks](size-classes.md). ([Apple: Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking), [Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), checked 2026-12-01)
- **iOS 27.1:** Depending on the device and the app's state, the system can move bar content to a vertical bar at the side of the screen, with the status bar changing axis, so the bars of steps 3 to 7 are not always horizontal. Opt a screen out with `preferredVerticalBarBehavior` in UIKit or `toolbarVerticalBehavior(_:)` in SwiftUI, only where horizontal bars serve it better; see [Choosing the right bar](choosing-a-bar.md). ([Apple: preferredVerticalBarBehavior](https://developer.apple.com/documentation/uikit/uiviewcontroller/preferredverticalbarbehavior), [Apple: toolbarVerticalBehavior(_:)](https://developer.apple.com/documentation/swiftui/view/toolbarverticalbehavior(_:)), checked 2026-12-01)

## Related

- [Navigation structure](navigation-structure.md): hierarchical, flat, experience-driven and combined navigation, and the goals
- [Choosing the right bar](choosing-a-bar.md): which bar for which job, item limits and consistency
- [Navigation bars](navigation-bars.md): leading items, title view and trailing items
- [Tab bars](tab-bars.md): tab items, the five-tab limit and stable modes
- [Toolbars](toolbars.md): actions for the current screen and the keyboard accessory
- [Search](search.md): search bars, scope bars and search behavior
- [Sidebars](sidebars.md): the split view's navigation list on large screens
- [Navigation on iPad](navigation-on-ipad.md): split view controllers and the compact fallback
- [Adapt with size classes, not device checks](size-classes.md): why an idiom check picks the wrong layout
- [Keeping the selected row highlighted](row-selection-on-pop.md): the deselection sample
- [Modality](modality.md): when to present instead of push
- [The status bar and home indicator in design](status-bar.md): the bar you leave alone
- [Bar materials and appearance](bar-material-appearance.md) and [Spring loading](spring-loading.md): refinements once the bars are chosen
- [Start an app design from nothing](start-an-app-design.md): the steps before this one
- [Polish an app for iPad](polish-for-ipad.md): turning a scaled-up iPhone app into an iPad app, step by step
