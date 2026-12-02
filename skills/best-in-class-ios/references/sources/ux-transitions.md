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

## Summary

Custom view controller transitions in UIKit: how modal presentation styles and transition styles work out of the box, and which objects to write when full control is needed. It centers on `UIViewControllerTransitioningDelegate`, `UIViewControllerAnimatedTransitioning`, `UIPercentDrivenInteractiveTransition` and `UIPresentationController`, plus the system-made transition coordinator and context. The chapter argues for using only the pieces a given effect needs, and for stock options such as `overFullScreen` and `UISheetPresentationController` detents before a custom transition. It closes with `matchedGeometryEffect` as the nearest SwiftUI analog. It assumes the reader knows basic view controller presentation and `UIView` animation.

## Three Key Takeaways

1. The stock presentation styles cover many cases well, so learn all of them before writing a custom transition. [@ux-transitions p.774]
2. Learn how the transition objects fit together first, since the API is hard to grasp at the start. [@ux-transitions p.774]
3. Custom transitions bring interactivity and delight; find the screens where that pays off. [@ux-transitions p.774]

## Section map

| Section | Page |
|---|---|
| How Transitions Work (not in this build) | 756 |
| How Custom Transitions Work (not in this build) | 758 |
| › The Transitioning Delegate (Required) (not in this build) | 760 |
| › An Animator, Interactive or Not (Optional) (not in this build) | 761 |
| › A Presentation Controller (Optional) (not in this build) | 764 |
| › UIKit Created Objects (not in this build) | 767 |
| › UIViewControllerTransitionCoordinator (not in this build) | 767 |
| › Transitioning Contexts (not in this build) | 768 |
| › Kicking off the Transition (not in this build) | 768 |
| › The High Level View (not in this build) | 769 |
| Tips (not in this build) | 770 |
| › Use Only What You Need (not in this build) | 770 |
| › A Little Onboarding Punch (not in this build) | 771 |
| › The Bottom Sheet and Detents (not in this build) | 771 |
| › Understanding Full Screen Transition Gotchas (not in this build) | 772 |
| › What About SwiftUI? (not in this build) | 772 |
| Three Key Takeaways (not in this build) | 774 |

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
