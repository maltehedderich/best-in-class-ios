---
type: api
title: DataScannerViewController
summary: "Scans text and barcodes in the live camera feed. Check support and availability, pick data types and quality, and stop scanning before you dismiss."
aliases: [DataScannerViewController, RecognizedDataType, VNBarcodeSymbology, qualityLevel, recognizesMultipleItems, isHighFrameRateTrackingEnabled, stopScanning, DataScannerViewControllerDelegate, barcode scanner, QR scanner]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-visionkit pp.1358-1366, tech-visionkit pp.1376-1377]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# DataScannerViewController

A ready-made view controller that scans text and barcodes in a live video feed, so you do not manage audio and video sessions [@tech-visionkit p.1358]. You decide what data you want and how accurate it must be in the initializer, then respond through a delegate [@tech-visionkit p.1362]. It has no SwiftUI version; see [VisionKit](visionkit.md) and [UIViewControllerRepresentable](uiviewcontrollerrepresentable.md) for bridging [@tech-visionkit p.1362].

## When to use

- If you want text (phone numbers, URLs, addresses) or barcodes from the live camera → use the data scanner. [@tech-visionkit pp.1358-1359]
- If the content is on a still image you show → use [ImageAnalysisInteraction](imageanalysisinteraction.md). [@tech-visionkit p.1358]
- If you scan paper documents → use [the document scanner](vndocumentcameraviewcontroller.md). [@tech-visionkit p.1358]

## Setup

- Add `NSCameraUsageDescription` to the Info.plist, with a short, specific reason (see [VisionKit](visionkit.md)). [@tech-visionkit pp.1358-1359]
- Set a delegate, or you cannot act on results. [@tech-visionkit p.1364]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `recognizedDataTypes` | initializer argument | What to capture: `RecognizedDataType` text or barcodes | [@tech-visionkit p.1363] |
| `.text(languages:textContentType:)` | `RecognizedDataType` | Text in the given languages, narrowed to a content type | [@tech-visionkit p.1359] |
| `dateTimeDuration`, `emailAddress`, `flightNumber`, `fullStreetAddress`, `shipmentTrackingNumber`, `telephoneNumber`, `URL`, `currency` | text content types | The kinds of text data on offer | [@tech-visionkit pp.1359-1360] |
| `VNBarcodeSymbology` | type | One static per barcode type, such as `qr`, `ean13`, `pdf417`; `msiPlessey` needs iOS 17 | [@tech-visionkit pp.1360-1362] |
| `qualityLevel` | initializer argument | Affects the camera's resolution: fast, accurate or a mix; the sample uses `.balanced` | [@tech-visionkit p.1363] |
| `recognizesMultipleItems` | initializer argument | All results in view, or the one in the middle; the user can change it by tapping | [@tech-visionkit p.1363] |
| `isHighFrameRateTrackingEnabled` | initializer argument | Turn on to overlay your own adornments on the feed | [@tech-visionkit p.1364] |
| `isHighlightingEnabled` | initializer argument | The yellow, target-like highlight over matches; unless you give your own feedback for matches, the author thinks it a good call to leave it on | [@tech-visionkit p.1364] |
| `isSupported`, `isAvailable` | type properties | Hardware and system support, and camera permission | [@tech-visionkit pp.1364-1365] |
| `startScanning()`, `stopScanning()` | methods | Start after presenting; stop before dismissing | [@tech-visionkit pp.1363-1365] |
| `DataScannerViewControllerDelegate` | protocol | `didAdd`, `didTapOn` and `becameUnavailableWithError` callbacks | [@tech-visionkit pp.1365-1366] |

## Example

Present a scanner for URLs in English [@tech-visionkit pp.1362-1363]; [full listing](../raw/chapters/tech-visionkit.md#p1362).

```swift
// Adapted from [@tech-visionkit p.1363]
let scannerVC = DataScannerViewController(
    recognizedDataTypes: [.text(languages: ["en-US"], textContentType: .URL)],
    qualityLevel: .balanced,
    recognizesMultipleItems: false,
    isHighFrameRateTrackingEnabled: false,
    isHighlightingEnabled: true)
scannerVC.delegate = self
if scannerVC.isScanningAvailable {
    self.present(scannerVC, animated: true) {
        try? scannerVC.startScanning()
    }
} else {
    // Delegate callback will fire
}
```

`isScanningAvailable` and `dismiss()` are the book's own extension; checking support plus camera access, and stopping before dismissal, are two steps you always need [@tech-visionkit pp.1364-1365]; [full listing](../raw/chapters/tech-visionkit.md#p1364).

```swift
// Adapted from [@tech-visionkit pp.1364-1365]
extension DataScannerViewController {
    var isScanningAvailable: Bool {
        return DataScannerViewController.isSupported && DataScannerViewController.isAvailable
    }

    func dismiss() {
        stopScanning()
        dismiss(animated: true)
    }
}
```

Handle results in the delegate [@tech-visionkit pp.1365-1366]; [full listing](../raw/chapters/tech-visionkit.md#p1365).

```swift
// Adapted from [@tech-visionkit pp.1365-1366]
func dataScanner(_ dataScanner: DataScannerViewController,
                 didAdd addedItems: [RecognizedItem],
                 allItems: [RecognizedItem]) {
    // Items discovered
}
func dataScanner(_ dataScanner: DataScannerViewController, didTapOn item: RecognizedItem) {
    switch item {
    case .text(let scannedURL):
        print("Found :\(scannedURL)")
    default:
        print("No op")
    }
}
func dataScanner(_ dataScanner: DataScannerViewController,
                 becameUnavailableWithError error: DataScannerViewController.ScanningUnavailable) {
    print("Scanner is unavailable: \(error.localizedDescription)")
}
```

## Gotchas

- The sample's `else` branch for an unavailable scanner holds only the comment "Delegate callback will fire" and names no callback. The delegate on p.1366 has `becameUnavailableWithError`, probably the one meant. [@tech-visionkit pp.1363-1366]
- Be specific: narrow data and language mean better performance and a better-suited model. Default to the device's locale. [@tech-visionkit p.1359; @tech-visionkit p.1377]
- The accuracy tip says to vary the quality level of the "document scanner" between `.balanced`, `.fast` and `.accurate`, but `qualityLevel` is an argument of the data scanner's initializer; the book does not say which scanner it means. Either way, it says to test on a device every time. [@tech-visionkit p.1363; @tech-visionkit pp.1376-1377]
- `isHighFrameRateTrackingEnabled` is for custom overlays; leave it false otherwise. [@tech-visionkit p.1364]
- **Not in the book:** barcodes are listed as `VNBarcodeSymbology` values, but no call that passes them in `recognizedDataTypes` is printed. The `didAdd` handler body is a comment only. [@tech-visionkit pp.1360-1366]

## Since the book

- **Book gap:** Pass barcodes as `.barcode(symbologies:)` in `recognizedDataTypes`, for example with `VNBarcodeSymbology` values (the parameter defaults to an empty array). The initializer also takes `isPinchToZoomEnabled` and `isGuidanceEnabled`. ([Apple: barcode(symbologies:)](https://developer.apple.com/documentation/visionkit/datascannerviewcontroller/recognizeddatatype/barcode(symbologies:)), [Apple: DataScannerViewController](https://developer.apple.com/documentation/visionkit/datascannerviewcontroller), checked 2026-12-01)

## Related

- [VisionKit](visionkit.md): choosing between the data scanner, image analysis and the document scanner
- [Live Text with ImageAnalysisInteraction](imageanalysisinteraction.md): Live Text and Visual Lookup on a still image
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): wrapping the controller for SwiftUI
