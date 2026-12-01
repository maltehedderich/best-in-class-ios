---
type: topic
title: Customized accessibility content
summary: "Move secondary details out of the label into custom content, which VoiceOver reads only on request. Use high importance sparingly: it is read with the label every time."
aliases: [customized accessibility content, More Content rotor, custom content importance, dense element, verbose accessibility label]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-custom-content pp.112-114, a11y-custom-content pp.119-121]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Customized accessibility content

Some elements hold more than a label can carry: a photo has a camera make, a location, a time, even the weather. Customized accessibility content, added in iOS 14, attaches such details to the element, and VoiceOver reads them only when the user asks for them through the "More Content" rotor [@a11y-custom-content pp.112-113]. The Photos app is the model: a photo is announced as "Photo" with its date, and its metadata waits behind the rotor [@a11y-custom-content pp.113-114].

## Rules

- Aim for enough context to make a choice, and no more: too much context makes navigation cumbersome. [@a11y-custom-content p.112]
- If an element holds dense information that would overload its label → keep the label short and offer the rest as custom content. [@a11y-custom-content pp.112-114]
- Audit every element with three questions: does it have useful detail too big for the label? Is any of that detail critical enough to announce every time? Is there data you planned to leave out that custom content can now expose? [@a11y-custom-content pp.120-121]
- If any answer is yes → adopt `AXCustomContentProvider` (UIKit) or the `accessibilityCustomContent` modifier (SwiftUI). [@a11y-custom-content p.121]
- If the label already describes the element well enough → there is little reason to mark any custom content as important; if you do need it, use it. [@a11y-custom-content p.119]
- If one detail must be heard whether or not the user picks "More Content" (the book's case: a photo's location) → give that item `.high` importance. [@a11y-custom-content p.119]
- In SwiftUI, either leave out `.accessibilityLabel` and let the `.high` item take its place, or keep both so the item enriches the label. [@a11y-custom-content p.120]

## How it works

- On the focused element, the user turns the rotor to "More Content" and swipes up or down; each swipe reads one item, such as "HDR - Photo Type". With the rotor on another setting, VoiceOver reads the element as before and skips the details. [@a11y-custom-content pp.113-114]
- Each item works like a dictionary entry: a label says what is described, a value says what it is ("Orientation", "Landscape"). [@a11y-custom-content p.114]
- An item with `.high` importance is read with the label: "(photo name). Location, Ozark Missouri." [@a11y-custom-content pp.119-120]

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Opt in | Adopt the `AXCustomContentProvider` protocol and return `AXCustomContent` items, each a label and a value | The `accessibilityCustomContent` modifier | [@a11y-custom-content p.114] |
| Read with the label | The item's `importance` property set to `.high` | The modifier's importance parameter, `.high` | [@a11y-custom-content pp.119-120] |

Other ways to handle a dense element: flatten the hierarchy ([Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md)), give Voice Control input labels ([Accessibility input labels](accessibility-input-labels.md)), or change which subviews are accessibility elements [@a11y-custom-content p.112].

## Implementation

The provider, the stacked modifiers, typed keys and the workaround for SwiftUI before iOS 15 are on [AXCustomContent and accessibilityCustomContent](axcustomcontent.md). Here, only the lines that raise one item to `.high` [@a11y-custom-content pp.119-120].

### SwiftUI

```swift
// Adapted from [@a11y-custom-content p.120]
.accessibilityCustomContent("Location", "Ozark Missouri", importance: .high)
```

### UIKit

The UIKit image view marks the location while it maps its metadata to items [@a11y-custom-content p.119]; [full listing](../raw/chapters/a11y-custom-content.md#p119).

```swift
// Adapted from [@a11y-custom-content p.119]
return mockMetadata.map {
    let content = AXCustomContent(label: $0.key, value: $0.value)
    if $0.key == "Location" {
        content.importance = .high
    }
    return content
}
```

## Pitfalls

- Every `.high` item lengthens what VoiceOver says for the element. Mark too many items, or even one, and you can undo what custom content gained. [@a11y-custom-content p.119]
- In SwiftUI, a label plus a `.high` item are both spoken by default; check the total for information overload, the very thing the API exists to avoid. [@a11y-custom-content p.120]
- **Not in the book:** p.113 says how VoiceOver users reach custom content, through the "More Content" rotor, but not whether or how other assistive technologies offer it. [@a11y-custom-content p.113]

## How to test

- Try the reference first: in Photos, focus a photo with VoiceOver, turn the rotor to "More Content" and swipe up and down. [@a11y-custom-content pp.113-114]
- In your app, focus each dense element, turn the rotor to "More Content", and swipe: each swipe should read one label and its value. Then leave the rotor elsewhere and check that only the label, plus any `.high` item, is read. [@a11y-custom-content pp.113-114; @a11y-custom-content pp.119-120] See [The VoiceOver rotor](voiceover-rotor.md).

## Related

- [AXCustomContent and accessibilityCustomContent](axcustomcontent.md): the UIKit protocol, the SwiftUI modifiers, typed keys and the workaround for SwiftUI before iOS 15
- [Labels, hints and values](accessibility-labels-hints-values.md): what the short label itself should say
- [Accessibility input labels](accessibility-input-labels.md): short spoken names for Voice Control, another fix for dense elements
- [The VoiceOver rotor](voiceover-rotor.md): how users turn the rotor to "More Content"
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): one element per row, another answer to a dense element
- [VoiceOver](voiceover.md): what VoiceOver needs from every screen
- Playbooks that use this page: [Make a list cell accessible](make-a-list-cell-accessible.md)
