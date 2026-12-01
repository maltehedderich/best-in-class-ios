---
type: source
id: ux-quick-look
title: "Quick Look Preview"
book: ux
pages: [675, 688]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Quick Look Preview

Raw text: [raw/chapters/ux-quick-look.md](../raw/chapters/ux-quick-look.md) · Digest: [meta/digests/ux-quick-look.json](../meta/digests/ux-quick-look.json)

## Summary

Quick Look is the system framework for previewing, and lightly editing, files an app does not support natively, so a tap on an unsupported file opens a preview instead of an error. The chapter centers on `QLPreviewController` with its data source and delegate, `QLPreviewItem` (usually an `NSURL`), the SwiftUI `quickLookPreview` modifier, a `UIViewControllerRepresentable` wrapper for delegate access, and `QLPreviewSceneActivationConfiguration` for previews from context menus and interactions. The tips cover using the built-in image viewer, the framework's limits, custom titles and `NSURL` bridging. It assumes basic UIKit and SwiftUI, including representables and context menus. Making custom file formats previewable and custom thumbnails are named as uses but not taught.

## Three Key Takeaways

1. Quick Look can handle nearly any file type that falls outside the app's own supported types. [@ux-quick-look p.688]
2. For an app's own file types, adopt `QLPreviewingController` so Quick Look can open them. [@ux-quick-look p.688]
3. Custom thumbnails can represent the app's file types. [@ux-quick-look p.688]

## Section map

| Section | Page |
|---|---|
| [Previewing Data](../raw/chapters/ux-quick-look.md#p677) | 677 |
| › [The Preview Controller](../raw/chapters/ux-quick-look.md#p678) | 678 |
| [SwiftUI and Quick Look Delegates](../raw/chapters/ux-quick-look.md#p681) | 681 |
| [Tips](../raw/chapters/ux-quick-look.md#p683) | 683 |
| › [Consider Quick Look's Image Viewer](../raw/chapters/ux-quick-look.md#p683) | 683 |
| › [Remember Quick Look's Purpose (And Limits)](../raw/chapters/ux-quick-look.md#p683) | 683 |
| › [Return Titles for Assets](../raw/chapters/ux-quick-look.md#p684) | 684 |
| › [Leverage NSURL](../raw/chapters/ux-quick-look.md#p684) | 684 |
| › [Present Quick Looks via Interactions](../raw/chapters/ux-quick-look.md#p685) | 685 |
| [Three Key Takeaways](../raw/chapters/ux-quick-look.md#p688) | 688 |

## Notes

- The text on p.687 says the starting index was set earlier "at the start of the chapter", but the earlier `QLPreviewController` and `quickLookPreview` samples (p.678) set no index; `initialPreviewIndex` first appears on p.685. [@ux-quick-look pp.678-687]
- The takeaway on `QLPreviewingController` and the custom-thumbnail takeaway cover topics the chapter announces (pp.676-677) but never shows in code or prose. [@ux-quick-look pp.677-688]

## Derived pages

<!-- generated:derived -->
- [Quick Look](../wiki/quick-look.md) · topic · pp.675-678, pp.683-685
- [QLPreviewController and quickLookPreview](../wiki/qlpreviewcontroller.md) · api · pp.678-683, pp.684-688
- [Wrapping UIKit controllers and views for SwiftUI](../wiki/uiviewcontrollerrepresentable.md) (updated) · api · pp.681-683
<!-- /generated:derived -->
