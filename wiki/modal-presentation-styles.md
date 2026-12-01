---
type: topic
title: Modal presentation styles
summary: "Sheet styles, full screen and popover differ in how much they cover and how they are dismissed. A full-screen presentation has no built-in way out."
aliases: [modalPresentationStyle, overFullScreen, formSheet, Form Sheets, Fullscreen, Popover, page sheet, cross dissolve, modal transition style]
domains: [design, ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [design-modality pp.501-503, ux-transitions pp.756-758, ux-transitions p.761, ux-transitions p.768, ux-transitions p.772]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Modal presentation styles

Once a screen should be modal, its style decides how much of the screen it covers and how the user gets out of it [@design-modality p.502]. In UIKit you pick a style by assigning it to the presented view controller's `modalPresentationStyle`; the stock styles need no further customization [@ux-transitions pp.756-757]. A separate transition style changes how the controller animates on the way [@ux-transitions p.758]. Whether to present modally at all is on [Modality](modality.md).

## Rules

- If the style takes the whole screen (full screen) → add a close button; the presentation has no exit of its own. [@design-modality pp.501-502]
- If the content under the presented controller must stay visible (a blur, a see-through view) → use `overFullScreen`. The other full-screen style removes the views beneath, and you need no custom transition for this. [@ux-transitions p.757; @ux-transitions p.772]
- If you want the content centered at a size you choose → use `formSheet` and override `preferredContentSize`. It only differs from a page sheet in a regular horizontal and vertical size class. [@ux-transitions p.757]
- Use `currentContext` only over a view controller whose `definesPresentationContext` is `true`; the new controller covers that one's content. [@ux-transitions p.757]
- Combine a transition style with a presentation style where it helps; many of them work together (a page sheet with a cross dissolve, for example). The partial page curl needs a full-screen presentation. [@ux-transitions p.758]
- Try each stock style before you write a custom transition; when a custom one is worth it is on [Custom view controller transitions](custom-view-controller-transitions.md). [@ux-transitions p.758]
- If you write a custom transition → set `.custom`; the setup is on [Custom view controller transitions](custom-view-controller-transitions.md). [@ux-transitions p.757; @ux-transitions p.768]

## How it works

How the kinds of modal look to the user [@design-modality p.502]:

| Kind | Covers | Way out | Page |
|---|---|---|---|
| Automatic, page and form sheets | Not the whole view: a sheet with rounded edges | Slide it down to dismiss; recent iOS versions add a little padding at its top | [@design-modality p.502] |
| Full screen | The whole view | None built in: add a close button | [@design-modality p.502] |
| Popover | Usually a small part of the screen; the book calls it the "tool tip" of iOS, found mostly on iPadOS | not shown | [@design-modality p.502] |

The UIKit values the book lists [@ux-transitions p.757]:

| `modalPresentationStyle` | What it does | Page |
|---|---|---|
| `automatic` | The system picks the most fitting style | [@ux-transitions p.757] |
| `currentContext` | Presents over the content of the controller whose `definesPresentationContext` is `true` | [@ux-transitions p.757] |
| `none` | No further adaptation happens | [@ux-transitions p.757] |
| `fullScreen` | Covers the entire screen and removes the views underneath | [@ux-transitions p.757; @ux-transitions p.772] |
| `pageSheet` | The classic card: covers most of the screen, not all, with rounded top edges | [@ux-transitions p.757] |
| `formSheet` | Centers the content; looks like `pageSheet` unless both size classes are regular (an iPad not sharing its screen); size it with `preferredContentSize` | [@ux-transitions p.757] |
| `overFullScreen` | Like `fullScreen`, but the views underneath stay | [@ux-transitions p.757] |
| `custom` | Your own transition objects run the presentation | [@ux-transitions p.757] |

The presentation style tells the system where the controller begins and where it ends up; the transition style tells it how to animate on the way, such as a cross dissolve or the page curl that suits reading apps [@ux-transitions p.758]. The design chapter counts the remaining styles, such as showing content over a given context or a custom transition, as mostly programming details [@design-modality p.503].

## Pitfalls

- Stock full-screen presentation removes the views beneath the presented controller. A blur or a transparent view then has nothing to hint at, which gives odd results. [@ux-transitions p.772]
- p.756 prints `myViewController.modalPresentationStyle == .fullScreen`, a comparison where the text means an assignment. [@ux-transitions p.756]
- p.772 names the style by its Objective-C name, `UIModalPresentationOverFullScreen`; p.757 prints `overFullScreen`. [@ux-transitions p.757; @ux-transitions p.772]
- The book disagrees with itself on custom transitions: p.768 says to start one with `.custom`, while the sample on p.761 sets `.overFullScreen` together with a custom `transitioningDelegate`. [@ux-transitions p.761; @ux-transitions p.768]
- Page and form sheets can adapt and present a little differently, but neither covers the whole view. [@design-modality p.502]
- **Not in the book:** p.758 describes cross dissolve and the partial page curl, but prints neither the property that sets a transition style nor its values. [@ux-transitions p.758]
- **Not in the book:** the cited pages print no code for presenting a popover or anchoring it. The share sheet sample anchors its popover with `popoverPresentationController?.sourceItem`; see [The share sheet](share-sheet.md). [@design-modality p.502]
- **Not in the book:** the cited pages show these styles in UIKit only; they name no SwiftUI way to present a sheet, a full-screen modal or a popover. Samples elsewhere use `.sheet(isPresented:)` ([ux-quick-look p.682](../raw/chapters/ux-quick-look.md#p682)) and `.fullScreenCover(item:)` ([Safari view controller](safari-view-controller.md)) without discussing styles; no SwiftUI popover appears. [@ux-transitions pp.756-758]

## How to test

- The book's sample project shows every presentation style in `CVCTFig1View.swift` and every transition style in `CVCTFig2View.swift`; try them all to get a feel for them. [@ux-transitions pp.757-758]
- Present a blurred or translucent controller full screen: with `fullScreen` the content underneath goes away, with `overFullScreen` it shows through. [@ux-transitions p.772]

## Since the book

- **iOS 18:** For most view controllers, `automatic` now maps to `formSheet` (to `pageSheet` before iOS 18); some system view controllers map it to another style. ([Apple: UIModalPresentationStyle.automatic](https://developer.apple.com/documentation/uikit/uimodalpresentationstyle/automatic), checked 2026-12-01)
- **iOS 26:** Sheets adopt Liquid Glass with a larger corner radius. In a regular-width, regular-height size class, a form sheet is centered over a layer with a Liquid Glass effect, and a page sheet over a dimming layer. Check content near the rounder corners, and remove custom backgrounds from sheets and popovers. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: UIModalPresentationStyle.formSheet](https://developer.apple.com/documentation/uikit/uimodalpresentationstyle/formsheet), [Apple: UIModalPresentationStyle.pageSheet](https://developer.apple.com/documentation/uikit/uimodalpresentationstyle/pagesheet), checked 2026-12-01)
- **Apple docs:** In a compact-height size class (an iPhone in landscape), `pageSheet` and `formSheet` behave like `fullScreen`, so there a sheet does cover the whole view. ([Apple: UIModalPresentationStyle.pageSheet](https://developer.apple.com/documentation/uikit/uimodalpresentationstyle/pagesheet), [Apple: UIModalPresentationStyle.formSheet](https://developer.apple.com/documentation/uikit/uimodalpresentationstyle/formsheet), checked 2026-12-01)
- **Book gap:** Set the transition style with `modalTransitionStyle` before presenting; the default is `coverVertical`, and `crossDissolve` and `partialCurl` are values of `UIModalTransitionStyle`. `partialCurl` needs the `fullScreen` presentation style, and anything else raises an exception. ([Apple: modalTransitionStyle](https://developer.apple.com/documentation/uikit/uiviewcontroller/modaltransitionstyle), [Apple: UIModalTransitionStyle.partialCurl](https://developer.apple.com/documentation/uikit/uimodaltransitionstyle/partialcurl), checked 2026-12-01)
- **Book gap:** For a popover, set `modalPresentationStyle` to `.popover` and anchor it through `popoverPresentationController` (`sourceItem`, `sourceView`). In a compact environment it behaves like `formSheet`; the HIG says to avoid popovers in compact views and use a sheet there. ([Apple: UIModalPresentationStyle.popover](https://developer.apple.com/documentation/uikit/uimodalpresentationstyle/popover), [Apple: Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers), checked 2026-12-01)
- **Book gap:** SwiftUI presents with `sheet(isPresented:onDismiss:content:)`, `fullScreenCover(isPresented:onDismiss:content:)` and `popover(isPresented:attachmentAnchor:arrowEdge:content:)`; `presentationSizing(_:)` (iOS 18) picks `form` or `page` sizing for a sheet. ([Apple: fullScreenCover](https://developer.apple.com/documentation/swiftui/view/fullscreencover(ispresented:ondismiss:content:)), [Apple: presentationSizing](https://developer.apple.com/documentation/swiftui/view/presentationsizing(_:)), [Apple: PresentationSizing](https://developer.apple.com/documentation/swiftui/presentationsizing), [Apple: popover(isPresented:attachmentAnchor:arrowEdge:content:)](https://developer.apple.com/documentation/swiftui/view/popover(ispresented:attachmentanchor:arrowedge:content:)), checked 2026-12-01)
- **iOS 27:** In SwiftUI, `navigationTransition(_:)` with `crossFade` makes a sheet fade in over the content instead of moving up. ([Apple: crossFade](https://developer.apple.com/documentation/swiftui/navigationtransition/crossfade), checked 2026-12-01)

## Related

- [Modality](modality.md): whether to present modally, and the exit every modal needs
- [Half-height sheets and detents](sheets-and-detents.md): a sheet that stops partway up the screen
- [Custom view controller transitions](custom-view-controller-transitions.md): the objects behind `.custom`, and when a stock style is enough
- [Reducing modality on iPad](reducing-modality-on-ipad.md): why the popover and the modal often give way to inline content on iPad
- [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md): the transitioning delegate, animators and interactive transitions
