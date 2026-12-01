---
type: api
title: PKCanvasView and PKToolPicker
summary: "Add a canvas, show the tool picker by making the canvas first responder, and add your own undo and redo buttons in compact size classes."
aliases: [PKCanvasView, PKDrawing, PKToolPicker, PKTool, PKToolPickerObserver, tool picker]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-pencilkit pp.1243-1249]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# PKCanvasView and PKToolPicker

`PKCanvasView` is the surface you draw on, built on `UIScrollView`; `PKToolPicker` is the palette of tools, and its visibility follows the responder chain [@tech-pencilkit p.1243; @tech-pencilkit p.1246]. PencilKit has no SwiftUI component for the canvas, so SwiftUI bridges it [@tech-pencilkit p.1245]. The rules for drawing apps are on [PencilKit](pencilkit.md).

## When to use

- If the app needs a drawing surface → add a `PKCanvasView` and register it as an observer of a tool picker (`toolPicker.addObserver(canvas)`). Finger and Apple Pencil both draw. [@tech-pencilkit pp.1243-1244]
- If the screen is SwiftUI → wrap the canvas view controller in a representable. The book's `CanvasView` is a different, Core Graphics-oriented view. [@tech-pencilkit p.1245]
- If the picker must show or hide → change the canvas's first responder status; the picker is not a view. [@tech-pencilkit p.1246]
- If the app runs in compact size classes → add your own undo and redo buttons; the compact picker hides them. [@tech-pencilkit p.1247]
- If content could sit under the picker → adopt `PKToolPickerObserver` and test the obscured frame. [@tech-pencilkit p.1248]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `PKCanvasView` | class | The drawing surface; built on `UIScrollView` | [@tech-pencilkit p.1243] |
| `PKDrawing` | class | The drawing's data model; makes images and thumbnails, or raw data to persist or send (AirDrop) | [@tech-pencilkit p.1243] |
| `PKToolPicker` | class | The tool palette; one instance per window | [@tech-pencilkit pp.1243-1246] |
| `PKTool` | class | Inks, erasers and the lasso; not every tool in the picker inherits from it | [@tech-pencilkit pp.1243-1246] |
| `addObserver(_:)` | method | Connects the picker to the canvas | [@tech-pencilkit p.1244] |
| `setVisible(_:forFirstResponder:)` | method | Shows the picker for that responder | [@tech-pencilkit p.1244; @tech-pencilkit p.1246] |
| `PKToolPicker.shared(for:)` | class method | The picker for a window | [@tech-pencilkit p.1246] |
| `rulerActive` | property of the canvas | Turns the ruler on; the ruler is not a `PKTool` | [@tech-pencilkit p.1246] |
| `canvas.undoManager` | property | Built-in undo and redo for your own buttons | [@tech-pencilkit p.1247] |
| `PKToolPickerObserver` | protocol | Reports frame changes of the picker | [@tech-pencilkit p.1248] |
| `toolPickerFramesObscuredDidChange(_:)` | method | Called when the obscured frames change | [@tech-pencilkit p.1248] |
| `frameObscured(in:)` | method of `PKToolPicker` | The `CGRect` the picker covers in a view | [@tech-pencilkit p.1248] |

## Example

SwiftUI: the canvas view controller, wrapped [@tech-pencilkit p.1245]; [full listing](../raw/chapters/tech-pencilkit.md#p1245).

```swift
// Adapted from [@tech-pencilkit p.1245]
struct PencilKitCanvasView: UIViewControllerRepresentable {
    typealias UIViewControllerType = PencilKitFig1ViewController

    func makeUIViewController(context: Context) -> UIViewControllerType {
        let drawingView = PencilKitFig1ViewController()
        return drawingView
    }

    func updateUIViewController(_ uiViewController: UIViewControllerType,
                                context: Context) {

    }
}
```

UIKit: a canvas with its tool picker [@tech-pencilkit pp.1243-1244]; [full listing](../raw/chapters/tech-pencilkit.md#p1243).

```swift
class PencilKitFig1ViewController: BaseSampleViewController {
    private let canvas: PKCanvasView = PKCanvasView(frame: .zero)
    private let toolPicker: PKToolPicker = PKToolPicker()

    override func viewDidLoad() {
        super.viewDidLoad()
        view.addSubview(canvas)
        canvas.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        canvas.frame = view.bounds
        // Add tool picker
        toolPicker.addObserver(canvas)
    }

    override func viewWillAppear(_ animated: Bool) {
        super.viewWillAppear(animated)
        toolPicker.setVisible(true, forFirstResponder: canvas)
        canvas.becomeFirstResponder()
    }
}
```

Undo and redo for compact size classes, added in `viewDidLoad` [@tech-pencilkit pp.1247-1248]; [full listing](../raw/chapters/tech-pencilkit.md#p1247).

```swift
// Adapted from [@tech-pencilkit pp.1247-1248]
let undoBtn = UIBarButtonItem(systemItem: .undo, primaryAction: .init { _ in
    self.canvas.undoManager?.undo()
})
let redoBtn = UIBarButtonItem(systemItem: .redo, primaryAction: .init { _ in
    self.canvas.undoManager?.redo()
})
navigationItem.rightBarButtonItems = [undoBtn, redoBtn]

let sizeTraits: [UITrait] = [UITraitVerticalSizeClass.self, UITraitHorizontalSizeClass.self]
registerForTraitChanges(sizeTraits) { (self: Self, previousTraitCollection: UITraitCollection) in
    // …
    self.navigationItem.rightBarButtonItems?.forEach {
        $0.isEnabled = showUndoRedo
    }
}
```

Check what the picker covers, as the book prints it [@tech-pencilkit p.1248]:

```swift
optional func toolPickerFramesObscuredDidChange(_ toolPicker: PKToolPicker) {
    guard let obscuredFrame = toolPicker.frameObscured(in view: myView) else {
        return
    }
    // obscuredFrame now contains a `CGRect` that's obscured in `myView`
```

## Gotchas

- In regular size classes the picker moves and docks to any edge; in compact ones it stays docked at the bottom, without undo and redo. [@tech-pencilkit p.1247]
- Keep the undo and redo buttons in step with the size class: the book enables them when either size class is compact, and says they hide or show as traits change. [@tech-pencilkit p.1248]
- The book says the picker could once have only one instance, and now you can show one per window. [@tech-pencilkit p.1246]
- The picker can stay visible while another control is first responder, through an override. The printed signature, `set(_ visible: Bool for responder: UIResponder)`, is garbled and does not match `setVisible(_:forFirstResponder:)`. [@tech-pencilkit p.1247; @tech-pencilkit p.1244]
- Two spellings of the picker's setup: the first sample creates `PKToolPicker()`; the later snippet uses `PKToolPicker.shared(for: window)`. The book does not say which to prefer. [@tech-pencilkit p.1243; @tech-pencilkit p.1246]
- The obscured-frame snippet is printed as an `optional func` with a body, `frameObscured(in view: myView)` carries a parameter label, and the closing brace falls on the next page. Not compiled here. [@tech-pencilkit pp.1248-1249]
- On p.1249 the delegate tip says `PKCanvas`; the type is `PKCanvasView`. [@tech-pencilkit p.1249]
- **Not in the book:** where the `PKToolPickerObserver` conformance sits, and how to adjust insets or the drawing once the frame changes. [@tech-pencilkit p.1248]
- **Not in the book:** the override sample has no body beyond a comment, so what decides to keep the picker visible is left to you. [@tech-pencilkit p.1247]

## Since the book

- **iOS 14:** Apple deprecates `PKToolPicker.shared(for:)`: create each picker with `init()`, or `init(toolItems:)` since iOS 18. Each window still manages its own tool picker. ([Apple: shared(for:)](https://developer.apple.com/documentation/pencilkit/pktoolpicker/shared(for:)), [Apple: PKToolPicker](https://developer.apple.com/documentation/pencilkit/pktoolpicker), checked 2026-12-01)
- **iOS 18:** The tool picker is configurable: `init(toolItems:)` sets which system tools appear and in what order, `PKToolPickerCustomItem` adds your own tools, and `accessoryItem` adds a button at the picker's trailing edge when there is room. Apple's reference describes a palette people can drag anywhere in the window and does not mention its undo and redo buttons. ([Apple: init(toolItems:)](https://developer.apple.com/documentation/pencilkit/pktoolpicker/init(toolitems:)), [Apple: PKToolPickerCustomItem](https://developer.apple.com/documentation/pencilkit/pktoolpickercustomitem), [Apple: accessoryItem](https://developer.apple.com/documentation/pencilkit/pktoolpicker/accessoryitem), checked 2026-12-01)
- **Apple docs:** In Swift the canvas's ruler property is `isRulerActive`, where the book prints `rulerActive`. ([Apple: isRulerActive](https://developer.apple.com/documentation/pencilkit/pkcanvasview/isruleractive), checked 2026-12-01)
- **Book gap:** `frameObscured(in:)` returns a non-optional `CGRect`: the part of the view, in its own coordinates, that the palette covers. The palette is partly transparent, so content may show through. ([Apple: frameObscured(in:)](https://developer.apple.com/documentation/pencilkit/pktoolpicker/frameobscured(in:)), checked 2026-12-01)

## Related

- [PencilKit](pencilkit.md): rules for drawing apps, the delegate and stroke data
- [Apple Pencil interactions](apple-pencil-interactions.md): drawing policy, double tap and Scribble
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the representable pattern
- [UndoManager](undomanager.md): the undo manager behind the canvas
- [Adapt with size classes, not device checks](size-classes.md): the compact and regular classes
