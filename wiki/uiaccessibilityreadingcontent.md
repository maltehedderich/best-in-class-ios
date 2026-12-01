---
type: api
title: UIAccessibilityReadingContent
summary: "Makes a custom long-form reading view readable line by line: map a point to a line number, return that line's text and frame, and return the whole page."
aliases: [UIAccessibilityReadingContent, accessibilityLineNumber(for:), accessibilityContent(forLineNumber:), accessibilityFrame(forLineNumber:), accessibilityPageContent, reading content protocol, line-by-line scanning, TextKit reading view]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-reading pp.136-147, a11y-reading pp.149-152]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIAccessibilityReadingContent

The UIKit protocol for a view that shows long-form content through TextKit, CoreText or plain UIKit. It tells the accessibility engine which line is at a touch point, what text and frame each line has, and what the whole page says [@a11y-reading p.136; @a11y-reading p.140].

## When to use

- If VoiceOver reads your custom reading view all at once, not at all or out of order → adopt the protocol. [@a11y-reading p.136]
- If the view should support both read-all and finger scrubbing → implement all four required functions; the focus frame then follows the line under the finger. [@a11y-reading pp.138-140]
- If one text view can hold all the content (no images, no rich media) → use a single TextKit view; the implementation shrinks to tracking text and frames per line in one view. [@a11y-reading p.150]
- If the content has foreign words or code → also return attributed strings; see [Speech attributes](accessibility-speech-attributes.md). [@a11y-reading p.152]
- If the reader pages forward on its own → see [Scrolling](accessibility-scrolling.md) for `accessibilityScroll`. [@a11y-reading p.147]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityLineNumber(for:)` | required method, returns `Int` | The line number at a touch point | [@a11y-reading p.140] |
| `accessibilityContent(forLineNumber:)` | required method, returns `String?` | The text of one line | [@a11y-reading p.140] |
| `accessibilityFrame(forLineNumber:)` | required method, returns `CGRect` | The frame VoiceOver outlines for that line | [@a11y-reading p.140] |
| `accessibilityPageContent()` | required method, returns `String?` | All lines' content together, for read-all | [@a11y-reading p.140] |
| `accessibilityScroll(_:)` | method, returns `Bool` | Turns the page forward or back for the direction passed in | [@a11y-reading p.147] |
| `.causesPageTurn` | trait | Marks the element that does the page turn | [@a11y-reading p.147] |
| `UIAccessibilityPageScrolledNotification` | notification | Posted when a scroll occurs and starts the page turn | [@a11y-reading p.147] |

## Example

The book's mock recipe view has an image (line 0), a label (line 1) and a text view (lines 2 and up), with an enum that names them [@a11y-reading pp.137-138]. Mapping a point to a line number, with the text view's local line offset by its enum value [@a11y-reading pp.141-142]; [full listing](../raw/chapters/a11y-reading.md#p141).

```swift
// Adapted from [@a11y-reading pp.141-142]
func accessibilityLineNumber(for point: CGPoint) -> Int {
    guard let subviewAtPoint = subviews.filter({ subview -> Bool in
        return subview.frame.contains(point)
    }).first else { return NSNotFound }
    switch subviewAtPoint {
    case itemImageView:
        return DisplayType.headerImage.rawValue
    case subtitleLabel:
        return DisplayType.nameAndCaloriesLabel.rawValue
    case descriptionTextView:
        let lineNumberAtPoint = lineNumberInTextView(atTouchPoint: point)
        guard lineNumberAtPoint != NSNotFound else { return DisplayType.longFormDescription.rawValue }
        return lineNumberAtPoint + DisplayType.longFormDescription.rawValue
    default:
        return NSNotFound
    }
}
```

The text at a line: a view with one line returns its `accessibilityLabel`; the text view translates the global line number first [@a11y-reading pp.143-144]; [full listing](../raw/chapters/a11y-reading.md#p143).

```swift
// Adapted from [@a11y-reading p.143]
func accessibilityContent(forLineNumber lineNumber: Int) -> String? {
    switch DisplayType(rawValue: lineNumber) {
    case .headerImage:
        return itemImageView.accessibilityLabel
    case .nameAndCaloriesLabel:
        return subtitleLabel.accessibilityLabel
    default:
        let translatedIndex = translateLineNumberToTextViewLineNumber(lineNumber)
        let allTextDataAtLine = textAndRectForLinesInTextView()
        guard translatedIndex >= 0 && translatedIndex <= allTextDataAtLine.count else { return nil }
        return textForLineNumber(translatedIndex)
    }
}
```

The frame at a line, in screen coordinates, and the page content [@a11y-reading pp.145-146]; [full listing](../raw/chapters/a11y-reading.md#p145).

```swift
// Adapted from [@a11y-reading pp.145-146]
func accessibilityFrame(forLineNumber lineNumber: Int) -> CGRect {
    switch DisplayType(rawValue: lineNumber) {
    case .headerImage:
        return itemImageView.accessibilityFrame
    case .nameAndCaloriesLabel:
        return subtitleLabel.accessibilityFrame
    default:
        // …
        let textDataAtLine = allTextDataAtLine[translatedIndex]
        return descriptionTextView.convert(textDataAtLine.textRect, to: nil)
    }
}

func accessibilityPageContent() -> String? {
    return itemImageView.accessibilityLabel! + subtitleLabel.text! + descriptionTextView.text
}
```

## Gotchas

- Without the protocol the view may give VoiceOver nothing to focus: the book's recipe view plays the "no more elements" sound. [@a11y-reading p.138]
- Return `NSNotFound` when no subview contains the point. [@a11y-reading pp.141-142]
- Scan `subviews` instead of calling `hitTest`: hit testing returns the furthest descendant, which here is often the container view. [@a11y-reading pp.142-143]
- The engine passes a global line number. Subtract the text view's first line number to index its own lines; the author keeps this in a named helper that documents why the offset happens. [@a11y-reading pp.143-144]
- Return a frame per line for the text view, not one for the whole view, or the focus frame will not match the scrubbing. Convert with `convert(_:to: nil)` to reach screen coordinates. [@a11y-reading pp.145-146]
- Build `accessibilityPageContent()` in the same order as the line numbers; otherwise read-all differs from scrubbing. [@a11y-reading p.146]
- Name line numbers with an enum such as `DisplayType` instead of magic numbers; the book credits a 2019 WWDC session for the idea. [@a11y-reading pp.149-150]
- The prose says the text view has six lines (pp.141, 144), but the diagram labels it 2-8, seven numbers. [@a11y-reading p.141; @a11y-reading p.144]
- The sample guards accept an index equal to the line count (`<= allTextDataAtLine.count`); the text does not discuss this, so the Example keeps it as printed. [@a11y-reading pp.143-145]
- `accessibilityPageContent()` concatenates the label's `text` with no separators, while the per-line function returns its `accessibilityLabel`; the two can differ. [@a11y-reading pp.143-146]
- The `translateLineNumberToTextViewLineNumber` listing on p.144 ends without its closing brace as printed. [@a11y-reading p.144]
- **Not in the book:** the bodies of `lineNumberInTextView(atTouchPoint:)`, `textAndRectForLinesInTextView()` and `textForLineNumber(_:)`; the book points to the demo project's `MenuItemView.swift`. [@a11y-reading p.142; @a11y-reading pp.143-145]

## Since the book

- **Book gap:** In Swift the page-scroll notification is `UIAccessibility.Notification.pageScrolled`. The app posts it with `post(notification:argument:)` after `accessibilityScroll(_:)` succeeds, with a string that describes the new position, such as "Page 19 of 27". For an element with the `causesPageTurn` trait, VoiceOver calls `accessibilityScroll(_:)` with `.next` when it finishes reading the page. ([Apple: pageScrolled](https://developer.apple.com/documentation/uikit/uiaccessibility/notification/pagescrolled), [Apple: accessibilityScroll(_:)](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityscroll(_:)), [Apple: post(notification:argument:)](https://developer.apple.com/documentation/uikit/uiaccessibility/post(notification:argument:)), [Apple: causesPageTurn](https://developer.apple.com/documentation/uikit/uiaccessibilitytraits/causespageturn), checked 2026-12-01)

## Related

- [Speech attributes for attributed strings](accessibility-speech-attributes.md): the optional attributed variants of the content functions and the keys they use
- [Accessibility scrolling and page turns](accessibility-scrolling.md): automatic page turning
- [Accessibility elements](accessibility-elements.md): how views become elements before line numbers matter
- [Textual context](textual-context.md): telling VoiceOver what kind of text it reads
