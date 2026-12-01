---
type: api
title: Loading and showing Live Photos
summary: "Filter the system picker to Live Photos, load the result through its item provider and show it in PHLivePhotoView, wrapped in a representable for SwiftUI."
aliases: [PHLivePhotoView, PhotosPicker, PHPickerViewController, PHImageManager, load a Live Photo, photo picker]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-live-photos pp.1152-1158, tech-live-photos pp.1160-1161]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Loading and showing Live Photos

Two steps: get a `PHLivePhoto` from the user's library, then assign it to a `PHLivePhotoView`, the only class that displays one [@tech-live-photos p.1155]. The view works much like `UIImageView`: assign its `livePhoto` property and you are done [@tech-live-photos p.1155]. When to show Live Photos, the badge and the playback hint are on [Live Photos](live-photos.md).

## When to use

- If you only need to load a Live Photo → filter the system picker to Live Photos. It runs out of process, so you need no library access. [@tech-live-photos p.1152]
- If the screen is SwiftUI → use `PhotosPicker`, then `loadTransferable(type:)`; this is the route the book recommends. [@tech-live-photos pp.1152-1154]
- If the screen is UIKit → use `PHPickerViewController`, then the result's item provider. [@tech-live-photos pp.1152-1153]
- If you already hold a `PHAsset` that is a Live Photo → fetch it with `PHImageManager`. [@tech-live-photos p.1154]
- If you don't want the new picker, for whatever reason → use `UIImagePickerController` with `kUTTypeImage` and `kUTTypeLivePhoto` in `mediaTypes`; the `editingInfo` dictionary then holds a `PHLivePhoto` under the `livePhoto` key. [@tech-live-photos p.1154]
- If SwiftUI needs to display one → wrap `PHLivePhotoView` yourself; SwiftUI has no equivalent. [@tech-live-photos p.1156]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `PhotosPicker(…matching: .livePhotos…)` | SwiftUI view | Picker limited to Live Photos; also takes `selection`, `maxSelectionCount`, `selectionBehavior`, `preferredItemEncoding` | [@tech-live-photos p.1152] |
| `PhotosPickerItem` | type | What SwiftUI gives you for a selection | [@tech-live-photos p.1153] |
| `loadTransferable(type: PHLivePhoto.self)` | method | Loads the Live Photo; the result is `.success` or `.failure` | [@tech-live-photos p.1154] |
| `PHPickerConfiguration` | type | `filter = .livePhotos`, `selectionLimit = 1` | [@tech-live-photos p.1153] |
| `PHPickerViewController` | UIKit controller | The picker; set its `delegate`, then present it | [@tech-live-photos p.1153] |
| `PHPickerResult` | type | The UIKit selection; its `itemProvider` loads the photo | [@tech-live-photos p.1153] |
| `itemProvider.canLoadObject(ofClass:)`, `loadObject(ofClass:)` | methods | Check for and load a `PHLivePhoto` | [@tech-live-photos p.1153] |
| `PHLivePhotoRequestOptions` | type | Options for `PHImageManager`: `isNetworkAccessAllowed`, `deliveryMode`, `progressHandler` | [@tech-live-photos p.1154] |
| `PHImageManager.default().requestLivePhoto(for:targetSize:contentMode:options:)` | method | Fetches the Live Photo of a `PHAsset` | [@tech-live-photos p.1155] |
| `PHLivePhotoView.livePhoto` | property | The photo to show | [@tech-live-photos p.1155] |
| `PHLivePhotoViewDelegate` | protocol | Reports `canBeginPlaybackWith`, `willBeginPlaybackWith` and `didEndPlaybackWith` | [@tech-live-photos p.1157] |
| `playbackGestureRecognizer` | property | The press gesture that starts playback; you can move it to another view | [@tech-live-photos p.1160] |

## Example

SwiftUI: the picker limited to Live Photos, and the load of the selected item [@tech-live-photos pp.1152-1154]; [full listing](../raw/chapters/tech-live-photos.md#p1152).

```swift
// Adapted from [@tech-live-photos pp.1152-1154]
PhotosPicker("Choose Live Photo",
             selection: $livePhoto,
             maxSelectionCount: 1,
             selectionBehavior: .ordered,
             matching: .livePhotos,
             preferredItemEncoding: .automatic)

selection.loadTransferable(type: PHLivePhoto.self) { result in
    switch result {
    case .success(let fetchedLivePhoto):
        print("Photo retrieved: \(fetchedLivePhoto.debugDescription)")
    case .failure(_):
        print("Error occurred.")
    }
}
```

The SwiftUI wrapper that shows the loaded photo [@tech-live-photos pp.1157-1158]; [full listing](../raw/chapters/tech-live-photos.md#p1157). The delegate method keeps the book's missing return type; see Gotchas.

```swift
// Adapted from [@tech-live-photos pp.1157-1158]
struct LivePhotoView: UIViewRepresentable {
    @Binding var livePhoto: PHLivePhoto?

    func makeUIView(context: Context) -> PHLivePhotoView {
        let phView = PHLivePhotoView()
        phView.delegate = context.coordinator
        return phView
    }
    func updateUIView(_ uiView: PHLivePhotoView, context: Context) {
        uiView.livePhoto = livePhoto
    }
    // …
    // In Coordinator: NSObject, PHLivePhotoViewDelegate
    func livePhotoView(_ livePhotoView: PHLivePhotoView, canBeginPlaybackWith playbackStyle: PHLivePhotoViewPlaybackStyle) -> {
        print("Live Photo can begin")
        return true
    }
}
```

UIKit: present the picker, then load the photo from the first result and assign it [@tech-live-photos pp.1155-1156]; [full listing](../raw/chapters/tech-live-photos.md#p1155).

```swift
// Adapted from [@tech-live-photos pp.1155-1156]
var config = PHPickerConfiguration()
config.filter = .livePhotos
config.selectionLimit = 1
// …
func picker(_ picker: PHPickerViewController, didFinishPicking results: [PHPickerResult]) {
    guard let firstResult = results.first,
              firstResult.itemProvider.canLoadObject(ofClass: PHLivePhoto.self) else {
        // …
        return
    }
    firstResult.itemProvider.loadObject(ofClass: PHLivePhoto.self) { result, error in
        DispatchQueue.main.async {
            self.photosView.livePhoto = result as? PHLivePhoto
            picker.dismiss(animated: true)
        }
    }
}
```

From a `PHAsset`, no picker involved [@tech-live-photos pp.1154-1155]:

```swift
// Adapted from [@tech-live-photos pp.1154-1155]
let fetchOps = PHLivePhotoRequestOptions()
fetchOps.isNetworkAccessAllowed = true
// …
let asset = PHAsset()

PHImageManager.default().requestLivePhoto(for: asset,
               targetSize: .init(width: 400, height: 400),
               contentMode: .aspectFit,
               options: fetchOps) { livePhoto, info in
    // Display Live Photo
}
```

## Gotchas

- The book's sample assigns `livePhoto` and dismisses the picker inside `DispatchQueue.main.async`, in the item provider's completion handler; the text states no rule about queues. [@tech-live-photos p.1156]
- A `PHLivePhotoView` shows a regular-looking image until the user presses and holds it. [@tech-live-photos p.1158]
- The delegate can also lengthen the press needed to start playback. [@tech-live-photos p.1160]
- The `canBeginPlaybackWith` method is printed with `-> {` and no return type, yet returns `true`, so a return type is missing. The book does not print the type. Not compiled here. [@tech-live-photos p.1157]
- The first UIKit loading sample prints `{ result error in`, with no comma; the end-to-end sample prints `{ result, error in`. The Example uses the second. [@tech-live-photos p.1153; @tech-live-photos p.1156]
- `let asset = PHAsset()` is a placeholder; the sample says the asset comes from the picker. [@tech-live-photos p.1155]
- **Not in the book:** the picker's SwiftUI sample binds `$livePhoto`, but the page never prints that state's type or how the loaded `PHLivePhoto` reaches `LivePhotoView`'s binding. [@tech-live-photos pp.1152-1154; @tech-live-photos p.1157]
- **Not in the book:** the delegate callbacks only print; the book names no use for them beyond reacting to the lifecycle. [@tech-live-photos pp.1157-1158; @tech-live-photos p.1160]

## Since the book

- **iOS 27:** Apple marks `UIImagePickerController`'s `photoLibrary` and `savedPhotosAlbum` source types deprecated and points to `PHPickerViewController`, so the route without the new picker is deprecated. In Swift, Apple's `mediaTypes` reference uses Uniform Type Identifiers (`UTType`; `UTType.livePhoto` since iOS 14) where the book uses `kUTType` constants. ([Apple: photoLibrary](https://developer.apple.com/documentation/uikit/uiimagepickercontroller/sourcetype-swift.enum/photolibrary), [Apple: savedPhotosAlbum](https://developer.apple.com/documentation/uikit/uiimagepickercontroller/sourcetype-swift.enum/savedphotosalbum), [Apple: mediaTypes](https://developer.apple.com/documentation/uikit/uiimagepickercontroller/mediatypes), [Apple: livePhoto](https://developer.apple.com/documentation/uniformtypeidentifiers/uttype-swift.struct/livephoto), checked 2026-12-01)
- **Book gap:** The `PhotosPicker` initializer that takes `maxSelectionCount` binds `selection` to an array of `PhotosPickerItem`, and `loadTransferable(type:completionHandler:)` on an item delivers an optional `PHLivePhoto`, which you then store in the state the `LivePhotoView` binding reads. ([Apple: PhotosPicker init](https://developer.apple.com/documentation/photosui/photospicker/init(_:selection:maxselectioncount:selectionbehavior:matching:preferreditemencoding:)-8ac23), [Apple: loadTransferable(type:completionHandler:)](https://developer.apple.com/documentation/photosui/photospickeritem/loadtransferable(type:completionhandler:)), [Apple: PHLivePhoto](https://developer.apple.com/documentation/photos/phlivephoto), checked 2026-12-01)

## Related

- [Live Photos](live-photos.md): when to show them, the LIVE badge, the playback hint and reading a photo's resources
- [NSItemProvider](nsitemprovider.md): the item provider behind a `PHPickerResult`
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the representable pattern `LivePhotoView` follows
