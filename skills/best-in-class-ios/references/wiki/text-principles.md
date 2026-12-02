---
type: topic
title: Text that works
summary: "Text should put accessibility before design preference, typically wrap rather than clip, show hierarchy by size, weight and color, and use platform features so people use it their way."
aliases: [UILabel, UITextField, UITextView, TextKit2, fontWidth, variable system fonts, text hierarchy, text controls]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-text pp.924-927, ux-text pp.941-942]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Text that works

Text that works responds to accessibility preferences, shows hierarchy through its size and weight, and adapts to the space it has; text that is hard to read or clips important information frustrates people [@ux-text p.924]. The book rests its text advice on four beliefs, the first four rules below, and admits that some of them have met pushback [@ux-text p.926]. Each links to the page with the detail.

## Rules

- Let text respond to accessibility needs before design preferences. Above all, use [Dynamic Type](dynamic-type.md). [@ux-text p.926; @ux-text p.927]
- Text should typically wrap rather than clip its contents: [Wrap text instead of truncating it](text-truncation-and-wrapping.md). [@ux-text p.926]
- Show hierarchy and meaning through font size, weight and color. The book faults its bad example for having no hierarchy at all, with a header smaller than the text below it (How it works). [@ux-text pp.925-926]
- Use the platform's text features so people can handle text the way they want, not the way you expect: [text content types](text-content-types.md) and [custom actions in the edit menu](edit-menu-custom-actions.md). [@ux-text p.926]
- Pick the control by its job: display, a single editable line, or long-form editing (table below). [@ux-text pp.926-927]
- If you need TextKit 2 in a SwiftUI app → bridge it with a representable; SwiftUI does not offer it directly. [@ux-text p.927]
- For typographic variety, use the system font's widths: compressed, condensed, expanded and standard, the default. The book counts them as one more reason system fonts are handy. [@ux-text pp.941-942]
- Combine widths with weights for variety. In SwiftUI, widths animate too, so text can move from compressed to expanded. [@ux-text p.942]

If you use a custom font anyway, scaling it is on [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md). Colors for text hierarchy are on [Color starts with typography](color-hierarchy.md), and swapping a long string for a short one is on [ViewThatFits](viewthatfits.md).

## How it works

The text controls of both frameworks, by job [@ux-text pp.926-927]:

| Job | UIKit | SwiftUI | Page |
|---|---|---|---|
| Short text for display, not editing: labels, headers | `UILabel` | `Text` | [@ux-text pp.926-927] |
| One line of editable text, such as an email address | `UITextField` | `TextField` | [@ux-text pp.926-927] |
| Multi-line, long-form editing, such as writing a book chapter | `UITextView` | `TextEntry` (as printed; see Pitfalls) | [@ux-text pp.926-927] |
| Lower-level text rendering for custom text controls | TextKit2 | not directly available | [@ux-text pp.926-927] |

- The book's example is one welcome screen for a hiking app, Trail Pal, set twice. In the bad version the header is smaller than the text below it, the text colors look random, and the description is clipped after a few words, so nobody can read what the app offers; the book says it looks like malware. [@ux-text pp.924-925]
- The good version changes nothing but the weights, colors and sizes of its text. [@ux-text p.925]
- Font widths in use: Photos sets memory titles such as "Bennett Playing" in the expanded width. [@ux-text p.941]

## Implementation

Both frameworks give the system font a width [@ux-text p.942].

### SwiftUI

The `fontWidth` modifier sets the width [@ux-text p.942]:

```swift
Text("Expanded Font")
    .fontWidth(.expanded)
```

### UIKit

UIKit passes the width when it creates the system font [@ux-text p.942]:

```swift
someLbl.font = .systemFont(ofSize: 20,
                           weight: .bold,
                           width: .expanded)
```

## Pitfalls

- The SwiftUI counterpart of `UITextView` is printed as `TextEntry`, a name that appears nowhere else in the chapter. [@ux-text p.927]
- The author is not sure whether SwiftUI uses TextKit 2 for rendering under the hood. [@ux-text p.927]
- **Not in the book:** the UIKit width sample uses a fixed 20-point size; the cited pages do not show a width on a font that also follows Dynamic Type. [@ux-text p.942]

## Since the book

- **iOS 26:** SwiftUI's `TextEditor` edits styled text: `init(text:selection:)` takes an `AttributedString` and an `AttributedTextSelection`, and the editor shows the system formatting controls in the context menu and the keyboard toolbar (`textInputFormattingControlVisibility(_:for:)`). ([Apple: TextEditor](https://developer.apple.com/documentation/swiftui/texteditor), [Apple: init(text:selection:)](https://developer.apple.com/documentation/swiftui/texteditor/init(text:selection:)), [Apple: SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), checked 2026-12-01)
- **Book gap:** SwiftUI's view for multi-line, long-form editing is `TextEditor`; Apple documents no `TextEntry`. ([Apple: TextEditor](https://developer.apple.com/documentation/swiftui/texteditor), checked 2026-12-01)
- **Book gap:** SwiftUI's `width(_:)` sets the width of a `Font` (iOS 16); in UIKit, pass a font through a `UIFontMetrics` object's `scaledFont(for:)`, which scales it to the current Dynamic Type setting. ([Apple: Font.width(_:)](https://developer.apple.com/documentation/swiftui/font/width(_:)), [Apple: scaledFont(for:)](https://developer.apple.com/documentation/uikit/uifontmetrics/scaledfont(for:)), checked 2026-12-01)

## Related

- [Dynamic Type](dynamic-type.md): text styles instead of point sizes, the first thing to get right
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): flexible height and minimum scale factors
- [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md): when a custom font is worth it, and how to scale it
- [Color starts with typography](color-hierarchy.md): ranking text with shades of a few colors
- [Text content types](text-content-types.md): autofill and the right keyboard for text inputs
- [Custom actions in the text edit menu](edit-menu-custom-actions.md): adding your own actions next to Cut, Copy and Paste
- [ViewThatFits](viewthatfits.md): showing a shorter string when the longer one does not fit
- [Safe areas](safe-area.md): keeping content clear of the notch, Dynamic Island and home indicator
- Checklists that use this page: [Dynamic Type and text checklist](dynamic-type-checklist.md)
