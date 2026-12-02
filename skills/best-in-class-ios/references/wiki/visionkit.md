---
type: topic
title: VisionKit
summary: "VisionKit wraps ready-made camera and image interfaces around common Vision tasks. Reach for it before Vision when you need scanning, Live Text or document capture."
aliases: [NSCameraUsageDescription, scanner controls, VisionKit versus Vision, camera permission]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-visionkit pp.1356-1359, tech-visionkit pp.1362-1363, tech-visionkit p.1370, tech-visionkit pp.1376-1378]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# VisionKit

VisionKit lets an app read photos and video much as a person does: take the name, email address and phone number off a business card, pick out URLs, find a face in a photo [@tech-visionkit p.1356]. It is not the same framework as Vision. Vision is the powerful one you can go deep and wide with; VisionKit gives you higher-level, ready-made interfaces that do the common Vision tasks faster [@tech-visionkit p.1357].

## Rules

- If a ready-made interface covers the task (scanning, Live Text, document capture) → use VisionKit, which does these common tasks faster. For advanced use cases → consider looking into Vision. [@tech-visionkit p.1357; @tech-visionkit p.1378]
- Choose the control by what the user points it at [@tech-visionkit p.1358; @tech-visionkit p.1362; @tech-visionkit p.1370]:

| Option | Use when | Cost |
|---|---|---|
| Data scanner, `DataScannerViewController` | You want text or barcodes from a live camera feed without managing capture sessions | You decide data types and accuracy up front, in its initializer |
| Image analysis interaction, `ImageAnalysisInteraction` | You show an image and want Live Text, Visual Lookup or its detected content on top of it | See [Live Text with ImageAnalysisInteraction](imageanalysisinteraction.md) |
| Document scanner, `VNDocumentCameraViewController` | You scan paper documents and need no live capture: it is faster, simpler and ready-made, and it evens out lighting, fixes perspective and lets users crop | Using its result takes more work: you process the scan with Vision |

- Add `NSCameraUsageDescription` to Info.plist before you use the camera. Give a short, specific reason; for scanning, something as direct as "We'll scan documents locally on your device". [@tech-visionkit pp.1358-1359]
- In a SwiftUI app → bridge the UIKit controllers. None of the controls in the chapter has a SwiftUI version. [@tech-visionkit p.1362]
- Ask for the narrowest data you need, such as one kind of text in one language. Recognition gets faster, and Apple picks a machine learning model suited to it. [@tech-visionkit p.1359; @tech-visionkit p.1377]
- Default the recognition language to the device's locale instead of a broad set of languages. [@tech-visionkit p.1377]
- Start with the most accurate settings, and test on a real device every time instead of assuming they are too slow. [@tech-visionkit pp.1376-1377]
- Results arrive on a background thread → go back to the main queue before you touch the interface. Missing it rarely crashes, but it can stall the app for seconds or hang it for good. [@tech-visionkit p.1377]
- Add VisionKit features where they fit naturally, such as Live Text so people can copy text out of images. [@tech-visionkit p.1378]

## How it works

- The same technology runs system features: selecting text in a photo, lifting the main subject out of an image, identifying plants. [@tech-visionkit p.1357]
- The data scanner finds two kinds of data, text and barcodes, each with narrower kinds inside it, such as only phone numbers or only QR codes. [@tech-visionkit p.1359]
- The document scanner is the controller that Files, Messages, Notes and Mail use. It hands you its result as a scan object through a delegate, and you dismiss it yourself. [@tech-visionkit p.1370]
- Nearly all of these APIs process on a background thread, because the work is expensive. [@tech-visionkit p.1377]

## Implementation

The cited pages show no SwiftUI code; the controls are UIKit only [@tech-visionkit p.1362].

### UIKit

The camera key as the sample project sets it [@tech-visionkit p.1359]. Write your own, specific reason instead of the sample's:

```xml
<key>NSCameraUsageDescription</key>
<string>For our code samples.</string>
```

The checks to make before presenting each control are on its page.

## Pitfalls

- Vision and VisionKit are two frameworks with similar names. They meet in practice: the document scanner's pages go through Vision to yield their text. [@tech-visionkit p.1357; @tech-visionkit p.1370]
- The accuracy tip pins the quality levels `.balanced`, `.fast` and `.accurate` on the document scanner, but `qualityLevel` is an argument of the data scanner's initializer, and the book describes the document scanner as having fewer options. [@tech-visionkit p.1363; @tech-visionkit p.1370; @tech-visionkit p.1376]
- **Not in the book:** the chapter tells SwiftUI apps to bridge the controllers but prints no bridging code. [@tech-visionkit p.1362]

## How to test

- Run from Xcode: its main thread checker reports interface updates made off the main queue. [@tech-visionkit p.1377]

## Since the book

- **Book gap:** VisionKit's documentation still lists no SwiftUI view for the data scanner, the image analysis interaction or the document camera on iOS (its one SwiftUI view, `CameraRegionView`, is visionOS-only). Wrap the controllers with `UIViewControllerRepresentable` and an image view with `UIViewRepresentable`. ([Apple: VisionKit](https://developer.apple.com/documentation/visionkit), [Apple: UIViewControllerRepresentable](https://developer.apple.com/documentation/swiftui/uiviewcontrollerrepresentable), [Apple: UIViewRepresentable](https://developer.apple.com/documentation/swiftui/uiviewrepresentable), checked 2026-12-01)

## Related

- [DataScannerViewController](datascannerviewcontroller.md): text and barcodes from the live camera, with data types, quality, availability checks and the delegate
- [Live Text with ImageAnalysisInteraction](imageanalysisinteraction.md): Live Text, subject lifting and Visual Lookup on an image view
- [Document scanning and text recognition](vndocumentcameraviewcontroller.md): the document camera and the Vision text request for its pages
- [Apple's machine learning frameworks](machine-learning-frameworks.md): Vision and the other frameworks under VisionKit
- [Vision requests and bounding boxes](vnimagerequesthandler.md): the Vision route for custom work
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the bridge a SwiftUI app needs
