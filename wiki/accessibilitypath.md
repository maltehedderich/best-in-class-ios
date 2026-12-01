---
type: api
title: accessibilityPath
summary: Override accessibilityPath to give the VoiceOver focus frame the element's real shape. Build the path in screen coordinates and leave the setter empty.
aliases: [accessibilityPath, UIAccessibilityPath, focus frame shape, VoiceOver focus outline]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-scenarios pp.302-306, a11y-scenarios pp.311-314]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# accessibilityPath

A `UIBezierPath?` property that replaces the default focus frame, a slightly rounded rectangle, with the shape you return [@a11y-scenarios p.303; @a11y-scenarios p.305]. The book says these APIs are not exposed to SwiftUI as of iOS 15 [@a11y-scenarios p.303].

## When to use

- If an element is a circle, a triangle or a map annotation, and the rectangular frame looks wrong → return a path with the element's geometry. Maps does this with a circle for its circular pins. [@a11y-scenarios pp.303-305]
- If the shape can move (a scroll view's content offset changes) → override the property and compute the path when asked. [@a11y-scenarios pp.313-314]
- If the custom path stops mattering → assign `nil` to get the default frame back. [@a11y-scenarios p.306]
- Expect a polish, not an audit fix: it makes VoiceOver incrementally better, and sighted VoiceOver users benefit. [@a11y-scenarios pp.303-306]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityPath` | property, `@NSCopying open var … UIBezierPath?` | The focus frame's shape, in screen coordinates; default `nil` | [@a11y-scenarios p.304; @a11y-scenarios pp.311-312] |
| `UIBezierPath(ovalIn:)` | initializer | A circle or ellipse in a rect | [@a11y-scenarios p.305] |
| `UIBezierPath(rect:)` | initializer | A rectangle | [@a11y-scenarios p.312] |
| `UIBezierPath()` | initializer | An empty path to draw yourself, with `move(to:)`, `addLine(to:)` and `close()` | [@a11y-scenarios pp.305-306; @a11y-scenarios p.313] |
| `convert(_:to:)` | method of `UIView` | With `nil` as the target, returns the value in screen coordinates | [@a11y-scenarios p.312] |

## Example

The circle: override the getter, convert the bounds to the screen, and leave the setter empty [@a11y-scenarios p.305]; [full listing](../raw/chapters/a11y-scenarios.md#p305).

```swift
open override var accessibilityPath: UIBezierPath? {
    get {
        var boundsToScreen = self.convert(self.bounds, to: nil)
        return UIBezierPath(ovalIn: boundsToScreen)
    }
    set { }
}
```

A triangle has no initializer, so it draws each point through `convert`, with `nil` for screen coordinates [@a11y-scenarios pp.305-306; @a11y-scenarios p.313]; [full listing](../raw/chapters/a11y-scenarios.md#p313).

```swift
// Adapted from [@a11y-scenarios p.313]
private func drawTriangle(with path:UIBezierPath, convertToScreenCoordinates:Bool = false) {
    path.move(to: self.convert(CGPoint(x: 0, y: 100), to: convertToScreenCoordinates ? nil : self))
    path.addLine(to: self.convert(CGPoint(x: 50, y: 0), to: convertToScreenCoordinates ? nil : self))
    path.addLine(to:self.convert(CGPoint(x: 100, y: 100), to: convertToScreenCoordinates ? nil : self))
    path.close()
}
```

The getter calls it with `convertToScreenCoordinates: true` and returns the path [@a11y-scenarios pp.305-306]. To go back to the default frame: `myCustomShape.accessibilityPath = nil` [@a11y-scenarios p.306].

## Gotchas

- The path must be in screen coordinates. The header comments say that setting or overriding it makes assistive technology prefer the path over the accessibility frame. [@a11y-scenarios pp.311-312]
- Override the property; do not assign a path. The engine asks often, and a shape in a scroll view moves with every frame. [@a11y-scenarios pp.313-314]
- The setter is empty on purpose: `set { }`. [@a11y-scenarios p.305; @a11y-scenarios p.313]
- The listing on p.313 prints the setter as `set { // do.nothing() }`, which puts the closing brace inside the comment. It does not compile as printed; the Example uses the form from p.305. [@a11y-scenarios p.313]
- The sample declares `var boundsToScreen` but only the rectangle case changes it. [@a11y-scenarios p.305; @a11y-scenarios p.312]
- The book's list on p.302 and its headings on pp.311 and 313 call this `UIAccessibilityPath`. No type of that name is printed; the API is the property `accessibilityPath`. [@a11y-scenarios pp.302-303; @a11y-scenarios p.311; @a11y-scenarios p.313]
- The chapter's drag descriptors can be supplied "on demand" in the same way, by overriding instead of assigning. [@a11y-scenarios p.311]
- **Not in the book:** a SwiftUI route for a custom focus shape. [@a11y-scenarios p.303]

## Since the book

- **iOS 17:** SwiftUI has a route for a custom focus shape: `contentShape(_:_:eoFill:)` with the `accessibility` kind makes the element's accessibility frame and path, and so the focus ring VoiceOver draws, match the shape without changing hit-testing; it also affects how the element is sorted. Apple says this is only needed when the hit-test shape differs significantly from the visual shape. ([Apple: ContentShapeKinds.accessibility](https://developer.apple.com/documentation/swiftui/contentshapekinds/accessibility), [Apple: contentShape(_:_:eoFill:)](https://developer.apple.com/documentation/swiftui/view/contentshape(_:_:eofill:)), checked 2026-12-01)
- **Book gap:** In UIKit, `accessibilityPathBlock` (iOS 17) takes a closure that returns the path, one of the block-based setters for accessibility attributes. ([Apple: accessibilityPathBlock](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilitypathblock), [Apple: Accessibility updates](https://developer.apple.com/documentation/updates/accessibility), checked 2026-12-01)

## Related

- [Accessibility elements](accessibility-elements.md): the elements whose frames the path replaces
- [Accessibility focus](accessibility-focus.md): the focus frame itself
- [Accessible drag and drop](accessible-drag-and-drop.md): the chapter's other override that the engine computes on demand
- [Make a custom control accessible](make-a-custom-control-accessible.md): where an optional path fits in the order of steps
- [VoiceOver](voiceover.md): what VoiceOver needs from every screen
