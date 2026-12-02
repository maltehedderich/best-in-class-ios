---
type: topic
title: Text direction and length across languages
summary: "Use natural alignment so text follows the language direction, let labels grow because translations run longer, and cap line width with the readable content guide."
aliases: [layoutDirection, textAlignment, readableContentGuide, right-to-left, RTL, natural alignment, text expansion, Arabic layout]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-localization pp.776-778, ux-localization pp.779-780, ux-localization pp.787-789, ux-sf-symbols pp.947-948]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Text direction and length across languages

Two properties of text change from one territory to the next: the direction it reads in and how long it runs. Arabic reads right to left, and the same string can be much longer in Russian than in English [@ux-localization p.777]. The book reduces the work to three principles: align text correctly, don't truncate it, and give it a readable width [@ux-localization p.787].

## Rules

- In UIKit, set `textAlignment` to `.natural`, not to `.left`; the book sees almost no reason ever to use `.left`. [@ux-localization p.777; @ux-localization pp.787-788]
- In SwiftUI, leave alignment alone: text follows the language direction out of the box. [@ux-localization p.787]
- Let text grow instead of truncating it. A title like "Tap here to complete your purchase" with no room to grow may lose its last word in Indonesian. [@ux-localization p.788]
- Give long text a comfortable line width. In UIKit, constrain the label's width to the view's `readableContentGuide`. [@ux-localization pp.788-789]
- In SwiftUI, the book knows no equivalent of the guide, but says you can get close with about 70% of the container's width. [@ux-localization p.789]
- Place icons next to text with the system's alignment APIs and SF Symbols; they handle most of the differences between scripts. [@ux-localization pp.778-779]

## How it works

- `.natural` resolves to `.left` for left-to-right languages and to `.right` for right-to-left ones. [@ux-localization p.788]
- Text has to grow for Dynamic Type anyway. At the largest accessibility size a label's point size can grow fourfold, so a design spec is exact only at its default size. [@ux-localization p.788]
- Arabic is a cursive script with no upper and lower case, which makes lining up icons with it tricky. [@ux-localization pp.778-779]
- A readable width matters most on iPad, where there is more width to fill, and in landscape. [@ux-localization pp.788-789]
- Many SF Symbols support localization out of the box: `chevron.backward` adapts its direction for right-to-left languages, and there are symbols for Devanagari, Hebrew and Arabic and variants for Thai, Chinese, Korean and other locales. More on [SF Symbols](sf-symbols.md). [@ux-sf-symbols p.947]

The tools for each principle, by framework:

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Alignment that follows the language | `textAlignment = .natural` | automatic | [@ux-localization pp.787-788] |
| Text that grows | Scroll views, Auto Layout, the trait collection | `ViewThatFits`, or an `HStack` that becomes a `VStack` | [@ux-localization p.788] |
| Readable width | `readableContentGuide` | no API; about 70% of the container's width gets close | [@ux-localization pp.788-789] |
| Reading the layout direction | not shown | `@Environment(\.layoutDirection)` | [@ux-localization pp.779-780] |

## Implementation

### SwiftUI

The book's preview sample reads the layout direction and picks a backward or a forward arrow for its "Go Back" row, to show the arrow following the injected direction [@ux-localization pp.779-780]; [full listing](../raw/chapters/ux-localization.md#p779). It is a sample, not a rule; Pitfalls has the possible double flip. Its previews in both directions are on [Testing other languages and regions](testing-localization.md).

```swift
// Adapted from [@ux-localization pp.779-780]
@Environment(\.layoutDirection) var direction

// …
HStack {
    Text("Go Back")
    Image(systemName: symbolForGlyph())
    Spacer()
}
// …

private func symbolForGlyph() -> String {
    let direction = direction == .leftToRight ? "backward" : "forward"
    return "arrow.uturn.\(direction)"
}
```

### UIKit

A multi-line label with natural alignment, sized to the readable content guide [@ux-localization pp.788-789]; [full listing](../raw/chapters/ux-localization.md#p788).

```swift
// Adapted from [@ux-localization pp.788-789]
let longLabel = UILabel(frame: .zero)
longLabel.text = iPhoneKeynoteIntro
longLabel.numberOfLines = 0
longLabel.textAlignment = .natural
longLabel.translatesAutoresizingMaskIntoConstraints = false
view.addSubview(longLabel)

// Readable Content Guide usage
NSLayoutConstraint.activate([
    longLabel.centerXAnchor.constraint(equalTo: view.centerXAnchor),
    longLabel.centerYAnchor.constraint(equalTo: view.centerYAnchor),
    longLabel.widthAnchor.constraint(equalTo: view.readableContentGuide.widthAnchor),
    longLabel.heightAnchor.constraint(equalTo: view.readableContentGuide.heightAnchor)
])
```

## Pitfalls

- Text pinned to `.left` looks odd in most cursive-script languages. [@ux-localization p.777]
- A label that fits the design at the default size can be cut off in a longer language or at a larger text size. [@ux-localization p.788]
- The SwiftUI sample swaps `arrow.uturn.backward` for `arrow.uturn.forward` by hand, while p.947 says a backward symbol such as `chevron.backward` already flips for right-to-left. The book doesn't say whether the `arrow.uturn` symbols flip on their own, which would make the swap a double flip. Not run here. [@ux-localization pp.779-780; @ux-sf-symbols p.947]
- **Not in the book:** a UIKit way to read the layout direction or to flip a glyph; pp.779-780 show the SwiftUI environment value only. [@ux-localization pp.779-780]
- **Not in the book:** SwiftUI code for the 70% reading width; p.789 gives the figure and no sample. [@ux-localization p.789]

## How to test

- Preview each SwiftUI view in `.leftToRight` and in `.rightToLeft`; in the book's sample, the arrow turns around. [@ux-localization pp.779-780]

The launch arguments that force right-to-left text or double every string are on [Launch arguments](launch-arguments.md).

## Since the book

- **HIG:** Align a paragraph (three or more lines) to match its own language, not the interface direction; one- and two-line text follows the current context. `.natural` aligns for the app's current localization, so a paragraph in another script may need its own alignment. ([Apple: Right to left](https://developer.apple.com/design/human-interface-guidelines/right-to-left), [Apple: NSTextAlignment.natural](https://developer.apple.com/documentation/uikit/nstextalignment/natural), checked 2026-12-01)
- **Book gap:** In UIKit, read the direction from a view's `effectiveUserInterfaceLayoutDirection` or the trait collection's `layoutDirection`; `imageFlippedForRightToLeftLayoutDirection()` marks an image to flip in a right-to-left layout, and `semanticContentAttribute` decides whether a view flips. ([Apple: effectiveUserInterfaceLayoutDirection](https://developer.apple.com/documentation/uikit/uiview/effectiveuserinterfacelayoutdirection), [Apple: UITraitCollection.layoutDirection](https://developer.apple.com/documentation/uikit/uitraitcollection/layoutdirection), [Apple: imageFlippedForRightToLeftLayoutDirection()](https://developer.apple.com/documentation/uikit/uiimage/imageflippedforrighttoleftlayoutdirection()), [Apple: UISemanticContentAttribute](https://developer.apple.com/documentation/uikit/uisemanticcontentattribute), checked 2026-12-01)
- **Book gap:** SwiftUI's documentation still lists no readable content guide. `containerRelativeFrame(_:alignment:_:)` (iOS 17) sizes a view from the length of its nearest container, which can express a fraction of the width such as the book's 70%. ([Apple: containerRelativeFrame(_:alignment:_:)](https://developer.apple.com/documentation/swiftui/view/containerrelativeframe(_:alignment:_:)), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo, bars shown vertically at the side are aligned with the hardware and stay on the same side in right-to-left languages; don't mirror them. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), checked 2026-12-02)

## Related

- [Internationalization](internationalization.md): the other touchpoints, color, units, copy and icons
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): how to let labels wrap or scale
- [Layouts that survive large text](dynamic-type-layout.md): stacks that change axis, the same tools for Dynamic Type
- [Testing other languages and regions](testing-localization.md): previews in both directions, locales and per-region schemes
- [SF Symbols](sf-symbols.md): symbols that adapt to the language direction
- Playbooks and checklists that use this page: [Stress-test a design against real data](design-robustness-checklist.md), [Localization checklist](localization-checklist.md), [Localize an app](localize-an-app.md)
