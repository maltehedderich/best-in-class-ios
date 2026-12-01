---
type: topic
title: Pointer support
summary: "Stock controls already behave with the pointer. Audit padding and custom controls, and give each the effect that fits it: highlight, lift or hover."
aliases: [hoverEffect, onHover, pointer, cursor, trackpad, mouse, pointer effects, highlight effect, lift effect, test the pointer in Simulator]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [ipad]
sources: [ux-pointer pp.897-904, ux-pointer pp.907-913]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Pointer support

The iPadOS pointer is a circle about the size of a fingertip, around 19 points, that morphs into the shape of the control it moves over. It extends touch input instead of copying the precise macOS arrow, because iPadOS controls were built for fingers [@ux-pointer pp.897-899; @ux-pointer p.913]. Stock controls get most pointer behavior for free, so the work is mainly an audit plus effects for custom controls [@ux-pointer pp.900-902].

## Rules

- Audit the app by using it with a pointer. Most controls already behave, but not all, and some need padding fixes. [@ux-pointer p.900]
- Start with bar button items, segmented controls and menu controllers: they get pointer effects automatically, so check that each has comfortable padding around it under the pointer. [@ux-pointer p.901]
- If a button-like control is wider than what it shows (a text control stretched to the container's width to center its text) → give the pointer a narrower width so the effect hugs the text. [@ux-pointer pp.900-901]
- Check the trackpad gestures: scroll views take a two-finger pinch, table views take two-finger swipes on rows. They usually work unless the views are heavily customized. [@ux-pointer pp.901-902]
- Decide whether controls that get no effect automatically, such as buttons, should have one, and give custom controls the right effect, or none. [@ux-pointer p.902]
- Pick the effect that fits the element: lift suits controls that already have a background, hover suits larger elements where morphing into their shape would feel jarring. The book's slide adds size and transparency criteria for each effect (table below). [@ux-pointer pp.903-904]
- Don't add pointer effects to every table row or button. Rows and large buttons already have generous tap targets, which is why they show no effect by default. [@ux-pointer p.911]
- Reach for custom pointer shapes or hover responses where they make an element's purpose clearer, such as an arrow accessory that says the selection will rotate. [@ux-pointer pp.899-900; @ux-pointer p.902; @ux-pointer p.913]
- In SwiftUI, use `.hoverEffect(.highlight)` or `.hoverEffect(.lift)`. There is no hover case; build that effect with `.onHover`. [@ux-pointer pp.907-908]
- If an element should appear only while the pointer is near it (Safari's address bar) → animate it in the pointer interaction's enter and exit callbacks in UIKit, or track hover with `.onHover` in SwiftUI. UIKit code: [UIPointerInteraction](uipointerinteraction.md). [@ux-pointer pp.909-910]
- If people should drag across items to select them → a collection view that is not a list and supports the bulk selection gesture gets band selection for free; other views need more, see [Band selection](band-selection.md). [@ux-pointer pp.908-909]

## How it works

The pointer has a shape, which can be any Bezier path plus accessories, and content effects, which change the element under it. When it enters a button's content area it turns from a circle into the button's shape, which tells people what they are about to click; in some places it also snaps to elements [@ux-pointer pp.898-900; @ux-pointer p.902]. UIKit exposes this through `UIPointerInteractionDelegate`, which can respond to pointer events, vend shapes and animate alongside the pointer [@ux-pointer p.902].

| Effect | Use for | What people see | Book's example | Page |
|---|---|---|---|---|
| Highlight | Small elements, transparent background | The pointer becomes the control's background, with parallax as it moves and a slight scale on click | Tab bar items | [@ux-pointer pp.903-904] |
| Lift | Small elements, opaque background | The element scales up a little and gets a shadow | App icons in the Dock | [@ux-pointer pp.903-904] |
| Hover | Larger elements, where morphing would feel jarring | Like a hover effect on the web; tint, scale and shadow can be set; pairs with a custom shape | A Calendar discard sheet | [@ux-pointer pp.903-904] |
| Automatic | Any | The system chooses | not shown | [@ux-pointer p.903] |

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Effect on a view | `UIPointerStyle` (a `UIPointerEffect` plus a shape) returned from a `UIPointerInteractionDelegate`; a plain `UIView` has no pointer interaction until you add one | `.hoverEffect(.highlight)`, `.hoverEffect(.lift)` | [@ux-pointer p.904; @ux-pointer p.907] |
| Hover effect | Offered; code not shown | `.onHover` plus an animated background | [@ux-pointer pp.903-904; @ux-pointer pp.907-908] |
| Reveal on hover | Animator in the enter and exit callbacks | `.onHover` | [@ux-pointer pp.909-910] |
| Band selection | Free in qualifying collection views, else `UIBandSelectionInteraction` | Not available, as far as the author knows | [@ux-pointer pp.908-909] |

## Implementation

The UIKit samples (an interaction on a plain view, the button opt-in, custom shapes, reveal on hover) are on [UIPointerInteraction](uipointerinteraction.md).

### SwiftUI

The stock highlight and lift effects [@ux-pointer p.907]:

```swift
Button("Highlight") {

}
.buttonStyle(.plain)
.hoverEffect(.highlight)

Button("Lift") {

}
.buttonStyle(.borderedProminent)
.hoverEffect(.lift)
```

A hover effect built from `.onHover`: the background turns gray while the pointer is over the button [@ux-pointer p.908]:

```swift
Button("Hover") {

}
.buttonStyle(.plain)
.padding()
.background {
    hoverBackground.cornerRadius(8.0)
}
.onHover { isHovering in
    withAnimation {
        hoverBackground = isHovering ? .gray : .clear
    }
}
```

## Pitfalls

- An effect sized to the whole control looks wrong when the control is wider than its content; the book's About sheet highlighted a full-width bar instead of the line of text. [@ux-pointer pp.900-901]
- **Not in the book:** p.901 shows the narrower-width fix only as before-and-after screenshots; it prints no API or code for it. [@ux-pointer p.901]
- **Not in the book:** the hover sample animates `hoverBackground`, whose declaration p.908 does not print. [@ux-pointer p.908]
- **Not in the book:** the SwiftUI pages cover `.hoverEffect` and `.onHover` only; they print no SwiftUI way to change the pointer's shape. [@ux-pointer pp.907-908]
- Band selection arrived in iOS 15 and grew in iOS 16; the book knows of no SwiftUI version. [@ux-pointer pp.908-909]

## How to test

- In Simulator, click the circle icon at the top right of the window: your Mac's trackpad or mouse becomes the iPad pointer. Press Escape to go back to touch. [@ux-pointer pp.911-912]
- Move the pointer over every control. Look for effects wider than their content, missing padding, and custom controls with no effect or the wrong one. [@ux-pointer pp.900-902]
- With a trackpad, pinch with two fingers in scroll views and swipe with two fingers on table rows. [@ux-pointer pp.901-902]

## Since the book

- **iPadOS 26:** The highlight effect now draws a Liquid Glass shape between the pointer and the control; iPadOS applies it by default to bar buttons, tab bars, segmented controls and edit menus. Lift (scale, a shadow and a specular highlight) is the default for standalone Liquid Glass controls, app icons and Control Center buttons. The HIG's matching rule: highlight for a group of controls in a Liquid Glass container, lift for a standalone Liquid Glass control or a small element with an opaque background, hover for large elements. ([Apple: Pointing devices](https://developer.apple.com/design/human-interface-guidelines/pointing-devices), checked 2026-12-01)
- **HIG, 2026-10:** The HIG now describes the pointer's default shape as an arrow, not the book's fingertip-sized circle; it still changes to system or custom shapes, such as the I-beam over text. ([Apple: Pointing devices](https://developer.apple.com/design/human-interface-guidelines/pointing-devices), checked 2026-12-01)
- **Xcode 27:** Simulated devices run in the new Device Hub. Apple's article on interacting with an iPad app there maps clicks to taps and names no control that turns the Mac's pointer into an iPad pointer, so the book's Simulator steps are no longer documented. ([Apple: Xcode updates](https://developer.apple.com/documentation/updates/xcode), [Apple: Interacting with your app in Device Hub](https://developer.apple.com/documentation/xcode/interacting-with-your-app-in-device-hub), checked 2026-12-01)
- **Book gap:** The HIG gives padding numbers for the audit: about 12 points around elements with a bezel, about 24 points around the visible edges of elements without one. Make the hit regions of adjacent custom bar buttons touch, so the highlight does not vanish between them. ([Apple: Pointing devices](https://developer.apple.com/design/human-interface-guidelines/pointing-devices), checked 2026-12-01)
- **Book gap:** SwiftUI's `pointerStyle(_:)` is not available on iOS or iPadOS (Apple lists it for visionOS), and on iPadOS `HoverEffect` still offers `automatic`, `highlight` and `lift`, with `hoverEffect(_:isEnabled:)` since iOS 17. In UIKit a `UIPointerShape` defines the shape of custom pointers; Apple recommends `UIPointerShape.roundedRect(_:radius:)` for any shape a rounded rectangle can express. ([Apple: pointerStyle(_:)](https://developer.apple.com/documentation/swiftui/view/pointerstyle(_:)), [Apple: HoverEffect](https://developer.apple.com/documentation/swiftui/hovereffect), [Apple: hoverEffect(_:isEnabled:)](https://developer.apple.com/documentation/swiftui/view/hovereffect(_:isenabled:)), [Apple: UIPointerShape](https://developer.apple.com/documentation/uikit/uipointershape-swift.enum), checked 2026-12-01)

## Related

- [UIPointerInteraction](uipointerinteraction.md): the UIKit API, button opt-in, custom shapes and reveal on hover
- [Band selection](band-selection.md): drag-to-select across collection views and custom grids
- [Hardware keyboard support](hardware-keyboard-support.md): shortcuts and keyboard navigation, the other iPad input
- [Polish an app for iPad](polish-for-ipad.md): where pointer work fits in the iPad routine
- Checklists that use this page: [iPad readiness checklist](ipad-readiness-checklist.md)
