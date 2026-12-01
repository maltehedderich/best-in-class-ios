---
type: source
id: a11y-reading
title: "Reading Content"
book: a11y
pages: [136, 152]
frameworks: [uikit]
ingested: 2026-11-30
---

# Reading Content

Raw text: [raw/chapters/a11y-reading.md](../raw/chapters/a11y-reading.md) · Digest: [meta/digests/a11y-reading.json](../meta/digests/a11y-reading.json)

## Summary

`UIAccessibilityReadingContent` is the UIKit protocol that makes custom long-form reading views (built on TextKit, CoreText or plain UIKit) work with VoiceOver, which otherwise may speak their content in one lump, skip it or scramble it. The chapter implements its four required functions on a mock recipe view that mixes an image, a label and a multi-line text view, so the view maps line numbers to subviews, returns text and focus frames per line, and returns the whole page for read-all. Tips cover automatic page turning with `accessibilityScroll`, attributed-string variants of the content functions with speech attributes (language, punctuation, pitch, queueing, IPA, spell-out), an enum for line numbers, and keeping the hierarchy to one TextKit text view where possible. It assumes UIKit view code, basic VoiceOver use and the `accessibilityLabel`/`accessibilityFrame` properties.

## Three Key Takeaways

1. Custom reading experiences and long-form content often work poorly with the accessibility engine unless they are adapted. [@a11y-reading p.152]
2. Define explicit line numbers and the content at each one so VoiceOver can read and focus the view correctly. [@a11y-reading p.152]
3. When long-form text contains other languages or specialized content, use attributed strings so it is spoken accurately. [@a11y-reading p.152]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-reading.md#p140) | 140 |
| [Tips](../raw/chapters/a11y-reading.md#p147) | 147 |
| › [Automatic Page Turning](../raw/chapters/a11y-reading.md#p147) | 147 |
| › [Attributed Strings](../raw/chapters/a11y-reading.md#p147) | 147 |
| › [Use an Enum to Represent View Ordering](../raw/chapters/a11y-reading.md#p149) | 149 |
| › [Opt for a Lean View Hierarchy Where Possible](../raw/chapters/a11y-reading.md#p150) | 150 |
| [Three Key Takeaways](../raw/chapters/a11y-reading.md#p152) | 152 |

## Notes

- The prose says the text view has six lines (pp.141, 144), but the line-number diagram labels it with the range 2-8, which is seven numbers. [@a11y-reading p.141]
- The sample bounds guards in `accessibilityContent(forLineNumber:)` and `accessibilityFrame(forLineNumber:)` allow an index equal to the line count; the text does not discuss this. [@a11y-reading pp.143-145]
- The sample `accessibilityPageContent()` concatenates the label's `text` and the other views without separators, while the per-line function returns the label's `accessibilityLabel`; the two can differ. [@a11y-reading pp.143-146]

## Derived pages

<!-- generated:derived -->
- [Accessibility scrolling and page turns](../wiki/accessibility-scrolling.md) · topic · p.147
- [Speech attributes for attributed strings](../wiki/accessibility-speech-attributes.md) (updated) · api · pp.147-149
- [UIAccessibilityReadingContent](../wiki/uiaccessibilityreadingcontent.md) · api · pp.136-147, pp.149-152
<!-- /generated:derived -->
