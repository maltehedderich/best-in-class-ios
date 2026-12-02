---
type: topic
title: Half-height sheets and detents
summary: "A sheet that stops halfway keeps the content behind it visible. Build it with sheet detents, not with a custom transition."
aliases: [UISheetPresentationController, detents, half sheet, bottom sheet, half-height sheet, partial sheet]
domains: [design, ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [design-modality pp.503-505, ux-transitions pp.771-772, ux-search pp.710-711]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Half-height sheets and detents

A sheet can stop halfway up the screen. It is still modal, but it leaves the content behind it in view, so the user can change the current context while looking at it [@design-modality p.503]. In UIKit this needs no custom transition: you set detents on the sheet presentation controller every view controller has [@ux-transitions pp.771-772].

## Rules

- If you want to offer editing controls for what is on screen → consider a half-height sheet; the data stays front and center while the controls work on it. Notes shows its Format controls this way. [@design-modality p.503]
- If editable controls don't fit inline in a list of data → put them in a half-height sheet. The book calls it a good compromise that still avoids full modality. [@design-modality pp.503-504]
- Don't write a custom view controller transition for a bottom sheet; UIKit supports one out of the box. [@ux-transitions p.771]
- Configure the sheet through the presented controller's `sheetPresentationController`, a `UISheetPresentationController`: set its `detents`, then present the controller. [@ux-transitions pp.771-772]
- In an immersive interface such as Maps, a bottom sheet can hold search; when to choose it is on [Search](search.md). [@ux-search pp.710-711]

## How it works

- A presentation controller can decide the frame the presented view ends up in. At a high level, that is all detents do: they set how high or low the sheet stops. [@ux-transitions p.772]
- In Maps, the bottom sheet holds the Search Maps field with Favorites and My Guides below it, under the map. [@ux-search p.711]
- The book treats the half-height sheet as the middle ground between inlining controls and a modal that hides the screen; whether to go modal at all is on [Modality](modality.md). [@design-modality pp.503-504]

How presentation controllers work in general is on [Custom view controller transitions](custom-view-controller-transitions.md) and [UIPresentationController](uipresentationcontroller.md).

## Implementation

The cited pages show no SwiftUI code for sheets or detents.

### UIKit

The book presents a plain view controller as a bottom sheet [@ux-transitions pp.771-772] ([full listing](../raw/chapters/ux-transitions.md#p771)):

```swift
// Adapted from [@ux-transitions pp.771-772]
let vc = UIViewController()
vc.view.backgroundColor = .purple
if let sheet = vc.sheetPresentationController {
    sheet.detents = detents
}
self.present(vc, animated: true, completion: nil)
```

## Pitfalls

- A half-height sheet is still modal in presentation, even though it doesn't hide the whole view. [@design-modality p.503]
- **Not in the book:** `detents` in the sample is a value the pages never print. They name no detent values and do not say how to choose the sheet's height. [@ux-transitions pp.771-772]
- **Not in the book:** the cited pages do not say how the user dismisses a half-height sheet, or whether the content behind it stays interactive while the sheet is up. [@design-modality p.503; @ux-transitions pp.771-772]

VoiceOver dismissal of a bottom sheet is on [Dismissing modals with VoiceOver](accessible-modal-dismissal.md).

## Since the book

- **iOS 26:** Sheets adopt Liquid Glass with a larger corner radius. Half sheets are inset from the edge of the display so content peeks through beneath them, and turn more opaque when expanded to full height. Check content near the rounder corners and in the gap around an inset sheet. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **Book gap:** The system detents are `.medium()` (about half the screen, inactive in compact height) and `.large()`; `custom(identifier:resolver:)` (iOS 16) computes another height. `detents` defaults to `[.large()]` and lists detents from smallest to largest. The HIG says to include a grabber (`prefersGrabberVisible`) in a resizable sheet and to support swiping down to dismiss. ([Apple: UISheetPresentationController.Detent.medium()](https://developer.apple.com/documentation/uikit/uisheetpresentationcontroller/detent/medium()), [Apple: detents](https://developer.apple.com/documentation/uikit/uisheetpresentationcontroller/detents), [Apple: custom(identifier:resolver:)](https://developer.apple.com/documentation/uikit/uisheetpresentationcontroller/detent/custom(identifier:resolver:)), [Apple: Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), checked 2026-12-01)
- **Book gap:** By default a noninteractive dimming view sits under the sheet at every detent. Set `largestUndimmedDetentIdentifier` (to `.medium`, say) to leave the content behind undimmed and interactive up to that detent. ([Apple: largestUndimmedDetentIdentifier](https://developer.apple.com/documentation/uikit/uisheetpresentationcontroller/largestundimmeddetentidentifier), checked 2026-12-01)
- **Book gap:** In SwiftUI, set detents on the sheet's content with `presentationDetents(_:)` (iOS 16), let people use the view behind with `presentationBackgroundInteraction(_:)` (iOS 16.4), and show the grabber with `presentationDragIndicator(_:)`. ([Apple: presentationDetents](https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:)), [Apple: presentationBackgroundInteraction](https://developer.apple.com/documentation/swiftui/view/presentationbackgroundinteraction(_:)), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo's outer display a sheet's bars are vertical by default; turn that off with `toolbarVerticalBehavior(_:)` or `preferredVerticalBarBehavior`. On the inner display its toolbar is horizontal for a centered or leading sheet and vertical for a trailing one; choose the place with `presentationPlacement(_:)` or `preferredPlacement` (both iOS 27). Sheets, alerts and context menus move clear of the fold on their own. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), [Apple: presentationPlacement(_:)](https://developer.apple.com/documentation/swiftui/view/presentationplacement(_:)), [Apple: preferredPlacement](https://developer.apple.com/documentation/uikit/uisheetpresentationcontroller/preferredplacement), checked 2026-12-02)

## Related

- [Modal presentation styles](modal-presentation-styles.md): the full-height sheet styles, full screen and popover
- [Modality](modality.md): when a modal is the right choice at all
- [Search](search.md): search in the navigation bar, a tab or a bottom sheet
- [Custom view controller transitions](custom-view-controller-transitions.md): why a bottom sheet needs no custom transition
- [UIPresentationController](uipresentationcontroller.md): the presentation controller that decides a presented view's final frame
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the escape gesture for sheets
- [Navigation on iPad](navigation-on-ipad.md): the iPad structure the book asks you to consider, a split view with a sidebar at regular width
