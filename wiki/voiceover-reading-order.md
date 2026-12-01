---
type: topic
title: VoiceOver reading order and grouping
summary: "Hide decorative elements, group related controls with shouldGroupAccessibilityChildren, and fix a wrong order in SwiftUI with accessibilitySortPriority."
aliases: [shouldGroupAccessibilityChildren, accessibilitySortPriority, "accessibility(hidden:)", accessibilityHidden, reading order, focus order, hide decorative elements, sort priority]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-navigation pp.176-177, a11y-navigation pp.184-186, a11y-swiftui pp.336-339, a11y-custom-content p.118]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# VoiceOver reading order and grouping

VoiceOver reads elements left to right (depending on the locale), then top to bottom [@a11y-navigation p.177]. When that order splits controls that belong together, or reads an action before the thing it acts on, VoiceOver users lose the context the layout gives everyone else [@a11y-navigation pp.184-185; @a11y-swiftui p.338]. Three tools fix it: hide what is decorative, group related views, and in SwiftUI, set a sort priority.

## Rules

- Hide purely decorative elements, such as decorative icons, from VoiceOver. Keep every element that helps navigation. [@a11y-navigation pp.176-177]
- If related controls end up apart in reading order (two stacked buttons beside a text: VoiceOver reads the top button, the text, then the bottom button) → in UIKit, put them in a container view and set its `shouldGroupAccessibilityChildren` to `true`. VoiceOver then follows the container's subview order. [@a11y-navigation pp.184-185]
- In SwiftUI, the book's `VStack` of the controls already reads them in order. If you do need the same effect in SwiftUI, the book points to `.accessibilityElement(children: .contain)`. [@a11y-navigation p.186]
- If SwiftUI reads an action before the item it acts on (the "Add to Order" text before the item's name) → give the element that should come first a higher `accessibilitySortPriority`. [@a11y-swiftui pp.336-339]
- Audit every container for a sensible order, whatever the layout looks like. [@a11y-swiftui p.339]
- Fix the order in code; the design doesn't have to change for it. [@a11y-swiftui p.339]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Hide a decorative element | `isAccessibilityElement = false` | `.accessibility(hidden: true)` | [@a11y-navigation pp.176-177] |
| Read a group's children back to back, in subview order | A container view with `shouldGroupAccessibilityChildren = true` | A `VStack`, or `.accessibilityElement(children: .contain)` | [@a11y-navigation pp.185-186] |
| Read one element before its siblings | not shown | `.accessibilitySortPriority(_:)` | [@a11y-swiftui pp.336-338] |

- SwiftUI gives every element in a container a sort priority of 0 and visits higher values first. With equal values it follows the order in which the views were inserted into the view tree. [@a11y-swiftui p.336]
- The book's food card reads "Add to Order", "Charcuterie Board", then the image. With priority 1 on the name, it reads "Charcuterie Board", then "Add to Order", then the image. [@a11y-swiftui pp.338-339]
- For the order Switch Control moves in, see [accessibilityNavigationStyle](accessibilitynavigationstyle.md).

## Implementation

### SwiftUI

A decorative image leaves VoiceOver [@a11y-navigation p.177]:

```swift
Image("Arrow")
   .accessibility(hidden: true)
```

The food card raises the item's name above the action text [@a11y-swiftui p.338] ([full listing](../raw/chapters/a11y-swiftui.md#p338)):

```swift
// Adapted from [@a11y-swiftui p.338]
ZStack {
    // …
    VStack(spacing: 6.0) {
        Text("Add to Order")
            .font(.title)
            .fontWeight(.bold)
        Text("Charcuterie Board")
            .fontWeight(.semibold)
            .accessibilitySortPriority(1)
    }
    .foregroundColor(.white)
}
// …
```

The book's SwiftUI version of the two buttons beside a text, an `HStack` that holds a `VStack` of the buttons and the `Text`, needs no fix [@a11y-navigation pp.185-186] ([full listing](../raw/chapters/a11y-navigation.md#p185)).

### UIKit

A decorative icon leaves VoiceOver with `myIcon.isAccessibilityElement = false` [@a11y-navigation p.176]. The two buttons move into a container that VoiceOver reads as a group [@a11y-navigation p.185] ([full listing](../raw/chapters/a11y-navigation.md#p185)):

```swift
// Adapted from [@a11y-navigation p.185]
let containerView = UIView(frame: .zero)
view.addSubview(containerView)
containerView.addSubview(favoriteBtn)
containerView.addSubview(bookmarkBtn)
containerView.translatesAutoresizingMaskIntoConstraints = false
containerView.shouldGroupAccessibilityChildren = true
```

## Pitfalls

- The same layout reads differently in the two frameworks: the UIKit screen needs the container, the SwiftUI one built with a `VStack` doesn't. [@a11y-navigation pp.185-186]
- p.186 says the SwiftUI `VStack` already gives the wanted order, then points to `.accessibilityElement(children: .contain)` for the same effect. The book doesn't say when the stack is not enough. [@a11y-navigation p.186]
- The book prints two spellings for hiding a SwiftUI view: `.accessibility(hidden: true)` [@a11y-navigation p.177] and `.accessibilityHidden(true)` [@a11y-custom-content p.118].
- **Not in the book:** the cited pages give UIKit no counterpart of `accessibilitySortPriority`; their only UIKit tool for the order is the grouping container. [@a11y-navigation pp.184-185; @a11y-swiftui pp.336-338]

## How to test

- With VoiceOver on, swipe through the screen and compare the order with how the elements relate. Before grouping, the sample reads "Favorite", the text, then "Bookmark"; after, both buttons, then the text. [@a11y-navigation p.185]
- Xcode's accessibility inspector for SwiftUI shows each element's label, value, traits and sort order, and reflects code changes in real time. [@a11y-swiftui p.336] How to open it from a preview is on [Accessibility Inspector](accessibility-inspector.md).

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks `accessibility(hidden:)` deprecated (iOS 27.3, in beta on the check date) and names `accessibilityHidden(_:)` (iOS 14) as its replacement, the other spelling the book prints. Hide decorative views with `accessibilityHidden(_:)`. ([Apple: accessibility(hidden:)](https://developer.apple.com/documentation/swiftui/view/accessibility(hidden:)), [Apple: accessibilityHidden(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityhidden(_:)), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)`, used in the food card sample, deprecated (iOS 27.3, in beta on the check date) in favor of `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), checked 2026-12-01)
- **Book gap:** Apple's VoiceOver guide fixes a wrong order by grouping: when VoiceOver should read elements in a different order, group them, for example by joining labels that belong together into one `UIAccessibilityElement` with an `accessibilityFrameInContainerSpace`; a container supplies its elements through `accessibilityElements`. ([Apple: Supporting VoiceOver in your app](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app), [Apple: accessibilityElements](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityelements), checked 2026-12-01)

## Related

- [accessibilityElement(children:)](accessibilityelement-children.md): `.contain` and the other SwiftUI grouping behaviors
- [accessibilityNavigationStyle](accessibilitynavigationstyle.md): how Switch Control groups and orders elements
- [Accessible navigation](accessible-navigation.md): reachability and a way back, which the order serves
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): merging a row into one element instead of ordering its parts
- [Accessibility elements](accessibility-elements.md): which views are elements in the first place
- [The VoiceOver rotor](voiceover-rotor.md): jumping between categories instead of reading in order
- [Accessibility Inspector](accessibility-inspector.md): checking elements and their order
- [VoiceOver](voiceover.md): what VoiceOver needs from every screen
- Playbooks and checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md), [Make a list cell accessible](make-a-list-cell-accessible.md)
