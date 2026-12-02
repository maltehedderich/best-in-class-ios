---
type: topic
title: Adapt with size classes, not device checks
summary: "Branch layout and navigation on the horizontal size class. An iPad window can be small, so an idiom check can pick the layout meant for a large screen."
aliases: [horizontalSizeClass, userInterfaceIdiom, compact width, regular width, idiom check, adaptive layout]
domains: [design, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-navigation pp.463-464, tech-scenes pp.1216-1217]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Adapt with size classes, not device checks

Running on an iPad does not promise a large screen: in multitasking, or in a window of its own, an iPad app can get very little room [@tech-scenes pp.1216-1217]. A check for the device idiom then picks the layout meant for a big screen. The horizontal size class reports the room the app actually has, so branch on that [@design-navigation pp.463-464]. Use this page whenever code asks "is this an iPad?" to decide on a layout or a navigation structure.

## Rules

- Don't branch layout or navigation on `UIDevice.current.userInterfaceIdiom == .pad`. The book says that is almost never what you want. [@design-navigation p.463; @tech-scenes p.1216]
- Branch on the horizontal size class instead: `traitCollection.horizontalSizeClass` in UIKit, the `horizontalSizeClass` environment value in SwiftUI. [@design-navigation p.463]
- If the horizontal size class is compact → show the tab-based navigation; otherwise show the split view, as the book's sample does. [@design-navigation pp.463-464]
- Build views that adapt and resize with the space they get. In UIKit, use Auto Layout rather than hard-coded frame calculations; in SwiftUI, use `ViewThatFits` and size class information. [@tech-scenes p.1217]
- Treat a layout that only stretches to fill the iPad as baseline effort. Think about iPadOS the way websites think about responsive design. [@design-navigation p.464]
- Expect some fine-tuning; the book says the size class API isn't perfect. [@design-navigation p.464]

## How it works

An idiom check answers which device the app runs on; it promises nothing about the room the app gets [@tech-scenes pp.1216-1217]. When the app is the small Slide Over app on an iPad, an idiom check still selects navigation built for much larger screens [@design-navigation p.464]. The book's figure shows the same on two iPads: two Reminders windows side by side, and Safari in a narrow window next to another app [@tech-scenes p.1217].

The pieces the cited pages print [@design-navigation pp.463-464; @tech-scenes pp.1216-1217]:

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Read the horizontal size class | `traitCollection.horizontalSizeClass` | `@Environment(\.horizontalSizeClass)` | [@design-navigation p.463] |
| Value the sample tests | `.regular` | `.compact` | [@design-navigation pp.463-464] |
| Adapt a layout to its space | Auto Layout | `ViewThatFits`, size classes | [@tech-scenes p.1217] |
| The device check to avoid | `UIDevice.current.userInterfaceIdiom == .pad` | not shown | [@design-navigation p.463; @tech-scenes p.1216] |

`ViewThatFits` has its own page: [ViewThatFits](viewthatfits.md).

## Implementation

### SwiftUI

A root view that reads the size class from the environment and picks its navigation [@design-navigation pp.463-464]:

```swift
struct RootView: View {
    @Environment(\.horizontalSizeClass) var hSizeClass

    var body: some View {
        if hSizeClass == .compact {
            TabView()
        } else {
            SplitView()
        }
    }
}
```

### UIKit

The device check the book warns against [@design-navigation p.463; @tech-scenes p.1216]:

```swift
if UIDevice.current.userInterfaceIdiom == .pad {
    // Do different nav
}
```

The size class check to use instead [@design-navigation p.463]:

```swift
if traitCollection.horizontalSizeClass == .regular {
    // Do different nav
}
```

## Pitfalls

- `SplitView()` in the SwiftUI sample is never introduced; the chapter does not say how that view is built. Split view navigation is on [Navigation on iPad](navigation-on-ipad.md). [@design-navigation pp.463-464]
- **Not in the book:** where the UIKit check runs; the cited pages print only the condition. A sample that updates the screen when the size class changes, with `registerForTraitChanges`, is in the PencilKit chapter: see [PKCanvasView and PKToolPicker](pkcanvasview.md). [@design-navigation pp.463-464]
- **Not in the book:** which size class each multitasking window (Slide Over, a split, a narrow window) reports. [@design-navigation pp.463-464; @tech-scenes pp.1216-1217]

## How to test

- Run the iPad app as the small Slide Over app: it must not show the navigation meant for large screens. [@design-navigation p.464]
- Open the app in a narrow window next to another app: the layout should fit the window, not the iPad. [@tech-scenes p.1217]

## Since the book

- **iPadOS 18:** A tab view can do the compact/regular switch itself: with `sidebarAdaptable` (SwiftUI) or `UITabBarController.Mode.tabSidebar` (UIKit), iPad shows a top tab bar that can turn into a sidebar, and iPhone, or iPad at a compact size, shows the regular tab bar. The HIG says to keep functionality the same as size classes change, and to consider switching from a tab bar to a sidebar in larger spaces. ([Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), [Apple: sidebarAdaptable](https://developer.apple.com/documentation/swiftui/tabviewstyle/sidebaradaptable), [Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), checked 2026-12-01)
- **iPadOS 26:** Windowed apps resize freely, so there are no fixed multitasking widths. The system sets size classes from the device type, the window configuration and the multitasking state, and an app can get every combination of size classes; the HIG says to determine layout by size class, not by device type or orientation. ([Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), [Apple: Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking), checked 2026-12-01)
- **Book gap:** To update when the size class changes in UIKit, register with `registerForTraitChanges(_:handler:)` (iOS 17) for `UITraitHorizontalSizeClass`, or read the trait in a method with automatic trait tracking such as `layoutSubviews()`, which UIKit calls again when the trait changes. In SwiftUI, a view that reads `horizontalSizeClass` from the environment is updated when it changes; Apple says to be prepared for changes while the app runs. ([Apple: registerForTraitChanges](https://developer.apple.com/documentation/uikit/uitraitchangeobservable-67e94/registerfortraitchanges%28_:handler:%29), [Apple: Automatic trait tracking](https://developer.apple.com/documentation/uikit/automatic-trait-tracking), [Apple: horizontalSizeClass](https://developer.apple.com/documentation/swiftui/environmentvalues/horizontalsizeclass), checked 2026-12-01)
- **iOS 27.1:** iPhone Duo runs an app at compact width on its outer display and regular width on its inner display, and resizes it as people fold, rotate or share the display in Split View; a split view expands on the inner display and collapses on the outer one, as between regular and compact. Apple says to build on size classes, size views to their container or scene rather than the screen, and not to base layout on `userInterfaceIdiom` or `UIInterfaceOrientation`. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), checked 2026-12-02)
- **iOS 27.1:** For a primary and a secondary view laid out side by side or stacked (`HStack`, `VStack`) or layered (`ZStack`), `ArrangementView` (SwiftUI) and `UIArrangementViewController` (UIKit) arrange the two by the container's shape and around the fold, in a `split` or `overlay` style, optionally limited to one axis. Keep navigation containers outside it, and don't put it in a list, scroll view or navigation split view. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), [Apple: ArrangementView](https://developer.apple.com/documentation/swiftui/arrangementview), [Apple: UIArrangementViewController](https://developer.apple.com/documentation/uikit/uiarrangementviewcontroller), checked 2026-12-02)

## Related

- [Navigation on iPad](navigation-on-ipad.md): the split view at regular width and the tab bar at compact width
- [Multiple windows](multiple-windows.md): why iPad windows can be small, and the other multi-window tips
- [Designing for iPad](ipad-design.md): thinking in "lots of space" and "limited space" instead of devices
- [Layouts that survive large text](dynamic-type-layout.md): adapting a layout to the text size, the other axis of adaptive layout
- [ViewThatFits](viewthatfits.md): letting SwiftUI pick the first layout that fits
- [AirPrint](airprint.md): printing items and formatters on iPhone and iPad
- [PKCanvasView and PKToolPicker](pkcanvasview.md): the canvas, the tool picker and undo buttons in code
- [Reducing modality on iPad](reducing-modality-on-ipad.md): inline editing instead of modals on iPad
- Playbooks and checklists that use this page: [iPad readiness checklist](ipad-readiness-checklist.md), [Choose navigation and bars for an app](choose-navigation-and-bars.md), [Polish an app for iPad](polish-for-ipad.md)
