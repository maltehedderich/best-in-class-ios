---
type: api
title: Custom environment keys
summary: "Wrap a check you repeat, such as Reduce Motion or Reduce Transparency, in an EnvironmentKey and an EnvironmentValues property."
aliases: [EnvironmentKey, custom environment key, defaultValue, EnvironmentValues extension]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-preferences pp.285-289]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Custom environment keys

A type that adopts SwiftUI's `EnvironmentKey` protocol, plus a property in an `EnvironmentValues` extension, gives you an environment value of your own. The book uses one to turn a compound accessibility check into a single value that views read like the system's [@a11y-preferences pp.286-287].

## When to use

- If you keep writing the same compound check, such as Reduce Motion together with Reduce Transparency → consider a custom key for it. [@a11y-preferences pp.285-286]
- If the check appears once → a local Boolean that combines the two environment values is fine. [@a11y-preferences pp.285-286]
- If your app's accessibility needs mix several settings → expect a few of these keys; the author writes a few in SwiftUI. [@a11y-preferences p.288]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `EnvironmentKey` | protocol | Declares a key; it requires the type of the value and a default value | [@a11y-preferences p.286] |
| `defaultValue` | static property | The value the key reports; the book computes it from `UIAccessibility` | [@a11y-preferences p.286] |
| `typealias Value` | type alias | The type the key stands for, `Bool` here | [@a11y-preferences p.286] |
| `EnvironmentValues` extension | computed property | Exposes the key under a name: `get { self[Key.self] }`. Leave it read-only, or add a setter to make it writable | [@a11y-preferences pp.286-287] |
| `@Environment(\.axAllowsBlurredAnimations)` | property wrapper | Reads the custom value in a view, like any system value | [@a11y-preferences p.287] |

## Example

The repeated check, inline, is two environment reads and a Boolean [@a11y-preferences p.286]:

```swift
@Environment(\.accessibilityReduceMotion) var axReduceMotionOn
@Environment(\.accessibilityReduceTransparency) var axReduceTransparencyOn

let shouldAnimate: Bool = !axReduceMotionOn && !axReduceTransparencyOn
```

As a key, it is declared once [@a11y-preferences p.286]; [full listing](../raw/chapters/a11y-preferences.md#p286):

```swift
private struct AXBlurredAnimationsEnabled: EnvironmentKey {
    static let defaultValue: Bool = (!UIAccessibility.isReduceMotionEnabled && !UIAccessibility.isReduceTransparencyEnabled)
    typealias Value = Bool
}

extension EnvironmentValues {
    var axAllowsBlurredAnimations: Bool {
        get { self[AXBlurredAnimationsEnabled.self] }
    }
}
```

A view then reads it and passes it to the splash animation; read the Gotchas before copying the last line [@a11y-preferences p.287]; [full listing](../raw/chapters/a11y-preferences.md#p287):

```swift
// Adapted from [@a11y-preferences p.287]
@Environment(\.axAllowsBlurredAnimations) var allowsBlurredAnimations: Bool
// …
    .animation(allowsBlurredAnimations ? nil : .easeOut, value: scale)
```

## Gotchas

- The sample looks inverted. `defaultValue` is true when neither Reduce Motion nor Reduce Transparency is on, as the name `axAllowsBlurredAnimations` suggests. Yet the view passes `nil` to `animation` when the value is true, which turns the animation off exactly when the user allows motion. The prose (true when "both allow transparency and motion are off") can be read either way. The Example keeps the book's code. [@a11y-preferences pp.286-287]
- The p.286 snippet does not show where `let shouldAnimate` is declared. Placed next to the two `@Environment` properties, as printed, it probably does not compile; not compiled here. [@a11y-preferences p.286]
- p.285 says the splash view also fades out a blur view; the splash sample on p.287 only scales, with no blur in it. [@a11y-preferences p.285; @a11y-preferences p.287]
- **Not in the book:** the key's `defaultValue` is a `static let` computed from `UIAccessibility`, and no sample updates it. The pages do not say whether `axAllowsBlurredAnimations` follows a change the user makes in Settings while the app runs, the way the system values do. [@a11y-preferences pp.286-287]
- **Not in the book:** the setter is mentioned but not printed, and no sample writes the value into the environment. [@a11y-preferences pp.286-287]

## Since the book

- **iOS 18:** The `Entry()` macro, added in June 2024, declares a custom value in one line: attach `@Entry` to a property with a default value in an `EnvironmentValues` extension, with no separate key type. Apple lists it as available from iOS 13. ([Apple: Entry()](https://developer.apple.com/documentation/swiftui/entry()), [Apple: SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), checked 2026-12-01)
- **Book gap:** Apple's `EnvironmentKey` example gives the property a setter, `set { self[MyEnvironmentKey.self] = newValue }`, and writes the value for a view and its subviews with `environment(_:_:)`. It does not say whether a `defaultValue` read from a system setting follows later changes. ([Apple: EnvironmentKey](https://developer.apple.com/documentation/swiftui/environmentkey), [Apple: environment(_:_:)](https://developer.apple.com/documentation/swiftui/view/environment(_:_:)), checked 2026-12-01)

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): why each setting is read up front and followed live
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): the system values a key can combine
- [Reduce Motion](reduce-motion.md): the single-setting version of the splash sample, to compare the `animation` argument with
- [Reduce Transparency](reduce-transparency.md): the other half of the combined check
