---
type: source
id: tech-pencilkit
title: "PencilKit"
book: tech
pages: [1239, 1257]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# PencilKit

Raw text: [raw/chapters/tech-pencilkit.md](../raw/chapters/tech-pencilkit.md) · Digest: [meta/digests/tech-pencilkit.json](../meta/digests/tech-pencilkit.json)

## Summary

PencilKit provides the drawing canvas and the Apple Pencil integration points on iOS. The chapter builds a working canvas from `PKCanvasView`, `PKDrawing`, `PKToolPicker` and `PKTool`, bridges it into SwiftUI, and covers tool picker visibility, undo and redo in compact size classes, and obscured content. The tips cover canvas delegate callbacks, left-handed layouts, drawing policies, Pencil double taps, dark mode, the Pencil screenshot gesture, Scribble in empty space and reading stroke data. The code is mostly UIKit and assumes familiarity with view controllers, the responder chain, size classes and `UIViewControllerRepresentable`.

## Three Key Takeaways

1. PencilKit is the right default for any drawing need in an app. [@tech-pencilkit p.1257]
2. Apple Pencil is more than a drawing device; it also marks up PDFs and more. [@tech-pencilkit p.1257]
3. Look for inventive uses of advanced features such as hover. [@tech-pencilkit p.1257]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-pencilkit.md#p1243) | 1243 |
| [Tools](../raw/chapters/tech-pencilkit.md#p1246) | 1246 |
| [Tips](../raw/chapters/tech-pencilkit.md#p1249) | 1249 |
| › [Use Canvas's Delegate](../raw/chapters/tech-pencilkit.md#p1249) | 1249 |
| › [Right and Left Hand](../raw/chapters/tech-pencilkit.md#p1250) | 1250 |
| › [Prefer Only Pencil Drawing](../raw/chapters/tech-pencilkit.md#p1252) | 1252 |
| › [Hide Effects View or Blurring](../raw/chapters/tech-pencilkit.md#p1252) | 1252 |
| › [Supporting Pencil Taps](../raw/chapters/tech-pencilkit.md#p1253) | 1253 |
| › [Handling Dark Mode](../raw/chapters/tech-pencilkit.md#p1254) | 1254 |
| › [Supporting the Screenshot Gesture](../raw/chapters/tech-pencilkit.md#p1254) | 1254 |
| › [Indirect Interaction Support](../raw/chapters/tech-pencilkit.md#p1255) | 1255 |
| › [Inspecting Strokes](../raw/chapters/tech-pencilkit.md#p1255) | 1255 |
| [Three Key Takeaways](../raw/chapters/tech-pencilkit.md#p1257) | 1257 |

## Notes

- The text spells the canvas type `PKCanvas` in the delegate tip; the code that follows uses `PKCanvasViewDelegate`. [@tech-pencilkit p.1249]
- The undo/redo and tool picker visibility snippets are partly garbled in print: the override example is written `set(_ visible: Bool for responder:)`, while the working call shown earlier is `setVisible(_:forFirstResponder:)`. [@tech-pencilkit pp.1246-1247]
- The prose names the three Pencil signals Altitude, Force and Orientation (azimuth); the illustration labels them Altitude, Pressure and Azimuth. [@tech-pencilkit pp.1240-1241]
- The nav bar blur snippet is cut off in print (the `setBackgroundImage` call is not closed before the next page). [@tech-pencilkit pp.1252-1253]

## Derived pages

<!-- generated:derived -->
- [PencilKit](../wiki/pencilkit.md) (updated) · topic · pp.1239-1243, pp.1248-1253, p.1254, pp.1255-1257
- [Apple Pencil interactions](../wiki/apple-pencil-interactions.md) (updated) · api · pp.1252-1255
- [PKCanvasView and PKToolPicker](../wiki/pkcanvasview.md) (updated) · api · pp.1243-1249
- [Wrapping UIKit controllers and views for SwiftUI](../wiki/uiviewcontrollerrepresentable.md) (updated) · api · pp.1243-1245
<!-- /generated:derived -->
