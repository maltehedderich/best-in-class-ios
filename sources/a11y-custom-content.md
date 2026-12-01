---
type: source
id: a11y-custom-content
title: "Customized Accessibility Content"
book: a11y
pages: [112, 124]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Customized Accessibility Content

Raw text: [raw/chapters/a11y-custom-content.md](../raw/chapters/a11y-custom-content.md) · Digest: [meta/digests/a11y-custom-content.json](../meta/digests/a11y-custom-content.json)

## Summary

Customized accessibility content lets an element carry detailed information that VoiceOver announces only when the user asks for it through the "More Content" rotor. The chapter shows the UIKit route (the `AXCustomContentProvider` protocol and `AXCustomContent` objects) and the SwiftUI route (the `accessibilityCustomContent` modifier), then covers the `importance` setting, an audit checklist for information-dense elements, strongly typed keys with `AccessibilityCustomContentKey`, and a `UIViewRepresentable` workaround for SwiftUI before iOS 15. It assumes the reader knows accessibility labels, the rotor and how VoiceOver navigation works.

## Three Key Takeaways

1. Customized accessibility content puts the user in charge of when they hear detailed information about an element. [@a11y-custom-content p.124]
2. Look for information-dense elements and opt them in to customized accessibility content. [@a11y-custom-content p.124]
3. Think carefully before using the `.high` importance attribute. [@a11y-custom-content p.124]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-custom-content.md#p114) | 114 |
| [Tips](../raw/chapters/a11y-custom-content.md#p119) | 119 |
| › [Choosing the Correct Importance](../raw/chapters/a11y-custom-content.md#p119) | 119 |
| › [Auditing for Dense Elements](../raw/chapters/a11y-custom-content.md#p120) | 120 |
| › [SwiftUI and Custom Content Keys](../raw/chapters/a11y-custom-content.md#p121) | 121 |
| › [SwiftUI and Pre iOS 15](../raw/chapters/a11y-custom-content.md#p122) | 122 |
| [Three Key Takeaways](../raw/chapters/a11y-custom-content.md#p124) | 124 |

## Notes

- The UIKit prose says VoiceOver reads "Healthy food" for a focused image, but the code sets the label to "Photo of" plus the image name. [@a11y-custom-content p.115]
- The UIKit sample's `mockMetadata` key "Camera Model:" has a trailing colon, while the SwiftUI sample uses "Camera Model" without one. [@a11y-custom-content pp.116-117]
- The UIKit sample's `accessibilityCustomContent` setter is an empty stub, so only the getter does work. [@a11y-custom-content p.116]
- The SwiftUI pizza sample prints the title "Pizza Receipe" and the food-photo sample uses the name "Healty Food"; both are printed typos. [@a11y-custom-content pp.117-118]

## Derived pages

<!-- generated:derived -->
- [Customized accessibility content](../wiki/accessibility-custom-content.md) · topic · pp.112-114, pp.119-121
- [VoiceOver reading order and grouping](../wiki/voiceover-reading-order.md) (updated) · topic · p.118
- [AXCustomContent and accessibilityCustomContent](../wiki/axcustomcontent.md) · api · pp.114-119, pp.121-124
- [Wrapping UIKit controllers and views for SwiftUI](../wiki/uiviewcontrollerrepresentable.md) (updated) · api · pp.122-123
- [Make a list cell accessible](../wiki/make-a-list-cell-accessible.md) (updated) · playbook · pp.119-121
<!-- /generated:derived -->
