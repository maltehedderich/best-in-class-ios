---
type: api
title: accessibilityRotor
summary: "SwiftUI custom rotors: build entries from identifiable data, pair them with views through an id and a namespace, or pass text ranges."
aliases: [accessibilityRotor, AccessibilityRotorEntry, accessibilityRotorEntry, ScrollViewReader, custom rotor in SwiftUI, rotor namespace, textRanges]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-rotor pp.59-67, a11y-rotor pp.74-76]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# accessibilityRotor

SwiftUI's modifier for a custom VoiceOver rotor, with the `AccessibilityRotorEntry` struct and the `accessibilityRotorEntry` modifier. Rotor entries find their views by identity: a view id, an identifiable model, or an id inside a namespace [@a11y-rotor p.59]. UIKit uses [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md) instead.

## When to use

- If the targets are rows of identifiable data in a `List` or `ForEach` → pass the data straight to `accessibilityRotor(_:entries:entryLabel:)`. [@a11y-rotor pp.59-60]
- If you want to build the entries yourself → use the rotor's view builder with `AccessibilityRotorEntry`; it gives the same result. [@a11y-rotor pp.60-61]
- If the targets are plain stacks with no identity, or live in other views → mark each one with `accessibilityRotorEntry(id:in:)` and share a `@Namespace`. [@a11y-rotor pp.61-65]
- If the targets are spans of text → pass `textRanges:` with `Range<String.Index>` values. [@a11y-rotor pp.65-67]
- If an entry can be offscreen inside a `ScrollViewReader` → scroll to it in the entry's closure. [@a11y-rotor pp.74-75]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityRotor(_:entries:entryLabel:)` | modifier | Rotor over identifiable data; `entryLabel` is a key path to a user-facing name | [@a11y-rotor p.60] |
| `accessibilityRotor(_:) { … }` | modifier with a view builder | Rotor whose entries you build | [@a11y-rotor pp.60-61] |
| `AccessibilityRotorEntry(_:id:)` | struct initializer | An entry for the view with that id | [@a11y-rotor p.61] |
| `AccessibilityRotorEntry(_:_:in:)` | struct initializer | An entry for an id inside a namespace | [@a11y-rotor p.63] |
| `AccessibilityRotorEntry(_:_:in:) { … }` | initializer with a trailing closure | Runs the closure (for example a scroll) when the entry is chosen | [@a11y-rotor p.75] |
| `accessibilityRotorEntry(id:in:)` | modifier | Marks this view as the entry with that id in that namespace | [@a11y-rotor pp.62-63] |
| `@Namespace` | property wrapper | Pairs entries with the rotor, even across views | [@a11y-rotor pp.62-64] |
| `accessibilityRotor(_:textRanges:)` | modifier | Rotor over `[Range<String.Index>]` of a text view | [@a11y-rotor pp.65-67] |
| `ScrollViewReader`, `scrollTo(_:)` | view, method | Brings an offscreen entry into view | [@a11y-rotor pp.74-75] |

## Example

From data, with the view builder: one `AccessibilityRotorEntry` per favorite game, made from its name and id [@a11y-rotor p.61]; [full listing](../raw/chapters/a11y-rotor.md#p61). The one-modifier form with `entries:` is on [The VoiceOver rotor](voiceover-rotor.md).

```swift
// Adapted from [@a11y-rotor p.61]
private let games: [VideoGame] = VideoGame.data
List(games){ game in
    VideoGameCell(game: game)
}
.accessibilityRotor("Favorited Games") {
    ForEach(games, id: \.id) { game in
        if game.isFavorite {
            AccessibilityRotorEntry(game.name, id: game.id)
        }
    }
}
```

From views without identity: one rotor that jumps between color rows. Each `HStack` gets the id and the entry modifier, and `ColorSquareRow`'s body is a `ForEach` of squares [@a11y-rotor pp.63-64]; [full listing](../raw/chapters/a11y-rotor.md#p63).

```swift
// Adapted from [@a11y-rotor p.63; @a11y-rotor p.75]
// … the redColors, blueColors and greenColors properties
@Namespace private var customRotorNamespace
var body: some View {
    VStack {
        HStack {
            ColorSquareRow(colors: redColors.colors)
        }
        .id(redColors.id)
        .accessibilityRotorEntry(id: redColors.id, in: customRotorNamespace)
        // … Spacer(), then the same for blueColors and greenColors
    }
    .accessibilityRotor("Color Rows") {
        let rowID: [UUID] = [redColors.id,blueColors.id,greenColors.id]
        ForEach(rowID, id: \.self) { model in
            AccessibilityRotorEntry("Color Rows", model, in: customRotorNamespace)
        }
    }
}
```

From text: phone numbers found with a regular expression [@a11y-rotor p.67]; [full listing](../raw/chapters/a11y-rotor.md#p66).

```swift
// Adapted from [@a11y-rotor p.67]
// … @State private var welcomeText, the directory text (pp.66-67)
TextEditor(text: $welcomeText)
    .font(.system(size: 22, weight: .medium, design: .rounded))
    .padding()
    .accessibilityRotor("Employee Phone Numbers", textRanges: self.phoneRanges())

private func phoneRanges() -> [Range<String.Index>] {
    let phoneRegex: String = "[(][0-9]{3}[)][-][0-9]{3}[-][0-9]{4}"
    guard let regexPattern = try? NSRegularExpression(pattern: phoneRegex, options: .caseInsensitive) else {
        return []
    }
    let welcomeTextRange = NSRange(welcomeText.startIndex..., in: welcomeText)
    let phoneNumMatches = regexPattern.matches(in: welcomeText, options: [], range: welcomeTextRange)
    return phoneNumMatches.compactMap { Range($0.range, in: welcomeText) }
}
```

## Gotchas

- p.63 declares `customRotorNamespace`, but its modifiers print `customRotorNames` and its entries `customRotor`. The Example uses the declared name, as the scrolling sample on p.75 does. [@a11y-rotor p.63; @a11y-rotor p.75]
- `entryLabel` only matters on macOS, according to the book. [@a11y-rotor p.60]
- The first two approaches need a `List`, a `ForEach` or a `ScrollView` with explicit ids; a plain `VStack` needs the entry modifier and a namespace. [@a11y-rotor pp.61-62]
- Rotors look for the container trait. `List` and `LazyVStack` have it; another custom view may need `.accessibilityElement(children: .combine)` before the rotor picks it up. [@a11y-rotor p.74] Another chapter points to `.contain` for this; both versions are on [accessibilityElement(children:)](accessibilityelement-children.md#gotchas).
- Inside a `ScrollViewReader`, an entry's content may be offscreen when the rotor reaches it. Give the entry a trailing closure that calls `reader.scrollTo(model)`; [full listing](../raw/chapters/a11y-rotor.md#p74). [@a11y-rotor pp.74-75]
- Text ranges are simpler than in UIKit: plain `Range<String.Index>` values, no `UITextRange`. [@a11y-rotor p.65]

## Since the book

- **Book gap:** Apple's documentation for `accessibilityRotor(_:entries:entryLabel:)` says the rotor must be attached to a `ScrollView`, or to an accessibility element directly within one such as a `ForEach`, and its examples put `.accessibilityElement(children: .contain)` on the scroll view. Apple describes `.contain` as making the view an accessibility container whose children stay separate elements, and `.combine` as merging the children into one element. ([Apple: accessibilityRotor(_:entries:entryLabel:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrotor(_:entries:entrylabel:)), [Apple: contain](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior/contain), [Apple: combine](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior/combine), checked 2026-12-01)
- **Book gap:** With `accessibilityRotor(_:entries:entryID:entryLabel:)`, SwiftUI scrolls entries into place as needed. For an entry in a namespace, or where no `ScrollView` is present, Apple says the entry's `prepare` closure may be needed to scroll the element into position with `ScrollViewReader`. ([Apple: accessibilityRotor(_:entries:entryID:entryLabel:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrotor(_:entries:entryid:entrylabel:)), [Apple: AccessibilityRotorEntry](https://developer.apple.com/documentation/swiftui/accessibilityrotorentry), checked 2026-12-01)

## Related

- [The VoiceOver rotor](voiceover-rotor.md): when a custom rotor is worth it, and the system rotor types
- [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md): the UIKit equivalent
- [accessibilityElement(children:)](accessibilityelement-children.md): making a custom view visible to the rotor
