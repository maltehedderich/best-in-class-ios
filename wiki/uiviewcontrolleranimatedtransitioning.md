---
type: api
title: Transitioning delegate and animators
summary: The transitioning delegate vends an animator, which sets the duration and moves the views, and optionally a percent-driven controller for interactive dismissal.
aliases: [UIViewControllerTransitioningDelegate, transitioningDelegate, UIViewControllerAnimatedTransitioning, animateTransition, transitionDuration, completeTransition, UIPercentDrivenInteractiveTransition, interactionControllerForDismissal, UIViewControllerContextTransitioning, animator, interactive dismissal]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-transitions pp.759-764, ux-transitions pp.768-771]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Transitioning delegate and animators

The UIKit objects behind a custom modal transition. The transitioning delegate is required: it vends the other objects to UIKit. The animator is optional: it animates the presented view and decides how long that takes. It does not decide where the view ends up [@ux-transitions pp.760-761]. When and why to write a custom transition is on [Custom view controller transitions](custom-view-controller-transitions.md).

## When to use

- If the presented view needs its own motion (coming up from a corner, a spring) → vend an animator from the delegate. No presentation controller is needed for that. [@ux-transitions pp.770-771]
- If a gesture should drive the dismissal → vend a `UIPercentDrivenInteractiveTransition` from the delegate and supply the progress. [@ux-transitions p.760; @ux-transitions p.763]
- If the final frame or a dimming view is the goal → that is a [presentation controller](uipresentationcontroller.md), not an animator. [@ux-transitions pp.761-762]
- If you only want to change the presenting view while the transition runs → use the [transition coordinator](uiviewcontrollertransitioncoordinator.md). [@ux-transitions p.770]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `transitioningDelegate` | property of the presented `UIViewController` | Tells UIKit you supply a custom transition | [@ux-transitions p.761] |
| `UIViewControllerTransitioningDelegate` | protocol | What your delegate conforms to; it vends animators, interactive controllers and presentation controllers | [@ux-transitions p.760] |
| `UIViewControllerAnimatedTransitioning` | protocol | What an animator adopts; it drives the custom animation and picks the duration | [@ux-transitions pp.760-761] |
| `animateTransition(using:)` | method | Where the animation runs | [@ux-transitions p.762] |
| `transitionDuration(using:)` | method, returns `TimeInterval` | The length of the transition | [@ux-transitions p.762] |
| `UIViewControllerContextTransitioning` | protocol | The context handed to the animator: container view, controllers, views, final frames | [@ux-transitions pp.761-762; @ux-transitions p.768] |
| `containerView`, `viewController(forKey:)`, `view(forKey:)` | context members | The container, the controllers and the views, for `.from` and `.to` | [@ux-transitions p.762] |
| `transitionWasCancelled` | context property | Whether the transition was cancelled | [@ux-transitions p.763] |
| `completeTransition(_:)` | context method | Called at the end of the animation, with whether it succeeded | [@ux-transitions p.763] |
| `UIPercentDrivenInteractiveTransition` | class | UIKit's object that does most of the interactive work; you supply the progress | [@ux-transitions p.763] |
| `interactionControllerForDismissal(using:)` | delegate method | Returns the interactive controller for dismissal, or `nil` | [@ux-transitions pp.763-764] |
| `presentationController(forPresented:presenting:source:)` | delegate method | Vends a `UIPresentationController` | [@ux-transitions p.764] |

## Example

The presenting controller keeps the delegate and sets it, together with a presentation style, on the controller it presents [@ux-transitions pp.760-761]; [full listing](../raw/chapters/ux-transitions.md#p761). The kick-off in two assignments is on [Custom view controller transitions](custom-view-controller-transitions.md).

```swift
// Adapted from [@ux-transitions p.761]
let vc = createDemoController()
vc.transitioningDelegate = customTransitionDelegate
vc.modalPresentationStyle = .overFullScreen
present(vc, animated: true, completion: nil)
```

Inside `animateTransition(using:)`, the flow is: get the views and the container from the context, put the views in their starting spot, then animate them [@ux-transitions p.762]. The last step ends the transition in the completion closure [@ux-transitions p.763]; [full listing](../raw/chapters/ux-transitions.md#p762).

```swift
// Adapted from [@ux-transitions pp.762-763]
let containerView = transitionContext.containerView
let fromVC = transitionContext.viewController(forKey: .from)
let toVC = transitionContext.viewController(forKey: .to)
let fromView = transitionContext.view(forKey: .from)
let toView = transitionContext.view(forKey: .to)
// …
UIView.animate(withDuration: transitionDuration(using: transitionContext), delay: 0.0, usingSpringWithDamping: 0.8, initialSpringVelocity: 0.9, options: .curveEaseOut) {
    if self.isPresenting {
        toView?.frame = toViewEndingFrame
        fromVC?.view.frame = containerFrame
    } else {
        fromView?.frame = fromViewEndingFrame
    }
} completion: { done in
    let succeeded = !transitionContext.transitionWasCancelled
    // …
    transitionContext.completeTransition(succeeded)
}
```

For interactive dismissal, the delegate vends the percent-driven object [@ux-transitions pp.763-764]; [full listing](../raw/chapters/ux-transitions.md#p763).

```swift
// Adapted from [@ux-transitions pp.763-764]
func interactionControllerForDismissal(using animator: UIViewControllerAnimatedTransitioning) -> UIViewControllerInteractiveTransitioning? {
    guard demoedUseCase == .interactiveAnimatorAndPresentationController else { return nil }
    return interactiveAnimator
}
```

## Gotchas

- You typically need a strong reference to the delegate; the author typically keeps it on the presenting controller. [@ux-transitions p.760]
- The animator does not choose the final frame. The presentation controller does, and the frame reaches the animator through the context. [@ux-transitions p.761; @ux-transitions pp.769-770]
- Style: p.761's sample sets `.overFullScreen` and p.768 says a custom transition starts with `.custom`. The book does not reconcile them. See [Modal presentation styles](modal-presentation-styles.md). [@ux-transitions p.761; @ux-transitions p.768]
- Start frame: the text says the view comes up from the bottom right (pp.759-760), but the printed starting origin uses the container's width for both x and y (p.762). The listing is not changed here. [@ux-transitions pp.759-762]
- The animation block uses `toViewEndingFrame`, `containerFrame` and `fromViewEndingFrame`, and the starting-frame code uses `toViewBeginningFrame`. The pages print no declaration for them. **Not in the book:** where they come from (the text only says the final frame arrives by way of the presentation controller). [@ux-transitions pp.762-763; @ux-transitions pp.769-770]
- `interactiveAnimator` in that sample is a property the pages never declare. The text only says to keep a `UIPercentDrivenInteractiveTransition` on the delegate and vend it later. [@ux-transitions pp.763-764]
- **Not in the book:** the interactive controller's setup and the pan handler that updates its progress. p.764 says the sample does this in the presentation controller, whose page lists what it leaves out: [UIPresentationController](uipresentationcontroller.md). [@ux-transitions pp.763-764]
- The animator's context is `UIViewControllerContextTransitioning`; the coordinator's closures get a `UIViewControllerTransitionCoordinatorContext`. They are two types with similar jobs. [@ux-transitions p.768]
- Use only the objects the effect needs; a presentation controller is superfluous for custom motion alone. [@ux-transitions pp.768-769; @ux-transitions pp.770-771]

## Since the book

- **Book gap:** The context reports the frames itself: `finalFrame(for:)` returns the ending frame of a view controller's view and `initialFrame(for:)` the starting one. To drive an interactive transition, call `update(_:)` on the `UIPercentDrivenInteractiveTransition` with the completion percentage while tracking the gesture, then `finish()` or `cancel()` once it crosses your threshold. ([Apple: finalFrame(for:)](https://developer.apple.com/documentation/uikit/uiviewcontrollercontexttransitioning/finalframe(for:)), [Apple: update(_:)](https://developer.apple.com/documentation/uikit/uipercentdriveninteractivetransition/update(_:)), checked 2026-12-01)

## Related

- [Custom view controller transitions](custom-view-controller-transitions.md): when a custom transition is worth it, and the kick-off
- [UIPresentationController](uipresentationcontroller.md): the final frame, the dimming view and the swipe-to-dismiss gesture
- [Transition coordinator](uiviewcontrollertransitioncoordinator.md): animations alongside the transition without an animator
- [Modal presentation styles](modal-presentation-styles.md): `.custom` versus `.overFullScreen`
