---
type: api
title: Live Text with ImageAnalysisInteraction
summary: "Add an image analysis interaction to an image view, analyze the image and assign the result to get Live Text, subject lifting and Visual Lookup."
aliases: [ImageAnalysisInteraction, ImageAnalyzer, preferredInteractionTypes, ImageAnalysisInteractionDelegate, Live Text, subject lifting, Visual Lookup]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-visionkit pp.1366-1370]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Live Text with ImageAnalysisInteraction

`ImageAnalysisInteraction` is an interaction you add to an existing image view; once the analysis is assigned, VisionKit presents the visual chrome on top of the image [@tech-visionkit p.1367]. It works like other `UIInteraction` types: create it, assign a delegate, attach it to a view [@tech-visionkit p.1366]. You pair it with an `ImageAnalyzer.Configuration` and an `ImageAnalyzer` [@tech-visionkit pp.1366-1367].

## When to use

- If you show an image and want users to select or copy its text → add Live Text with the interaction. [@tech-visionkit p.1367]
- The same interaction offers subject lifting, Visual Lookup and machine-readable codes such as barcodes. [@tech-visionkit p.1367]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `ImageAnalysisInteraction(_:)` | initializer | The interaction; the sample passes `self` | [@tech-visionkit p.1368] |
| `preferredInteractionTypes` | property | What to offer; defaults to an empty array, and nothing happens until you set it. The sample uses `.textSelection` and later `.automatic` | [@tech-visionkit pp.1367-1368] |
| `ImageAnalyzer.Configuration(_:)` | initializer | What data to look for, such as `[.text]` | [@tech-visionkit pp.1367-1368] |
| `ImageAnalyzer()` | initializer | Performs the analysis | [@tech-visionkit p.1368] |
| `analyze(_:configuration:)` | async throwing method | Returns the analysis | [@tech-visionkit p.1368] |
| `analysis` | property of the interaction | Assign the result back; VisionKit then draws the chrome | [@tech-visionkit pp.1367-1368] |
| `ImageAnalysisInteractionDelegate` | protocol | Callbacks such as `liveTextButtonDidChangeToVisible` | [@tech-visionkit pp.1369-1370] |

## Example

End to end, the order is: create the interaction and set its preferred types, add it to the image view, create a configuration, analyze with an `ImageAnalyzer`, assign the analysis back [@tech-visionkit p.1367]. The sample runs it from `viewDidAppear`; [full listing](../raw/chapters/tech-visionkit.md#p1368).

```swift
// Adapted from [@tech-visionkit p.1368]
private func scanImage() async {
    guard let img = imageView.image else {
        print("Image isn't present within image view.")
        return
    }
    let liveTextInteraction = ImageAnalysisInteraction(self)
    liveTextInteraction.preferredInteractionTypes = [.textSelection]
    imageView.addInteraction(liveTextInteraction)
    let configuration = ImageAnalyzer.Configuration([.text])
    let analyzer = ImageAnalyzer()
    do {
        let analysis = try await analyzer.analyze(img, configuration: configuration)
        liveTextInteraction.analysis = analysis
        liveTextInteraction.preferredInteractionTypes = .automatic
        print("Text detected.")
    } catch {
        print(error.localizedDescription)
    }
}
```

When the analysis finishes, a Live Text button appears to show that data was found [@tech-visionkit p.1369]. Respond to the button through the delegate [@tech-visionkit pp.1369-1370]; [full listing](../raw/chapters/tech-visionkit.md#p1369).

```swift
extension VisionKitFig2ViewController: ImageAnalysisInteractionDelegate {
    func interaction(_ interaction: ImageAnalysisInteraction,
                     liveTextButtonDidChangeToVisible visible: Bool) {
        print("Live text button visibility change.")
    }
}
```

## Gotchas

- Without `preferredInteractionTypes`, nothing happens. [@tech-visionkit p.1367]
- The configuration needs the data you want analyzed, just as the interaction needs its preferred types; set both. [@tech-visionkit p.1367]
- `analyze(_:configuration:)` is `async`. The sample calls `scanImage()` inside a `Task` from `viewDidAppear`, and the analysis runs concurrently while the image displays. [@tech-visionkit pp.1368-1369]
- The book says to assign a delegate, but the sample only passes `self` to the initializer. Whether that is the delegate is not stated. [@tech-visionkit pp.1366-1368]
- **Not in the book:** only `.text`, `.textSelection` and `.automatic` are printed. The values for subject lifting, Visual Lookup and codes, in the configuration and in the interaction types, are not. [@tech-visionkit pp.1367-1368]
- **Not in the book:** the image view setup is left to the sample project, and these pages show no SwiftUI form of the interaction. [@tech-visionkit pp.1366-1368]

## Since the book

- **Book gap:** The interaction types are `textSelection`, `dataDetectors`, `imageSubject` (subject lifting), `visualLookUp`, `automatic` and `automaticTextOnly`; the analyzer's types are `text`, `machineReadableCode` and `visualLookUp`. The initializer `init(_:)` takes the delegate. ([Apple: ImageAnalysisInteraction](https://developer.apple.com/documentation/visionkit/imageanalysisinteraction), [Apple: ImageAnalysisInteraction.InteractionTypes](https://developer.apple.com/documentation/visionkit/imageanalysisinteraction/interactiontypes), [Apple: init(_:)](https://developer.apple.com/documentation/visionkit/imageanalysisinteraction/init(_:)), [Apple: ImageAnalyzer.AnalysisTypes](https://developer.apple.com/documentation/visionkit/imageanalyzer/analysistypes), checked 2026-12-01)

## Related

- [VisionKit](visionkit.md): which control fits which job, and the main-thread rule
- [DataScannerViewController](datascannerviewcontroller.md): scanning in the live camera feed
