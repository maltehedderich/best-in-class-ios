---
type: topic
title: PencilKit
summary: "PencilKit gives you the canvas and the tool picker, and adapts inks to Dark Mode. You still handle obscured content and what to do with the strokes; consider a left-handed layout."
aliases: [Apple Pencil, drawing canvas, PKCanvasViewDelegate, overrideUserInterfaceStyle, interpolatedPoints, left-handed layout, stroke data]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-pencilkit pp.1239-1243, tech-pencilkit pp.1248-1253, tech-pencilkit p.1254, tech-pencilkit pp.1255-1257]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# PencilKit

PencilKit powers drawing, markup and document signing on iOS. It has two parts: a canvas that takes input from a finger, Apple Pencil or another stylus, and the Apple Pencil itself, which does more than draw [@tech-pencilkit pp.1239-1240]. Setting up the canvas and the tool picker, in UIKit and wrapped for SwiftUI, is on [PKCanvasView and PKToolPicker](pkcanvasview.md); the Pencil's own gestures are on [Apple Pencil interactions](apple-pencil-interactions.md).

## Rules

- Use PencilKit for any drawing need: sketching, markup, signatures, handwriting. [@tech-pencilkit p.1239; @tech-pencilkit p.1257]
- Make every interface respond the moment the Pencil touches it. Users know how pencils work, and keeping that illusion is what spares them a learning curve. [@tech-pencilkit p.1241]
- If you target iOS 16 or later → the navigation bar blur toggling found in older PencilKit samples is no longer necessary. PencilKit's own optimizations account for it, so blur and visual effect views need no performance worry. [@tech-pencilkit p.1241; @tech-pencilkit pp.1252-1253]
- Keep content clear of the tool picker: its frame can change, so adopt `PKToolPickerObserver` and adjust insets, a control's frame or the drawing when it does. The code is on [PKCanvasView and PKToolPicker](pkcanvasview.md). [@tech-pencilkit pp.1248-1249]
- Adopt `PKCanvasViewDelegate` to learn when the drawing changes, a tool starts or stops, and rendering finishes. [@tech-pencilkit p.1249]
- If you offer custom tools next to the tool picker → use the tool callbacks to give feedback. [@tech-pencilkit pp.1249-1250]
- If you restore drawings from disk → show a loading element until rendering has finished; it can take a while. [@tech-pencilkit pp.1249-1250]
- If you put custom controls over the canvas → consider a right- and left-handed toggle that moves them between the leading and trailing edges. [@tech-pencilkit p.1250]
- Let PencilKit adapt inks and the palette to Dark Mode. If a drawing depends on exact colors (a detailed portrait) → keep one appearance with `overrideUserInterfaceStyle`. [@tech-pencilkit p.1254]
- To draw along a stroke or trace it, read `path.interpolatedPoints(by:)`. The path's own points are B-spline control points, not points on the line. [@tech-pencilkit pp.1255-1256]
- If only Apple Pencil should draw and fingers should scroll → set the canvas's `drawingPolicy`; see [Apple Pencil interactions](apple-pencil-interactions.md). [@tech-pencilkit p.1252]
- If handwriting in empty space should create content, as in Reminders → install `UIIndirectScribbleInteraction`; see [Apple Pencil interactions](apple-pencil-interactions.md). [@tech-pencilkit p.1255]
- Look beyond drawing: the Pencil also marks up PDFs, and newer features such as hover invite new uses. [@tech-pencilkit p.1242; @tech-pencilkit p.1257]

## How it works

The few objects PencilKit needs [@tech-pencilkit p.1243]:

| Object | Role |
|---|---|
| `PKCanvasView` | Where the user draws; built on `UIScrollView` |
| `PKDrawing` | The drawing's data model; makes images, thumbnails or raw data to save or send, over AirDrop for example |
| `PKToolPicker` | The tool palette: colors, opacity, pens, markers and more |
| `PKTool` | The tools in the picker: inks, erasers, the lasso |

- The Pencil reports 240 times a second, with three signals that shape each stroke: altitude (tilt), force (how hard it presses) and orientation, also called azimuth. [@tech-pencilkit p.1240]
- A drawing holds an array of strokes. Each stroke has a path (its shape), an ink, a transform for its position and a mask; its render bounds is one rectangle that covers them all. [@tech-pencilkit p.1255]
- Strokes are data, so you can annotate them, animate them or trace them back, for example to show someone how to write a letter. [@tech-pencilkit p.1255]
- Recent releases added Smart Selection, inserting empty space, a better tool picker and hover, which previews where the Pencil hovers over the canvas. [@tech-pencilkit p.1242]

## Implementation

### SwiftUI

The book's handedness toggle pins an overlay of controls to the leading or trailing edge of the canvas [@tech-pencilkit pp.1250-1251] ([full listing](../raw/chapters/tech-pencilkit.md#p1250)). `HandMode` is the sample's enum with `.rightHanded` and `.leftHanded`, set from a toolbar menu; `PencilKitCanvasView` is the wrapper on [PKCanvasView and PKToolPicker](pkcanvasview.md).

```swift
// Adapted from [@tech-pencilkit p.1251]
@State private var handMode: HandMode = .rightHanded
@State private var controlAlignment: Alignment = .leading

var body: some View {
    ZStack {
        PencilKitCanvasView()
    }
    .overlay(alignment: controlAlignment) {
        VStack(spacing: 16) {
            // …
        }
        .padding(.horizontal)
        .animation(.easeOut, value: controlAlignment)
    }
    // …
    .onChange(of: handMode) {
        controlAlignment = handMode == .rightHanded ? .leading : .trailing
    }
}
```

### UIKit

The delegate callbacks, which the book's sample logs [@tech-pencilkit p.1249]:

```swift
extension PencilKitFig2ViewController: PKCanvasViewDelegate {
    func canvasViewDrawingDidChange(_ canvasView: PKCanvasView) {
        print(#function)
    }
    func canvasViewDidEndUsingTool(_ canvasView: PKCanvasView) {
        print(#function)
    }
    func canvasViewDidFinishRendering(_ canvasView: PKCanvasView) {
        print(#function)
    }
    func canvasViewDidBeginUsingTool(_ canvasView: PKCanvasView) {
        print(#function)
    }
}
```

Walking a stroke's points on the line itself [@tech-pencilkit p.1256]:

```swift
for stroke in canvas.drawing.strokes {
    let path = stroke.path
    for point in path.interpolatedPoints(by: .distance(10)) {
        // Use point
    }
}
```

## Pitfalls

- Looping over `stroke.path` directly gives you the B-spline control points, which you rarely want when you draw the path. [@tech-pencilkit p.1256]
- The delegate tip calls the canvas `PKCanvas`; the type is `PKCanvasView`, as the code that follows uses. [@tech-pencilkit p.1249]
- **Not in the book:** p.1254 names `overrideUserInterfaceStyle` but prints no code: it does not say which view or controller to set it on, or which style to pick. [@tech-pencilkit p.1254]
- **Not in the book:** the delegate sample only prints. There is no code for the loading element while a drawing renders. [@tech-pencilkit pp.1249-1250]
- **Not in the book:** hover is named as a feature to explore, but no API for it is named or shown. [@tech-pencilkit p.1242; @tech-pencilkit p.1257]

## How to test

- Log each delegate callback, as the book's `PencilKitFig2ViewController` does, then draw, switch tools and load a drawing to see when each one fires. [@tech-pencilkit p.1249]
- On an iPad with an Apple Pencil, start writing in a text control: input should begin at once, with no delay. [@tech-pencilkit p.1241]

## Since the book

- **iOS 17.5:** With Apple Pencil Pro, PencilKit's marker and fountain pen strokes record barrel roll; `PKContentVersion.version3` is the content version that includes these inks. ([Apple: Apple Pencil updates](https://developer.apple.com/documentation/updates/applepencil), [Apple: PKContentVersion.version3](https://developer.apple.com/documentation/pencilkit/pkcontentversion/version3), checked 2026-12-01)
- **iOS 26:** PaperKit builds on PencilKit for a full markup experience: `PaperMarkupViewController` shows PencilKit drawing together with shapes, images and text boxes, and `PaperMarkup` saves and renders both. ([Apple: PaperKit](https://developer.apple.com/documentation/paperkit), checked 2026-12-01)
- **iOS 27:** Strokes and stroke paths have stable ids; the canvas has a `selection` and reports changes in `canvasViewSelectionDidChange(_:)`; `erasePath(_:mask:transform:)` erases along a path; and `PKStrokeRecognizer` recognizes handwriting, searches within ink and produces text to index. ([Apple: PencilKit updates](https://developer.apple.com/documentation/updates/pencilkit), [Apple: PKStrokeRecognizer](https://developer.apple.com/documentation/pencilkit/pkstrokerecognizer), checked 2026-12-01)
- **Book gap:** For a hover preview, use `UIHoverGestureRecognizer`: its `zOffset` (iPadOS 16.1) gives the Pencil's normalized distance from the screen. Apple's sample "Adopting hover support for Apple Pencil" draws a preview of where the Pencil will touch down. ([Apple: zOffset](https://developer.apple.com/documentation/uikit/uihovergesturerecognizer/zoffset), [Apple: Adopting hover support for Apple Pencil](https://developer.apple.com/documentation/uikit/adopting-hover-support-for-apple-pencil), checked 2026-12-01)
- **Book gap:** The tool picker has its own `overrideUserInterfaceStyle` and `colorUserInterfaceStyle`; Apple's reference says to consider the second when you set the first. ([Apple: PKToolPicker.overrideUserInterfaceStyle](https://developer.apple.com/documentation/pencilkit/pktoolpicker/overrideuserinterfacestyle), checked 2026-12-01)

## Related

- [PKCanvasView and PKToolPicker](pkcanvasview.md): the canvas, the tool picker, the SwiftUI wrapper, undo and redo in compact size classes, and the obscured-frame check
- [Apple Pencil interactions](apple-pencil-interactions.md): drawing policy, double tap, the screenshot gesture and Scribble
- [Dark Mode](dark-mode.md): how the rest of the app adapts to the dark appearance
- [iPad](ipad.md): the other iPad features, Apple Pencil among them
- Playbooks that use this page: [Polish an app for iPad](polish-for-ipad.md)
