---
type: api
title: AccessibilityFocusState
summary: "SwiftUI's property wrapper for accessibility focus. Bind it with accessibilityFocused to read focus, set it to move focus, and scope it to one technology."
aliases: [AccessibilityFocusState, accessibilityFocused, AccessibilityTechnologies, move accessibility focus in SwiftUI]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-focus pp.128-131, a11y-focus pp.134-136]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# AccessibilityFocusState

A SwiftUI struct, used as a property wrapper, that holds accessibility focus. SwiftUI updates its value as the focus of VoiceOver, Switch Control and other technologies moves, and the `accessibilityFocused(_:equals:)` modifier ties it to views. Together they do the job of UIKit's focus overrides [@a11y-focus p.128].

## When to use

- If a view should know whether it has focus → bind a `Bool` focus state with `.accessibilityFocused($isFocused)` and react to its changes. [@a11y-focus pp.128-129]
- If focus should move between several views from code → use an optional `Hashable` enum, bind each view to one case with `equals:`, and assign the case you want focused. [@a11y-focus p.134]
- If a field should have focus when the screen appears → the book's sample assigns the state in `onAppear`, after a 0.35-second delay it does not explain (see Gotchas). [@a11y-focus p.130]
- If only one technology matters → create the state with `AccessibilityFocusState(for:)` and an `AccessibilityTechnologies` value such as `.voiceOver`. [@a11y-focus pp.134-135]
- If the focus state should trigger an action automatically → first check that the action is low cost and would be helpful, not obnoxious, every time; the test is on [Running actions when an element gains focus](actions-on-accessibility-focus.md). [@a11y-focus pp.130-131]

UIKit's focus methods are on [Accessibility focus](accessibility-focus.md).

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `AccessibilityFocusState` | struct, used as `@AccessibilityFocusState` | Holds the focus state; SwiftUI writes to it as focus enters and leaves | [@a11y-focus pp.128-129] |
| `accessibilityFocused(_:)` | modifier | Binds a `Bool` focus state to the view | [@a11y-focus p.129] |
| `accessibilityFocused(_:equals:)` | modifier | Binds the view to one value of the focus state; assigning that value moves focus to the view | [@a11y-focus p.128; @a11y-focus p.134] |
| `init(for technologies: AccessibilityTechnologies) where Value == Bool` | initializer | Limits the focus state to the technologies you pass | [@a11y-focus p.135] |
| `AccessibilityTechnologies` | type | Names the technologies, such as `.voiceOver` | [@a11y-focus p.135] |

## Example

Each square reports its own focus state through its accessibility value [@a11y-focus pp.128-129]; [full listing](../raw/chapters/a11y-focus.md#p128).

```swift
// Adapted from [@a11y-focus pp.128-129]
@State private var focusText: String = "Focus State:\nUnknown"
@AccessibilityFocusState private var isFocused: Bool

ZStack {
    // …
}
.frame(width: 100, height: 100)
.accessibilityElement(children: .combine)
.accessibilityValue(focusText)
.accessibilityFocused($isFocused)
.onChange(of: isFocused) { val in
    if val {
        focusText = "Focus State:\nFocused"
    } else {
        focusText = "Focus State:\nNot Focused"
    }
}
```

A form moves focus to its text field shortly after it appears [@a11y-focus pp.129-130]; [full listing](../raw/chapters/a11y-focus.md#p129).

```swift
// Adapted from [@a11y-focus pp.129-130]
enum AXPurchaseFocusableElement: Hashable {
    case textfield
    case button
}
@State private var additionField:String = ""
@AccessibilityFocusState private var axFocus: AXPurchaseFocusableElement?
Form {
    // …
    TextField("", text: $additionField, prompt: Text("What's 3+4?"))
        .accessibilityFocused($axFocus, equals: .textfield)
    Button("Continue"){ }
    // …
    .accessibilityFocused($axFocus, equals: .button)
}
.onAppear {
    DispatchQueue.main.asyncAfter(deadline: .now() + 0.35) {
        self.axFocus = .textfield
    }
}
```

To limit the same state to VoiceOver [@a11y-focus p.135]:

```swift
@AccessibilityFocusState(for: .voiceOver) private var axFocus: AXPurchaseFocusableElement?
```

## Gotchas

- When focus leaves, SwiftUI sets the state to `false` for a `Bool` and to `nil` for a custom type, so declare a custom type as optional. [@a11y-focus p.129; @a11y-focus p.134]
- Any type that conforms to `Hashable` works with `equals:`. [@a11y-focus p.134]
- Without `init(for:)`, the state follows any active technology: VoiceOver, Switch Control and more. [@a11y-focus p.128]
- p.135 prints `init(for:)` with `where Value == Bool`, yet the example right after it passes an optional enum type. One of the two is probably wrong; not compiled here. [@a11y-focus p.135]
- **Not in the book:** why the `onAppear` assignment waits 0.35 seconds, and whether a shorter delay or none works. [@a11y-focus p.130]
- **Not in the book:** p.129 compares moving focus here with what the Switch Control chapter did in UIKit, but the cited pages print no UIKit code that moves focus. See [Screen and layout change notifications](screen-change-notifications.md). [@a11y-focus p.129]

## Since the book

- **iOS 17:** Apple's documentation marks the one-parameter `onChange(of:perform:)` used in the first sample deprecated; use `onChange(of:initial:_:)`, whose closure takes zero or two parameters. Apple notes that the replacement captures values from the new state, not the state before the change. ([Apple: onChange(of:perform:)](https://developer.apple.com/documentation/swiftui/view/onchange(of:perform:)), checked 2026-12-01)
- **iOS 26:** `accessibilityDefaultFocus(_:_:)` names the element an assistive technology such as VoiceOver lands on first: when a scene appears, when a focus state update moves focus, and when the layout changes and focus must move to new content. Apple's documentation mentions no delay. ([Apple: accessibilityDefaultFocus(_:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilitydefaultfocus(_:_:)), checked 2026-12-01)

## Related

- [Accessibility focus](accessibility-focus.md): what focus is, and UIKit's focus methods, identifiers and focused-element query
- [Screen and layout change notifications](screen-change-notifications.md): moving VoiceOver focus after a screen change
- [Running actions when an element gains focus](actions-on-accessibility-focus.md): which actions are worth running on focus
- [Keyboard focus and selection](keyboard-focus-navigation.md): selection that follows focus, and the focus halo
