---
type: source
id: ux-transitions
title: "Custom View Controller Transitions"
book: ux
pages: [752, 774]
frameworks: [uikit, swiftui]
ingested: 2026-11-30
---

# Custom View Controller Transitions

Raw text: [raw/chapters/ux-transitions.md](../raw/chapters/ux-transitions.md) · Digest: [meta/digests/ux-transitions.json](../meta/digests/ux-transitions.json)

## Summary

Custom view controller transitions in UIKit: how modal presentation styles and transition styles work out of the box, and which objects to write when full control is needed. It centers on `UIViewControllerTransitioningDelegate`, `UIViewControllerAnimatedTransitioning`, `UIPercentDrivenInteractiveTransition` and `UIPresentationController`, plus the system-made transition coordinator and context. The chapter argues for using only the pieces a given effect needs, and for stock options such as `overFullScreen` and `UISheetPresentationController` detents before a custom transition. It closes with `matchedGeometryEffect` as the nearest SwiftUI analog. It assumes the reader knows basic view controller presentation and `UIView` animation.

## Three Key Takeaways

1. The stock presentation styles cover many cases well, so learn all of them before writing a custom transition. [@ux-transitions p.774]
2. Learn how the transition objects fit together first, since the API is hard to grasp at the start. [@ux-transitions p.774]
3. Custom transitions bring interactivity and delight; find the screens where that pays off. [@ux-transitions p.774]

## Section map

| Section | Page |
|---|---|
| [How Transitions Work](../raw/chapters/ux-transitions.md#p756) | 756 |
| [How Custom Transitions Work](../raw/chapters/ux-transitions.md#p758) | 758 |
| › [The Transitioning Delegate (Required)](../raw/chapters/ux-transitions.md#p760) | 760 |
| › [An Animator, Interactive or Not (Optional)](../raw/chapters/ux-transitions.md#p761) | 761 |
| › [A Presentation Controller (Optional)](../raw/chapters/ux-transitions.md#p764) | 764 |
| › [UIKit Created Objects](../raw/chapters/ux-transitions.md#p767) | 767 |
| › [UIViewControllerTransitionCoordinator](../raw/chapters/ux-transitions.md#p767) | 767 |
| › [Transitioning Contexts](../raw/chapters/ux-transitions.md#p768) | 768 |
| › [Kicking off the Transition](../raw/chapters/ux-transitions.md#p768) | 768 |
| › [The High Level View](../raw/chapters/ux-transitions.md#p769) | 769 |
| [Tips](../raw/chapters/ux-transitions.md#p770) | 770 |
| › [Use Only What You Need](../raw/chapters/ux-transitions.md#p770) | 770 |
| › [A Little Onboarding Punch](../raw/chapters/ux-transitions.md#p771) | 771 |
| › [The Bottom Sheet and Detents](../raw/chapters/ux-transitions.md#p771) | 771 |
| › [Understanding Full Screen Transition Gotchas](../raw/chapters/ux-transitions.md#p772) | 772 |
| › [What About SwiftUI?](../raw/chapters/ux-transitions.md#p772) | 772 |
| [Three Key Takeaways](../raw/chapters/ux-transitions.md#p774) | 774 |

## Notes

- The sample on p.761 sets `modalPresentationStyle = .overFullScreen` together with a custom `transitioningDelegate`, while p.768 says a custom transition needs `.custom`. [@ux-transitions pp.761-768]
- The code on p.756 compares with `==` where an assignment is meant. [@ux-transitions p.756]
- The text names the style `UIModalPresentationOverFullScreen` (Objective-C spelling) on p.772 and `overFullScreen` on p.757. [@ux-transitions pp.757-772]
- The text on p.761 types the animator's context as `UIViewControllerContextTransitioning`; p.768 names the coordinator's context `UIViewControllerTransitionCoordinatorContext`. They are two different types. [@ux-transitions pp.761-768]
- The start-frame code for presenting on p.762 uses the container width for both x and y, while the text on p.759 says the view comes from the bottom right. [@ux-transitions pp.759-762]

## Derived pages

<!-- generated:derived -->
- [Custom view controller transitions](../wiki/custom-view-controller-transitions.md) (updated) · topic · pp.752-756, pp.758-761, pp.767-774
- [Half-height sheets and detents](../wiki/sheets-and-detents.md) (updated) · topic · pp.771-772
- [Modal presentation styles](../wiki/modal-presentation-styles.md) (updated) · topic · pp.756-758, p.761, p.768, p.772
- [Transition coordinator](../wiki/uiviewcontrollertransitioncoordinator.md) · api · pp.767-771
- [Transitioning delegate and animators](../wiki/uiviewcontrolleranimatedtransitioning.md) · api · pp.759-764, pp.768-771
- [UIPresentationController](../wiki/uipresentationcontroller.md) · api · pp.764-768
<!-- /generated:derived -->
