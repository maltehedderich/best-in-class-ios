---
type: topic
title: Navigation on iPad
summary: "Consider rethinking the iPhone structure for iPad: a split view with a sidebar at regular width, falling back to a tab bar at compact width."
aliases: [UISplitViewController, setViewController, split view controller, master-detail, three-column layout]
domains: [design]
frameworks: [swiftui, uikit]
platforms: [ipad]
sources: [design-navigation pp.461-464]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Navigation on iPad

A structure that works on iPhone may not work as well on iPad, because the screen is much larger even between the largest iPhone and the smallest iPad [@design-navigation p.461]. Many apps keep the iPhone structure anyway; it used to be hard to manage, but size classes, Auto Layout, split view controller improvements and SwiftUI have made a separate structure realistic [@design-navigation p.462]. Choosing the structure itself is on [Navigation structure](navigation-structure.md).

## Rules

- Consider revisiting the iPhone navigation structure for iPad; it may not work quite as well there. An app stretched to fill the space is only the baseline effort. [@design-navigation pp.461-462; @design-navigation p.464]
- Design for iPad the way websites follow responsive design: adapt to the space you get. [@design-navigation p.464]
- If the app uses flat navigation → show a split view at regular width, which keeps the same flat structure, and a tab bar at compact width, where it works better. [@design-navigation pp.462-463]
- In UIKit, give a `UISplitViewController` one view controller per column for regular size (`.primary`, `.supplementary`, `.secondary`) and a tab bar controller for `.compact`, each with `setViewController(_:for:)`. [@design-navigation p.462]
- Branch the navigation on the horizontal size class, not on `UIDevice.current.userInterfaceIdiom == .pad`, which the book says is almost never what you want. An app in a small Slide Over window is still on an iPad and would get navigation meant for a large screen. The code for both frameworks is on [Adapt with size classes](size-classes.md). [@design-navigation pp.463-464]

## How it works

The book's split view sets these columns [@design-navigation p.462]:

| Size | Column | Controller in the sample |
|---|---|---|
| Regular | `.primary` | `masterVC` |
| Regular | `.supplementary` | `suppVC` |
| Regular | `.secondary` | `detailVC` |
| Compact | `.compact` | `tabVC`, a `UITabBarController` |

Photos shows the result. At full width on iPad it has a sidebar (For You, People, Places, Favorites, Recents, Search, then Utilities and My Albums) beside the All Photos grid. In a narrow window over Settings, the same app shows a bottom tab bar with All Photos, For You, Albums and Search [@design-navigation p.463]. Both layouts are flat navigation; only the control changes with the width [@design-navigation pp.462-463]. What the sidebar can hold is on [Sidebars](sidebars.md).

## Implementation

The SwiftUI sample on these pages, a `TabView()` or a `SplitView()` picked by the horizontal size class, is on [Adapt with size classes](size-classes.md) [@design-navigation pp.463-464]. The cited pages show no SwiftUI split view.

### UIKit

A split view with three columns at regular width and a tab bar controller at compact width [@design-navigation p.462]:

```swift
// Adapted from [@design-navigation p.462]
let splitVc = UISplitViewController()

let masterVC = UIViewController()
let suppVC = UIViewController()
let detailVC = UIViewController()

// For regular size
splitVc.setViewController(masterVC, for: .primary)
splitVc.setViewController(suppVC, for: .supplementary)
splitVc.setViewController(detailVC, for: .secondary)

// For compact size
let tabVC = UITabBarController()
splitVc.setViewController(tabVC, for: .compact)
```

## Pitfalls

- The book declares `splitVc` and then calls `splitVC`, and prints `. supplementary` with a stray space. The snippet uses the declared name and `.supplementary`. [@design-navigation p.462]
- A size-class check is not perfect either: sometimes the layout needs fine-tuning. Still, never assume an iPad check is enough. [@design-navigation p.464]
- **Not in the book:** the sample creates the controller with a plain `UISplitViewController()`; p.462 does not say whether the supplementary column or the compact fallback needs a particular split view style. [@design-navigation p.462]
- **Not in the book:** how the compact tab bar controller gets its tabs, and how they map to the sidebar's items when the size class changes. [@design-navigation pp.462-463]
- **Not in the book:** `SplitView()` in the SwiftUI sample is never defined, so the chapter shows no SwiftUI split view. [@design-navigation pp.463-464]

## How to test

- Run the app as the small Slide Over window on iPad: it should show the compact navigation, not the layout meant for a full screen. [@design-navigation p.464]
- Compare with Photos: a sidebar at full width, a tab bar in a narrow window. [@design-navigation p.463]

## Related

- [Adapt with size classes, not device checks](size-classes.md): the size-class checks in UIKit and SwiftUI, and why an idiom check fails
- [Sidebars](sidebars.md): what a sidebar holds, nesting, and the show and hide toggle
- [Navigation structure](navigation-structure.md): hierarchical, flat or experience-driven, and why to use stock controls
- [Tab bars](tab-bars.md): the compact-width fallback
- [Designing for iPad](ipad-design.md): iPad as its own design, multitasking and narrow windows
- [Polish an app for iPad](polish-for-ipad.md): the iPad work in order, navigation included
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
