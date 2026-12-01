---
type: source
id: a11y-convenience
title: "Convenience Functions"
book: a11y
pages: [289, 302]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Convenience Functions

Raw text: [raw/chapters/a11y-convenience.md](../raw/chapters/a11y-convenience.md) · Digest: [meta/digests/a11y-convenience.json](../meta/digests/a11y-convenience.json)

## Summary

Small accessibility utility APIs that fit no single earlier chapter. `AXNameFromColor` turns a `CGColor` into a readable color name for VoiceOver labels or any UI that lists colors. `AXMFiHearingDevice` reports which ears receive streamed audio, which paired hearing devices match the app's entitlement, and whether bidirectional streaming is supported. `UIAccessibility.registerGestureConflictWithZoom()` and `zoomFocusChanged` handle clashes with the system Zoom gesture and move the Zoom window to important content. The chapter assumes the earlier VoiceOver and notification chapters, basic UIKit gesture recognizers and `NotificationCenter` publishers.

## Three Key Takeaways

1. Nearly every one-off accessibility need has a dedicated one-off API. [@a11y-convenience p.302]
2. Know that these niche APIs exist, so they can be looked up when needed, rather than memorizing their details. [@a11y-convenience p.302]
3. These are tools an app may rarely need, but passing familiarity with them pays off. [@a11y-convenience p.302]

## Section map

| Section | Page |
|---|---|
| [Three Key Takeaways](../raw/chapters/a11y-convenience.md#p302) | 302 |

## Notes

- The prose describes the example gesture as a triple tap with two fingers, but the sample code sets two taps and three touches, which matches the system Zoom gesture. [@a11y-convenience p.297]
- The prose names Zoom's reserved gesture "UITapGesture" and a SwiftUI `.onTap` modifier; the sample code on p.297 uses `UITapGestureRecognizer`.. [@a11y-convenience pp.295-298]
- The chapter says `.cgColor` can return nil for dynamic colors but the sample passes it to `AXNameFromColor` without a nil check. [@a11y-convenience pp.290-292]

## Derived pages

<!-- generated:derived -->
- [Supporting Zoom](../wiki/zoom-support.md) · topic · pp.295-302
- [AXMFiHearingDevice](../wiki/axmfihearingdevice.md) · api · pp.292-295
- [AXNameFromColor](../wiki/axnamefromcolor.md) (updated) · api · pp.289-292
<!-- /generated:derived -->
