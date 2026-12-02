---
type: topic
title: Safe areas
summary: "Keep content and text inside the safe area so the notch, Dynamic Island and home indicator never cover it. The margins differ per device."
aliases: [safe area layout guide, notch, Dynamic Island, home indicator, safe area margins]
domains: [design]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-devices pp.572-575, ux-text pp.942-943]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Safe areas

The safe area is the part of the screen where content can go without being clipped [@design-devices p.573]. Apple added the safe area layout guide and margins when the notch arrived, so that nobody puts content under it [@design-devices p.573]. Hardware keeps changing (the notch then, the Dynamic Island as the book was written), and the safe area spares you from guessing where text would be hidden [@ux-text p.942]. The chapter's wider aim: don't interfere with the parts of the device and the system that iOS users already know [@design-devices p.572].

## Rules

- Design inside the safe area; within it you can lay content out as you like without clipping. [@design-devices p.573]
- Expect the safe area margins to differ between iPhones. A design that follows them mostly stops caring whether a device has a home indicator or a home button. [@design-devices pp.573-575]
- Place content outside the safe area only for immersion, which almost always means media or games. [@design-devices p.575]
- Respect the safe area layout guides and margins wherever you show text, so that no hardware feature covers it. [@ux-text p.942]
- In SwiftUI, keep the default: the layout system honors the safe area for you, and you would have to opt out by hand. [@ux-text p.943]
- In UIKit, constrain views to the safe area layout guide, in container views too. [@ux-text p.943]

## How it works

What the safe area keeps clear, per device, as the book's figures show it [@design-devices pp.573-575]:

| Device | The safe area | Page |
|---|---|---|
| iPhone with a notch | Starts below the notch and the status bar, ends above the home indicator | [@design-devices p.573] |
| iPhone with a home indicator | Ends above the strip that holds the indicator | [@design-devices p.574] |
| iPhone with a home button (SE) | Effectively the whole screen | [@design-devices p.575] |
| Any device with a navigation bar | Also starts below the bar | [@design-devices p.575] |

The status bar at the top is nearly always present [@design-devices p.575]; hiding or restyling it is a decision of its own, on [The status bar and home indicator in design](status-bar.md).

Hardware is only one reason. The safe area guides also help with multitasking, external displays, Display Zoom, internationalization, and differing resolutions or color spaces [@ux-text pp.942-943].

## Implementation

The cited pages show no SwiftUI code, because SwiftUI applies the safe area without any [@ux-text p.943].

### UIKit

A text view pinned to the safe area layout guide in width, height and center [@ux-text p.943]:

```swift
NSLayoutConstraint.activate([
    textView.widthAnchor.constraint(equalTo: view.safeAreaLayoutGuide.widthAnchor),
    textView.heightAnchor.constraint(equalTo: view.safeAreaLayoutGuide.heightAnchor),
    textView.centerXAnchor.constraint(equalTo: view.safeAreaLayoutGuide.centerXAnchor),
    textView.centerYAnchor.constraint(equalTo: view.safeAreaLayoutGuide.centerYAnchor)
])
```

## Pitfalls

- **Not in the book:** p.943 mentions the SwiftUI opt-out but neither names its API nor says when to use it. Samples in other chapters call `.ignoresSafeArea()` without explaining it (one is on [Safari view controller](safari-view-controller.md)). [@ux-text p.943]
- **Not in the book:** the margin values of each device; the figures show the safe area only as a colored fill. [@design-devices pp.573-575]
- **Not in the book:** the cited pages name "safe area margins" next to the layout guide, but print no API for the margins. Elsewhere the book reads `view.safeAreaInsets.left` once, unexplained, in a label sample ([a11y-basics p.22](../raw/chapters/a11y-basics.md#p22)). [@design-devices p.573; @ux-text p.942]

## Since the book

- **iOS 27.1:** Reserved regions describe the parts of a view that hardware or the system takes: `occlusion` regions (the Dynamic Island, a camera, window controls) cover content, and `division` regions (the hinge of iPhone Duo) split it. Framework views such as split views and sheets adjust for them; a custom view that places its own content queries them with `reservedRegions(kind:options:)` on `UIView` or `reservedRegions(kind:options:layoutDirectionBehavior:)` on SwiftUI's `GeometryProxy`. ([Apple: UIView.ReservedRegion](https://developer.apple.com/documentation/uikit/uiview/reservedregion), [Apple: ReservedRegion](https://developer.apple.com/documentation/swiftui/reservedregion), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **iOS 26:** The HIG now says to extend full-screen background content beneath sidebars, toolbars and tab bars to fill the screen or window. Where a sidebar or inspector would cover important parts of an image, a background extension effect mirrors and blurs it beneath them (`backgroundExtensionEffect()` in SwiftUI, `UIBackgroundExtensionView` in UIKit). ([Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), [Apple: backgroundExtensionEffect](https://developer.apple.com/documentation/swiftui/view/backgroundextensioneffect%28%29), checked 2026-12-01)
- **Book gap:** SwiftUI's opt-out is `ignoresSafeArea(_:edges:)` (iOS 14), which extends a view into the safe area for the given `SafeAreaRegions` and edges, for example so a background reaches the screen edges. ([Apple: ignoresSafeArea](https://developer.apple.com/documentation/swiftui/view/ignoressafearea%28_:edges:%29), checked 2026-12-01)
- **Book gap:** Without Auto Layout, read the raw values from a view's `safeAreaInsets`; a container view controller that covers part of a child adds to the child's safe area with `additionalSafeAreaInsets`. The HIG Layout page prints no per-device margins. ([Apple: Positioning content relative to the safe area](https://developer.apple.com/documentation/uikit/positioning-content-relative-to-the-safe-area), [Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo bars at the side make the safe area uneven; lay out with safe areas so controls on either edge, including another app's in Split View, never cover content. Extend a hero or background image under a vertical bar with `backgroundExtensionEffect()` or `UIBackgroundExtensionView`. When the device folds, prefer an even number of grid columns and small shifts over rearranging the screen. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), checked 2026-12-02)

## Related

- [The status bar and home indicator in design](status-bar.md): leaving the status bar alone, and a blur where content scrolls under it
- [Designing for iPad](ipad-design.md): multitasking windows, the other reason layouts must follow their space
- [Text that works](text-principles.md): the other rules for text that holds up on every display
- [Layouts that survive large text](dynamic-type-layout.md): scroll views and stacks for text that outgrows the screen
- [Status bar and home indicator preferences](system-chrome-preferences.md): overriding the status bar and home indicator preferences
