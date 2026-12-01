---
type: topic
title: Flattening the accessibility hierarchy
summary: "Merge a cell's child elements into one element with a combined label so users swipe less, then give back what flattening removed through custom actions."
aliases: [flattening hierarchy, combine accessibility elements, container as single element, flatten a cell]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.43-45, a11y-actions pp.83-84, a11y-swiftui pp.324-326]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Flattening the accessibility hierarchy

Flattening gathers several pieces of information, such as the labels of a table view cell, into one accessibility element with one combined description. VoiceOver users then hear the whole item in one stop instead of swiping through its title, platform, rating and favorite star one by one [@a11y-voiceover pp.43-44].

## Rules

- If a row shows several labels about one item → hide the labels from accessibility and give the row one label that covers them. [@a11y-voiceover p.44]
- Rebuild the combined label each time the row's data changes, in the method that sets the data. [@a11y-voiceover p.44]
- Put every fact about the item into that label, so no value is read apart from the item it belongs to. The book's label template runs title, platform, rating, then favorite state; for the first row of its figure, the UIKit sample would read "Mass Effect, on Xbox. Rated 4.5/5 - favorited." [@a11y-voiceover pp.43-44]
- After flattening, expose what the hidden children could do (the favorite star) through custom actions or any other applicable accessibility API. [@a11y-actions pp.83-84]
- In SwiftUI, flatten with `.accessibilityElement(children: .combine)`, or set one `accessibilityLabel` on the row view as the book's game list does. [@a11y-swiftui p.325; @a11y-voiceover p.44]
- If the children are custom interactive controls → check on a device what `.combine` keeps; see [accessibilityElement(children:)](accessibilityelement-children.md#gotchas). [@a11y-swiftui p.326]

## How it works

Read one element at a time, a list row costs several swipes. By the time VoiceOver says "not favorited", the user may no longer know which game it belongs to, and finding out means swiping back to the title [@a11y-voiceover pp.43-44]. Flattening fixes both: fewer swipes, and every fact about the row in one announcement [@a11y-voiceover pp.44-45]. It can feel wrong to developers who don't rely on VoiceOver, but without it every app costs VoiceOver users twice the work for half the benefit [@a11y-voiceover p.45].

| Approach | Framework | Interactive children | Page |
|---|---|---|---|
| Hide the children, label the row | UIKit | Expose again as custom actions or another accessibility API | [@a11y-voiceover p.44; @a11y-actions p.84] |
| Label the row view | SwiftUI | Expose again as custom actions or another accessibility API | [@a11y-voiceover p.44; @a11y-actions p.84] |
| `.accessibilityElement(children: .combine)` | SwiftUI | Stock `Button`s become custom actions; more customized controls may not | [@a11y-swiftui pp.325-326] |

## Implementation

### SwiftUI

The book labels the row view directly [@a11y-voiceover p.44]:

```swift
VideoGameCell(game: game)
    .accessibilityLabel("\(game.name), on \(game.platform). Rated \(game.rating) - \(game.isFavorite ? "favorited." : "Not favorited.")")
```

For the `.combine` route, and how a stock `Button` survives it as a custom action, see [accessibilityElement(children:)](accessibilityelement-children.md) [@a11y-swiftui pp.325-326].

### UIKit

The sample takes the four subviews out of accessibility and builds the label whenever the data is set [@a11y-voiceover p.44] ([full listing](../raw/chapters/a11y-voiceover.md#p44)):

```swift
// Adapted from [@a11y-voiceover p.44]
[titleLbl, ratingLbl, platformLbl, favoriteImgView].forEach {
    $0.isAccessibilityElement = false
}

func setData(from game: VideoGame) {
    // … set the labels' text and the star image from game …
    accessibilityLabel = "\(titleLbl.text!), on \(platformLbl.text!). Rated \(ratingLbl.text!) - \(game.isFavorite ? "favorited." : "Not favorited.")"
}
```

Then give the star back as a custom action; see [Custom accessibility actions](custom-accessibility-actions.md) [@a11y-actions p.84].

## Pitfalls

- Flattening removes the children from the accessibility engine on purpose, and their functions go with them unless you expose them again. [@a11y-actions p.84]
- The book's flattened game cell still needs a way to toggle the favorite; the label only reports it. [@a11y-voiceover p.45]
- **Not in the book:** p.44 shows neither sample making the row itself one element. The UIKit code sets `accessibilityLabel` in `setData(from:)` without setting `isAccessibilityElement` on the row, and does not say which class `setData(from:)` belongs to. The SwiftUI code puts the label on `VideoGameCell` without `.accessibilityElement(children:)`. [@a11y-voiceover p.44]

## How to test

With VoiceOver on, one swipe should move exactly one row and read all of it [@a11y-voiceover pp.44-45]. Then check that each function the row offered by touch can still be reached [@a11y-actions p.84].

## Related

- [accessibilityElement(children:)](accessibilityelement-children.md): SwiftUI's combine, contain and ignore, with code
- [Custom accessibility actions](custom-accessibility-actions.md): giving back the functions of hidden children
- [Accessibility input labels](accessibility-input-labels.md): a short Voice Control name when the flattened label is too long to say
- [Make a list cell accessible](make-a-list-cell-accessible.md): the full procedure for a cell
- [Accessibility elements](accessibility-elements.md): grouping with `UIAccessibilityElement` instead of the whole cell
- [VoiceOver](voiceover.md): why information overload matters
- [Customized accessibility content](accessibility-custom-content.md): secondary details that VoiceOver reads only on request
- [Accessible drag and drop](accessible-drag-and-drop.md): naming drag sources and drop points for VoiceOver
- [VoiceOver reading order and grouping](voiceover-reading-order.md): hiding, grouping and ordering elements for VoiceOver
- Playbooks that use this page: [Make a custom control accessible](make-a-custom-control-accessible.md)
