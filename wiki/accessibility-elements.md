---
type: topic
title: Accessibility elements
summary: "Standard controls are accessible by default. Mark custom views as elements, and use UIAccessibilityElement to group views or to expose drawn content."
aliases: [UIAccessibility, isAccessibilityElement, UIAccessibilityElement, accessibilityElements, accessibilityFrame, accessibilityFrameInContainerSpace, accessibility element, informal protocol]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-basics pp.21-30, a11y-swiftui pp.321-324]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility elements

An accessibility element is an object that the accessibility APIs recognize and report to VoiceOver, Voice Control and the other assistive technologies [@a11y-basics pp.22-23]. UIKit vends elements through `UIAccessibility`, an informal protocol (an Objective-C category whose parts a type may implement or skip) that SwiftUI also builds on [@a11y-basics p.22]. Stock controls arrive mostly accessible. Custom views, grouped content and drawn content need you to supply the values [@a11y-basics pp.23-28].

## Rules

- Count on stock UIKit and SwiftUI controls for most of the work (the book says 90%), and supply the rest yourself where the UI is custom. [@a11y-basics pp.23-24]
- Learn the six core properties first: `isAccessibilityElement`, `accessibilityTraits`, `accessibilityFrame`, `accessibilityLabel`, `accessibilityValue` and `accessibilityHint`. [@a11y-basics pp.23-24]
- If an image view, or a subclass such as the book's tic-tac-toe board, should be read → set `isAccessibilityElement = true` and give it a label. Image views are not elements by default, so the label alone is half the fix. [@a11y-basics pp.29-30]
- If several views carry one piece of information (a caption and its number) → replace them with one `UIAccessibilityElement` whose label joins both, and assign the new elements to the view's `accessibilityElements`. [@a11y-basics pp.25-27]
- If content is drawn and has no `UIView` behind it (a custom-drawn icon) → create a `UIAccessibilityElement` for it. [@a11y-basics pp.27-28]
- Tell assistive technologies where a custom element sits. The book's sample sets `accessibilityFrameInContainerSpace` to the union of the frames of the views the element replaces. [@a11y-basics pp.26-27]
- In SwiftUI, create custom elements with `.accessibilityElement(children:)` and pick how the children are treated. [@a11y-swiftui p.324]
- Fewer views in the SwiftUI view tree make accessibility simpler, but the author does not worry much about the tree's size; nothing replaces trying it on a device. [@a11y-swiftui pp.323-324]

## How it works

| Property | What it tells assistive technologies | Page |
|---|---|---|
| `isAccessibilityElement` | Whether accessibility APIs recognize the object at all | [@a11y-basics p.23] |
| `accessibilityTraits` | Its role, such as button or static text | [@a11y-basics p.23] |
| `accessibilityFrame` | Where it is, in screen coordinates | [@a11y-basics p.23] |
| `accessibilityLabel` | A short name; localize it | [@a11y-basics p.24] |
| `accessibilityValue` | Its value, if it has one; localize it | [@a11y-basics p.24] |
| `accessibilityHint` | What happens when the user interacts with it; localize it | [@a11y-basics p.24] |

- VoiceOver reads in the direction of the device's locale. In many English-speaking regions it starts top left, moves right, then down a row, like a book. On a scoreboard whose captions sit above their values, that order reads both captions before either value. [@a11y-basics pp.25-26]
- SwiftUI translates its view graph into native components and builds the accessibility elements from the graph's nodes. Once a host view has the graph, the accessibility engine hands the elements' information to VoiceOver, Voice Control and the rest. [@a11y-swiftui pp.323-324]

## Implementation

The book's scoreboard shows "Score" over "24-38" and "Quarter" over "3rd - 4:25". Read as four labels, VoiceOver says both captions first and both values after. Grouped, it reads each caption with its value [@a11y-basics pp.25-26].

The cited pages show no SwiftUI code for grouping. SwiftUI groups views with `.accessibilityElement(children:)` [@a11y-swiftui p.324]; the code is on [accessibilityElement(children:)](accessibilityelement-children.md).

### UIKit

The sample creates one element per caption and value, then hands both to the view [@a11y-basics p.27] ([full listing](../raw/chapters/a11y-basics.md#p27)):

```swift
// Adapted from [@a11y-basics p.27]
var customElements: [UIAccessibilityElement] = []

// … in viewDidLoad():
let groupedScore = UIAccessibilityElement(accessibilityContainer: view!)
groupedScore.accessibilityLabel = "\(scoreLbl.text!), \(scoreAmountLbl.text!)"
groupedScore.accessibilityFrameInContainerSpace = scoreLbl.frame.union(scoreAmountLbl.frame)
customElements.append(groupedScore)

let groupedQuarter = UIAccessibilityElement(accessibilityContainer: view!)
groupedQuarter.accessibilityLabel = "Third quarter, \(quarterActualLbl.text!) minutes left."
groupedQuarter.accessibilityFrameInContainerSpace = quarterLbl.frame.union(quarterActualLbl.frame)
customElements.append(groupedQuarter)

view.accessibilityElements = customElements
```

## Pitfalls

- Free accessibility can mislead. When the stock labels are read in the wrong pairing, the context gets muddled, and that can do more harm than good. [@a11y-basics p.26]
- `UIAccessibilityElement` is not only for objects that don't inherit from `UIView` or `UIResponder`. Reach for it whenever several views should read as one. [@a11y-basics pp.24-25]
- Don't stop at what stock controls give you. The result is nearly good enough, and the book sees that as the reason accessibility work gets overlooked. [@a11y-basics p.23]
- The quarter element's code does not produce the output the book shows. Its label hard-codes "Third quarter" and inserts the whole time label, which the figure shows as "3rd - 4:25", so as printed VoiceOver would say "Third quarter, 3rd - 4:25 minutes left." The figure shows "3rd quarter, 4:25 minutes left." Listen to your own grouped labels with VoiceOver. [@a11y-basics pp.26-27]
- **Not in the book:** p.27 sets `accessibilityFrameInContainerSpace` to the union of two label frames, but does not say which coordinate space the property expects, or how it relates to `accessibilityFrame`, which p.23 gives in screen coordinates. [@a11y-basics p.23; @a11y-basics p.27]

## How to test

Turn VoiceOver on and swipe through the screen. Each grouped pair should be one stop, read the way a sighted user reads the screen [@a11y-basics pp.25-27]. Nothing replaces trying it on a device [@a11y-swiftui p.324]. For a run without the screen, use [Screen Curtain](screen-curtain.md).

## Since the book

- **Book gap:** `accessibilityFrameInContainerSpace` is the element's frame in the coordinate space of its container view. Setting it adjusts `accessibilityFrame` automatically, and Apple suggests it for elements whose frame the container can move, such as content in a scroll view. ([Apple: accessibilityFrameInContainerSpace](https://developer.apple.com/documentation/uikit/uiaccessibilityelement/accessibilityframeincontainerspace), checked 2026-12-01)

## Related

- [Labels, hints and values](accessibility-labels-hints-values.md): what to put in the three text properties of an element
- [Accessibility traits](accessibility-traits.md): telling VoiceOver what kind of element it is
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): merging a whole cell into one element
- [accessibilityElement(children:)](accessibilityelement-children.md): SwiftUI's combine, contain and ignore behaviors, with code
- [Make a custom control accessible](make-a-custom-control-accessible.md): the steps for a hand-built control
- [Screen Curtain](screen-curtain.md): testing with the display off
- [accessibilityNavigationStyle](accessibilitynavigationstyle.md): grouping a container's children for Switch Control scanning
- [accessibilityPath](accessibilitypath.md): giving the VoiceOver focus frame the element's real shape
- [UIAccessibilityReadingContent](uiaccessibilityreadingcontent.md): line-by-line reading of a custom text view
- [VoiceOver reading order and grouping](voiceover-reading-order.md): hiding, grouping and ordering elements for VoiceOver
