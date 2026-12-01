---
type: topic
title: Half-height sheets and detents
summary: "A sheet that stops halfway keeps the content behind it visible. Build it with sheet detents, not with a custom transition."
aliases: [UISheetPresentationController, detents, half sheet, bottom sheet, half-height sheet, partial sheet]
domains: [design, ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [design-modality pp.503-505, ux-transitions pp.771-772, ux-search pp.710-711]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Half-height sheets and detents

A sheet can stop halfway up the screen. It is still modal, but it leaves the content behind it in view, so the user can change the current context while looking at it [@design-modality p.503]. In UIKit this needs no custom transition: you set detents on the sheet presentation controller every view controller has [@ux-transitions pp.771-772].

## Rules

- If you want to offer editing controls for what is on screen → consider a half-height sheet; the data stays front and center while the controls work on it. Notes shows its Format controls this way. [@design-modality p.503]
- If editable controls don't fit inline in a list of data → put them in a half-height sheet. The book calls it a good compromise that still avoids full modality. [@design-modality pp.503-504]
- Don't write a custom view controller transition for a bottom sheet; UIKit supports one out of the box. [@ux-transitions p.771]
- Configure the sheet through the presented controller's `sheetPresentationController`, a `UISheetPresentationController`: set its `detents`, then present the controller. [@ux-transitions pp.771-772]
- If the interface is immersive, with no navigation bar or tab bar at the top (Maps) → consider placing search in a bottom sheet. [@ux-search pp.710-711]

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

## Related

- [Modal presentation styles](modal-presentation-styles.md): the full-height sheet styles, full screen and popover
- [Modality](modality.md): when a modal is the right choice at all
- [Search](search.md): search in the navigation bar, a tab or a bottom sheet
- [Custom view controller transitions](custom-view-controller-transitions.md): why a bottom sheet needs no custom transition
- [UIPresentationController](uipresentationcontroller.md): the presentation controller that decides a presented view's final frame
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the escape gesture for sheets
