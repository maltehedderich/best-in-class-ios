---
type: source
id: tech-live-photos
title: "Live Photos"
book: tech
pages: [1149, 1163]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Live Photos

Raw text: [raw/chapters/tech-live-photos.md](../raw/chapters/tech-live-photos.md) · Digest: [meta/digests/tech-live-photos.json](../meta/digests/tech-live-photos.json)

## Summary

Live Photos pair a still image with a short video and audio captured just before and after the shutter, and the Camera app uses them by default. The chapter centers on showing them correctly: `PHLivePhoto` as a display-only model, loading through `PHPickerViewController` and `PhotosPicker`, older routes through `PHAsset` and `UIImagePickerController`, and `PHLivePhotoView` (wrapped for SwiftUI). The Tips add the Live badge image, hint playback, delegate callbacks, extracting the paired video and photo with `PHAssetResource`, and Apple's web library. It assumes basic UIKit and SwiftUI view code and the item provider and `Transferable` material from the Drag and Drop chapter.

## Three Key Takeaways

1. Live Photos are a media format that exists only on Apple platforms. [@tech-live-photos p.1163]
2. Look for creative ways to use them in the app. [@tech-live-photos p.1163]
3. At a minimum, support playing them back properly wherever they are shown. [@tech-live-photos p.1163]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-live-photos.md#p1151) | 1151 |
| [Tips](../raw/chapters/tech-live-photos.md#p1158) | 1158 |
| › [The badge](../raw/chapters/tech-live-photos.md#p1158) | 1158 |
| › [Hint at Playback](../raw/chapters/tech-live-photos.md#p1159) | 1159 |
| › [Photo View Delegate](../raw/chapters/tech-live-photos.md#p1160) | 1160 |
| › [Inspecting Live Photos](../raw/chapters/tech-live-photos.md#p1160) | 1160 |
| › [Bonus: Web Support](../raw/chapters/tech-live-photos.md#p1161) | 1161 |
| [Three Key Takeaways](../raw/chapters/tech-live-photos.md#p1163) | 1163 |

## Notes

- The third takeaway says Live Photos exist only on Apple platforms, while the bonus tip presents Apple's JavaScript library for showing them on the web. [@tech-live-photos pp.1161-1163]
- Printed code typos: `{ result error in` lacks a comma (p.1153), and the `canBeginPlaybackWith` delegate method on p.1157 has `-> {` with no return type (it returns a Bool). [@tech-live-photos pp.1153-1157]
- The script URL for the web library is printed with a stray space (`lpk/ 1/`). [@tech-live-photos p.1161]

## Derived pages

<!-- generated:derived -->
- [Live Photos](../wiki/live-photos.md) (updated) · topic · pp.1149-1152, pp.1158-1163
- [Loading and showing Live Photos](../wiki/phlivephotoview.md) (updated) · api · pp.1152-1158, pp.1160-1161
- [NSItemProvider](../wiki/nsitemprovider.md) (updated) · api · pp.1153-1156
- [Wrapping UIKit controllers and views for SwiftUI](../wiki/uiviewcontrollerrepresentable.md) (updated) · api · pp.1156-1158
<!-- /generated:derived -->
