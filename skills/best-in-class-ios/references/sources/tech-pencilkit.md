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

## Summary

PencilKit provides the drawing canvas and the Apple Pencil integration points on iOS. The chapter builds a working canvas from `PKCanvasView`, `PKDrawing`, `PKToolPicker` and `PKTool`, bridges it into SwiftUI, and covers tool picker visibility, undo and redo in compact size classes, and obscured content. The tips cover canvas delegate callbacks, left-handed layouts, drawing policies, Pencil double taps, dark mode, the Pencil screenshot gesture, Scribble in empty space and reading stroke data. The code is mostly UIKit and assumes familiarity with view controllers, the responder chain, size classes and `UIViewControllerRepresentable`.

## Three Key Takeaways

1. PencilKit is the right default for any drawing need in an app. [@tech-pencilkit p.1257]
2. Apple Pencil is more than a drawing device; it also marks up PDFs and more. [@tech-pencilkit p.1257]
3. Look for inventive uses of advanced features such as hover. [@tech-pencilkit p.1257]

## Section map

| Section | Page |
|---|---|
| How it Works (not in this build) | 1243 |
| Tools (not in this build) | 1246 |
| Tips (not in this build) | 1249 |
| › Use Canvas's Delegate (not in this build) | 1249 |
| › Right and Left Hand (not in this build) | 1250 |
| › Prefer Only Pencil Drawing (not in this build) | 1252 |
| › Hide Effects View or Blurring (not in this build) | 1252 |
| › Supporting Pencil Taps (not in this build) | 1253 |
| › Handling Dark Mode (not in this build) | 1254 |
| › Supporting the Screenshot Gesture (not in this build) | 1254 |
| › Indirect Interaction Support (not in this build) | 1255 |
| › Inspecting Strokes (not in this build) | 1255 |
| Three Key Takeaways (not in this build) | 1257 |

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
