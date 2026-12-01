---
type: api
title: Transition coordinator
summary: A system-made object that runs your animations alongside a transition, in the same timing, and tells you if an interactive transition was cancelled.
aliases: [transitionCoordinator, UIViewControllerTransitionCoordinator, animate(alongsideTransition:completion:), alongside animation]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-transitions pp.767-771, design-navigation pp.465-466]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Transition coordinator

UIKit makes the transition coordinator and hands it to you; you typically don't create or subclass it. A view controller has one during any presentation or dismissal, on its `transitionCoordinator` property [@ux-transitions p.767]. It runs your animations in the same animation group as the transition, for stock transitions and custom ones, so you do not manage the timing [@ux-transitions p.767; @ux-transitions pp.769-770].

## When to use

- If you want to change the presenting controller's view while a transition runs (the book's sample turns its background red) → animate it through the coordinator. No custom transition or presentation controller is needed. [@ux-transitions p.770]
- If you want custom chrome during the transition → that is the presentation controller's job, and it can animate that chrome. The book's dimming view example is on [UIPresentationController](uipresentationcontroller.md). [@ux-transitions p.767; @ux-transitions p.769]
- If a gesture-driven transition can be cancelled → undo your change in the completion closure when `context.isCancelled` is true. [@ux-transitions p.770; @design-navigation p.466]
- If the animation is the presented view's own motion → that belongs to the [animator](uiviewcontrolleranimatedtransitioning.md), not the coordinator. [@ux-transitions p.767; @ux-transitions pp.770-771]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `transitionCoordinator` | optional property of `UIViewController` | The coordinator of the transition under way | [@ux-transitions p.767] |
| `animate(alongsideTransition:completion:)` | method | Runs your animations with the transition, then the completion closure for clean-up | [@ux-transitions pp.767-768] |
| `animate { … } completion: { … }` | method, label omitted | The same call as the book's helper prints it, with the label omitted | [@design-navigation p.466] |
| `UIViewControllerTransitionCoordinatorContext` | protocol | The context both closures receive: done, cancelled, interruptible and more | [@ux-transitions p.768] |
| `context.isCancelled` | property | True when an interactive transition was cancelled | [@ux-transitions p.770; @design-navigation p.466] |

## Example

The plain form, with the two closures [@ux-transitions pp.767-768]:

```swift
// Adapted from [@ux-transitions pp.767-768]
transitionCoordinator?.animate(alongsideTransition: { context in
    // These animations will happen alongside the transition
}, completion: { context in
    // Perform any clean up
})
```

Turn the presenting view red during the transition, and fade it back to the grouped background when it ends. If the transition was cancelled, the completion closure restores the color at once [@ux-transitions p.770]; [full listing](../raw/chapters/ux-transitions.md#p770).

```swift
// Adapted from [@ux-transitions p.770]
transitionCoordinator?.animate(alongsideTransition: { context in
    self.tv.backgroundColor = .red
}, completion: { context in
    if context.isCancelled {
        self.tv.backgroundColor = .systemGroupedBackground
    } else {
        UIView.animate(withDuration: 0.25, delay: 0.0, options: .curveEaseOut) {
            self.tv.backgroundColor = .systemGroupedBackground
        } completion: { finished in
        }
    }
})
```

The book's deselect-on-pop helper uses the same call to fade a table row's highlight and reselect it on cancel: see [Keeping the selected row highlighted](row-selection-on-pop.md) [@design-navigation pp.465-466].

## Gotchas

- Two spellings: pp.767-768 and p.770 print `animate(alongsideTransition:completion:)` with its labels; the helper on p.466 calls `coordinator.animate { … } completion: { … }` with the first label left out. [@ux-transitions pp.767-768; @ux-transitions p.770; @design-navigation p.466]
- The closures receive a `UIViewControllerTransitionCoordinatorContext`; the animator's context is a different type, `UIViewControllerContextTransitioning`, with a similar job. [@ux-transitions p.768]
- The red-background sample's `tv` is not declared on the cited pages (the text says "presenting controller's view"). **Not in the book:** what `tv` is. [@ux-transitions p.770]
- **Not in the book:** a rule for where to call it. pp.767-768 and p.770 do not say in which method the call goes, and the call site of the helper on pp.465-466 is not printed. One printed call site, inside a presentation controller, is on [UIPresentationController](uipresentationcontroller.md). [@ux-transitions pp.767-768; @ux-transitions p.770; @design-navigation pp.465-466]
- The book's helper reads `self.transitionCoordinator` in a `guard` and returns when it is `nil`. [@design-navigation pp.465-466]

## Since the book

- **Book gap:** Apple names no fixed call site either. `transitionCoordinator` returns a coordinator only while a presentation or dismissal is in progress (UIKit also checks the ancestors) and `nil` otherwise, so read it from code that runs during the transition. Apple prefers it to making the same changes in `viewWillAppear(_:)`. ([Apple: transitionCoordinator](https://developer.apple.com/documentation/uikit/uiviewcontroller/transitioncoordinator), [Apple: UIViewControllerTransitionCoordinator](https://developer.apple.com/documentation/uikit/uiviewcontrollertransitioncoordinator), checked 2026-12-01)

## Related

- [Custom view controller transitions](custom-view-controller-transitions.md): which objects an effect needs, and when the coordinator alone is enough
- [Keeping the selected row highlighted](row-selection-on-pop.md): the deselect-on-pop helper that uses this call
- [UIPresentationController](uipresentationcontroller.md): fades its dimming view through the coordinator
- [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md): the animator, for the presented view's own motion
