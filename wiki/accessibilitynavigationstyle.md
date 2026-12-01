---
type: api
title: accessibilityNavigationStyle
summary: "Controls whether Switch Control scans a container's children as one group or one by one. Pair it with accessibilityElements to fix the scan order."
aliases: [accessibilityNavigationStyle, UIAccessibilityNavigationStyle, Switch Control navigation order, ".combined", scan order]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-switch-control pp.91-94]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# accessibilityNavigationStyle

A UIKit property you set on a container to tell Switch Control how to move through what it holds: as one stop, or element by element. Only Switch Control reads it, and the book counts it, under the name `UIAccessibilityNavigationStyle`, as the one API made just for Switch Control [@a11y-switch-control pp.91-92].

## When to use

- If the elements of a container sit where a top-to-bottom, left-to-right scan visits them in the wrong order (buttons at random heights) → set `.combined` on each container and assign `accessibilityElements` in the order you mean. [@a11y-switch-control pp.92-94]
- If each element inside a container should be a stop of its own → `.separate`. [@a11y-switch-control pp.91-92]
- If the default top-to-bottom, left-to-right order already fits → leave it at `.automatic`. [@a11y-switch-control p.91]
- If VoiceOver reads in the wrong order → this property won't help, because only Switch Control considers it; see [VoiceOver reading order and grouping](voiceover-reading-order.md). [@a11y-switch-control p.91]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityNavigationStyle` | property | Set on a container: how Switch Control navigates the elements inside it | [@a11y-switch-control p.91; @a11y-switch-control p.93] |
| `UIAccessibilityNavigationStyle` | name in the book | The name the section heading and footnote give this API; the code sets `accessibilityNavigationStyle` | [@a11y-switch-control pp.91-92] |
| `.automatic` | value | The default: the system moves top-to-bottom, then left-to-right | [@a11y-switch-control p.91] |
| `.separate` | value | Each element inside the container is navigated on its own | [@a11y-switch-control pp.91-92] |
| `.combined` | value | The container is one stop, however many elements it holds; once it is chosen, the user steps through its elements | [@a11y-switch-control p.92; @a11y-switch-control p.94] |
| `accessibilityElements` | property | The container's elements in the order Switch Control should visit them | [@a11y-switch-control p.94] |

## Example

A red container on top and a blue one below each hold three buttons at random heights. Each container becomes one stop, and its buttons follow the order of its subviews [@a11y-switch-control pp.93-94]; [full listing](../raw/chapters/a11y-switch-control.md#p93).

```swift
// Adapted from [@a11y-switch-control pp.93-94]
[topContainer, bottomContainer].forEach {
    for idx in 0..<buttonsPerContainer {
        let yPosition = randomYPositionIn(container: $0)
        let xPosition = xPositionFor(index: idx)
        let button = createButtonWithText(String(idx))
        button.frame = CGRect(x: xPosition, y: yPosition, width: 80, height: 80)
        $0.addSubview(button)
    }

    // .combined means the elements are navigated by
    // single level sections (the top and bottom individually)
    $0.accessibilityNavigationStyle = .combined
    // Precise ordering (1,2,3 and then 4,5,6 - no matter of their visual order)
    $0.accessibilityElements = $0.subviews
}
```

A switch user now picks the top or the bottom container, then moves through its buttons in numerical order instead of visiting every button out of order [@a11y-switch-control p.94].

## Gotchas

- Without the change, the scan follows the default order and starts at button "2" of the red container: 2, 1, 0 in the figure. p.92 attributes that order to the VoiceOver engine, the figure on p.93 to Switch Control. [@a11y-switch-control pp.92-93]
- The section heading and the p.91 footnote say `UIAccessibilityNavigationStyle`; the property the code sets is `accessibilityNavigationStyle`. The book does not say how the two names relate. [@a11y-switch-control pp.91-92; @a11y-switch-control p.93]
- The ordering comment counts 1,2,3 and then 4,5,6, but each container titles its buttons from 0 (`String(idx)`). [@a11y-switch-control pp.93-94]
- **Not in the book:** the helpers `randomYPositionIn(container:)`, `xPositionFor(index:)` and `createButtonWithText(_:)`, and the constant `buttonsPerContainer`, are not printed. [@a11y-switch-control p.93]
- **Not in the book:** a SwiftUI way to set the navigation style or the Switch Control order; pp.91-94 show UIKit only. [@a11y-switch-control pp.91-94]

## Since the book

- **Book gap:** `UIAccessibilityNavigationStyle` is the enum type of the `accessibilityNavigationStyle` property, with the cases `automatic` (the default), `separate` and `combined`. Apple's documentation describes it in terms of assistive apps in general and does not name Switch Control. ([Apple: UIAccessibilityNavigationStyle](https://developer.apple.com/documentation/uikit/uiaccessibilitynavigationstyle), [Apple: accessibilityNavigationStyle](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilitynavigationstyle), [Apple: UIAccessibilityNavigationStyle.automatic](https://developer.apple.com/documentation/uikit/uiaccessibilitynavigationstyle/automatic), checked 2026-12-01)
- **Book gap:** Apple's documentation shows no SwiftUI counterpart of `accessibilityNavigationStyle`. To keep a group's elements together and in order, make the group an accessibility container with `accessibilityElement(children: .contain)`: all its children are navigated in order before the next container. `accessibilitySortPriority(_:)` orders an element among its siblings, higher numbers first; see [VoiceOver reading order and grouping](voiceover-reading-order.md). ([Apple: contain](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior/contain), [Apple: accessibilitySortPriority(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilitysortpriority(_:)), checked 2026-12-01)

## Related

- [Switch Control](switch-control.md): when the scan order matters, and the rest of Switch Control support
- [Accessibility elements](accessibility-elements.md): `accessibilityElements` and what makes a view an element
- [VoiceOver reading order and grouping](voiceover-reading-order.md): the tools that set VoiceOver's order
