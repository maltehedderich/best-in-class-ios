---
type: topic
title: Live Photos
summary: "Show a Live Photo in a Live Photo view so it plays. Consider the LIVE badge and a playback hint when it scrolls into view. Read its resources for uploads."
aliases: [PHLivePhoto, PHAssetResource, PHLivePhotoBadgeOptions, LIVE badge, LivePhotosKit JS, playback hint, startPlayback]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-live-photos pp.1149-1152, tech-live-photos pp.1158-1163]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Live Photos

A Live Photo is a still picture plus a short video and matching audio, captured a moment before and a moment after the shutter [@tech-live-photos pp.1149-1150]. The Camera app shoots them by default, so an app that imports or shows the user's photos will meet them, and its first job is to display them as Live Photos [@tech-live-photos p.1150]. Taking one apart into its video and photo is a rarer need, mostly for media and editing apps [@tech-live-photos p.1151].

## Rules

- If the app shows photos the user brings in (an import flow, your own small media picker) → display Live Photos so they play. Shown as a static image, they confuse or disappoint users who expected a Live Photo. [@tech-live-photos p.1150]
- Prefer Apple's own photo picker interfaces where they fit; they already show Live Photos properly. [@tech-live-photos p.1150]
- To load one, start with the system picker filtered to Live Photos, the quick route for display since iOS 14: `PhotosPicker` in SwiftUI, `PHPickerViewController` in UIKit. It runs out of process, so the app needs no photo library access. [@tech-live-photos pp.1151-1152]
- Treat `PHLivePhoto` as display data only. Like a `UIImage`, it does not hold the files it was made from. [@tech-live-photos p.1151]
- If you need those files (to upload, export or edit them) → ask `PHAssetResource.assetResources(for:)` for the resources of the `PHLivePhoto` you already show, and read each one through `PHAssetResourceManager`. [@tech-live-photos pp.1151-1152; @tech-live-photos pp.1160-1161]
- If a server or another app must show it as a Live Photo later → upload all of its parts; without them it ends up a static image. [@tech-live-photos pp.1160-1161]
- Consider the LIVE badge over the photo: the book calls it one way to make Live Photo support more robust, and it tells users that pressing plays the photo. `PHLivePhotoView` does not draw it. If playback is off, you can pass `.liveOff` for a badge that says so. [@tech-live-photos pp.1158-1159]
- If you want the playback hint Photos shows → call `startPlayback(with: .hint)` when a Live Photo scrolls into view; it plays a little of the motion without sound. The hint is not built in; you start it yourself. [@tech-live-photos pp.1159-1160]
- At the very least, support proper playback wherever Live Photos appear; then look for new ways to use them. [@tech-live-photos p.1163]

## How it works

| Part | API | Page |
|---|---|---|
| Model, for display only | `PHLivePhoto` | [@tech-live-photos p.1151] |
| View that plays it when the user presses and holds | `PHLivePhotoView`; its gesture is `playbackGestureRecognizer`, which you can move to another view | [@tech-live-photos p.1158; @tech-live-photos p.1160] |
| Files behind it | `PHAssetResource`, read with `PHAssetResourceManager`; the video is the `PHAssetResourceType.pairedVideo` resource | [@tech-live-photos pp.1151-1152; @tech-live-photos p.1161] |
| Badge | `PHLivePhotoView.livePhotoBadgeImage(options:)` with `PHLivePhotoBadgeOptions`: `.overContent`, or `.liveOff` | [@tech-live-photos p.1159] |
| Playback styles | `.hint`: some motion, no sound; `.full`: all of it | [@tech-live-photos p.1160] |
| Web | LivePhotosKit JS, from Apple's CDN in a `<script>` tag or with `npm install --save livephotoskit` | [@tech-live-photos pp.1161-1162] |

The view's delegate tells you when playback is about to start, has started and has stopped, and can make the press that starts playback longer. The delegate and the SwiftUI wrapper are on [Loading and showing Live Photos](phlivephotoview.md). [@tech-live-photos p.1160]

## Implementation

Reading every resource of a Live Photo, here the sample's optional `phLivePhoto` [@tech-live-photos pp.1160-1161]:

```swift
private func inspectLivePhoto() {
    guard let livePhoto = phLivePhoto else {
        return
    }
    let components = PHAssetResource.assetResources(for: livePhoto)
    let fetchOptions = PHAssetResourceRequestOptions()
    fetchOptions.isNetworkAccessAllowed = true
    components.forEach {
        PHAssetResourceManager.default().requestData(for: $0, options: fetchOptions) { data in
            print("Handle data")
        } completionHandler: { error in
            print("Handle error")
        }
    }
}
```

### SwiftUI

The badge is an image that `PHLivePhotoView` hands out; the book wraps it in an image view for SwiftUI [@tech-live-photos p.1159]:

```swift
struct LivePhotoBadgeView: UIViewRepresentable {
    let livePhotoEnabled: Bool

    func makeUIView(context: Context) -> some UIView {
        let options: PHLivePhotoBadgeOptions = livePhotoEnabled ? .overContent : .liveOff
        let badge = PHLivePhotoView.livePhotoBadgeImage(options: options)
        let imageView = UIImageView(image: badge)

        return imageView
    }

    func updateUIView(_ uiView: UIViewType, context: Context) {
        // No op
    }
}
```

### UIKit

The hint, on the Live Photo view that scrolls into view [@tech-live-photos p.1160]:

```swift
livePhotoView.startPlayback(with: .hint)
```

## Pitfalls

- In a `PHLivePhotoView`, a Live Photo looks like a regular image until someone presses and holds it. Nothing tells users it plays unless you add the badge or the hint. [@tech-live-photos p.1158]
- Searching the web for how to load Live Photos turns up dated answers that do more work than needed. If you only load and show one, the system picker is the modern route. [@tech-live-photos p.1152]
- The book contradicts itself about the web: a takeaway calls Live Photos a format found only on Apple platforms, while the bonus tip offers Apple's JavaScript library for showing them on web pages. [@tech-live-photos pp.1161-1163]
- The CDN script address is printed with a stray space, `lpk/ 1/livephotoskit.js`; without it the path is `https://cdn.apple-livephotoskit.com/lpk/1/livephotoskit.js`. [@tech-live-photos p.1161]
- **Not in the book:** the badge sample builds the badge view, but no code places it over the photo. The screenshot of Photos shows it at the top left. [@tech-live-photos pp.1158-1159]
- **Not in the book:** no code detects the moment a Live Photo scrolls into view, where the hint should start. [@tech-live-photos pp.1159-1160]
- **Not in the book:** the resource sample only prints in its handlers. It does not show how to tell the paired video from the photo, or how to rebuild a Live Photo from uploaded parts. [@tech-live-photos p.1161]
- **Not in the book:** p.1151 says you can create your own Live Photos, but shows no code for it. [@tech-live-photos p.1151]

## How to test

- Pick a Live Photo and press and hold it: it should play, as it does in Photos. [@tech-live-photos p.1158]
- Scroll a Live Photo into view: with the hint in place, a little of its motion plays without sound. [@tech-live-photos p.1160]

## Since the book

- **HIG:** The Live Photos guidelines call a hint of movement the best way to tell a Live Photo from a still, and note that apps get no built-in motion effect like the one in Photos, so you design your own. Show the system badge only where movement isn't possible, in the same place on every photo (typically a corner), and never add a button that reads as video playback. ([Apple: Live Photos](https://developer.apple.com/design/human-interface-guidelines/live-photos), checked 2026-12-01)
- **HIG:** Keep a Live Photo intact: don't present its frames or audio separately, apply edits to every frame (or offer to convert it to a still), let people preview it before they share it and always offer to share it as a still photo, show progress while it downloads, and show a still where Live Photos aren't supported. ([Apple: Live Photos](https://developer.apple.com/design/human-interface-guidelines/live-photos), checked 2026-12-01)
- **Book gap:** To rebuild a Live Photo from its files, such as the photo and paired video you uploaded, `PHLivePhoto.request(withResourceFileURLs:placeholderImage:targetSize:contentMode:resultHandler:)` loads one asynchronously; cancel it with `cancelRequest(withRequestID:)`. ([Apple: request(withResourceFileURLs:placeholderImage:targetSize:contentMode:resultHandler:)](https://developer.apple.com/documentation/photos/phlivephoto/request(withresourcefileurls:placeholderimage:targetsize:contentmode:resulthandler:)), checked 2026-12-01)

## Related

- [Loading and showing Live Photos](phlivephotoview.md): the pickers, the loading code, `PHLivePhotoView`, its SwiftUI wrapper and its delegate
- [NSItemProvider](nsitemprovider.md): the item provider that a UIKit picker result hands you
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the representable pattern the badge view uses
