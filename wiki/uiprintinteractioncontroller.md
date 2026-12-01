---
type: api
title: UIPrintInteractionController
summary: "Assign printingItem for images, URLs and data, or a print formatter for text, markup and view content, set a UIPrintInfo, then present."
aliases: [UIPrintInteractionController, printingItem, UIPrintInfo, printFormatter, UISimpleTextPrintFormatter, viewPrintFormatter, print formatter]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-airprint pp.1033-1038, tech-airprint pp.1039-1041]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIPrintInteractionController

The UIKit view controller that runs a print job from start to finish. You configure the shared instance with the content, then present it, and the framework guides the person through printing [@tech-airprint p.1033]. SwiftUI apps call the same class from a button action [@tech-airprint p.1040]. When and why to print, and how to present on iPhone and iPad, is on [AirPrint](airprint.md).

## When to use

- If the content is one image, URL or `Data` → assign it to `printingItem`. [@tech-airprint p.1033]
- If you have several of those → assign an array to `printingItems`. [@tech-airprint p.1034]
- If you print text, an attributed string, markup or a view's drawn content → assign a print formatter to `printFormatter`. [@tech-airprint pp.1036-1037]
- If a map view, text view or web view should print what it shows → ask it for its own formatter. [@tech-airprint pp.1037-1038]
- If you need full control of the header, content and footer → subclass `UIPrintPageRenderer`; the book prints no sample. [@tech-airprint p.1038]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIPrintInteractionController.shared` | class property | The controller you configure and present | [@tech-airprint p.1033] |
| `present(animated:completionHandler:)` | method | Slides the print UI up from the bottom on iPhone. Most samples pass a trailing closure that gets `controller`, `completed` and `error`; the SwiftUI sample passes `completionHandler: nil` | [@tech-airprint p.1033; @tech-airprint pp.1039-1041] |
| `present(from:in:animated:)` | method | The variant for iPad, which also covers popovers; printed with a trailing closure only | [@tech-airprint pp.1039-1040] |
| `printingItem` | property | One "ready-to-print" item: a URL, `Data` or `UIImage` | [@tech-airprint p.1033] |
| `printingItems` | property | An array of the same kinds of items | [@tech-airprint p.1034] |
| `printPageRenderer`, `printFormatter` | properties | Set to nil when you assign printing items; use either those or a renderer or formatter, not both | [@tech-airprint p.1034] |
| `printInfo` | property | The `UIPrintInfo` for the job; without it UIKit uses its defaults | [@tech-airprint p.1035; @tech-airprint p.1036] |
| `UIPrintInfo.printInfo()` | class method | Creates the metadata object | [@tech-airprint p.1035] |
| `jobName` | `UIPrintInfo` property | Names the job | [@tech-airprint p.1035] |
| `orientation` | `UIPrintInfo` property | Portrait or landscape | [@tech-airprint p.1035] |
| duplex | `UIPrintInfo` option | Short or long edge printing, if the printer supports duplex; the property name is not shown | [@tech-airprint p.1035] |
| `outputType` | `UIPrintInfo` property | Grayscale, general, photo or photo grayscale; the samples use `.photo` and `.general` | [@tech-airprint p.1035; @tech-airprint p.1037; @tech-airprint p.1041] |
| printer identifier | `UIPrintInfo` field | Read-only; the person picks the printer in the print UI | [@tech-airprint p.1035] |
| `UISimpleTextPrintFormatter(attributedText:)` | initializer | A formatter for plain or attributed text | [@tech-airprint p.1037] |
| `viewPrintFormatter()` | method on a view | Returns the formatter a view supplies for its own content, as `mapView.viewPrintFormatter()` | [@tech-airprint p.1038] |
| `showsNumberOfCopies` | property | The SwiftUI sample sets it to `false` | [@tech-airprint p.1041] |
| `printContent(_:)` | optional responder method | Called by the print command (`UIApplicationSupportsPrintCommand`) on the first responder that implements it | [@tech-airprint p.1039] |

## Example

A photo as a printing item, with the metadata set first [@tech-airprint p.1033; @tech-airprint p.1035] ([full listing](../raw/chapters/tech-airprint.md#p1033)):

```swift
// Adapted from [@tech-airprint pp.1033-1035]
let printerController = UIPrintInteractionController.shared
let info = UIPrintInfo.printInfo()
info.outputType = .photo
info.jobName = "Best-in-Class Photo Example"
info.orientation = .portrait
printerController.printInfo = info
printerController.printingItem = imageView.image

printerController.present(animated: true) {controller, completed, error in
    // Handle errors or success
}
```

The next form is a formatter for an attributed string [@tech-airprint p.1037] ([full listing](../raw/chapters/tech-airprint.md#p1037)):

```swift
// Adapted from [@tech-airprint p.1037]
private func printList() {
    let printerController = UIPrintInteractionController.shared
    // …
    let textRenderer = UISimpleTextPrintFormatter(attributedText: generateListText())
    printerController.printFormatter = textRenderer
    printerController.printInfo = info

    // Present the picker, more on that below in "Tips"
}
```

A map view supplies its own formatter, so the code is otherwise the same [@tech-airprint p.1038]:

```swift
printerController.printFormatter = mapView.viewPrintFormatter()
```

## Gotchas

- Printing items and a formatter or renderer exclude each other: assigning `printingItem` or `printingItems` sets `printPageRenderer` and `printFormatter` to nil. [@tech-airprint p.1034]
- The text-list sample sets `outputType` to `.photo`, while the SwiftUI sample sets `.general` for the same list. The book gives no reason. [@tech-airprint p.1037; @tech-airprint p.1041]
- The Custom Rendering tip says `printItem` and `UIGraphicsPDFRendererFormat`; the property is `printingItem` and its sample uses `UIGraphicsPDFRenderer`. The PDF sample is on [AirPrint](airprint.md). [@tech-airprint p.1038]
- The SwiftUI sample calls `generateShoppingList()` and wraps the result in `NSAttributedString(...)`, while the UIKit sample's helper is `generateListText()` and returns an attributed string already. The body of `generateShoppingList()` is not printed. [@tech-airprint p.1036; @tech-airprint p.1041]
- **Not in the book:** the class names of the view and markup text formatters. The chapter lists them as "view formatter" and "markup text formatter" only. [@tech-airprint pp.1036-1037]
- **Not in the book:** the property name for duplex mode. [@tech-airprint p.1035]
- **Not in the book:** the full `AirPrintFig3ViewController` listing. The page prints the comment line on p.1037 and the one formatter line on p.1038, so how `mapView` is set up is not shown. [@tech-airprint pp.1037-1038]

## Since the book

- **Apple docs:** `UIPrintInfo.printerID` is settable: the person's choice in the print UI sets it, and the app may provide a printer ID as a hint, such as the last printer used. `UIPrinterPickerController` shows the standard printer picker. The page calls the identifier read-only. ([Apple: printerID](https://developer.apple.com/documentation/uikit/uiprintinfo/printerid), [Apple: UIPrinterPickerController](https://developer.apple.com/documentation/uikit/uiprinterpickercontroller), checked 2026-12-01)
- **Book gap:** The duplex option is `UIPrintInfo.duplex`, a `UIPrintInfo.Duplex` value. On a duplex-capable printer the default is single-sided for photos and double-sided along the long edge for other documents. ([Apple: duplex](https://developer.apple.com/documentation/uikit/uiprintinfo/duplex-swift.property), checked 2026-12-01)
- **Book gap:** The view formatter is `UIViewPrintFormatter` (what `viewPrintFormatter()` returns) and the markup text formatter is `UIMarkupTextPrintFormatter`, which lays out HTML text. ([Apple: UIViewPrintFormatter](https://developer.apple.com/documentation/uikit/uiviewprintformatter), [Apple: UIMarkupTextPrintFormatter](https://developer.apple.com/documentation/uikit/uimarkuptextprintformatter), checked 2026-12-01)

## Related

- [AirPrint](airprint.md): when to print, the iPhone and iPad presentation split, the print command and the SwiftUI button
