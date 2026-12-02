---
type: topic
title: Navigation bars
summary: "A navigation bar says where the user is and holds leading items, a title and trailing items. Put few items in it and move them per size class if needed."
aliases: [UIBarButtonItem, navigation bar, nav bar, title view, bar button position, leading and trailing items, large title]
domains: [design]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-bars pp.470-475, design-bars pp.486-487, design-navigation p.467]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Navigation bars

A navigation bar tells people where they are and helps them navigate. It always sits at the top of the screen, right below the status bar [@design-bars p.470]. It usually works with a navigation controller for hierarchical navigation, but it can also stand alone [@design-bars p.470]. The content of the screen decides which of its three parts you use: leading items, a title view and trailing items [@design-bars pp.470-471].

## Rules

- If the user is more than one level deep in the hierarchy → the first leading item is the back button. [@design-bars p.471]
- In a standalone bar of a modally presented screen → the leading item need not be a back button; the Reminders sheet puts Cancel there. [@design-bars pp.470-471]
- Outside a modal, and as long as the user is not more than one level deep → the leading slot can hold context-specific actions, such as editing a data set. [@design-bars p.471]
- Name the view in the title view, usually with a label. If the content already makes clear where the user is → a title that says it again is redundant. [@design-bars p.471]
- To find the title, treat the view as a book: the name you would give the book is the title. [@design-bars p.471]
- Use the large title format only if it puts the emphasis on the content. If it draws attention away from the content, don't. [@design-bars p.472]
- The title view can hold nearly any view. A segmented control there can flatten navigation, as in Phone's Recents. [@design-bars pp.472-473] The navigation chapter's rule on segmented controls is on [Navigation structure](navigation-structure.md).
- If the trailing items should reinforce the critical actions of the current context → make them actionable items, such as Add or Edit. [@design-bars p.473]
- If the view is presented modally → the trailing item should probably be Done. The author follows Apple's apps and puts Done at the top right in many views, as he is not sure the Human Interface Guidelines give any firm advice. [@design-bars pp.473-474]
- A custom back button image typically doesn't make much sense: people know the chevron from all over iOS. If you make one anyway, supply a matching custom mask image ([Bar materials and appearance](bar-material-appearance.md)). [@design-bars p.487]
- When the layout adapts to size classes → give the bar items a specific position for each size class. Photos in iOS 15 moves its items and even uses a toolbar in some cases. [@design-bars p.487]
- Custom push and pop transitions are fine when they serve the app; the navigation itself stays hierarchical. The book points to Wallet in iOS 15. [@design-bars p.486]

How many items fit, and why not to mix glyph and text items: [Choosing the right bar](choosing-a-bar.md). `UIBarButtonItem` adopts `UISpringLoadedInteractionSupporting` [@design-bars p.487]; when and how to let a held drag activate a bar item is on [Spring loading](spring-loading.md).

## How it works

The parts of a navigation bar, and how the book says to supply them [@design-bars pp.470-474]:

| Part | What goes there | UIKit | SwiftUI |
|---|---|---|---|
| Leading items | The back button; Cancel in a modal; a context action such as editing | `UIBarButtonItem` | `.toolbar` |
| Title view | A label with the view's title, the large title, or another view such as a segmented control | not shown | not shown |
| Trailing items | Add, Edit, Done, or an actionable glyph | `UIBarButtonItem` | `.toolbar` |
| Item prompt | A prompt shown above the title view | not shown | not shown |

The trailing items depend on the context more than any other part [@design-bars p.473]. The navigation bar API is more than a decade old and more flexible than many developers assume: its font, spacing and background material, among other things, can be changed [@design-bars p.474]. The background material and its default behavior are on [Bar materials and appearance](bar-material-appearance.md).

## Examples

- **Reminders, Details sheet:** Cancel, the title Details and Done: a standalone bar in a modal. [@design-bars pp.470-471]
- **Photos, Albums:** a leading plus button above the large title Albums. [@design-bars p.472]
- **Phone, Recents:** a segmented control (All, Missed) as the title view, Edit as the trailing item. [@design-bars p.473]
- **Reminders list:** a Back button, and a circled ellipsis glyph as the actionable trailing item. [@design-bars p.474]
- **Wallet:** a title and one bold add button in the trailing slot, nothing else. [@design-bars p.486]
- **Wallet and Photos in iOS 15:** named for a custom push and pop transition and for per-size-class item placement. The book shows neither. [@design-bars pp.486-487]

## Pitfalls

- The book says the item prompt shows "right about the title view"; it means above it. [@design-bars p.471]
- Two chapters frame a segmented control in the title view differently. The bars chapter says it can help flatten navigation, as in Phone's Recents [@design-bars pp.472-473]; the navigation chapter says segmented controls are not meant for navigation, only for switching data of the current context in and out [@design-navigation p.467].
- **Not in the book:** the chapter names `UIBarButtonItem` and `.toolbar` for the leading and trailing items but prints no code for either, and names no API for the title view, the large title or the item prompt. [@design-bars pp.470-472]
- **Not in the book:** the chapter only says that robust APIs exist for custom push and pop transitions and does not name them; Wallet's transition and Photos' item placement are not shown, so their exact behavior cannot be recovered. [@design-bars pp.486-487] Building custom transitions: [Custom view controller transitions](custom-view-controller-transitions.md).

## Since the book

- **iOS 26:** The HIG has no page of its own for navigation bars; its Toolbars page covers the top toolbar, "sometimes called a navigation bar". Its items sit on Liquid Glass in groups, and the HIG asks for few custom backgrounds and tints, the standard Back and Close symbols rather than text labels, and large titles (`prefersLargeTitles`) to keep people oriented. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), checked 2026-12-01)
- **HIG, 2026-03:** The HIG now gives firm advice for modal views: in a single-view sheet, Cancel goes on the leading edge of the top toolbar and Done on the trailing edge, and a Done button always comes with Cancel or Back. ([Apple: Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), checked 2026-12-01)
- **iOS 26:** Give one key action such as Done the `.prominent` style (`UIBarButtonItem.Style.prominent`) on the trailing side. ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: UIBarButtonItem.Style.prominent](https://developer.apple.com/documentation/uikit/uibarbuttonitem/style-swift.enum/prominent), checked 2026-12-01)
- **Book gap:** The title view is `titleView` on `UINavigationItem`, or a `ToolbarItem` with the `principal` placement in SwiftUI, which takes precedence over `navigationTitle(_:)`. The large title needs `prefersLargeTitles` on the bar and `largeTitleDisplayMode` on the item; in SwiftUI it is `toolbarTitleDisplayMode(_:)`. The item prompt is `prompt`. ([Apple: UINavigationItem](https://developer.apple.com/documentation/uikit/uinavigationitem), [Apple: principal](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/principal), [Apple: UINavigationBar.prefersLargeTitles](https://developer.apple.com/documentation/uikit/uinavigationbar/preferslargetitles), [Apple: toolbarTitleDisplayMode(_:)](https://developer.apple.com/documentation/swiftui/view/toolbartitledisplaymode(_:)), checked 2026-12-01)
- **iOS 26:** A navigation bar can show a subtitle: `subtitle`, `largeTitle` and `largeSubtitle` on `UINavigationItem`; `navigationSubtitle(_:)` and the `subtitle` and `largeSubtitle` toolbar placements in SwiftUI. ([Apple: UINavigationItem.subtitle](https://developer.apple.com/documentation/uikit/uinavigationitem/subtitle), [Apple: largeSubtitle](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/largesubtitle), checked 2026-12-01)
- **iOS 27:** In SwiftUI, `visibilityPriority(_:)` decides which toolbar items move into the overflow menu first when space runs out, `ToolbarOverflowMenu` holds actions that always go there, and the `topBarPinnedTrailing` placement pins an item to the trailing edge. `toolbarMinimizationBehavior(_:for:)` lets the navigation bar minimize on scroll. ([Apple: visibilityPriority](https://developer.apple.com/documentation/swiftui/toolbarcontent/visibilitypriority%28_:%29), [Apple: ToolbarOverflowMenu](https://developer.apple.com/documentation/swiftui/toolbaroverflowmenu), [Apple: SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo the navigation bar's items join a vertical bar at the side. Put Back or Close at the top, then a prominent action such as Done (`topBarPinnedTrailing`, UIKit `pinnedTrailingGroup`); a custom Back or Close is a `cancellationAction` item or goes in `leadingItemGroups`. Prefer symbols: items that show text stay in a horizontal bar. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), checked 2026-12-02)

## Related

- [Choosing the right bar](choosing-a-bar.md): which bar for which job, and the item limits for navigation bars
- [Toolbars](toolbars.md): where actions go when the navigation bar has no room, and at compact size classes
- [Spring loading](spring-loading.md): bar items that activate when a drag hovers over them
- [Bar materials and appearance](bar-material-appearance.md): the bar's background material, and custom back button mask images
- [Navigation structure](navigation-structure.md): the hierarchical navigation that a navigation bar usually carries
- [Custom view controller transitions](custom-view-controller-transitions.md): replacing the push and pop animation
- [Search](search.md): the search bar and where it goes
- [The status bar and home indicator in design](status-bar.md): when to hide the status bar and home indicator
- [Labels, hints and values](accessibility-labels-hints-values.md): the accessibility label an image-only button needs
- [Tint and accent color](tint-and-accent-color.md): where iOS applies the app's tint, such as the back button, and the brand color as a likely fit for it
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
