---
type: topic
title: Bold Text and Button Shapes
summary: "With Bold Text on, SwiftUI text styles likely get bolder on their own, so thicken your custom borders too. Give custom text buttons an outline when Button Shapes is on."
aliases: [legibilityWeight, accessibilityShowButtonShapes, Bold Text, Button Shapes, Bolder Text, button borders]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-preferences pp.282-285, a11y-notifications pp.257-258]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Bold Text and Button Shapes

Button Shapes and Bold Text are display settings that system controls follow on their own; custom views need a few changes [@a11y-preferences pp.282-284]. With Button Shapes on, system buttons get borders or shapes, and text buttons such as a navigation controller's Back button are underlined [@a11y-preferences p.282]. With Bold Text on, font weights should get a bit heavier, and SwiftUI views that use text styles likely do so by default [@a11y-preferences pp.283-284].

## Rules

- If Button Shapes is on → give your custom, mostly text-based buttons a visible shape. The book adds a classic rounded border around the text. [@a11y-preferences p.282]
- Give such custom controls the accessibility traits a button needs, too; the book's sample leaves them out. [@a11y-preferences p.282]
- If Bold Text is on → make font weights a little heavier. Text in SwiftUI text styles likely does this already. [@a11y-preferences pp.283-284]
- If Bold Text is on → also thicken other elements, such as borders. [@a11y-preferences p.284]
- In UIKit, read `UIAccessibility.isBoldTextEnabled` and observe `boldTextStatusDidChangeNotification`; the book's handler considers bolder or higher-contrast interface elements. [@a11y-notifications pp.257-258]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Bold Text is on | `UIAccessibility.isBoldTextEnabled` | `@Environment(\.legibilityWeight)` equals `.bold` | [@a11y-notifications p.257; @a11y-preferences pp.283-284] |
| Bold Text changed | `boldTextStatusDidChangeNotification` | the environment value (see [Reacting to accessibility settings](accessibility-preferences.md)) | [@a11y-notifications p.257] |
| Button Shapes is on | not shown | `@Environment(\.accessibilityShowButtonShapes)` | [@a11y-preferences p.282] |

The book's screenshots compare both settings. With Button Shapes on, "Start Tutorial" gains its outline and Back is underlined [@a11y-preferences p.283]. With Bold Text on, the text is heavier and the card's border thicker [@a11y-preferences p.285].

## Implementation

### SwiftUI

A text-based button that draws its border only while Button Shapes is on; the stroke width is 0 otherwise [@a11y-preferences pp.282-283]; [full listing](../raw/chapters/a11y-preferences.md#p282):

```swift
// Adapted from [@a11y-preferences pp.282-283]
struct CustomButton: View {
    @Environment(\.accessibilityShowButtonShapes) var axShowButtonShapesOn

    var body: some View {
        Text("Start Tutorial ➡")
            .foregroundColor(.blue)
            .font(.system(size: 24, weight: .medium, design: .rounded))
            .padding()
            .overlay {
                RoundedRectangle(cornerRadius: 16)
                    .stroke(Color.blue, lineWidth: axShowButtonShapesOn ? 4 :0)
            }
    }
}
```

A card whose border width grows from 5 to 8 with Bold Text [@a11y-preferences p.284]; [full listing](../raw/chapters/a11y-preferences.md#p284):

```swift
// Adapted from [@a11y-preferences p.284]
@Environment(\.legibilityWeight) var axLegibilityWeight
// …
.background {
    Color(UIColor.tertiarySystemGroupedBackground)
        .border(Color.primary, width: axLegibilityWeight == .bold ? 8 : 5)
}
```

### UIKit

The cited pages show no UIKit code for Button Shapes. For Bold Text, the notification handler [@a11y-notifications pp.257-258]:

```swift
let boldTextChanged = axPublisher.boldTextStatusChanged
    .sink { _ in
        if UIAccessibility.isBoldTextEnabled {
            // Consider bolder or more constrasted interface elements
        } else {
            // Regular display
        }
}
```

## Pitfalls

- Bolder text takes more room: in the book's Bold Text screenshot, "Fruits and Veggies" wraps onto a second line. The prose does not mention it. [@a11y-preferences p.285]
- The custom button is a `Text` with padding and an overlay; it has no tap action and no button trait. A footnote says production code should add the traits. [@a11y-preferences pp.282-283]
- **Not in the book:** the pages name no UIKit property or notification for Button Shapes. [@a11y-preferences p.282; @a11y-notifications pp.257-258]
- **Not in the book:** the pages do not say whether UIKit fonts get heavier on their own with Bold Text, as SwiftUI text styles do. [@a11y-preferences p.283; @a11y-notifications pp.257-258]

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): reading a setting and following its changes
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): the other display settings, including the contrast one the Bold Text handler mentions
- [Dynamic Type](dynamic-type.md): text styles, which pick up Bold Text by themselves
- [Accessibility traits](accessibility-traits.md): the button trait a custom text button still needs
- [Conditional modifiers and view identity in SwiftUI](swiftui-conditional-modifiers.md): why the border is drawn with width 0 instead of added with an `if`
- [UIAccessibility notifications](uiaccessibility-notifications.md): every UIKit accessibility notification
- Playbooks that use this page: [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md)
