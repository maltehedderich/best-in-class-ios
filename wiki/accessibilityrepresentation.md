---
type: api
title: accessibilityRepresentation
summary: Stand a stock control in for a custom-built or Canvas-drawn view. Accessibility sees the stock control and the visual stays as it is.
aliases: [accessibilityRepresentation, accessible custom control in SwiftUI, accessible Canvas chart, accessibility stand-in view]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-swiftui pp.329-335]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# accessibilityRepresentation

A SwiftUI modifier that reflects any view or stock control to the accessibility engine in place of the view that is actually drawn. You keep the custom look and gain Apple's accessibility work for the stock control [@a11y-swiftui pp.329-330].

## When to use

- If a custom view looks and acts like a stock control (a photo with "Add to Order" on it that works as a button) → put that stock control in the representation. [@a11y-swiftui pp.330-332]
- If a view is drawn with `Canvas` and has no accessibility of its own → build a `ForEach` over the same data that drew it, so each item is its own element. [@a11y-swiftui pp.332-335]
- If you only need to group, merge or hide existing views → use the `accessibilityElement(children:)` modes instead: contain for lists, combine to flatten, ignore to opt out. [@a11y-swiftui p.329]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityRepresentation { … }` | view modifier, takes a `ViewBuilder` | What the accessibility engine sees instead of the real view | [@a11y-swiftui pp.331-332] |
| `Button("Add to Order") { }` | stock control used as a stand-in | Gives the element its role and label | [@a11y-swiftui pp.331-332] |
| `ForEach` inside the builder | view | One element per data item | [@a11y-swiftui pp.332-335] |
| `.accessibilityElement(children: .contain)` | modifier on the stand-in's container | Keeps the generated items together | [@a11y-swiftui p.335] |
| `.accessibilityLabel(_:)`, `.accessibilityValue(_:)` | modifiers | Name and value of each chart item | [@a11y-swiftui p.335] |

## Example

A button stand-in. The view is a `ZStack` of image, overlay and text; the representation says "button" and the visual is untouched [@a11y-swiftui pp.330-332]; [full listing](../raw/chapters/a11y-swiftui.md#p331).

```swift
// Adapted from [@a11y-swiftui pp.331-332]
ZStack {
    Image("Healthy Food")
        .resizable()
    // …
    Text("Add to Order")
        .font(.title)
    // …
}
.cornerRadius(8.0)
.frame(width: 280, height: 200, alignment: .center)
.accessibilityRepresentation {
    Button("Add to Order") { }
}
.onTapGesture {
    onOrder()
}
```

A `Canvas` chart: one stand-in item per data point, using the data that draws the bars [@a11y-swiftui pp.333-335]; [full listing](../raw/chapters/a11y-swiftui.md#p333).

```swift
// Adapted from [@a11y-swiftui pp.334-335]
Canvas { ctx, size in
    // …
}
// … .padding and .background modifiers
.accessibilityRepresentation {
    VStack {
        ForEach(caloricIntake.indices, id: \.self) { index in
            RoundedRectangle(cornerSize: .zero)
                .accessibilityValue("\(caloricIntake[index]) minutes of exercise.")
                .accessibilityLabel("Exercise for \(dayOfWeekFor(index:index).long)")
        }
    }
    .accessibilityElement(children: .contain)
}
```

## Gotchas

- SwiftUI hides the representation and makes it non-interactive; it only creates elements for the engine. Keep the view's own `onTapGesture`. [@a11y-swiftui p.332]
- The stand-in's action is empty in the sample, and `onOrder()` has a placeholder body; the real work stays in the tap handler. [@a11y-swiftui pp.331-332]
- When Apple changes how buttons work with the engine, the stand-in gains that for free. [@a11y-swiftui p.332]
- The second listing has an empty `// Xcode ->` file comment, reuses the name `SwiftUITechniquesFig5View` and splits across pp.331-332. The prose after it calls the element a `VStack`, but the code is a `ZStack`. [@a11y-swiftui pp.331-332]
- The chart sample names its data `caloricIntake` and `caloricCeiling` although the chart shows exercise minutes. Its value text says "minutes of exercise". [@a11y-swiftui pp.333-335]
- The sample's items are `RoundedRectangle` views; the book does not say whether another view type works as well. [@a11y-swiftui p.335]
- **Not in the book:** a UIKit counterpart, and a stand-in for a tab bar; p.342 names the route without code and is on [Accessible custom tab bars](custom-tab-bar-accessibility.md). [@a11y-swiftui pp.329-335]

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks `cornerRadius(_:antialiased:)`, used in the button sample, deprecated (iOS 27.3, in beta on the check date); use `clipShape(_:style:)`. ([Apple: cornerRadius(_:antialiased:)](https://developer.apple.com/documentation/swiftui/view/cornerradius(_:antialiased:)), [Apple: clipShape(_:style:)](https://developer.apple.com/documentation/swiftui/view/clipshape(_:style:)), checked 2026-12-01)
- **Book gap:** Apple names a first choice before the stand-in: a custom style, such as a custom `ToggleStyle`, inherits the accessibility of its control automatically. Use `accessibilityRepresentation(representation:)` when the view cannot use its parent's accessibility elements. ([Apple: accessibilityRepresentation(representation:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrepresentation(representation:)), [Apple: ToggleStyle](https://developer.apple.com/documentation/swiftui/togglestyle), checked 2026-12-01)

## Related

- [Make a custom control accessible](make-a-custom-control-accessible.md): where the stand-in fits among the other steps
- [accessibilityElement(children:)](accessibilityelement-children.md): contain, combine and ignore
- [Accessible custom tab bars](custom-tab-bar-accessibility.md): the tab bar alternative to a representation
