---
type: topic
title: Accessibility traits
summary: "Traits tell assistive technologies what kind of element something is. Give custom buttons, headers and other look-alikes the trait the stock control would have."
aliases: [accessibilityTraits, accessibilityAddTraits, isButton, header trait, button trait, static text trait]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.39-41, a11y-rotor pp.52-53, a11y-inspector pp.363-365]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility traits

A trait answers "What kind of element is this?": a button, a header, static text. When VoiceOver knows the role of each element, it can give users a more coherent experience, and the system rotors only behave as users expect when the traits are right [@a11y-voiceover pp.39-40; @a11y-rotor pp.52-53].

## Rules

- Leave the traits of stock controls alone; the system sets them (a `UIButton` is already a button). Set them yourself for a custom control, or when the meaning of an existing control changes. [@a11y-voiceover pp.39-40]
- If something is tappable but isn't a button (a label with a tap gesture, an image used as a button) → give it the button trait. [@a11y-voiceover p.40; @a11y-inspector p.363]
- If something works as a heading → give it the header trait, so the Headings rotor can reach it. [@a11y-rotor pp.52-53; @a11y-inspector pp.364-365]
- If an element plays several roles → combine traits; the property is a bitmask (`[.button, .header]`). [@a11y-voiceover p.40]
- If the element already has traits you want to keep → add with `insert` or `formUnion`. Assigning a new set replaces whatever was there. [@a11y-voiceover pp.40-41]
- In SwiftUI, add traits with `.accessibilityAddTraits`, and remove implicit ones that no longer apply with `.accessibilityRemoveTraits`, such as `.isStaticText` on tappable text. [@a11y-voiceover p.40; @a11y-inspector p.365]

## How it works

| Role | UIKit | SwiftUI | Page |
|---|---|---|---|
| Button | `.button` | `.isButton` | [@a11y-voiceover p.40; @a11y-inspector p.363] |
| Header | `.header` | `.isHeader` | [@a11y-voiceover p.40; @a11y-inspector p.365] |
| Static text | not shown | `.isStaticText` | [@a11y-voiceover p.40] |
| Adjustable | `.adjustable` | not shown | [@a11y-voiceover p.41] |

A custom header without the header trait is missing from the Headings rotor, so VoiceOver users lose a way to move through the screen [@a11y-rotor pp.52-53].

Other traits the book teaches live with their features: `.isTabBar` on [Accessible custom tab bars](custom-tab-bar-accessibility.md), `.causesPageTurn` on [Accessibility scrolling and page turns](accessibility-scrolling.md), `.notEnabled` on [Switch Control](switch-control.md).

## Implementation

### SwiftUI

A tappable folder title that acts as both a header and a button drops its static-text trait first [@a11y-voiceover p.40] ([full listing](../raw/chapters/a11y-voiceover.md#p40)):

```swift
// Adapted from [@a11y-voiceover p.40]
Text("Change Folder")
    .onTapGesture {
      // Change a folder
    }
    .accessibilityRemoveTraits([.isStaticText])
    .accessibility(addTraits: [.isHeader, .isButton])
```

The Inspector chapter marks a "Summary" title as a header [@a11y-inspector p.365]:

```swift
// Adapted from [@a11y-inspector p.365]
Text("Summary")
    .font(.system(size: 28))
    .accessibilityAddTraits(.isHeader)
```

### UIKit

The same folder title as a `UILabel` with a tap gesture [@a11y-voiceover p.40] ([full listing](../raw/chapters/a11y-voiceover.md#p40)):

```swift
// Adapted from [@a11y-voiceover p.40]
let myTappableLabel = UILabel(frame: .zero)
myTappableLabel.text = "Change Folder"
myTappableLabel.isUserInteractionEnabled = true

let tapGesture = UITapGestureRecognizer(target: self, action: #selector(testFunc))
myTappableLabel.addGestureRecognizer(tapGesture)
myTappableLabel.accessibilityTraits = [.button, .header]
```

To add traits instead of replacing them [@a11y-voiceover p.41]:

```swift
myAccessibilityElement.accessibilityTraits.insert(.button)

// Or, add multiple values at once
myAccessibilityElement.accessibilityTraits.formUnion([.button, .adjustable])
```

The Inspector chapter's header fix in UIKit is one assignment, `summaryLabel.accessibilityTraits = .header` [@a11y-inspector p.365].

## Pitfalls

- `accessibilityTraits = [...]` overwrites any traits that were there. A footnote on p.41 says the p.40 sample does this: it keeps only the traits it assigns. Use `insert` or `formUnion` to add. [@a11y-voiceover pp.40-41] The Inspector chapter's UIKit header fix assigns as well. [@a11y-inspector p.365]
- Adding a trait in SwiftUI does not remove the implicit ones. The book's tappable `Text` removes `.isStaticText` before it adds the header and button traits. [@a11y-voiceover p.40]
- The book prints the SwiftUI add modifier in two spellings: `.accessibility(addTraits:)` on a11y-voiceover p.40 and `.accessibilityAddTraits(_:)` on a11y-inspector p.363 and p.365. [@a11y-voiceover p.40; @a11y-inspector p.363; @a11y-inspector p.365]
- **Not in the book:** p.41 adds `.adjustable` in a `formUnion` sample, but the cited pages do not say what the trait does or what an adjustable element has to implement. The increment and decrement overrides are on [UIAccessibilityAction](uiaccessibilityaction.md). [@a11y-voiceover p.41]

## How to test

- In [Accessibility Inspector](accessibility-inspector.md), pick the element and read its traits under Basic. Before the fix the "Summary" label shows only Static Text; after it, the header trait is there. [@a11y-inspector pp.364-365]
- With VoiceOver on, turn the rotor to Headings and move through the screen: every element that works as a heading should be reached. [@a11y-rotor pp.52-53]

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks the SwiftUI modifier `accessibility(addTraits:)` deprecated (iOS 27.3, in beta on the check date). Use `accessibilityAddTraits(_:)` instead. ([Apple: accessibility(addTraits:)](https://developer.apple.com/documentation/swiftui/view/accessibility(addtraits:)), checked 2026-12-01)
- **Book gap:** An element with the UIKit `adjustable` trait must also implement `accessibilityIncrement()` and `accessibilityDecrement()`; Apple names sliders and picker views as examples. SwiftUI's `AccessibilityTraits` lists no adjustable trait; add `accessibilityAdjustableAction(_:)`, whose handler gets an increment or decrement direction. ([Apple: adjustable](https://developer.apple.com/documentation/uikit/uiaccessibilitytraits/adjustable), [Apple: accessibilityIncrement()](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityincrement()), [Apple: accessibilityAdjustableAction(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityadjustableaction(_:)), [Apple: AccessibilityTraits](https://developer.apple.com/documentation/swiftui/accessibilitytraits), checked 2026-12-01)

## Related

- [Accessibility elements](accessibility-elements.md): traits belong to an element; make the view one first
- [The VoiceOver rotor](voiceover-rotor.md): which system rotors depend on which traits
- [Labels, hints and values](accessibility-labels-hints-values.md): the strings spoken together with the role
- [UIAccessibilityAction](uiaccessibilityaction.md): the increment and decrement overrides, which the book lists apart from the adjustable trait
- [Accessible custom tab bars](custom-tab-bar-accessibility.md): the tab bar trait for a hand-built tab bar
- [Accessibility scrolling and page turns](accessibility-scrolling.md): the page-turn trait for custom paging views
- [Switch Control](switch-control.md): the not-enabled trait and other ways to mark interactivity
- [Accessibility Inspector](accessibility-inspector.md): reading an element's traits in a running app
- [Bold Text and Button Shapes](bold-text-and-button-shapes.md): thicker custom borders and outlined text buttons
- [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md): rotor objects and the search predicate in UIKit
- [VoiceOver](voiceover.md): what VoiceOver needs from every screen
- Playbooks and checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md), [Make a custom control accessible](make-a-custom-control-accessible.md)
