---
type: topic
title: Magic Tap
summary: "A two-finger VoiceOver gesture that works anywhere and runs the current screen's single most important action. Implement it only where one action clearly is that."
aliases: [accessibilityPerformMagicTap, ".magicTap", two-finger double tap]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-actions p.78, a11y-actions pp.81-83, a11y-actions pp.85-88, a11y-voiceover p.36]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Magic Tap

Magic Tap is a VoiceOver gesture, made with two fingers anywhere on the screen, that runs the one action that matters most in the current context. In the Phone app it answers or ends the call [@a11y-actions p.78; @a11y-actions p.87]. UIKit implements it as a system action override, SwiftUI through its action modifier [@a11y-actions pp.81-82]. The book describes the gesture in two ways; see Pitfalls.

## Rules

- Implement Magic Tap only for the most critical action of a screen. Not every screen needs one. [@a11y-actions p.78]
- Pick the core action of the experience: a messaging app sends the message, a VoIP app answers and hangs up calls, a podcast player plays and pauses. [@a11y-actions p.87]
- Let it stand for the whole view, not for one element: the user can perform it anywhere, whatever has focus. [@a11y-actions p.87]
- If the action belongs to one element, such as a slide control → override `accessibilityActivate()`. If it is critical for the screen as a whole → Magic Tap may be the better choice. [@a11y-actions p.85; @a11y-actions p.87]
- In UIKit, override `accessibilityPerformMagicTap()`, run the action and return `true`. [@a11y-actions pp.82-83]
- In SwiftUI, add `.accessibilityAction(.magicTap, { … })`. The sample's closure returns no `Bool`. [@a11y-actions pp.81-82]
- From the override, call the method the UI already uses and return `true`, even if that method knows nothing of success. [@a11y-actions pp.86-87]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Install it | Override `accessibilityPerformMagicTap() -> Bool` | `.accessibilityAction(.magicTap, { … })` | [@a11y-actions pp.81-83] |
| Kind of API | One of the `UIAccessibilityAction` overrides | A modifier similar to the one for named custom actions | [@a11y-actions p.78; @a11y-actions p.81] |
| Result | `Bool`: whether the action worked | None | [@a11y-actions p.78; @a11y-actions pp.81-82] |
| Where the book puts it | On the view controller | On the `Text` view | [@a11y-actions pp.81-83] |

In UIKit, custom actions are objects you create while Magic Tap is a method you override; SwiftUI blurs that line and installs both with similar modifiers [@a11y-actions p.81]. The other system overrides and the custom actions are on [UIAccessibilityAction](uiaccessibilityaction.md) and [Custom accessibility actions](custom-accessibility-actions.md).

## Implementation

### SwiftUI

Magic Tap switches a text view's background between blue and green [@a11y-actions pp.81-82]; [full listing](../raw/chapters/a11y-actions.md#p81). `bgColorIsBlue` is a property of the view whose declaration the page does not print.

```swift
// Adapted from [@a11y-actions pp.81-82]
Text("Magic Tap installed.\nDouble tap with two fingers to\nperform magic tap action.")
    .background(bgColorIsBlue ? Color.blue : Color.green)
    .accessibilityAction(.magicTap, {
        self.bgColorIsBlue.toggle()
    })
```

### UIKit

The same screen as a view controller: the override calls the method that already toggles the color [@a11y-actions pp.82-83]; [full listing](../raw/chapters/a11y-actions.md#p82).

```swift
// Adapted from [@a11y-actions pp.82-83]
class CustomAndSystemActionsFig2ViewController: BaseSampleViewController {
    private var bgColorIsBlue: Bool = true
    // … textLabel, and its layout in viewDidLoad()

    private func toggleBackgroundColorForText() {
        bgColorIsBlue.toggle()
        let newColor = bgColorIsBlue ? UIColor.blue : UIColor.green
        textLabel.backgroundColor = newColor
    }

    override func accessibilityPerformMagicTap() -> Bool {
        toggleBackgroundColorForText()
        return true
    }
}
```

## Pitfalls

- The book describes the gesture in two ways. The sample screen's text says to double tap with two fingers (pp.81-82), and so does the VoiceOver chapter's gesture list, as the gesture that starts or stops the current action, without the name Magic Tap (a11y-voiceover p.36). p.87 says users two-finger tap anywhere, and p.85 says a two-finger tap triggers `accessibilityActivate` too, so the actions chapter does not tell the two gestures apart. [@a11y-actions pp.81-82; @a11y-voiceover p.36; @a11y-actions p.85; @a11y-actions p.87]
- Don't rewrite the action's logic inside the override. The book's counterexample toggles `thingToFavorite.isFavorited` in `accessibilityPerformMagicTap()` instead of calling `toggleFavorite()`; at the next change, one of the two copies gets forgotten. [@a11y-actions pp.86-87]
- p.87 prints the method as `accessibilityMagicTap`; it is `accessibilityPerformMagicTap()`, as on p.78 and in the samples. [@a11y-actions p.78; @a11y-actions p.87]
- **Not in the book:** the samples put the override on a view controller (pp.82-83) and on a type the D.R.Y. sample does not name (p.86). The book does not say which objects VoiceOver asks for Magic Tap, or in what order, when the focused element has no override. [@a11y-actions pp.82-83; @a11y-actions p.86]

## How to test

Turn VoiceOver on, put focus on any element of the screen, and perform the Magic Tap gesture: the screen's main action should run wherever focus is [@a11y-actions p.87]. The book gives the gesture as a double tap with two fingers (pp.81-82) and as a two-finger tap (p.87), so the Pitfalls above apply [@a11y-actions pp.81-82; @a11y-actions p.87]. See [VoiceOver gestures](voiceover-gestures.md).

## Since the book

- **Book gap:** Apple's VoiceOver testing guide lists a two-finger tap as the gesture that stops and resumes speaking, and a one-finger double tap as the one that activates the selected element; it does not name the Magic Tap gesture. ([Apple: Supporting VoiceOver in your app](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app), checked 2026-12-01)

## Related

- [UIAccessibilityAction](uiaccessibilityaction.md): all six UIKit system action overrides, and the activate and Magic Tap gestures compared across chapters
- [Custom accessibility actions](custom-accessibility-actions.md): actions specific to your app, and SwiftUI's action modifiers
- [VoiceOver gestures](voiceover-gestures.md): the full gesture list
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): when `accessibilityActivate` fits a gesture-only control better
