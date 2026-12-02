---
type: topic
title: Custom view controller transitions
summary: "Write a custom transition only when a stock style or sheet detents cannot do the job, build only the objects the effect needs, and keep it from getting in the way."
aliases: [custom transition, view controller transition, matchedGeometryEffect, transitioning context]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-transitions pp.752-756, ux-transitions pp.758-761, ux-transitions pp.767-774]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Custom view controller transitions

In UIKit, every time one view controller presents another, a view controller transition takes place. Most are modal; a navigation controller pushes and pops instead [@ux-transitions pp.752-753]. A custom transition replaces the stock animation and frames: a photo in Photos grows from its spot in the grid, and a card in the App Store's Today tab opens into a full-screen story [@ux-transitions pp.753-754]. The API is UIKit only; in SwiftUI the closest tool is `.matchedGeometryEffect` [@ux-transitions p.752; @ux-transitions pp.772-773].

## Rules

- Learn the stock presentation and transition styles first. Write a custom transition only when you need full control over where the controller starts, where it ends and how it moves. [@ux-transitions p.758; @ux-transitions p.774]
- If you want a bottom sheet → use sheet detents, not a custom transition. [@ux-transitions p.771]
- If the content under a full-screen presentation must stay visible (a blur, transparency) → use `overFullScreen`, not a custom transition. [@ux-transitions p.772]
- Start from the effect you want and work backwards to the objects it needs. Build only those: extra pieces are work for little payoff. [@ux-transitions pp.768-769; @ux-transitions p.771]
- Keep it from getting in the way. The author's Spend Stack transition took the same time as UIKit's own, so it felt no longer than the stock one; the book counts that among the reasons it worked. [@ux-transitions p.756]
- Aim for a transition that people hardly notice and still enjoy. A gratuitous one gets in the way. [@ux-transitions p.752; @ux-transitions p.755]
- If users may open the wrong item by accident → consider an interactive transition, so a swipe can cancel it before it finishes, as in Photos. Being in control simply feels better, the book argues. [@ux-transitions p.754]
- Consider a custom transition in onboarding or early in the app, where it can impress people, but keep it light: a weighty one there can lose them for good. [@ux-transitions p.771]
- Start the transition in two steps: set the presented controller's `modalPresentationStyle` to `.custom`, then assign your delegate to its `transitioningDelegate`. [@ux-transitions p.768]
- You typically need a strong reference to the transitioning delegate; where the author keeps it is on [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md). [@ux-transitions p.760]
- You typically don't create or subclass the transition coordinator or the transitioning contexts; UIKit hands them to you when you need them. [@ux-transitions p.767]
- In SwiftUI → link the outgoing and incoming views through a namespace with `.matchedGeometryEffect`. SwiftUI presentations work differently, but this is the closest match. [@ux-transitions pp.772-773]

## How it works

The objects, as the book's recap lists them [@ux-transitions pp.769-770]:

| Object | Made by | Job | Page |
|---|---|---|---|
| Transitioning delegate (`UIViewControllerTransitioningDelegate`) | you, required | Vends the other objects to UIKit | [@ux-transitions pp.760-761; @ux-transitions p.769] |
| Animator (`UIViewControllerAnimatedTransitioning`) | you, optional | Animates the presented view and sets the duration. It does not choose the final frame | [@ux-transitions pp.760-761; @ux-transitions p.769] |
| Interactive animation controller | you, optional | Lets a gesture drive the animator; you supply the progress | [@ux-transitions p.760] |
| Presentation controller | you, optional | Supplies the final frame as a `CGRect`, and chrome on the presenting side such as a dimming view | [@ux-transitions pp.760-761; @ux-transitions p.769] |
| Transition coordinator (`transitionCoordinator`) | UIKit | Runs your animations alongside any transition, stock or custom, in the same animation group | [@ux-transitions p.767; @ux-transitions p.769] |
| Transitioning context | UIKit | Reports the container view, the controllers, where the views end up, and whether the transition is done, cancelled or interruptible | [@ux-transitions p.768; @ux-transitions p.770] |

Which objects an effect needs:

| Effect | Build | Page |
|---|---|---|
| Change the presenting view during the transition (a red background) | Nothing but a call on the transition coordinator | [@ux-transitions p.770] |
| Custom motion for the presented view | A delegate that vends an animator; no presentation controller | [@ux-transitions pp.770-771] |
| A dimming view during the transition | A delegate that vends a presentation controller | [@ux-transitions pp.760-761] |
| A sheet that stops partway up | Nothing custom: sheet detents | [@ux-transitions pp.771-772] |
| Keep the content under a full-screen presentation | Nothing custom: `overFullScreen` | [@ux-transitions p.772] |

The transitioning context is how the frame from the presentation controller reaches the animator [@ux-transitions pp.769-770]. The author's Spend Stack opened Settings as a centered card over a blurred list instead of a sheet; it worked because it was playful, as useful as the stock one and no longer [@ux-transitions pp.755-756].

## Implementation

The cited pages show no SwiftUI code: pp.772-773 name `.matchedGeometryEffect` and a namespace only.

### UIKit

The author typically keeps the delegate on the presenting controller, and two assignments start the transition [@ux-transitions p.760; @ux-transitions p.768]. What the delegate vends is on [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md).

```swift
// Adapted from [@ux-transitions p.760; @ux-transitions p.768]
private let myCustomTransitioningDelegate = CustomTransitionDelegate()
// …
myViewController.modalPresentationStyle = .custom
myViewController.transitioningDelegate = myCustomTransitioningDelegate
```

## Pitfalls

- A common misconception: the animator does not decide where the presented view ends up. The presentation controller supplies the final frame, and the animator reads it from the transitioning context. [@ux-transitions p.761; @ux-transitions pp.769-770]
- The book names two presentation styles to start a custom transition with, `.custom` and `.overFullScreen`; both are on [Modal presentation styles](modal-presentation-styles.md#pitfalls). [@ux-transitions p.761; @ux-transitions p.768]
- There are two context types: the animator receives a `UIViewControllerContextTransitioning`, the coordinator's closures a `UIViewControllerTransitionCoordinatorContext`. They do much the same under different names. [@ux-transitions p.768]
- The API is confusing at first: some objects are yours, some are UIKit's, and you need only some of them. The author suggests rereading the section and working through his sample project. [@ux-transitions pp.758-759; @ux-transitions p.769]
- **Not in the book:** the code that turns the drag into the interactive transition's progress. p.767 says it sits at the bottom of the sample's presentation controller file, but does not print it. [@ux-transitions p.767]
- **Not in the book:** pp.772-773 print no `.matchedGeometryEffect` code and do not say how it combines with SwiftUI's own presentations. [@ux-transitions pp.772-773]

VoiceOver dismissal of a custom-transition sheet is on [Dismissing modals with VoiceOver](accessible-modal-dismissal.md).

## How to test

- Start the transition and swipe it back before it finishes: an interactive transition should cancel, as tapping the wrong photo in Photos does. [@ux-transitions p.754]
- Compare the custom transition with the stock one it replaces: does it get in the way? The book's Spend Stack transition worked partly because it took no longer than UIKit's. [@ux-transitions p.756]

## Since the book

- **iOS 18:** A systemwide zoom transition gives the grow-from-the-thumbnail effect without a custom transition, and people can grab, slow or reverse it at any time. In UIKit, set the presented controller's `preferredTransition` to `zoom(options:sourceViewProvider:)`; in SwiftUI, apply `navigationTransition(_:)` with `zoom(sourceID:in:)` to the destination and `matchedTransitionSource(id:in:)` to the source, in a `NavigationStack` or a sheet. ([Apple: Enhancing your app with fluid transitions](https://developer.apple.com/documentation/uikit/enhancing-your-app-with-fluid-transitions), [Apple: navigationTransition(_:)](https://developer.apple.com/documentation/swiftui/view/navigationtransition(_:)), checked 2026-12-01)
- **Book gap:** `matchedGeometryEffect(id:in:properties:anchor:isSource:)` links only the geometry of views that share an id in a namespace: when one is inserted as another is removed, SwiftUI interpolates their frames, while the usual transitions decide how each is drawn. Exactly one view in the group should be the source. ([Apple: matchedGeometryEffect](https://developer.apple.com/documentation/swiftui/view/matchedgeometryeffect(id:in:properties:anchor:issource:)), checked 2026-12-01)

## Related

- [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md): the delegate, the animator's duration and animation, interactive dismissal
- [UIPresentationController](uipresentationcontroller.md): final frame, dimming view and the swipe-to-dismiss gesture
- [Transition coordinator](uiviewcontrollertransitioncoordinator.md): animations alongside a stock or custom transition
- [Modal presentation styles](modal-presentation-styles.md): the stock styles to try first, and transition styles such as cross dissolve
- [Half-height sheets and detents](sheets-and-detents.md): the bottom sheet that needs no custom transition
- [Micro animations](micro-animations.md): purpose and timing of smaller animations
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the exit a custom presentation owes VoiceOver users
- [Navigation bars](navigation-bars.md): what goes in a navigation bar and how its items move per size class
