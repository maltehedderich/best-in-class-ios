---
type: api
title: UIPresentationController
summary: Decides the presented view's final frame and owns chrome such as a dimming view, which it fades alongside the transition.
aliases: [UIPresentationController, frameOfPresentedViewInContainerView, presentationTransitionWillBegin, presentationTransitionDidEnd, dimming view, scrim]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-transitions pp.764-768]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIPresentationController

The UIKit class for the presentation side of a transition: chrome that lives outside the two controllers (a dimming view) and the final frame of the presented view. It does not control the animations [@ux-transitions p.764; @ux-transitions p.767]. It is optional; the animator and the delegate are on [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md).

## When to use

- If you want a dimming view during the transition → build it in a presentation controller. [@ux-transitions pp.764-765]
- If the presented view should end somewhere other than the stock frame (half the screen, say) → override the final frame here, not in the animator. [@ux-transitions pp.765-766]
- If frames must follow a size class or trait collection change → read those values here and adjust. [@ux-transitions p.764]
- If a gesture should dismiss the presented view → attach the recognizer here, once the transition is complete. [@ux-transitions p.766]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIPresentationController` | class | Subclass it (no protocol); hook into the presentation lifecycle to add chrome | [@ux-transitions p.765] |
| `presentationController(forPresented:presenting:source:)` | `UIViewControllerTransitioningDelegate` method | The delegate vends your subclass to UIKit | [@ux-transitions p.764] |
| `presentationTransitionWillBegin()` | method to override | Add chrome, such as the dimming view, before the transition | [@ux-transitions p.765] |
| `presentationTransitionDidEnd(_:)` | method to override | Add the swipe-to-dismiss gesture once the transition is complete | [@ux-transitions p.766] |
| `frameOfPresentedViewInContainerView` | `CGRect` property to override | The final frame; the animator finds it in the transitioning context | [@ux-transitions pp.765-766] |
| `containerView`, `presentedViewController` | properties | The container to put chrome in, and the controller being presented | [@ux-transitions p.765] |

## Example

The delegate vends the controller [@ux-transitions pp.764-765], which sets up the dimming view and fades it in with the transition [@ux-transitions p.765]; [full listing](../raw/chapters/ux-transitions.md#p765).

```swift
// Adapted from [@ux-transitions pp.764-765]
func presentationController(forPresented presented: UIViewController, presenting: UIViewController?, source: UIViewController) -> UIPresentationController? {
    // Truncated for clarity
    TransitionPresentationController(presentedViewController: presented, presenting: presenting)
}

override func presentationTransitionWillBegin() {
    guard let container = containerView else { return }
    dimmingView.frame = container.bounds
    dimmingView.alpha = 0.0
    container.insertSubview(dimmingView, at: 0)

    presentedViewController.transitionCoordinator.animate(alongsideTransition: { [weak self] context in
        self?.dimmingView.alpha = 1.0
    }, completion: { [weak self] context in
        if context.isCancelled {
            self?.dimmingView.alpha = 0.0
        }
    })
}
```

The final frame: half the container's width, full height, on the right [@ux-transitions pp.765-766]; [full listing](../raw/chapters/ux-transitions.md#p765).

```swift
// Adapted from [@ux-transitions pp.765-766]
override var frameOfPresentedViewInContainerView: CGRect {
    var presentedViewFrame = CGRect.zero
    guard let containerBounds = containerView?.bounds else { return .zero }

    presentedViewFrame.size = CGSize(width: (containerBounds.size.width/2), height: containerBounds.size.height)
    presentedViewFrame.origin.x = containerBounds.size.width - presentedViewFrame.size.width;
    return presentedViewFrame;
}
```

Swipe to dismiss: after the transition, a pan recognizer goes on the container [@ux-transitions p.766]; [full listing](../raw/chapters/ux-transitions.md#p766).

```swift
// Adapted from [@ux-transitions p.766]
override func presentationTransitionDidEnd(_ completed: Bool) {
    guard let container = containerView,
    transitioningDelegateWantsInteractiveDismissal == true,
    let _ = presentedViewController.transitioningDelegate as? TransitionDelegate else { return }
    // …
    panGesture = UIPanGestureRecognizer(target: self, action: #selector(handleSwipeToDismiss(pan:)))
    panGesture?.maximumNumberOfTouches = 1
    container.addGestureRecognizer(panGesture!)
}
```

## Gotchas

- The final frame comes from here, not from the animator. The animator reads it from the transitioning context. [@ux-transitions pp.765-766]
- The dimming view animation runs through the transition coordinator, so it shares the transition's timing, and its completion closure resets the alpha if the transition was cancelled. [@ux-transitions p.765; @ux-transitions p.767]
- As printed, the sample calls `presentedViewController.transitionCoordinator.animate(…)` with no `?` after `transitionCoordinator`, while the transition coordinator section writes `transitionCoordinator?.animate(…)`. The Example keeps the first form. Not compiled here. [@ux-transitions p.765; @ux-transitions pp.767-768]
- The delegate method is printed with a comment "Truncated for clarity", and the sample's `dimmingView`, `panGesture` and `transitioningDelegateWantsInteractiveDismissal` are not declared on the cited pages. The first sample's closing brace falls on the next page. **Not in the book:** where they are declared. [@ux-transitions pp.764-766]
- **Not in the book:** `handleSwipeToDismiss(pan:)`. p.767 says the handler is at the bottom of the sample's file and updates the interactive transition's progress by how far the user dragged; it is not printed. [@ux-transitions pp.766-767]

## Related

- [Custom view controller transitions](custom-view-controller-transitions.md): when a custom transition pays off, and which objects an effect needs
- [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md): the delegate that vends it, and the animator that reads its frame
- [Transition coordinator](uiviewcontrollertransitioncoordinator.md): the `animate(alongsideTransition:completion:)` call the dimming view uses
- [Half-height sheets and detents](sheets-and-detents.md): a bottom sheet needs no presentation controller of your own
