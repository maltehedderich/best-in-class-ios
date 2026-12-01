---
type: topic
title: Spring loading
summary: "Let a drag held over a bar item, button or custom view activate it, so people can navigate while they carry something."
aliases: [UISpringLoadedInteractionSupporting, UISpringLoadedInteraction, spring-loaded, hover to activate, drag hover tap]
domains: [design]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [design-bars pp.486-487, tech-drag-and-drop pp.1134-1135]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Spring loading

Spring loading works together with drag and drop: holding dragged content over a control activates it, as a tap would [@tech-drag-and-drop p.1134]. It exists so people can still navigate in the middle of a drag, for example to pop a view off a navigation stack [@tech-drag-and-drop p.1134]. The design chapter suggests spring-loaded bar items to drive power-user flows [@design-bars p.486]. Drag and drop itself is on [Drag and drop](drag-and-drop.md).

## Rules

- If people would benefit from going back, or from triggering an action, by dragging something onto a bar item → make sure the item supports spring loading. `UIBarButtonItem` adopts `UISpringLoadedInteractionSupporting`. [@design-bars pp.486-487]
- Lean on the stock controls: various UIKit controls, buttons among them, conform to `UISpringLoadedInteractionSupporting` out of the box. [@tech-drag-and-drop p.1134]
- If a custom view should act when a drag hovers over it → add a `UISpringLoadedInteraction` to the view and handle the activation in its closure. [@tech-drag-and-drop p.1134]

## How it works

The user drags something onto a spring-loaded item and holds it there. After a moment, about a second in the book's demo, the item blinks and activates [@design-bars p.486; @tech-drag-and-drop p.1135]. While the drag hovers, a highlight shape appears around the item to show it is about to activate [@tech-drag-and-drop p.1135]. A spring-loaded back button then pops the view off the navigation stack, the same as a tap [@tech-drag-and-drop p.1135].

## Implementation

The cited pages show no SwiftUI code for spring loading.

### UIKit

A custom view gets the behavior from an interaction [@tech-drag-and-drop p.1134]:

```swift
let spring = UISpringLoadedInteraction { interaction, context in
    // Handle interaction
}
view.addInteraction(spring)
```

## Pitfalls

- **Not in the book:** how to switch spring loading on for a `UIBarButtonItem` or a button. The pages say the types adopt the protocol, but print no property or call that enables it. [@design-bars pp.486-487; @tech-drag-and-drop p.1134]
- **Not in the book:** what the interaction's closure should do. The sample's body is a comment, and the back-button demo, `DragDropFig3ViewController.swift`, is not printed. [@tech-drag-and-drop pp.1134-1135]

## How to test

- Drag something over a spring-loaded back button and hold it there: after about a second the button blinks and the view pops off the navigation stack. The book's sample project shows this in `DragDropFig3ViewController.swift`. [@tech-drag-and-drop p.1135]

## Since the book

- **Book gap:** A type that adopts `UISpringLoadedInteractionSupporting`, such as `UIBarButtonItem`, takes part in spring loading while its `isSpringLoaded` property is `true`. ([Apple: isSpringLoaded](https://developer.apple.com/documentation/uikit/uispringloadedinteractionsupporting/isspringloaded), checked 2026-12-01)
- **Book gap:** In SwiftUI, `springLoadingBehavior(_:)` with `.enabled` lets a view, such as a button that reveals a list of folders, activate when people pause on it with dragged content. ([Apple: springLoadingBehavior](https://developer.apple.com/documentation/swiftui/view/springloadingbehavior%28_:%29), checked 2026-12-01)

## Related

- [Drag and drop](drag-and-drop.md): the drags that spring loading works with, drop zones and multi-item drags
- [Navigation bars](navigation-bars.md): the bar items that can be spring-loaded
- [Polish an app for iPad](polish-for-ipad.md): drag and drop among the other iPad work
- [Navigation structure](navigation-structure.md): hierarchical, flat and experience-driven navigation
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
