---
type: topic
title: The VoiceOver rotor
summary: "System rotors only list elements with the matching trait. Add a custom rotor when users would jump between a category that no system rotor covers."
aliases: [Rotor Control, rotor, SystemRotorType, Headings rotor, dead rotor, isAccessibilityItem, system rotors]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-rotor pp.50-56, a11y-rotor pp.59-60, a11y-rotor pp.68-70, a11y-rotor pp.73-74]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# The VoiceOver rotor

The rotor (the book's "Rotor Control") is VoiceOver's dial for moving by category: the user picks one, such as Headings, and then jumps between the elements of that category. It gives VoiceOver users the scanning that sighted users do by eye, skipping straight to the section they want [@a11y-rotor pp.50-52]. Apps take part in two ways: correct traits for the system rotors, and custom rotors for categories the system doesn't offer [@a11y-rotor pp.52-53].

## Rules

- Give heading-like elements the header trait, and other elements the trait that matches their role, so the system rotors find them. [@a11y-rotor pp.52-53; @a11y-rotor p.68]
- If users would scan the screen by a category that no system rotor covers (the rows of a grid, the favorites in a list) → add a custom rotor. [@a11y-rotor p.52; @a11y-rotor p.54; @a11y-rotor p.60]
- How you build a custom rotor is up to you, but try to make it navigate the way a sighted user would scan and use the screen. [@a11y-rotor p.56]
- If the category exists in `SystemRotorType` but the system doesn't offer it on your screen (images) → create the rotor with that system type instead of a name. It then appears under the system's name ("Images"). [@a11y-rotor pp.69-70]
- Assign rotors to the view whose content they navigate; they are offered while that view has focus. Collecting children's rotors on a parent: see [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md#gotchas). [@a11y-rotor p.68]
- If a custom rotor doesn't appear → check that the items you return are accessibility elements with a navigational trait; static text does nothing for a rotor. [@a11y-rotor pp.73-74]
- In SwiftUI, a view without the container trait may need extra work to join a rotor; see [accessibilityRotor](accessibilityrotor.md#gotchas). [@a11y-rotor p.74]

## How it works

- The user twists two fingers on the screen to turn the dial, then swipes up or down to move between the items of the chosen category. Left and right swipes still move through every element, so a rotor works alongside normal navigation. [@a11y-rotor p.52; @a11y-rotor p.55]
- The categories change with context: speaking rate, misspelled words, input methods and more. [@a11y-rotor p.52]
- For a grid of colored rows you have two designs: one rotor ("Color Rows") whose swipes move from row to row, or one rotor per row ("Red", "Blue", "Green") whose swipes move within the row. [@a11y-rotor pp.54-56]

`SystemRotorType` cases, as the book lists them [@a11y-rotor pp.68-69]:

| Group | Cases |
|---|---|
| Links | `link`, `visitedLink` |
| Headings | `heading`, `headingLevel1` … `headingLevel6` |
| Text styles | `boldText`, `italicText`, `underlineText`, `misspelledWord` |
| Content | `image`, `textField`, `table`, `list`, `landmark` |
| No type | `none` |

## Implementation

### SwiftUI

A rotor over the favorites in a list is one modifier; `favorited` is an `Array` extension that keeps the favorite games [@a11y-rotor pp.59-60]; [full listing](../raw/chapters/a11y-rotor.md#p59). The view builder, namespaces and text ranges are on [accessibilityRotor](accessibilityrotor.md).

```swift
// Adapted from [@a11y-rotor pp.59-60]
private let games: [VideoGame] = VideoGame.data
List(games){ game in VideoGameCell(game: game) }
    .accessibilityRotor("Favorited Games", entries: games.favorited, entryLabel: \.name)
```

### UIKit

The "Images" rotor passes the system type where a named rotor passes a string [@a11y-rotor p.70]. Its search closure works like the row rotor on [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md#example), direction mapping included (see the Gotchas there) [@a11y-rotor pp.55-56; @a11y-rotor p.70]; [full listing](../raw/chapters/a11y-rotor.md#p70).

```swift
// Adapted from [@a11y-rotor p.70]
private func imageRotor() -> UIAccessibilityCustomRotor {
    return UIAccessibilityCustomRotor(systemType: .image) { [unowned self] predicate in
        // …
    }
}
```

## Pitfalls

- A dead rotor (assigned but never shown) usually means the returned items aren't accessible. The book says to check `isAccessibilityItem`; the property it means is `isAccessibilityElement`. [@a11y-rotor pp.73-74]
- A custom header without the header trait is invisible to the Headings rotor, which takes functionality away from VoiceOver users. [@a11y-rotor pp.52-53]

## How to test

Turn VoiceOver on, twist two fingers to find your rotor in the dial, then swipe up and down: each swipe should land on the next item of the category [@a11y-rotor p.52; @a11y-rotor p.55]. Past the first or the last item, the search closure returns nil, which tells VoiceOver it reached the beginning or the end [@a11y-rotor p.56]. See [VoiceOver gestures](voiceover-gestures.md).

## Related

- [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md): UIKit rotors, search predicates and text ranges
- [accessibilityRotor](accessibilityrotor.md): SwiftUI rotors from data, ids and namespaces, or text ranges
- [Accessibility traits](accessibility-traits.md): the traits the system rotors rely on
- [VoiceOver gestures](voiceover-gestures.md): the rotor twist and the other gestures
- [VoiceOver](voiceover.md): the screen reader the rotor belongs to
- [Customized accessibility content](accessibility-custom-content.md): secondary details that VoiceOver reads only on request
- [Accessible navigation](accessible-navigation.md): reaching every part of the app with VoiceOver and getting back out
- [Custom accessibility actions](custom-accessibility-actions.md): named actions for swipes, hidden buttons and shortcuts
- [VoiceOver reading order and grouping](voiceover-reading-order.md): hiding, grouping and ordering elements for VoiceOver
- [Supporting Zoom](zoom-support.md): making custom gestures and content work with Zoom
