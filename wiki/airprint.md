---
type: topic
title: AirPrint
summary: "Hand a ready-to-print item or a formatter to the print controller and describe the job. Present it differently on iPhone and iPad, and add the print command."
aliases: [printing, print dialog, UIApplicationSupportsPrintCommand, printContent, "Cmd+P", UIPrintPageRenderer, UIGraphicsPDFRenderer, print from SwiftUI]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-airprint pp.1031-1036, tech-airprint pp.1038-1042]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# AirPrint

AirPrint is Apple's printing technology. It is built into most printers, and its APIs let people pick a printer while the app decides what gets printed [@tech-airprint pp.1031-1032]. The API is UIKit only; SwiftUI apps call the same classes [@tech-airprint pp.1032-1033].

## Rules

- If the app prints anything → use AirPrint. The book calls it *the* way to print from an iOS app. [@tech-airprint p.1032]
- Configure `UIPrintInteractionController.shared` with the content, then present it; handle errors or success in the completion handler. [@tech-airprint p.1033]
- Use either printing items or a formatter or renderer, never both: assigning items sets the controller's formatter and page renderer to nil. [@tech-airprint p.1034]
- Create a print info object only when you change the job name, orientation, duplex or output type; otherwise UIKit's defaults are fine. [@tech-airprint pp.1035-1036]
- Don't try to choose the printer: its identifier is read-only and the person picks it in the print UI. [@tech-airprint p.1035]
- On iPad → present with `present(from:in:animated:)`; `present(animated:)` slides up from the bottom on iPhone but does not work on iPad. The book uses the iPad variant on both. [@tech-airprint pp.1039-1040]
- Add `UIApplicationSupportsPrintCommand` with the value YES to Info.plist and implement `printContent(_:)`, so ⌘P works from iPad keyboards and the macOS menu bar. [@tech-airprint pp.1038-1039]
- In SwiftUI → call the UIKit controller from a button action. The controller is mostly independent of a presenting view controller, so you can reuse an existing formatter without much trouble. [@tech-airprint p.1040]

## How it works

`UIPrintInteractionController` runs the job from start to finish: you present it and the system guides the person through printing [@tech-airprint p.1033]. What you print decides the route [@tech-airprint pp.1033-1034; @tech-airprint p.1036; @tech-airprint p.1038]:

| Content | Route | Page |
|---|---|---|
| One image, URL or `Data` | assign it to `printingItem` | [@tech-airprint p.1033] |
| Several of those | assign an array to `printingItems` | [@tech-airprint p.1034] |
| Text or an attributed string | a simple text formatter on `printFormatter` | [@tech-airprint p.1036; @tech-airprint p.1041] |
| What a map view shows | the map view's `viewPrintFormatter()` | [@tech-airprint p.1038] |
| A complex PDF or your own drawing | draw it with `UIGraphicsPDFRenderer`, assign the data to `printingItem` | [@tech-airprint p.1038] |
| Full control of header, content and footer | subclass `UIPrintPageRenderer` | [@tech-airprint p.1038] |

When the print command fires, UIKit walks the responder chain and calls `printContent(_:)` on the first responder that implements it [@tech-airprint p.1039]. The controller's properties, the print info fields and the formatters are on [UIPrintInteractionController](uiprintinteractioncontroller.md).

## Implementation

### SwiftUI

A toolbar button calls a function that prints through the UIKit controller [@tech-airprint pp.1040-1041] ([full listing](../raw/chapters/tech-airprint.md#p1040)):

```swift
// Adapted from [@tech-airprint pp.1040-1041]
// …
.toolbar {
    ToolbarItem(placement: .navigationBarTrailing) {
        Button {
            printList()
        } label: {
            Image(systemName: "printer.fill")
        }
    }
}

private func printList() {
    let printController = UIPrintInteractionController.shared
    // …
    printController.present(animated: true, completionHandler: nil)
}
```

### UIKit

The book's presentation branches on the idiom [@tech-airprint pp.1039-1040] ([full listing](../raw/chapters/tech-airprint.md#p1039)):

```swift
// Adapted from [@tech-airprint pp.1039-1040]
if UIDevice.current.userInterfaceIdiom == .pad {
    printerController.present(from: .zero, in: view, animated: true) {controller, completed, error in
        if error != nil {
            Swift.debugPrint("Error while printing: \(String(describing: error))")
        }
    }
} else {
    printerController.present(animated: true) {controller, completed, error in
        // …
    }
}
```

A PDF you draw yourself goes in as a printing item [@tech-airprint p.1038]:

```swift
let renderer = UIGraphicsPDFRenderer()
printerController.printingItem = renderer.pdfData { ctx in
     // Drawing code
}
```

## Pitfalls

- The Custom Rendering tip names `printItem` and `UIGraphicsPDFRendererFormat`; the property is `printingItem`, and the code uses `UIGraphicsPDFRenderer`. [@tech-airprint p.1038]
- The book branches on `userInterfaceIdiom` while saying apps should usually avoid the iPhone-or-iPad question, and then uses the iPad variant on both anyway. See [Adapt with size classes, not device checks](size-classes.md). [@tech-airprint pp.1039-1040]
- **Not in the book:** what to pass as the rect for `present(from:in:animated:)`. The sample passes `.zero`, while the prose mentions popovers from bar button items. [@tech-airprint pp.1039-1040]
- **Not in the book:** the body of `generateShoppingList()`, which the SwiftUI sample prints. The UIKit chapter's list comes from `generateListText()`. [@tech-airprint p.1036; @tech-airprint pp.1040-1041]
- **Not in the book:** a `UIPrintPageRenderer` subclass. The class is named, with no sample. [@tech-airprint p.1038]

## Since the book

- **iOS 27.3 (beta):** Apple's documentation marks `ToolbarItemPlacement.navigationBarTrailing`, which the SwiftUI sample uses, deprecated; use `topBarTrailing`. ([Apple: navigationBarTrailing](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/navigationbartrailing), checked 2026-12-01)
- **Apple docs:** Apple documents `present(animated:completionHandler:)` for iPhone and says that calling it on iPad with animation makes the printing options animate from the window frame; the page says the method does not work on iPad. ([Apple: present(animated:completionHandler:)](https://developer.apple.com/documentation/uikit/uiprintinteractioncontroller/present(animated:completionhandler:)), checked 2026-12-01)
- **Book gap:** For a popover from a bar button item, `present(from:animated:completionHandler:)` takes the `UIBarButtonItem` itself; `present(from:in:animated:completionHandler:)` takes the rect in a view that the popover animates from. On iPhone both animate up from the bottom. ([Apple: present(from:animated:completionHandler:)](https://developer.apple.com/documentation/uikit/uiprintinteractioncontroller/present(from:animated:completionhandler:)), [Apple: present(from:in:animated:completionHandler:)](https://developer.apple.com/documentation/uikit/uiprintinteractioncontroller/present(from:in:animated:completionhandler:)), checked 2026-12-01)
- **Apple docs:** `UIPrintInfo.printerID` is settable: the person's choice in the print UI sets it, and the app may provide a printer ID as a hint, such as the last printer used. `UIPrinterPickerController` shows the standard printer picker. The page calls the identifier read-only. ([Apple: printerID](https://developer.apple.com/documentation/uikit/uiprintinfo/printerid), [Apple: UIPrinterPickerController](https://developer.apple.com/documentation/uikit/uiprinterpickercontroller), checked 2026-12-01)

## Related

- [UIPrintInteractionController](uiprintinteractioncontroller.md): printing items, print info, formatters and the full UIKit samples
- [Adapt with size classes, not device checks](size-classes.md): the general rule the presentation split breaks
- [Let people share and export content](share-content.md): printing next to the other ways out of the app
- [Data import and export](data-import-and-export.md): printing as one data I/O route
