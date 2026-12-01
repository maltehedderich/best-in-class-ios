---
type: topic
title: Conditional modifiers and view identity in SwiftUI
summary: "In most cases, don't branch with if to apply a modifier: an .if extension changes the view's identity and breaks animations. Keep one modifier chain and feed it an inert value."
aliases: [conditional modifier, view identity, if modifier extension, inert modifier value, ternary in modifier]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-adaptable pp.238-242]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Conditional modifiers and view identity in SwiftUI

Accessibility code in SwiftUI keeps running into one question: how to apply a modifier only while a setting is on, such as an animation only when Reduce Motion is off [@a11y-adaptable pp.238-239]. The easy answers, an `if` that returns two views or an `.if` view extension, change the view's identity. The book's answer is one modifier chain whose values depend on the setting [@a11y-adaptable pp.239-241].

## Rules

- Don't return the same view twice from an `if`/`else`, once plain and once with modifiers: you then have two view instances to manage, read and maintain. [@a11y-adaptable pp.238-239]
- Keep one set of modifiers and put the condition inside their arguments, so that in the off case the modifier has no effect. [@a11y-adaptable p.239]
- In most cases, don't write an `.if` view extension that applies modifiers only when a condition holds. Its two branches are two different view types, so the view's identity changes. [@a11y-adaptable pp.239-240]
- Choose between two values with a ternary inside one modifier: `.foregroundColor(showRed ? .red : .black)`. [@a11y-adaptable p.241]
- If the modifier has a "no effect" value → pass it for the off case, often `nil`: `.frame(width: shouldShowWider ? 300 : nil)`. [@a11y-adaptable p.241]
- Return two different views only when you understand what that does to identity; sometimes it is what you want, or it can't be avoided. [@a11y-adaptable p.241]

## How it works

| Approach | Identity | Verdict | Page |
|---|---|---|---|
| `if`/`else` returning the view with and without modifiers | two view instances | avoid: twice the code to keep in step | [@a11y-adaptable pp.238-239] |
| `.if(condition) { view in … }` extension | two different view types | avoid in most cases: animations fall back to a fade | [@a11y-adaptable pp.239-241] |
| Ternary inside one modifier | kept | the default | [@a11y-adaptable p.241] |
| Inert value, such as `nil`, for the off case | kept | the default when the modifier has a no-op value | [@a11y-adaptable p.241] |

- SwiftUI can't interpolate between two different view types. A color change made through the `.if` extension therefore fades one view out and the other in instead of animating the color. [@a11y-adaptable pp.240-241]
- In the Reduce Motion fix, the opacity expression only yields 0.0 while the view is hidden and motion is allowed. With Reduce Motion on, the view starts at 1.0, so the animation modifier stays in place but has nothing to animate. [@a11y-adaptable p.239]
- Branching leads to bugs that are hard to debug if you don't know about identity, a risk the book calls out for developers new to SwiftUI. Its recommendation: aim for one set of modifiers. [@a11y-adaptable pp.240-241]

## Implementation

### SwiftUI

The What's New fix keeps every modifier and folds the setting into the opacity [@a11y-adaptable p.239]; [full listing](../raw/chapters/a11y-adaptable.md#p239). The setting comes from `@Environment(\.accessibilityReduceMotion)` [@a11y-adaptable p.238].

```swift
WhatsNewView2()
    .opacity(isHidden && !prefersReducedMotion ? 0.0 : 1.0)
    .animation(.easeInOut(duration: 1.0))
    .onAppear {
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {
            self.isHidden = false
    }
```

The extension the book advises against [@a11y-adaptable pp.239-240]; [full listing](../raw/chapters/a11y-adaptable.md#p239):

```swift
extension View {
    @ViewBuilder func `if`<Content: View>(_ shouldModify: Bool, modified: (Self) -> Content) -> some View {
        if shouldModify {
            modified(self)
        } else {
            self
        }
    }
}
```

## Pitfalls

- The p.239 fix opens two closures, `.onAppear` and `asyncAfter`, but prints only one closing brace; the snippet keeps the brace count as printed. [@a11y-adaptable p.239]
- The `.if` extension takes no `else` closure, yet the `showRed` sample passes one, and its `Text("Test)` lacks the closing quote, as do the two good samples on p.241. Read those samples as pseudocode. [@a11y-adaptable pp.239-241]
- The two-view sample names its state `hidden` (p.238), the fix names it `isHidden` (p.239), and the fix uses `WhatsNewView2()` where the other samples use `WhatsNewView()`. [@a11y-adaptable pp.238-240]
- These samples call `.animation(_:)` with an animation only, no `value:`. The form with `value:` is on [Reduce Motion](reduce-motion.md#swiftui). [@a11y-adaptable pp.238-240]
- **Not in the book:** the pages say an `.if` branch breaks identity but do not show the case where returning two views is the right call, or how to tell. [@a11y-adaptable p.241]

## Since the book

- **iOS 15:** Apple's documentation marks the `animation(_:)` form without a value deprecated since iOS 15 and names `animation(_:value:)` or `withAnimation(_:_:)` instead. `animation(_:value:)` takes an optional `Animation` too, so `nil` stays the inert value. ([Apple: animation(_:) (deprecated)](https://developer.apple.com/documentation/swiftui/view/animation(_:)-1hc0p), [Apple: animation(_:value:)](https://developer.apple.com/documentation/swiftui/view/animation(_:value:)), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)` deprecated (iOS 27.3, in beta on the check date) in favor of `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), [Apple: foregroundStyle(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundstyle(_:)), checked 2026-12-01)

## Related

- [Reduce Motion](reduce-motion.md): the setting this pattern serves most, in UIKit and SwiftUI
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): the settings you feed into the modifiers
- [Bold Text and Button Shapes](bold-text-and-button-shapes.md): a border whose width is 0 when the setting is off, another inert value
