---
type: topic
title: Scaling images at accessibility sizes
summary: "Let glyphs that guide navigation or explain an action grow with accessibility text sizes: turn on image adjusting, ship vector artwork and avoid fixed size constraints."
aliases: [UIAccessibilityContentSizeCategoryImageAdjusting, adjustsImageSizeForAccessibilityContentSizeCategory, largeContentSizeImage, Preserve Vector Data, setBackgroundImage, greaterThanOrEqualToConstant, icon scaling, large content viewer]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-images pp.152-162, a11y-dynamic-type p.203]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Scaling images at accessibility sizes

Text is not the only thing that should grow with the user's size setting: glyphs that show direction or what a control does should grow for people with visual impairments too [@a11y-images pp.153-155]. UIKit's `UIAccessibilityContentSizeCategoryImageAdjusting` protocol has a single property, `adjustsImageSizeForAccessibilityContentSizeCategory`. `UIImageView`, `UIButton` and `NSTextAttachment` already adopt it, so the work is switching it on and supplying vector artwork [@a11y-images pp.153-154; @a11y-images p.157].

## Rules

- The protocol is meant mainly for glyphs and icons: imagery that helps users navigate or orient themselves is a candidate. Even then it may not fit; the book says there is no cut-and-dried rule. [@a11y-images p.155; @a11y-images p.160]
- If users could not see an icon well unscaled and it shows how something is done or where a tap leads → the author would probably scale it. [@a11y-images p.161]
- If Apple scales a similar glyph in its own apps → the author would probably follow its example. [@a11y-images p.161]
- Set `adjustsImageSizeForAccessibilityContentSizeCategory` to true on the image view or button. With scalable artwork, that is all the API needs. [@a11y-images p.157]
- Ship the image as a vector asset: export it with vector data (a PDF, for example), add it to the asset catalog, check Preserve Vector Data and pick a single scale. [@a11y-images pp.156-157]
- Constrain the image view with `greaterThanOrEqualToConstant`; `equalToConstant` keeps it at that size at every setting. [@a11y-images p.160]
- Keep a content mode that allows scaling; the default does. If nothing grows, check it first. [@a11y-images p.158]
- On a button, set the glyph with `setImage(_:for:)`: a background image does not scale. [@a11y-images pp.158-159]
- Don't adopt the protocol on a custom control. To scale anything else, use `UIFontMetrics` ([UIFontMetrics](uifontmetrics.md)). [@a11y-images p.159; @a11y-dynamic-type p.203]
- For bar button items, set `largeContentSizeImage`. At accessibility sizes, touching and holding the item then shows the glyph large with its title. [@a11y-images p.155]

## How it works

- Despite its name, the protocol does not follow every step of the size setting. The book's sentence on when images update is hard to parse; its code comment says the image is resized when `isAccessibilityCategory` on the trait collection's `preferredContentSizeCategory` is true, and in the demo the image grows with each larger accessibility size. [@a11y-images p.154; @a11y-images p.158]
- The book uses image adjusting for vector images and `UIFontMetrics` for the size of arbitrary custom controls. [@a11y-dynamic-type p.203]

What scales, per control [@a11y-images pp.153-159]:

| Control | What scales | Page |
|---|---|---|
| `UIImageView` | Its image; the view's intrinsic content size grows with it | [@a11y-images pp.157-158] |
| `UIButton` | The image set with `setImage(_:for:)`; not the background image. Image insets stay applied | [@a11y-images pp.158-159] |
| `NSTextAttachment` | Adopts the protocol; nothing more shown | [@a11y-images pp.153-154] |
| `UIBarButtonItem` | `largeContentSizeImage`, shown in a large modal on touch and hold | [@a11y-images p.155] |

## Implementation

The cited pages show no SwiftUI code for scaling images.

### UIKit

Which button image scales [@a11y-images pp.158-159]:

```swift
// Adapted from [@a11y-images pp.158-159]
// This would scale
demoButton.setImage(UIImage(systemName:"square.and.arrow.up.fill"), for: .normal)

// This wouldn't
demoButton.setBackgroundImage(UIImage(imageNamed:"btnBackground"), for: .normal)
```

Constraints that let the image view grow, in place of `equalToConstant: 64` [@a11y-images p.160]:

```swift
imgView.widthAnchor.constraint(greaterThanOrEqualToConstant: 64).isActive = true
imgView.heightAnchor.constraint(greaterThanOrEqualToConstant: 64).isActive = true
```

## Pitfalls

- Fixed width and height constraints win: with `equalToConstant: 64` the image view stays 64 by 64 points at an accessibility size. [@a11y-images p.160]
- Image edge insets on a button stay in place when the image grows. [@a11y-images p.159]
- Going by the code comment, the image probably does not change below the accessibility sizes, so test at an accessibility size. The sentence on p.154 is hard to parse; not verified on a device. [@a11y-images p.154]
- A footnote on p.153 calls `NSTextAttachment` a macOS control, while the header on p.154 lists it among the classes that adopt this UIKit protocol. [@a11y-images pp.153-154]
- p.159 prints the background image as `UIImage(imageNamed:)`, where the line above uses `UIImage(systemName:)`. Not compiled. [@a11y-images pp.158-159]
- **Not in the book:** no listing sets `adjustsImageSizeForAccessibilityContentSizeCategory` to true. The demo file `ImageAdjustingFig1ViewController.swift` is not printed beyond its constraints. [@a11y-images pp.157-160]
- **Not in the book:** `largeContentSizeImage` appears in prose and a screenshot only, with no code and no word on controls other than bar button items. [@a11y-images p.155]

## How to test

- Raise the text size into the accessibility range and check that the glyph grows with the text; the book's demo switches between AC Large and AC XLXLXL. [@a11y-images pp.156-158]
- At an accessibility size, touch and hold a bar button item: the modal should show its glyph and title. [@a11y-images p.155]

The ways to change the size are on [Testing Dynamic Type](dynamic-type-testing.md).

## Since the book

- **Book gap:** Apple's reference settles what image adjusting covers: when `adjustsImageSizeForAccessibilityContentSizeCategory` is `true`, the object scales its image to the accessibility content size categories; when `false`, it shows the image at the regular content sizes. Set it to `true` typically only when the image contains vector data that scales well. ([Apple: adjustsImageSizeForAccessibilityContentSizeCategory](https://developer.apple.com/documentation/uikit/uiaccessibilitycontentsizecategoryimageadjusting/adjustsimagesizeforaccessibilitycontentsizecategory), [Apple: UIAccessibilityContentSizeCategoryImageAdjusting](https://developer.apple.com/documentation/uikit/uiaccessibilitycontentsizecategoryimageadjusting), checked 2026-12-01)
- **Book gap:** `largeContentSizeImage` on `UIBarItem` defaults to `nil`, and UIKit then scales the item's `image`. Any other view joins the large content viewer with `showsLargeContentViewer`, `largeContentImage` and a `UILargeContentViewerInteraction`; SwiftUI has `accessibilityShowsLargeContentViewer()`. Apple reserves the viewer for items that must stay small, such as tab bar buttons. ([Apple: largeContentSizeImage](https://developer.apple.com/documentation/uikit/uibaritem/largecontentsizeimage), [Apple: UILargeContentViewerInteraction](https://developer.apple.com/documentation/uikit/uilargecontentviewerinteraction), [Apple: UILargeContentViewerItem](https://developer.apple.com/documentation/uikit/uilargecontentvieweritem), [Apple: accessibilityShowsLargeContentViewer()](https://developer.apple.com/documentation/swiftui/view/accessibilityshowslargecontentviewer()), checked 2026-12-01)
- **Book gap:** In SwiftUI, SF Symbols scale with Dynamic Type automatically; to scale the frame of another image, use a `ScaledMetric` value, optionally relative to a text style. ([Apple: Typography](https://developer.apple.com/design/human-interface-guidelines/typography), [Apple: ScaledMetric](https://developer.apple.com/documentation/swiftui/scaledmetric), checked 2026-12-01)

## Related

- [Dynamic Type](dynamic-type.md): the text scaling these images follow
- [UIFontMetrics](uifontmetrics.md): scaling custom controls, borders and sizes that are not images
- [SF Symbols](sf-symbols.md): system glyphs, sized like text
- [Testing Dynamic Type](dynamic-type-testing.md): switching to accessibility sizes while the app runs
- Playbooks and checklists that use this page: [Dynamic Type and text checklist](dynamic-type-checklist.md), [Support Dynamic Type on a screen](support-dynamic-type.md)
