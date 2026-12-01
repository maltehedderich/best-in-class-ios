---
type: api
title: Vision requests and bounding boxes
summary: "Create a handler, perform the requests, check for errors and hop to the main queue. Convert normalized bounding boxes, which start at the lower left, to view coordinates."
aliases: [VNImageRequestHandler, VNDetectFaceRectanglesRequest, boundingBox, VNImageRectForNormalizedRect, face detection, normalized bounding box]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-machine-learning pp.1172-1176, tech-visionkit pp.1357-1358, tech-visionkit pp.1376-1378]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Vision requests and bounding boxes

Most Vision work has the same setup: create a `VNImageRequestHandler`, load it with requests, perform them, look for errors, then dispatch back to the main queue for interface work [@tech-machine-learning p.1173]. The sample detects a face in an image and draws a red rectangle around it [@tech-machine-learning p.1173]. For the ready-made scanners built on top of Vision, see [VisionKit](visionkit.md).

## When to use

- If you need a Vision capability that no VisionKit control covers (faces, contours, poses and so on) → create a handler and requests yourself. [@tech-machine-learning p.1173; @tech-visionkit p.1378]
- If you only need text or barcodes from a live camera, Live Text on an image, or a scanned document → [VisionKit](visionkit.md)'s ready-made interfaces do these common tasks faster. [@tech-visionkit pp.1357-1358]
- If a request returns a `boundingBox` → convert it to view coordinates before you draw. [@tech-machine-learning p.1175]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `VNImageRequestHandler(cgImage:)` | initializer | The handler that runs requests against one image | [@tech-machine-learning p.1173] |
| `perform(_:)` | method, throws | Runs an array of requests | [@tech-machine-learning p.1174] |
| `VNDetectFaceRectanglesRequest` | class | A request with a completion closure that gets `req` and `error` | [@tech-machine-learning p.1173] |
| `VNFaceObservation` | class | An element of `req.results`; its `boundingBox` locates the face | [@tech-machine-learning p.1173] |
| `boundingBox` | property, `CGRect` | The detected object's box, normalized to the processed image, origin at the lower left. Most requests with one inherit from `VNDetectedObjectObservation` | [@tech-machine-learning p.1175] |
| `VNImageRectForNormalizedRect(_:_:_:)` | function | Converts a normalized box with the target width and height as `Int` values | [@tech-machine-learning pp.1173-1176] |

## Example

Detect a face in an image view's image and mark it [@tech-machine-learning pp.1173-1174]; [full listing](../raw/chapters/tech-machine-learning.md#p1173). The rectangle is converted before the hop to the main queue, and the view's bounds are read before the request, outside the closure.

The cited pages show no SwiftUI code for Vision requests.

### UIKit

```swift
// Adapted from [@tech-machine-learning pp.1173-1174]
guard let img = imageView.image, let liftAssetCGImage = img.cgImage else { return }
let imageRequestHandler = VNImageRequestHandler(cgImage: liftAssetCGImage)
let imageViewRect = imageView.bounds
let faceDetectRequest = VNDetectFaceRectanglesRequest { req, error in
    guard error == nil, let result = req.results?.first as? VNFaceObservation else {
        print(error!.localizedDescription)
        return
    }
    let faceRect = VNImageRectForNormalizedRect(result.boundingBox, Int(imageViewRect.size.width), Int(imageViewRect.size.height))
    DispatchQueue.main.async {
        let faceMark = UIView(frame: faceRect)
        // …
        self.imageView.addSubview(faceMark)
    }
}
do {
    try imageRequestHandler.perform([faceDetectRequest])
} catch { print(error.localizedDescription) }
```

## Gotchas

- Vision's requests do not run on the main queue, because they can be expensive. Hop to main for any interface work, and read interface properties such as `bounds` into a variable before the request. Otherwise the main thread checker reports it. [@tech-machine-learning p.1174]
- Results arrive on a background thread; go back to the main queue, as [VisionKit](visionkit.md) explains. [@tech-visionkit p.1377]
- Pass the image view's size to `VNImageRectForNormalizedRect`, not the image's pixel size; the two rarely match unless you downsample the image yourself. The book calls "the image size" misleading here. [@tech-machine-learning p.1176]
- The normalized box uses ratios (half the width is 0.5) and the origin is the lower left, unlike the top-left origin of UIKit and SwiftUI. Use the built-in function and do not write your own conversion. [@tech-machine-learning p.1175]
- Request options trade accuracy for speed. Experiment, start from the most accurate setting and test on a device each time. [@tech-visionkit pp.1376-1377]
- The sample's guard prints `error!` when `error == nil` but the results hold no face (the guard's other condition fails), which would force-unwrap `nil`. Not compiled here; kept as printed. [@tech-machine-learning p.1173]
- The sample takes only `req.results?.first`, so it marks one face. [@tech-machine-learning p.1173]
- **Not in the book:** the face sample sets no image orientation, and the chapter prints no code for the other Vision requests listed on pp.1169-1171. See [Apple's machine learning frameworks](machine-learning-frameworks.md). The VisionKit chapter prints one more, a text recognition request; see [Document scanning and text recognition](vndocumentcameraviewcontroller.md). [@tech-machine-learning pp.1173-1176]

## Since the book

- **iOS 18:** Vision's Swift-only API does the same work with `ImageRequestHandler` and `DetectFaceRectanglesRequest` on Swift concurrency, and converts a box with `NormalizedRect`'s `toImageCoordinates(_:origin:)`, whose origin defaults to the lower left. Apple files the sample's `VNImageRequestHandler`, `VNDetectFaceRectanglesRequest` and `VNImageRectForNormalizedRect` under the original API, which is not deprecated. ([Apple: Vision](https://developer.apple.com/documentation/vision), [Apple: ImageRequestHandler](https://developer.apple.com/documentation/vision/imagerequesthandler), [Apple: toImageCoordinates](https://developer.apple.com/documentation/vision/normalizedrect/toimagecoordinates(_:origin:)), checked 2026-12-01)
- **Book gap:** For an image with a known orientation, create the handler with `init(cgImage:orientation:options:)` and pass its `CGImagePropertyOrientation`. ([Apple: init(cgImage:orientation:options:)](https://developer.apple.com/documentation/vision/vnimagerequesthandler/init(cgimage:orientation:options:)-63ojm), checked 2026-12-01)

## Related

- [Apple's machine learning frameworks](machine-learning-frameworks.md): which framework fits which job
- [VisionKit](visionkit.md): ready-made interfaces for the common Vision tasks
- [Document scanning and text recognition](vndocumentcameraviewcontroller.md): a Vision text request run on scanned pages
