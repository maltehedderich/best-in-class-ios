---
type: api
title: Apple Pencil interactions
summary: "Limit drawing to the Pencil with the drawing policy, honor the user's double-tap preference, return custom data for the screenshot gesture, and accept Scribble."
aliases: [drawingPolicy, UIPencilInteraction, preferredTapAction, UIScreenshotServiceDelegate, UIIndirectScribbleInteraction, Pencil double tap, Scribble, pencil-only drawing]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-pencilkit pp.1252-1255]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Apple Pencil interactions

The Pencil's own features, beyond drawing, are UIKit interactions and delegates: a drawing policy on the canvas, the double tap, the screenshot gesture and Scribble in empty space [@tech-pencilkit pp.1252-1255]. When they matter is on [PencilKit](pencilkit.md); the canvas is on [PKCanvasView and PKToolPicker](pkcanvasview.md).

## When to use

- If only the Pencil should draw → set the canvas's `drawingPolicy`. The `UIPencilInteraction.prefersPencilOnlyDrawing` boolean is the global setting. [@tech-pencilkit p.1252]
- If the app reacts to the Pencil's double tap → follow the user's preferred action from Settings; if you can't, switch modes non-destructively. [@tech-pencilkit p.1253]
- If a screenshot made with the Pencil should produce something else (a PDF) → adopt `UIScreenshotServiceDelegate`. [@tech-pencilkit p.1254]
- If empty space should accept handwriting, as Reminders does → install `UIIndirectScribbleInteraction` on a view and adopt its protocol. [@tech-pencilkit p.1255]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `drawingPolicy` | property of the canvas | Sets which input draws | [@tech-pencilkit p.1252] |
| `UIPencilInteraction.prefersPencilOnlyDrawing` | global setting | When on, the canvas takes input from the Pencil only | [@tech-pencilkit p.1252] |
| `UIPencilInteraction`, `UIPencilInteractionDelegate` | interaction and protocol | Report a double tap through `pencilInteractionDidTap(_:)` | [@tech-pencilkit p.1253] |
| `UIPencilInteraction.preferredTapAction` | class property | The user's choice: `.ignore`, `.switchEraser`, `.switchPrevious`, `.showColorPalette`, `.showInkAttributes` | [@tech-pencilkit p.1253] |
| `UIScreenshotServiceDelegate` | protocol | Provides your data when a screenshot is taken with the Pencil | [@tech-pencilkit p.1254] |
| `screenshotService.delegate` | property of `UIWindowScene` | Where you set that delegate | [@tech-pencilkit p.1254] |
| `UIIndirectScribbleInteraction` | interaction | Lets any empty area accept Scribble input | [@tech-pencilkit p.1255] |

| Drawing policy | Behavior | Page |
|---|---|---|
| Any | Finger, stylus or Apple Pencil all draw | [@tech-pencilkit p.1252] |
| Pencil | The Pencil draws; fingers scroll or make smart selections | [@tech-pencilkit p.1252] |
| Default | Follows the global setting while the tool picker shows; with it hidden, only the Pencil draws | [@tech-pencilkit p.1252] |

## Example

React to the double tap by following the user's setting [@tech-pencilkit pp.1253-1254]; [full listing](../raw/chapters/tech-pencilkit.md#p1253).

```swift
// Adapted from [@tech-pencilkit pp.1253-1254]
let interaction = UIPencilInteraction()
interaction.delegate = self
view.addInteraction (interaction)

extension MyViewController: UIPencilInteractionDelegate {
    func pencilInteractionDidTap(_ interaction: UIPencilInteraction) {
        switch UIPencilInteraction.preferredTapAction {
        case .ignore:
            print("doNothing()")
        case .switchEraser:
            switchEraser()
        // …
        @unknown default:
            print("Unknown interaction.")
        }
    }
}
```

Hand back your own PDF for the Pencil screenshot [@tech-pencilkit pp.1254-1255]; [full listing](../raw/chapters/tech-pencilkit.md#p1254). The book prints it with typos; see Gotchas.

```swift
// Adapted from [@tech-pencilkit pp.1254-1255]
class DrawingViewController: UIScreenshotServiceDelegate {
    override func viewwillAppear() {
        super.viewWillAppear()
        let scene = view.window.windowScene
        scene.screenshotService.delegate = self
    }
}

func screenshotService( UIScreenshotService, generatePDFRepresentationWithCompletion: (Data?, Int, CGRect) -> Void) {
    // Generate .pdf data
    // Handle indexOfPage
    // handle rectIncurrentPage in .pdf coordinates, which is bottom left, not top right like view.
}
```

## Gotchas

- Prefer the user's configured double-tap action; Apple has default uses for the tap and the user can change them in Settings. [@tech-pencilkit p.1253]
- If you cannot follow the preference, switch modes non-destructively. [@tech-pencilkit p.1253]
- `.prefersPencilOnlyDrawing` is global; `drawingPolicy` sets the choice on one canvas. [@tech-pencilkit p.1252]
- The screenshot sample's comment puts the `.pdf` page rectangle in PDF coordinates, "bottom left, not top right like view". The "top right" for a view is probably a slip; not verified here. [@tech-pencilkit pp.1254-1255]
- The screenshot sample is printed with typos: `viewwillAppear()` in lowercase, `class DrawingViewController: UIScreenshotServiceDelegate` without a superclass, a method signature with an unnamed first parameter, and `view.window.windowScene` without optional chaining. Kept as printed, not compiled here. [@tech-pencilkit p.1254]
- If you target iOS 16 or later, the blurred navigation bar toggle of older PencilKit samples (`updateNavigationBarBackground()`) is no longer necessary: PencilKit's own optimizations account for the latency, so blur and visual effect views need no performance worry. [@tech-pencilkit pp.1252-1253]
- **Not in the book:** `UIIndirectScribbleInteraction` has no sample and the book does not name its delegate methods. [@tech-pencilkit p.1255]
- **Not in the book:** the helper calls `switchEraser()`, `enablePreviousTool()`, `toggleColorPallete()` and `presentInkingMetadata()` are not printed. p.1252 says to assign to `drawingPolicy` but prints no code for it and no Swift names for the three policies. [@tech-pencilkit pp.1252-1253]

## Since the book

- **iOS 17.5:** Apple deprecates `pencilInteractionDidTap(_:)`; implement `pencilInteraction(_:didReceiveTap:)` instead. People set the preference in Settings > Apple Pencil > Actions > Double Tap, and `UIPencilPreferredAction` adds `showContextualPalette` and `runSystemShortcut`. ([Apple: pencilInteractionDidTap(_:)](https://developer.apple.com/documentation/uikit/uipencilinteractiondelegate/pencilinteractiondidtap(_:)), [Apple: Handling double taps from Apple Pencil](https://developer.apple.com/documentation/applepencil/handling-double-taps-from-apple-pencil), [Apple: UIPencilPreferredAction](https://developer.apple.com/documentation/uikit/uipencilpreferredaction), checked 2026-12-01)
- **iOS 17.5:** Apple Pencil Pro adds squeeze: handle it in `pencilInteraction(_:didReceiveSqueeze:)` and read `preferredSqueezeAction`. SwiftUI has `onPencilDoubleTap(perform:)`, `onPencilSqueeze(perform:)` and the `preferredPencilDoubleTapAction` environment value. ([Apple: Apple Pencil updates](https://developer.apple.com/documentation/updates/applepencil), [Apple: Apple Pencil interactions](https://developer.apple.com/documentation/uikit/apple-pencil-interactions), [Apple: Handling squeezes from Apple Pencil](https://developer.apple.com/documentation/applepencil/handling-squeezes-from-apple-pencil), [Apple: Handling double taps from Apple Pencil](https://developer.apple.com/documentation/applepencil/handling-double-taps-from-apple-pencil), checked 2026-12-01)
- **Book gap:** The drawing policies are `PKCanvasViewDrawingPolicy.default`, `.anyInput` and `.pencilOnly`, assigned to the canvas's `drawingPolicy`. ([Apple: PKCanvasViewDrawingPolicy](https://developer.apple.com/documentation/pencilkit/pkcanvasviewdrawingpolicy), checked 2026-12-01)
- **Book gap:** `UIIndirectScribbleInteraction` takes a delegate that adopts `UIIndirectScribbleInteractionDelegate`: it lists the writable elements (`indirectScribbleInteraction(_:requestElementsIn:completion:)`, `indirectScribbleInteraction(_:frameForElement:)`) and focuses one when writing starts (`indirectScribbleInteraction(_:focusElementIfNeeded:referencePoint:completion:)`). ([Apple: UIIndirectScribbleInteractionDelegate](https://developer.apple.com/documentation/uikit/uiindirectscribbleinteractiondelegate-hdh), checked 2026-12-01)

## Related

- [PencilKit](pencilkit.md): when to use these features in a drawing app
- [PKCanvasView and PKToolPicker](pkcanvasview.md): the canvas that `drawingPolicy` belongs to
