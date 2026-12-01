---
type: api
title: "accessibilityElement(children:)"
summary: "SwiftUI's grouping modifier: combine merges children into one element, contain keeps them as a group, ignore replaces them with what you supply."
aliases: ["accessibilityElement(children:)", ".combine", ".contain", ".ignore", combine children, SwiftUI accessibility container]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-swiftui pp.324-329, a11y-rotor p.74]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# accessibilityElement(children:)

The SwiftUI modifier that creates a custom accessibility element and tells SwiftUI how to treat the elements inside it. Its argument, an `AccessibilityChildBehavior`, is `.combine`, `.contain` or `.ignore`. Most custom SwiftUI accessibility work starts here [@a11y-swiftui p.324].

## When to use

- If the children describe one thing and the user should hear them in one stop → `.combine`, SwiftUI's version of flattening. It eases navigation, and with a depth-heavy view tree it is typically the choice to consider. [@a11y-swiftui p.325; @a11y-swiftui p.329]
- If the children are a list of data the user should step through in order before moving on → `.contain`. The book calls it useful for depth-heavy controls like lists. [@a11y-swiftui pp.326-327; @a11y-swiftui p.329]
- If the children are decorative, or too complex or verbose to read as they are → `.ignore`, then describe the element yourself. [@a11y-swiftui pp.327-329]
- If a view doesn't show up in a rotor → the book applies `.combine` so the rotor can pick it up. [@a11y-rotor p.74]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityElement(children:)` | modifier | Creates a custom accessibility element and sets how its children are treated | [@a11y-swiftui p.324] |
| `AccessibilityChildBehavior` | struct | How the accessibility engine treats the children | [@a11y-swiftui p.324] |
| `.combine` | behavior | Flattens the view and its children into one element. For a `VStack` of two `Text` views, VoiceOver reads both texts as one, with the trait `.isStaticText`. A stock `Button` inside becomes a custom action | [@a11y-swiftui pp.325-326] |
| `.contain` | behavior | The view becomes a container; its children are visited in order before the next container, and it joins the Container rotor | [@a11y-swiftui pp.326-327] |
| `.ignore` | behavior | The view and its children leave the accessibility engine; a new element takes their place and reports only what you add | [@a11y-swiftui pp.327-328] |
| (no modifier) | default | A `VStack` acts as a container and each `Text` is its own element | [@a11y-swiftui pp.328-329] |

## Example

`.combine` merges the stack into one element and turns the stock `Button` into a custom accessibility action [@a11y-swiftui p.326] ([full listing](../raw/chapters/a11y-swiftui.md#p326)):

```swift
// Adapted from [@a11y-swiftui p.326]
VStack {
    Text("Combine Children")
        .font(.headline)
    Text("Both Text view values are reported.")
    Button("Tap Me") {
        // This button and its action will be pulled
        // Out as a custom accessibility action for us
    }
}
.accessibilityElement(children: .combine)
```

`.ignore` hides the children, so you supply the value and the trait [@a11y-swiftui p.328] ([full listing](../raw/chapters/a11y-swiftui.md#p328)):

```swift
// Adapted from [@a11y-swiftui p.328]
VStack {
    Text("Ignore")
        .font(.headline)
    Text("Both Text view values are reported.")
}
.accessibilityElement(children: .ignore)
.accessibilityValue("Ignore behavior. Children aren't reported.")
.accessibilityAddTraits(.isStaticText)
```

## Gotchas

- `.combine` assumes the children can be treated as one element. Stock `Button`s carry over as custom actions; more customized controls may not, so try it on a device. [@a11y-swiftui p.326]
- **Not in the book:** p.325 gives the `.combine` output (the joined text, the `.isStaticText` trait) only for two `Text` views. p.326 does not say what VoiceOver reads, or which trait it reports, once the stack holds a `Button`. [@a11y-swiftui pp.325-326]
- `.contain` wraps the view in a `UIViewRepresentable` behind the scenes. [@a11y-swiftui p.324]
- `.contain` doesn't slow users down much, because the rotor lets them skip between containers, unless other parts of the screen carry the wrong traits. [@a11y-swiftui p.327]
- After `.ignore`, the element tells VoiceOver nothing until you add the traits and the label or value. [@a11y-swiftui p.328]
- p.74 says rotors look for the container trait, and p.327 says `.contain` puts a view in the Container rotor, yet p.74's fix for a view missing from a rotor uses `.combine`. [@a11y-rotor p.74; @a11y-swiftui p.327]

## Since the book

- **Book gap:** Apple documents what `.combine` does with a `Button`: the new element merges properties from all non-hidden children, some properties are transformed or ignored, not all traits are merged, and a `default` action may become a named action. Apple's own example combines an image, a name and an "Options" `Button`. It does not say what VoiceOver reads. ([Apple: combine](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior/combine), checked 2026-12-01)
- **Book gap:** Called without an argument, `accessibilityElement(children:)` uses `.ignore`. ([Apple: accessibilityElement(children:)](https://developer.apple.com/documentation/swiftui/view/accessibilityelement(children:)), checked 2026-12-01)
- **Book gap:** Apple's example for `accessibilityRotor(_:entries:)` puts `.accessibilityElement(children: .contain)`, not `.combine`, on a `ScrollView` around a `LazyVStack`, and attaches the rotor there. Apple's documentation does not say which views carry the container trait on their own. ([Apple: accessibilityRotor(_:entries:)](https://developer.apple.com/documentation/swiftui/view/accessibilityrotor(_:entries:)), checked 2026-12-01)

## Related

- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): when and why to merge a row into one element
- [Accessibility elements](accessibility-elements.md): the UIKit side, `UIAccessibilityElement` and `accessibilityElements`
- [VoiceOver reading order and grouping](voiceover-reading-order.md): containers and sort priority for the reading order
- [accessibilityRotor](accessibilityrotor.md): SwiftUI rotors, which need container views
- [Accessibility input labels](accessibility-input-labels.md): short spoken names for elements with long or icon-only labels
- [accessibilityRepresentation](accessibilityrepresentation.md): standing a stock control in for a custom-drawn view
- [AXCustomContent and accessibilityCustomContent](axcustomcontent.md): the custom content APIs in UIKit and SwiftUI
- Playbooks that use this page: [Make a list cell accessible](make-a-list-cell-accessible.md)
