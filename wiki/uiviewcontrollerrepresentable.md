---
type: api
title: Wrapping UIKit controllers and views for SwiftUI
summary: "Where SwiftUI has no native view, wrap the UIKit one in a representable and receive delegate callbacks through a coordinator."
aliases: [UIViewControllerRepresentable, UIViewRepresentable, makeCoordinator, Coordinator, wrap UIKit in SwiftUI]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-custom-content pp.122-123, ux-quick-look pp.681-683, ux-data-io pp.984-985, tech-cloudkit pp.1070-1071, tech-live-photos pp.1156-1158, tech-safari pp.1278-1280, tech-pencilkit pp.1243-1245]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Wrapping UIKit controllers and views for SwiftUI

A representable is how a SwiftUI app uses a UIKit view or controller that has no SwiftUI view of its own. The book does this for Quick Look, the share sheet, cloud sharing, `PHLivePhotoView`, Safari and PencilKit; each wrapper has its own page, and this page is the pattern they share [@ux-quick-look p.681; @ux-data-io p.984; @tech-cloudkit p.1070; @tech-live-photos p.1156; @tech-safari p.1278; @tech-pencilkit p.1245].

## When to use

- If a UIKit view controller has no SwiftUI view (cloud sharing, Safari, the activity controller, the PencilKit canvas) → wrap it in `UIViewControllerRepresentable`. [@tech-cloudkit p.1070; @tech-safari p.1278; @ux-data-io p.984; @tech-pencilkit p.1245]
- If it is a `UIView` (`PHLivePhotoView`, a custom image view) → wrap it in `UIViewRepresentable`. [@tech-live-photos pp.1156-1157; @a11y-custom-content p.122]
- If you need the delegate callbacks and SwiftUI exposes none → give the wrapper a coordinator and set it as the delegate. [@ux-quick-look p.681; @tech-live-photos p.1157]
- If SwiftUI already has a view for the job and you need nothing more → skip the wrapper: `ShareLink` brings up the share sheet without wrapped UIKit code. [@ux-data-io p.985] Quick Look's SwiftUI modifier is on [QLPreviewController and quickLookPreview](qlpreviewcontroller.md).
- If a SwiftUI view must be seen by a UIKit-only API → the book also describes the other direction, wrapping the view in a containing `UIView`, without a sample. [@a11y-custom-content p.123]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIViewControllerRepresentable` | protocol | Hosts a `UIViewController` as a SwiftUI view | [@ux-quick-look p.681; @tech-safari p.1279] |
| `UIViewRepresentable` | protocol | Hosts a `UIView` as a SwiftUI view | [@a11y-custom-content p.123; @tech-live-photos p.1157] |
| `UIViewControllerType`, `UIViewType` | typealias | The wrapped class; the book sets it in some wrappers and relies on inference in others | [@ux-quick-look p.681; @a11y-custom-content p.123] |
| `makeUIViewController(context:)` | method | Creates and returns the controller; set `delegate = context.coordinator` here | [@ux-quick-look p.681] |
| `updateUIViewController(_:context:)` | method | Empty in the Safari, PencilKit and cloud sharing wrappers; the Quick Look wrapper prints none | [@tech-safari p.1279; @tech-pencilkit p.1245; @tech-cloudkit p.1070; @ux-quick-look pp.681-682] |
| `makeUIView(context:)`, `updateUIView(_:context:)` | methods | The view versions; the update pushes the binding into the view | [@tech-live-photos p.1157] |
| `makeCoordinator()` | method | Returns the `Coordinator` that receives delegate calls | [@ux-quick-look p.681; @tech-live-photos p.1157] |
| `Coordinator` | nested class | An `NSObject` that adopts the delegate protocols; the Quick Look and Live Photos ones keep their parent wrapper, the cloud sharing one keeps none | [@ux-quick-look pp.681-682; @tech-live-photos p.1157; @tech-cloudkit p.1071] |

The wrappers the book prints, and where each is described:

| Wrapper | Wraps | Coordinator | Described on | Page |
|---|---|---|---|---|
| `WrappedCornerImageView` | `CornerRoundedImage`, a UIKit view | none | [Accessibility custom content](axcustomcontent.md) | [@a11y-custom-content p.123] |
| `WrappedPreviewView` | `QLPreviewController` | data source and delegate | [QLPreviewController and quickLookPreview](qlpreviewcontroller.md) | [@ux-quick-look pp.681-682] |
| `ShareSheetView` | `UIActivityViewController` | none | [The share sheet](share-sheet.md) | [@ux-data-io pp.984-985] |
| `CloudSharingView` | `UICloudSharingController` | `UICloudSharingControllerDelegate` | [CloudKit sharing](cloudkit-sharing.md) | [@tech-cloudkit pp.1070-1071] |
| `LivePhotoView` | `PHLivePhotoView` | `PHLivePhotoViewDelegate` | [PHLivePhotoView](phlivephotoview.md) | [@tech-live-photos pp.1156-1158] |
| `SafariBrowserView` | `SFSafariViewController` | not shown on these pages; see its page | [SFSafariViewController](sfsafariviewcontroller.md) | [@tech-safari p.1279] |
| `PencilKitCanvasView` | `PencilKitFig1ViewController`, which owns a `PKCanvasView` | none | [PKCanvasView](pkcanvasview.md) | [@tech-pencilkit p.1245] |

## Example

The Live Photos wrapper shows the pattern: `makeUIView` sets the coordinator as delegate, `updateUIView` copies the state into the view, and the coordinator keeps its parent and adopts the delegate protocol [@tech-live-photos pp.1157-1158]. The Quick Look coordinator keeps its parent too; the cloud sharing one is created with `Coordinator()` and keeps none [@ux-quick-look pp.681-682; @tech-cloudkit p.1071]. The wrapper's first half is on [PHLivePhotoView](phlivephotoview.md); this is the coordinator side. [full listing](../raw/chapters/tech-live-photos.md#p1157)

```swift
// Adapted from [@tech-live-photos pp.1157-1158]
func makeCoordinator() -> Coordinator {
    Coordinator(parent: self)
}

class Coordinator: NSObject, PHLivePhotoViewDelegate {
    let parent: LivePhotoView

    init(parent: LivePhotoView) {
        self.parent = parent
    }
    // …
    func livePhotoView(_ livePhotoView: PHLivePhotoView, willBeginPlaybackWith playbackStyle: PHLivePhotoViewPlaybackStyle) {
        print("Live Photo will begin")
    }

    func livePhotoView(_ livePhotoView: PHLivePhotoView, didEndPlaybackWith playbackStyle: PHLivePhotoViewPlaybackStyle) {
        print("Live Photo did end")
    }
}
```

For a controller wrapper whose coordinator is both data source and delegate, see the `WrappedPreviewView` on [QLPreviewController and quickLookPreview](qlpreviewcontroller.md) [@ux-quick-look pp.681-682]. For the minimal form with no coordinator, `SafariBrowserView` passes the URL in and returns `SFSafariViewController(url: url)` from `makeUIViewController` [@tech-safari p.1279]. The `ShareSheetView` wrapper and its `makeUIViewController` are printed on [The share sheet](share-sheet.md) [@ux-data-io p.985]; the `CloudSharingView` wrapper is on [CloudKit sharing](cloudkit-sharing.md) [@tech-cloudkit pp.1070-1071].

## Gotchas

- Present the wrapper like any other `View`: the Quick Look sample uses a sheet, the Safari sample a full-screen cover. [@ux-quick-look pp.682-683; @tech-safari p.1280] Why the Safari controller must not be pushed is on [In-app browsing with Safari](safari-view-controller.md).
- Use the controller wrapper for controllers; the one for PencilKit wraps a view controller class from the sample project, not `PKCanvasView` itself. [@tech-pencilkit p.1245]
- The `ShareSheetView` declares `excludedActivityTypes` as a constant with a default and no initializer parameter, so as printed it probably cannot exclude anything. Not compiled here. [@ux-data-io pp.984-985]
- The Quick Look coordinator comment prints `Cooridnator`. [@ux-quick-look p.681]
- **Not in the book:** a general explanation of when `updateUIViewController` runs, or of how the coordinator is created and kept. Each wrapper just implements the methods. [@ux-quick-look pp.681-682; @tech-live-photos p.1157]
- **Not in the book:** a sample of the containing `UIView` that p.123 describes, which wraps a SwiftUI view to reach the custom content API. [@a11y-custom-content p.123] A SwiftUI view hosted in UIKit with `UIHostingController` is printed for extensions: see [Share and action extensions](share-and-action-extensions.md).
- The cloud sharing wrapper's delegate callbacks sit in a coordinator; its accepted-share callback is handled in a scene delegate, not the wrapper. [@tech-cloudkit p.1071]

## Since the book

- **iOS 26:** A SwiftUI app can open a link in an in-app browser without wrapping `SFSafariViewController`: `onOpenURL(prefersInApp:)` sets an open-URL action that prefers the in-app browser, and the `openURL` action takes `prefersInApp` too (`callAsFunction(_:prefersInApp:)`). ([Apple: onOpenURL(prefersInApp:)](https://developer.apple.com/documentation/swiftui/view/onopenurl(prefersinapp:)), [Apple: callAsFunction(_:prefersInApp:)](https://developer.apple.com/documentation/swiftui/openurlaction/callasfunction(_:prefersinapp:)), checked 2026-12-01)
- **Book gap:** The other direction, a SwiftUI view inside UIKit, is `UIHostingController` (iOS 13), whose view is a `UIView`; `UIHostingConfiguration` (iOS 16) puts SwiftUI content in a collection or table view cell. ([Apple: UIHostingController](https://developer.apple.com/documentation/swiftui/uihostingcontroller), [Apple: UIHostingConfiguration](https://developer.apple.com/documentation/swiftui/uihostingconfiguration), checked 2026-12-01)

## Related

- [QLPreviewController and quickLookPreview](qlpreviewcontroller.md): a wrapper with a combined data source and delegate coordinator
- [The share sheet](share-sheet.md): `ShareSheetView` and the native `ShareLink`
- [Sharing CloudKit data](cloudkit-sharing.md): `CloudSharingView`
- [Loading and showing Live Photos](phlivephotoview.md): `LivePhotoView`, a `UIViewRepresentable`
- [SFSafariViewController](sfsafariviewcontroller.md): the minimal wrapper and its coordinator
- [In-app browsing with Safari](safari-view-controller.md): presenting the Safari controller modally, never pushed
- [Share and action extensions](share-and-action-extensions.md): the other direction, a SwiftUI view in a `UIHostingController`
- [PKCanvasView and PKToolPicker](pkcanvasview.md): wrapping the PencilKit canvas
- [AXCustomContent and accessibilityCustomContent](axcustomcontent.md): a representable used to reach a UIKit-only API
- [DataScannerViewController](datascannerviewcontroller.md): scanning text and barcodes in the live camera feed
- [Live Photos](live-photos.md): showing and playing Live Photos
- [VisionKit](visionkit.md): VisionKit's ready-made camera and image interfaces
- [Document scanning and text recognition](vndocumentcameraviewcontroller.md): scanning documents and recognizing their text
