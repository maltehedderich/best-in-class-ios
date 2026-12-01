---
type: api
title: ViewThatFits
summary: Give ViewThatFits several alternatives, such as a long and a short string, and it shows the first one that fits the available space.
aliases: [ViewThatFits, long and short string variants, adaptive text]
domains: [ux]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [ux-text p.927, ux-text pp.940-941]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# ViewThatFits

`ViewThatFits` is a SwiftUI container. You pass it a closure of views, and it displays the one that fits the available space [@ux-text p.940]. The book recommends it for text, since devices come in many sizes and forms and text should adapt to them [@ux-text p.940].

## When to use

- If a string has a shorter version ("Try it out for free today!" and "Try today!") → offer both inside `ViewThatFits`. [@ux-text p.940]
- Order the views from largest to smallest. It goes down the list and picks the first that fits. [@ux-text p.940]
- If the fit should be tested on the vertical axis → specify the axis; horizontal is the default. [@ux-text p.940]

If the text could simply wrap, see [Wrap text instead of truncating it](text-truncation-and-wrapping.md) first.

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `ViewThatFits { … }` | SwiftUI view | Shows the first child that fits the given axis | [@ux-text p.940] |
| Axis | argument | Horizontal by default; the book names no label or type for it | [@ux-text p.940] |

## Example

The sample toggles the font size on tap. A larger font makes `ViewThatFits` evaluate again, and when the long string no longer fits horizontally, the short one appears [@ux-text pp.940-941] ([full listing](../raw/chapters/ux-text.md#p940)):

```swift
// Adapted from [@ux-text pp.940-941]
@State private var fontSize: CGFloat = 20.0

VStack {
    // …
    ViewThatFits {
        Text("Try it out for free today!")
        Text("Try today!")
    }
    .font(.system(size: fontSize,
                  weight: .black,
                  design: .default))
}
.padding()
.onTapGesture {
    fontSize = (fontSize == 20.0) ? 40.0 : 20.0
}
```

## Gotchas

- The sample sets a fixed point size with `.system(size:)` [@ux-text pp.940-941], although the chapter says a new font should typically use a text style rather than a hardcoded size, so that it scales with Dynamic Type [@ux-text p.927].
- **Not in the book:** how `ViewThatFits` behaves with Dynamic Type text styles, or when no alternative fits. The sample shows only two strings. [@ux-text pp.940-941]
- **Not in the book:** the argument that selects the axis; the text says only that it is horizontal by default. [@ux-text p.940]

## Since the book

- **iOS 16:** Apple's documentation says `ViewThatFits` constrains both axes by default, not only the horizontal one: `init(in:content:)` takes an `Axis.Set` that defaults to `[.horizontal, .vertical]`, so pass `.horizontal` or `.vertical` to test one axis. It shows the first child whose ideal size fits on the constrained axes; the order is usually largest to smallest, but not always, since a view can fit one axis and not the other. ([Apple: ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits), [Apple: init(in:content:)](https://developer.apple.com/documentation/swiftui/viewthatfits/init(in:content:)), checked 2026-12-01)

## Related

- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): the first choice when text is too long
- [Layouts that survive large text](dynamic-type-layout.md): layouts that adapt to larger text
- [Text that works](text-principles.md): the principles that make text hold up
- [Adapt with size classes, not device checks](size-classes.md): branching layout on size class instead of device
