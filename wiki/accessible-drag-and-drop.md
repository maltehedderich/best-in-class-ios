---
type: topic
title: Accessible drag and drop
summary: "Name drag sources and drop points with location descriptors so VoiceOver offers them in the Actions rotor. Table and collection views supply them with their built-in drag and drop."
aliases: [UIAccessibilityDragging, accessibilityDragSourceDescriptors, accessibilityDropPointDescriptors, UIAccessibilityLocationDescriptor, VoiceOver drag and drop, Drag Item action]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-scenarios p.303, a11y-scenarios pp.307-311, a11y-scenarios pp.314-318]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessible drag and drop

VoiceOver offers drags the way it offers custom actions: in the Actions rotor, under a name you supply or a default one such as "Drag Item" [@a11y-scenarios p.307]. What the accessibility engine needs from the app are locations: where a drag can start and where a drop can land. You hand them over as location descriptors [@a11y-scenarios pp.307-308]. The book calls these APIs UIKit-only as of iOS 15 [@a11y-scenarios p.303].

## Rules

- Understand custom actions first: drags reach VoiceOver users through the same Actions rotor. [@a11y-scenarios p.307]
- For each view that can start a drag (`UIDragInteraction`), assign a `UIAccessibilityLocationDescriptor` to its `accessibilityDragSourceDescriptors`. [@a11y-scenarios pp.308-310]
- For each view that accepts a drop (`UIDropInteraction`), assign one to its `accessibilityDropPointDescriptors`. [@a11y-scenarios pp.308-310]
- Name each descriptor for its action. VoiceOver announces the name when the user is about to start the drag ("Drag Number 1", "Drop Numbers"). [@a11y-scenarios p.310; @a11y-scenarios p.314]
- Leave out the point in most cases: without one, the engine uses the center of the view. Pass a point when the view has more than one drag point or drop zone. [@a11y-scenarios p.310; @a11y-scenarios p.315]
- If a subview covers the drag source (a label as large as the view) → take it out of accessibility and make the view itself the element; otherwise the label swallows the drag. If you can't, pass the label as the descriptor's view. [@a11y-scenarios pp.314-315]
- If one view has several drag points or drop zones → create one descriptor per location, each with its point, and assign them all in the array. [@a11y-scenarios pp.315-316]
- If you use the built-in drag and drop of a table or collection view → UIKit supplies the descriptors. You can still supply your own, for example with a better-suited name when the default drags aren't descriptive enough. [@a11y-scenarios pp.316-317]
- If a descriptor has to be computed when the engine asks for it → override the property instead of assigning it. [@a11y-scenarios p.311]
- Expose every drag and drop to the rotor, and test each area that uses `UIDragInteraction` or `UIDropInteraction`. [@a11y-scenarios p.318]

## How it works

`UIAccessibilityDragging` is an informal protocol: an extension on `NSObject`, available since iOS 11, so any `UIView` or `UIAccessibilityElement` has its two properties [@a11y-scenarios p.308].

| Property | Type | Describes | Page |
|---|---|---|---|
| `accessibilityDragSourceDescriptors` | `[UIAccessibilityLocationDescriptor]?` | Where drags can begin in the object | [@a11y-scenarios p.308] |
| `accessibilityDropPointDescriptors` | `[UIAccessibilityLocationDescriptor]?` | Where a drop can occur in the object | [@a11y-scenarios p.308] |

A location descriptor answers "what and where" with three parts [@a11y-scenarios pp.308-310]:

| Part | Argument | If left out | Page |
|---|---|---|---|
| What: the name VoiceOver reads | `name:` | not shown | [@a11y-scenarios p.308; @a11y-scenarios p.310] |
| Where: the point | `point:` | The center of the view | [@a11y-scenarios p.310] |
| Where: the view | `view:`, or `in:` after `point:` | not shown | [@a11y-scenarios pp.309-310; @a11y-scenarios p.316] |

The view argument decouples the descriptor from the view hierarchy: you can describe a drag in a subview or in a parent from whichever place in your code is handiest [@a11y-scenarios p.309]. The properties are arrays because one view can offer several drags or drops [@a11y-scenarios p.315].

## Implementation

The cited pages show no SwiftUI code; the book says these APIs are not exposed to SwiftUI as of iOS 15 [@a11y-scenarios p.303]. For drag and drop itself in SwiftUI, see [Drag and drop in SwiftUI](drag-and-drop-swiftui.md).

### UIKit

The book's number game drags digit tiles into a "well". Each tile is one element with a label and a drag descriptor, and the label covering it is opted out [@a11y-scenarios pp.314-315] ([full listing](../raw/chapters/a11y-scenarios.md#p314)):

```swift
// Adapted from [@a11y-scenarios pp.314-315]
let accessibilityString: String = "Number \(digit.description)"
accessibilityLabel = accessibilityString

numLabel.isAccessibilityElement = false
isAccessibilityElement = true

accessibilityTraits = [.button]

let dragDescriptor: UIAccessibilityLocationDescriptor = UIAccessibilityLocationDescriptor(name: "Drag " + accessibilityString, view: self)
accessibilityDragSourceDescriptors = [dragDescriptor]
```

The well's initializer exposes its drop location [@a11y-scenarios p.310]:

```swift
// Adapted from [@a11y-scenarios p.310]
let dropDescriptor = UIAccessibilityLocationDescriptor(name: "Drop Numbers", view: self)
accessibilityDropPointDescriptors = [dropDescriptor]
```

With two drop zones in the well, each descriptor gets its own point [@a11y-scenarios p.316]:

```swift
// Adapted from [@a11y-scenarios p.316]
let leftCoefficientDropDescriptor = UIAccessibilityLocationDescriptor(name: "Drop Left Coefficient", point: leftCoefficientPoint, in: self)
// … rightCoefficientDropDescriptor: the same with "Drop Right Coefficient" and rightCoefficientPoint
accessibilityDropPointDescriptors = [leftCoefficientDropDescriptor, rightCoefficientDropDescriptor]
```

## Pitfalls

- p.314 calls the drag property `accessibilityDragPointDescriptors`; the protocol listing on p.308 and the code on pp.310 and 315 use `accessibilityDragSourceDescriptors`. [@a11y-scenarios p.308; @a11y-scenarios p.310; @a11y-scenarios pp.314-315]
- The printed line for the right drop zone does not match the left one: it has no comma before its last argument, and labels the view `view:` where the left one says `in:`. The snippet above leaves it out. Not compiled. [@a11y-scenarios p.316]
- **Not in the book:** how `leftCoefficientPoint` and `rightCoefficientPoint` are computed, and in which view's coordinates a `point:` is given. [@a11y-scenarios pp.315-316]
- **Not in the book:** how a VoiceOver user finishes the drop. p.311 says the whole drag and drop works through the Actions rotor, but its figure shows only the start and the result. [@a11y-scenarios p.311]
- **Not in the book:** an override of the descriptor properties. p.311 mentions supplying them on demand but prints no sample. [@a11y-scenarios p.311]
- **Not in the book:** the default names that table and collection views give their drags. [@a11y-scenarios pp.316-317]

## How to test

With VoiceOver on, focus each drag source, select the Actions rotor and check that your drag is offered under its name; then carry out the whole drag and drop with VoiceOver [@a11y-scenarios pp.310-311]. Do it in every area that uses `UIDragInteraction` or `UIDropInteraction` [@a11y-scenarios p.318].

## Since the book

- **iOS 16:** SwiftUI has its own modifiers: `accessibilityDragPoint(_:description:)` and `accessibilityDropPoint(_:description:)` take a `UnitPoint` and a description. Drag and drop interactions in a view are exposed to assistive technologies automatically; when a view has more than one, give each a description. One element can have several points, each with its own description. ([Apple: accessibilityDragPoint(_:description:)](https://developer.apple.com/documentation/swiftui/view/accessibilitydragpoint(_:description:)), [Apple: accessibilityDropPoint(_:description:)](https://developer.apple.com/documentation/swiftui/view/accessibilitydroppoint(_:description:)), checked 2026-12-01)
- **Book gap:** A descriptor's `point` is in the coordinate space of the view it is created with, and `init(name:view:)` uses that view's activation point. Assigning `nil` to `accessibilityDragSourceDescriptors` or `accessibilityDropPointDescriptors` restores the automatic behavior, while an empty array says the element has no drags or drops. ([Apple: UIAccessibilityLocationDescriptor.point](https://developer.apple.com/documentation/uikit/uiaccessibilitylocationdescriptor/point), [Apple: init(name:view:)](https://developer.apple.com/documentation/uikit/uiaccessibilitylocationdescriptor/init(name:view:)), [Apple: accessibilityDragSourceDescriptors](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilitydragsourcedescriptors), [Apple: accessibilityDropPointDescriptors](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilitydroppointdescriptors), checked 2026-12-01)

## Related

- [Drag and drop](drag-and-drop.md): designing drag and drop itself
- [Custom accessibility actions](custom-accessibility-actions.md): the Actions rotor, where VoiceOver offers drags
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): taking covering subviews out of accessibility
- [UIDragInteraction and UIDropInteraction](uidraginteraction.md): the interactions the descriptors describe
- [Drag and drop in table and collection views](table-view-drag-and-drop.md): the built-in drags that come with descriptors
- [accessibilityPath](accessibilitypath.md): the same chapter's other override, computed when the engine asks
