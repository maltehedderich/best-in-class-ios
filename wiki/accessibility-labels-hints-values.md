---
type: topic
title: Labels, hints and values
summary: "The label names an element, the value gives its current state, the hint says what using it does. Image-only buttons need a label; add a hint or value only where it helps."
aliases: [accessibilityLabel, accessibilityHint, accessibilityValue, The Big Three, UIAccessibilityLabel, UIAccessibilityHint, UIAccessibilityValue, conditional accessibility label, unlabeled button]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-basics pp.23-34, a11y-voiceover pp.42-43, a11y-swiftui pp.342-343, a11y-inspector pp.361-363]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Labels, hints and values

The book calls the label, the value and the hint "The Big Three", the properties with the biggest impact on VoiceOver [@a11y-basics p.28; @a11y-voiceover pp.42-43]. The section headings print them as `UIAccessibilityLabel`, `UIAccessibilityHint` and `UIAccessibilityValue`; the code uses the properties `accessibilityLabel`, `accessibilityHint` and `accessibilityValue` [@a11y-basics pp.28-32].

## Rules

- Leave the label alone when the system derives it: UIKit controls take it from their title, and SwiftUI sets it for text-based views most of the time. [@a11y-basics pp.28-29]
- If an element shows only an icon or an image → give it a label that names it ("Start Stream", "Add to Cart"). [@a11y-basics pp.30-31; @a11y-inspector pp.362-363]
- If that element is an image view acting as a button → also make it an element and give it the button trait; see [Accessibility elements](accessibility-elements.md). [@a11y-basics p.31; @a11y-inspector p.363]
- Keep labels short and to the point, and localize the label, the value and the hint. [@a11y-basics p.24]
- If the outcome of using the element isn't clear from its label → add a hint that says what will happen ("Start streaming the broadcast"). Hints are needed less often than labels. [@a11y-basics pp.30-31]
- If the element has a current value (a slider's level, the text typed into a field) → set `accessibilityValue` and let the label name the field ("Message Text"). [@a11y-basics p.32]
- Keep the value in sync as the state changes. Combine, closures or delegates are the places to update it. [@a11y-basics p.33]
- Don't fold the value or the hint into the label. iOS decides when to speak each one, and many elements need no hint or value at all. [@a11y-basics p.33]
- If a label should apply only in some states (SwiftUI) → pass `isEnabled:` to `accessibilityLabel` instead of removing the view. [@a11y-swiftui pp.342-343]

## How it works

| Property | Answers | Default | Example | Page |
|---|---|---|---|---|
| `accessibilityLabel` | What is the element? | Derived from a UIKit control's title; set by SwiftUI most of the time | "Start Stream" | [@a11y-basics pp.28-31; @a11y-voiceover pp.42-43] |
| `accessibilityValue` | What is its value now? | not shown | The text typed into a message field | [@a11y-basics p.32; @a11y-voiceover pp.42-43] |
| `accessibilityHint` | What happens if I use it? | not shown | "Start streaming the broadcast" | [@a11y-basics pp.30-32; @a11y-voiceover p.43] |

## Implementation

The book's broadcast screen has an image view that acts as a play button [@a11y-basics pp.30-31].

### SwiftUI

The play icon gets its hint and label with `.accessibility(hint:)` and `.accessibility(label:)`, and the message field its value with `.accessibility(value:)` [@a11y-basics pp.31-32] ([full listing](../raw/chapters/a11y-basics.md#p31)):

```swift
// Adapted from [@a11y-basics pp.31-32]
Image(systemName: "play.fill")
    .aspectRatio(contentMode: .fit)
    .frame(width: 44, height: 44)
    .foregroundColor(.blue)
    .accessibility(hidden: false)
    .accessibility(hint: Text("Start streaming the broadcast"))
    .accessibility(label: Text("Start Stream"))

@State private var chatMessage: String = "Let's chat accessibility!"

TextField("Tap to enter a message", text: $chatMessage)
    .accessibility(value: Text(chatMessage))
```

The Inspector chapter's fix gives an icon both the button trait and a label [@a11y-inspector p.363] ([full listing](../raw/chapters/a11y-inspector.md#p363)):

```swift
// Adapted from [@a11y-inspector p.363]
Image(systemName:"cart.circle.fill")
    .resizable()
    .frame(width: 54, height: 54)
    .foregroundColor(.blue)
    .accessibilityAddTraits(.isButton)
    .accessibilityLabel("Add to Cart")
    .onTapGesture {
        showConfirmation.toggle()
    }
    // …
```

A label that applies only while a demo can be played [@a11y-swiftui p.343] ([full listing](../raw/chapters/a11y-swiftui.md#p343)):

```swift
// Adapted from [@a11y-swiftui p.343]
// …
Button {
    playSelectedDemo()
} label: {
    Image(systemName: "play.fill")
}
.accessibilityLabel(Text("Play demo."), isEnabled: isDemoEnabled)
```

### UIKit

The image view becomes an element with a label, a hint and the button trait, and the text field reports its text as the value [@a11y-basics pp.31-32] ([full listing](../raw/chapters/a11y-basics.md#p31)):

```swift
// Adapted from [@a11y-basics pp.31-32]
let imageView = UIImageView(image: UIImage(systemName: "play.fill"))
// …
imageView.accessibilityLabel = "Start Stream"
imageView.accessibilityHint = "Start streaming the broadcast"
imageView.isAccessibilityElement = true
imageView.accessibilityTraits = .button
imageView.isUserInteractionEnabled = true

let textField = UITextField(frame: .zero)
// …
textField.accessibilityValue = textField.text
```

## Pitfalls

- An icon is not enough even on a real `UIButton` or SwiftUI `Button`: without a label, VoiceOver can't say what it is for. [@a11y-basics p.31]
- An icon with a tap gesture and no label or trait is skipped completely. Accessibility Inspector's auto navigation passes right over it. [@a11y-inspector p.362]
- The SwiftUI play-icon sample sets no button trait, while its UIKit twin sets `.button` and enables user interaction. [@a11y-basics p.31] The Inspector chapter's fix for a similar icon adds `.accessibilityAddTraits(.isButton)`. [@a11y-inspector p.363]
- The book prints the SwiftUI modifiers in two spellings: `.accessibility(label:)`, `.accessibility(hint:)` and `.accessibility(value:)` on a11y-basics pp.31-32, and `.accessibilityLabel(_:)` on a11y-swiftui p.343 and a11y-inspector p.363. On these pages, the hint and the value appear only in the first spelling. [@a11y-basics pp.31-32; @a11y-swiftui p.343; @a11y-inspector p.363]
- **Not in the book:** p.33 says the value needs a sturdier way to stay in sync than the UIKit sample's one-time assignment on p.32, and names Combine, closures and delegates, but prints no sample of it. [@a11y-basics pp.32-33]

## How to test

In [Accessibility Inspector](accessibility-inspector.md), start auto navigation. It reads out what VoiceOver would pick up, in the order the elements reach the accessibility engine, and skips what the engine does not see. Or click the target icon to pick one element [@a11y-inspector p.362].

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks the SwiftUI modifiers `accessibility(label:)`, `accessibility(hint:)`, `accessibility(value:)` and `accessibility(hidden:)` deprecated (iOS 27.3, in beta on the check date). Use `accessibilityLabel(_:)`, `accessibilityHint(_:)`, `accessibilityValue(_:)` and `accessibilityHidden(_:)` instead. ([Apple: accessibility(label:)](https://developer.apple.com/documentation/swiftui/view/accessibility(label:)), [Apple: accessibility(hint:)](https://developer.apple.com/documentation/swiftui/view/accessibility(hint:)), [Apple: accessibility(value:)](https://developer.apple.com/documentation/swiftui/view/accessibility(value:)), [Apple: accessibility(hidden:)](https://developer.apple.com/documentation/swiftui/view/accessibility(hidden:)), checked 2026-12-01)
- **Book gap:** Since iOS 17, UIKit has block-based setters for accessibility attributes: `accessibilityValueBlock` takes a closure that returns the string (`AXStringReturnBlock`), in place of a value assigned once. ([Apple: UIAccessibility](https://developer.apple.com/documentation/uikit/uiaccessibility-protocol), [Apple: accessibilityValueBlock](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityvalueblock), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)`, used in the samples, deprecated (iOS 27.3, in beta on the check date); use `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), checked 2026-12-01)

## Related

- [Accessibility elements](accessibility-elements.md): making a view an element before it can carry a label
- [Accessibility traits](accessibility-traits.md): the role that goes with the label, such as button or header
- [Accessibility input labels](accessibility-input-labels.md): extra or shorter names for Voice Control
- [Customized accessibility content](accessibility-custom-content.md): details that would make the label too long
- [Accessibility Inspector](accessibility-inspector.md): checking the three values without running VoiceOver
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): alternatives for controls that need a drag, slide or custom gesture
- [Accessible navigation](accessible-navigation.md): reaching every part of the app with VoiceOver and getting back out
- [AXNameFromColor](axnamefromcolor.md): turning a color into a readable name
- [Accessible custom tab bars](custom-tab-bar-accessibility.md): making a hand-built tab bar read as a tab bar
- [Textual context](textual-context.md): telling VoiceOver what kind of text it reads
- [Voice Control](voice-control.md): Voice Control, and its overlays as a quick label check
- [VoiceOver](voiceover.md): what VoiceOver needs from every screen
- Playbooks and checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md), [Make a custom control accessible](make-a-custom-control-accessible.md)
