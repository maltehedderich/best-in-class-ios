---
type: api
title: Document scanning and text recognition
summary: "The document camera returns page images only. Run a Vision text request on each page, off the main thread, and choose accuracy or speed."
aliases: [VNDocumentCameraViewController, VNDocumentCameraScan, VNRecognizeTextRequest, recognitionLevel, document scanner, OCR, scan documents]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-visionkit pp.1370-1376]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Document scanning and text recognition

`VNDocumentCameraViewController` is the ready-made scanner from Files, Messages, Notes and Mail. It needs no interface setup, evens out the lighting, fixes the perspective and lets users crop [@tech-visionkit p.1370]. It hands you a `VNDocumentCameraScan` of images and no text, so you process it with Vision [@tech-visionkit pp.1370-1371]. For bridging it into a SwiftUI app, see [UIViewControllerRepresentable](uiviewcontrollerrepresentable.md).

## When to use

- If you scan paper documents and need no live capture → use the document camera; it is faster and simpler than the data scanner. [@tech-visionkit p.1370]
- If you need the text → run a `VNRecognizeTextRequest` on each page image; the scan has no text of its own. [@tech-visionkit pp.1370-1371]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `VNDocumentCameraViewController.isSupported` | type property | Check before presenting | [@tech-visionkit p.1371] |
| `delegate` | property | Receives the result | [@tech-visionkit p.1371] |
| `documentCameraViewController(_:didFinishWith:)` | delegate method | Delivers a `VNDocumentCameraScan` | [@tech-visionkit p.1373] |
| `pageCount`, `imageOfPage(at:)` | properties of the scan | Number of pages and a page's image | [@tech-visionkit pp.1373-1374] |
| `VNRecognizeTextRequest(completionHandler:)` | initializer | The Vision request that reads the text | [@tech-visionkit p.1372] |
| `recognitionLevel` | property | `.accurate` in the sample | [@tech-visionkit pp.1372-1373] |
| `usesLanguageCorrection` | property | `true` in the sample, for better results | [@tech-visionkit pp.1372-1373] |
| `VNImageRequestHandler(cgImage:)` | initializer | Runs the request on a page image; see [Vision requests](vnimagerequesthandler.md) | [@tech-visionkit p.1374] |

## Example

Present the scanner when it is supported and assign the delegate [@tech-visionkit p.1371]; [full listing](../raw/chapters/tech-visionkit.md#p1371).

```swift
if VNDocumentCameraViewController.isSupported {
    let docScanner = VNDocumentCameraViewController()
    docScanner.delegate = self
    present(docScanner, animated: true)
} else {
    print("Scanning is not supported.")
}
```

Process the first page when the user finishes. You dismiss the controller yourself [@tech-visionkit pp.1370-1374]; [full listing](../raw/chapters/tech-visionkit.md#p1373).

```swift
// Adapted from [@tech-visionkit pp.1373-1374]
func documentCameraViewController(_ controller: VNDocumentCameraViewController,
                                  didFinishWith scan: VNDocumentCameraScan) {
    controller.dismiss(animated: true) {
        DispatchQueue.global(qos: .userInitiated).async {
            guard scan.pageCount > 0 else {
                print("There were no pages returned.")
                return
            }
            guard let cgImage = scan.imageOfPage(at: 0).cgImage else {
                print("Couldn't create Core Graphics image from result.")
                return
            }
            let request = VNImageRequestHandler(cgImage: cgImage)
            do {
                try request.perform([self.textRequest])
            } catch { print(error) }
        }
    }
}
```

The sample declares the text request as a property and builds it in `setupTextDectionRequest()`. Its closure collects the results into one string and returns to the main queue [@tech-visionkit pp.1371-1373]; [full listing](../raw/chapters/tech-visionkit.md#p1372).

```swift
// Adapted from [@tech-visionkit p.1372]
private var textRequest = VNRecognizeTextRequest()
textRequest = VNRecognizeTextRequest(completionHandler: { (request, error) in
    // … error check
    guard let results = request.results as? [VNRecognizedTextObservation], !results.isEmpty else {
        print("There were no results")
        return
    }
    var allResults = ""
    for scannedText in results {
        guard let foundText = scannedText.topCandidates(1).first else { continue }
        allResults += foundText + "\n"
    }
    DispatchQueue.main.async {
        self.textView.text = allResults
    }
})
textRequest.recognitionLevel = .accurate
textRequest.usesLanguageCorrection = true
```

## Gotchas

- You are responsible for dismissing the controller when finished. [@tech-visionkit p.1370]
- The sample appends `foundText` from `topCandidates(1).first` straight to a `String`, which as printed probably does not type-check. Kept as printed, not compiled. [@tech-visionkit p.1372]
- The document scanner knows nothing about the text request; they are independent. Accurate results suit it because no live video is involved; for live video use less accurate values. [@tech-visionkit p.1373]
- The sample's delegate dispatches off the main queue before Vision runs, and the request's closure returns to main for the text view. [@tech-visionkit pp.1373-1374]
- The sample uses only page 0 of a scan, which can hold several pages. [@tech-visionkit p.1374]
- On the author's pamphlet, with text at many positions and no natural reading order, Vision returned the text top to bottom and left to right; his first scan had only a few misreads. [@tech-visionkit pp.1375-1376]
- The accuracy tip names `.balanced`, `.fast` and `.accurate` for the "document scanner", but the sample sets `recognitionLevel` on the text request, and the document camera has no quality argument in the sample. See [VisionKit](visionkit.md). [@tech-visionkit pp.1371-1374; @tech-visionkit p.1376]
- **Not in the book:** the delegate's error callbacks are left to the sample project, and the pages say nothing on a camera usage key for the document scanner. [@tech-visionkit pp.1370-1374]

## Since the book

- **iOS 18:** Vision's Swift-only API reads text with `RecognizeTextRequest`, performed with Swift concurrency; `VNRecognizeTextRequest`, which the sample uses, stays in the original API and is not deprecated. ([Apple: Vision](https://developer.apple.com/documentation/vision), [Apple: RecognizeTextRequest](https://developer.apple.com/documentation/vision/recognizetextrequest), checked 2026-12-01)
- **iOS 26:** For scanned documents, `RecognizeDocumentsRequest` returns a `DocumentObservation` that groups the text by words, lines and paragraphs and holds tables, lists and barcodes, instead of a flat list of text observations. ([Apple: RecognizeDocumentsRequest](https://developer.apple.com/documentation/vision/recognizedocumentsrequest), [Apple: Vision updates](https://developer.apple.com/documentation/updates/vision), checked 2026-12-01)

## Related

- [VisionKit](visionkit.md): choosing between the three controls
- [Vision requests and bounding boxes](vnimagerequesthandler.md): the handler and the main-queue rule
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): wrapping the controller for SwiftUI
