---
type: api
title: Feedback generators
summary: "The three UIKit generators (impact with five styles, notification with three outcomes, selection) and a small wrapper that prepares and fires them."
aliases: [UIImpactFeedbackGenerator, UINotificationFeedbackGenerator, UISelectionFeedbackGenerator, UIImpactFeedbackGenerator.FeedbackStyle, impact haptic, notification haptic, selection haptic, Haptics wrapper]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-haptics pp.805-807, ux-haptics pp.809-811]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Feedback generators

UIKit plays the stock haptics through three generator classes, one per family: impact, notification and selection [@ux-haptics p.805; @ux-haptics p.807; @ux-haptics p.809]. They extend a common base class, but there is no shared object to create: you create the generator of the family you want to play [@ux-haptics p.809]. When to play which, and how sparingly, is on [Haptics](haptics.md).

## When to use

- If something snaps into place, collides with an element or hits a bound → `UIImpactFeedbackGenerator`, with the style whose force fits the physical metaphor. [@ux-haptics pp.805-806]
- If a task is done and you know how it went → `UINotificationFeedbackGenerator`: Success when nothing went wrong, Warning when it worked only in part, Error when it failed. [@ux-haptics pp.806-807]
- If an element's selection changes, as a time picker's does while it scrolls → `UISelectionFeedbackGenerator`. [@ux-haptics p.807]
- If no stock pattern fits → Core Haptics, which the book only names; see [Haptics](haptics.md). [@ux-haptics p.807]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIImpactFeedbackGenerator(style:)` | class | Impact haptics for physical metaphors, created with a style | [@ux-haptics p.805; @ux-haptics p.809] |
| `UIImpactFeedbackGenerator.FeedbackStyle` | enum | The force of the impact. The book lists five styles by name: Light, Medium, Heavy, Rigid, Soft | [@ux-haptics p.806; @ux-haptics p.809] |
| `impactOccurred()` | method | Plays the impact | [@ux-haptics p.809] |
| `impactOccurred(intensity:)` | method | Plays the impact with a custom `CGFloat` intensity | [@ux-haptics p.809] |
| `UINotificationFeedbackGenerator()` | class | Haptics that reinforce an outcome | [@ux-haptics p.806; @ux-haptics p.810] |
| `UINotificationFeedbackGenerator.FeedbackType` | enum | The outcome: Success, Warning, Error. The samples print `.success` and `.error` | [@ux-haptics p.806; @ux-haptics p.810] |
| `notificationOccurred(_:)` | method | Plays the outcome passed in | [@ux-haptics p.810] |
| `UISelectionFeedbackGenerator()` | class | The single selection pattern | [@ux-haptics p.807; @ux-haptics p.809] |
| `selectionChanged()` | method | Plays the selection pattern | [@ux-haptics p.809] |
| `prepare()` | method | Called on each generator right before it fires, in every wrapper function | [@ux-haptics pp.809-810] |
| `Haptics` | struct, app code | The book's wrapper: one static function per family | [@ux-haptics pp.809-810] |

## Example

The book's wrapper makes any stock haptic a single call; the notification function follows the same pattern [@ux-haptics pp.809-810] ([full listing](../raw/chapters/ux-haptics.md#p809)):

```swift
// Adapted from [@ux-haptics pp.809-810]
struct Haptics {
    static func hapticsSelectionFeedback() {
        let selection = UISelectionFeedbackGenerator()
        selection.prepare()
        selection.selectionChanged()
    }

    static func hapticImpactFeedback(style: UIImpactFeedbackGenerator.FeedbackStyle, intensity: CGFloat? = nil) {
        let impact = UIImpactFeedbackGenerator(style: style)
        impact.prepare()
        if let customIntensity = intensity {
            impact.impactOccurred(intensity: customIntensity)
        } else {
            impact.impactOccurred()
        }
    }
    // …
}
```

The notification function, and a call site that reports the outcome of a text scan [@ux-haptics p.810]:

```swift
// Adapted from [@ux-haptics p.810]
static func hapticNotificationFeedback(style: UINotificationFeedbackGenerator.FeedbackType) {
    let notification = UINotificationFeedbackGenerator()
    notification.prepare()
    notification.notificationOccurred(style)
}

func performOCR() {
    let taskResult = OCREngine.parse()

    switch taskResult {
    case .success:
        Haptics.hapticNotificationFeedback(style: .success)
    case .failure:
        Haptics.hapticNotificationFeedback(style: .error)
    }
}
```

## Gotchas

- Warning is the in-between outcome: the task worked only to a degree, such as a scan that read some of the text but not all of it. [@ux-haptics p.806]
- Error is a little more aggressive than the other two; it says that something went wrong. [@ux-haptics p.806]
- Impact has five patterns, notification three, selection one. [@ux-haptics pp.806-807]
- The OCR call site handles only success and failure, so it never plays Warning, the pattern p.806 suggests for a partial scan. [@ux-haptics p.806; @ux-haptics p.810]
- The wrapper has no opt-out. [Haptics](haptics.md) adds a guard on a stored preference at the top of each function. [@ux-haptics pp.810-811]
- **Not in the book:** what `prepare()` does, or how early before the event to call it; the wrapper calls it just before it fires. [@ux-haptics pp.809-810]
- **Not in the book:** the Swift case names of the five impact styles and of Warning; the pages list them by name only. [@ux-haptics p.806]

## Since the book

- **iOS 27:** `UIFeedbackGenerator`'s `init()`, which the notification and selection generators inherit, and `UIImpactFeedbackGenerator`'s `init(style:)` are deprecated in iOS 27.0; the replacements `init(view:)` (iOS 17.5) and `init(style:view:)` attach the generator to a view. The wrapper above creates its generators with the deprecated initializers. `UIImpactFeedbackGenerator` also has location variants of its trigger, such as `impactOccurred(intensity:at:)`. ([Apple: UIFeedbackGenerator](https://developer.apple.com/documentation/uikit/uifeedbackgenerator), [Apple: init()](https://developer.apple.com/documentation/uikit/uifeedbackgenerator/init()), [Apple: init(view:)](https://developer.apple.com/documentation/uikit/uifeedbackgenerator/init(view:)), [Apple: init(style:)](https://developer.apple.com/documentation/uikit/uiimpactfeedbackgenerator/init(style:)), [Apple: UIImpactFeedbackGenerator](https://developer.apple.com/documentation/uikit/uiimpactfeedbackgenerator), checked 2026-12-01)
- **iPadOS 17.5:** A fourth generator, `UICanvasFeedbackGenerator`, signals drawing events such as an object snapping to a guide; with Apple Pencil Pro on a compatible iPad it plays a haptic. ([Apple: UICanvasFeedbackGenerator](https://developer.apple.com/documentation/uikit/uicanvasfeedbackgenerator), checked 2026-12-01)
- **Book gap:** `prepare()` keeps the Taptic Engine ready for a short time (typically seconds) so feedback plays with lower latency. Call it before the triggering event: calling it right before the trigger, as the wrapper does, does not improve latency. It is optional but highly recommended. The Swift cases are `light`, `medium`, `heavy`, `rigid`, `soft` for `FeedbackStyle` and `success`, `warning`, `error` for `FeedbackType`. ([Apple: prepare()](https://developer.apple.com/documentation/uikit/uifeedbackgenerator/prepare()), [Apple: FeedbackStyle](https://developer.apple.com/documentation/uikit/uiimpactfeedbackgenerator/feedbackstyle), [Apple: FeedbackType](https://developer.apple.com/documentation/uikit/uinotificationfeedbackgenerator/feedbacktype), checked 2026-12-01)

## Related

- [Haptics](haptics.md): which family to use when, sparingly, on iPad too, with an in-app switch to turn them off
