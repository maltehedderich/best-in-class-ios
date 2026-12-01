---
type: api
title: AXCustomContent and accessibilityCustomContent
summary: "UIKit adopts AXCustomContentProvider and returns label and value pairs. SwiftUI stacks accessibilityCustomContent modifiers; consider typed keys for a key you reuse."
aliases: [AXCustomContentProvider, AXCustomContent, accessibilityCustomContent, AccessibilityCustomContentKey, importance, custom content before iOS 15]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-custom-content pp.114-119, a11y-custom-content pp.121-124]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# AXCustomContent and accessibilityCustomContent

The API behind customized accessibility content. In UIKit, a class adopts the `AXCustomContentProvider` protocol and returns `AXCustomContent` objects, each a label and a value; SwiftUI offers the `accessibilityCustomContent` modifier instead [@a11y-custom-content p.114]. When to use it and how much to raise: [Customized accessibility content](accessibility-custom-content.md).

## When to use

- If the element is a UIKit view → adopt `AXCustomContentProvider` and return one `AXCustomContent` per detail. [@a11y-custom-content pp.114-116]
- If the element is a SwiftUI view → stack one `accessibilityCustomContent` modifier per detail. A `View` struct cannot adopt the protocol, which is limited to classes. [@a11y-custom-content pp.117-118]
- If the SwiftUI view is complex → put the modifiers on the container and hide the children that show the same data. [@a11y-custom-content p.118]
- If a key is needed in more than one or two places → define it once as a static property on `AccessibilityCustomContentKey`. [@a11y-custom-content pp.121-122]
- If the SwiftUI app runs before iOS 15, where the modifier does not exist → wrap a UIKit view that adopts the protocol in a `UIViewRepresentable`. [@a11y-custom-content p.122]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `AXCustomContentProvider` | protocol (UIKit) | Its one requirement is `accessibilityCustomContent` | [@a11y-custom-content p.114] |
| `accessibilityCustomContent: [AXCustomContent]!` | property, `{ get set }` | The items VoiceOver steps through in "More Content" | [@a11y-custom-content p.114; @a11y-custom-content p.117] |
| `AXCustomContent(label:value:)` | class initializer | One item: what is described, and its value | [@a11y-custom-content p.114; @a11y-custom-content p.116] |
| `importance` | property of `AXCustomContent` | `.high` reads the item with the label even outside "More Content" | [@a11y-custom-content p.119] |
| `accessibilityCustomContent(_:_:)` | modifier (SwiftUI) | One item from a key and a value | [@a11y-custom-content pp.117-118] |
| `accessibilityCustomContent(_:_:importance:)` | modifier (SwiftUI) | The same, with an importance such as `.high` | [@a11y-custom-content pp.117-118] |
| `AccessibilityCustomContentKey` | struct (SwiftUI) | A typed key; extend it with static properties and pass one as the modifier's first argument | [@a11y-custom-content pp.121-122] |
| `accessibilityHidden(true)` | modifier (SwiftUI) | Takes children whose data the custom content repeats out of accessibility | [@a11y-custom-content p.118] |
| `UIViewRepresentable` | protocol (SwiftUI) | Hosts the UIKit provider in SwiftUI before iOS 15 | [@a11y-custom-content pp.122-123] |

## Example

### SwiftUI

One modifier per detail, the location raised to `.high`; `foodName` is a constant of the view [@a11y-custom-content p.117]; [full listing](../raw/chapters/a11y-custom-content.md#p117).

```swift
// Adapted from [@a11y-custom-content p.117]
Image(foodName)
    // … resizable, aspect ratio and frame
    .accessibilityLabel(foodName)
    .accessibilityCustomContent("Description", "Healthy food platter")
    .accessibilityCustomContent("Created", "July 8th, 2021")
    .accessibilityCustomContent("Camera Model", "Leica Deluxe 7 Digital Camera")
    .accessibilityCustomContent("Location", "Ozark Missouri", importance: .high)
```

On a composite view, the modifiers go on the container, and the stack that lists the same ingredients is hidden [@a11y-custom-content p.118].

```swift
// Adapted from [@a11y-custom-content p.118]
VStack {
    Text("Pizza Recipe")
    Image("Pizza")
    HStack {
        /* Text() with recipe components below */
    }
    .accessibilityHidden(true)
}
.accessibilityCustomContent("Sauce", "Marinara")
.accessibilityCustomContent("Toppings", "Pepperoni")
.accessibilityCustomContent("Cheese", "Cheddar")
.accessibilityCustomContent("Crust", "Thin")
```

A typed key, defined once and passed in place of the string [@a11y-custom-content pp.121-122]; [full listing](../raw/chapters/a11y-custom-content.md#p121).

```swift
// Adapted from [@a11y-custom-content pp.121-122]
extension AccessibilityCustomContentKey {
    static var location: AccessibilityCustomContentKey {
        AccessibilityCustomContentKey("Location")
    }
}

// … in the body of CustomizedAccessibilityContentFig3View
Image("Healthy Food")
    // … resizable, aspect ratio, frame and clip shape
    .accessibilityLabel("Healthy Food")
    // Note the key we made is used here
    .accessibilityCustomContent(.location, "Ozark, Missouri")
```

Before iOS 15, wrap the UIKit provider below and use it as `WrappedCornerImageView()`, here with a frame of 240 by 120 and `.clipped()` [@a11y-custom-content pp.122-123]; [full listing](../raw/chapters/a11y-custom-content.md#p122).

```swift
// Adapted from [@a11y-custom-content p.123]
struct WrappedCornerImageView: View, UIViewRepresentable {
    typealias UIViewType = CornerRoundedImage

    func makeUIView(context: Context) -> CornerRoundedImage {
        return CornerRoundedImage(withImageName: "Healthy Food", roundingCorners: .all)
    }
    // … an empty updateUIView(_:context:)
}
```

### UIKit

An image view that turns its metadata dictionary into items [@a11y-custom-content pp.116-117]; [full listing](../raw/chapters/a11y-custom-content.md#p116). Its initializer keeps the label short: `isAccessibilityElement = true` and `accessibilityLabel = "Photo of \(name)"` [@a11y-custom-content p.115]. Raising one item to `.high` inside the same `map` is on [Customized accessibility content](accessibility-custom-content.md#implementation).

```swift
// Adapted from [@a11y-custom-content pp.116-117]
class CornerRoundedImage: UIImageView, AXCustomContentProvider {
    var accessibilityCustomContent: [AXCustomContent]! {
        get {
            return mockMetadata.map {
                return AXCustomContent(label: $0.key,
                                       value: $0.value)
            }
        }
        set (customContent) { }
    }

    private let mockMetadata: [String:String] = ["Created":"July 8th, 2021", "Camera Model:":"Leica Deluxe 7 Digital Camera", "Location":"Ozark Missouri"]
    // … rest of the image view
}
```

## Gotchas

- Without `.accessibilityHidden(true)` on the children that repeat the data, users hear it all up front and again in "More Content", which defeats the API and makes navigation a chore. [@a11y-custom-content p.118]
- **Not in the book:** p.118 says to composite the views and opt the others out, but the sample puts no `accessibilityElement(children:)` on the `VStack`. It does not say which element carries the custom content, or what VoiceOver reads for the title and the image. [@a11y-custom-content p.118]
- The UIKit setter is an empty stub; only the getter does work. [@a11y-custom-content p.116]
- The UIKit prose says VoiceOver reads something like "Healthy food" for the image, while the code sets the label to "Photo of" plus the name. [@a11y-custom-content p.115]
- The UIKit metadata key is "Camera Model:" with a colon, the SwiftUI key "Camera Model" without; the label is what VoiceOver reads. [@a11y-custom-content pp.116-117]
- The other direction also works, with more effort: wrap a SwiftUI view in a `UIView` to reach the API, then bring it back with a representable. [@a11y-custom-content p.123]
- Printed typos: the pizza title is printed "Pizza Receipe" (p.118), corrected in the Example, and the food sample's `foodName` is "Healty Food" (p.117). [@a11y-custom-content pp.117-118]

## Related

- [Customized accessibility content](accessibility-custom-content.md): when an element needs custom content, and when to use `.high`
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): representables and coordinators in general
- [accessibilityElement(children:)](accessibilityelement-children.md): SwiftUI's grouping modifier, for composite views
