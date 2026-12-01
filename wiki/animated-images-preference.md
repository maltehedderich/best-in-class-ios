---
type: topic
title: Animated images preference
summary: "Play animated images such as GIFs only when animatedImagesEnabled is true. Otherwise show the first frame, and update when the setting changes."
aliases: [animatedImagesEnabled, animatedImagesEnabledDidChangeNotification, GIF playback, auto-play animated images]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-settings pp.345-347, a11y-settings pp.353-354]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Animated images preference

Users can switch off animated images in Settings, under Accessibility → Motion → Animated Images, and your app should follow that choice too; it makes the app better for people who are sensitive to motion [@a11y-settings p.345]. `AccessibilitySettings.animatedImagesEnabled` reports the setting [@a11y-settings p.345].

## Rules

- Check `AccessibilitySettings.animatedImagesEnabled` before you animate a GIF. [@a11y-settings p.345]
- If it is `false` → take only the first frame of the GIF and show that. [@a11y-settings p.345]
- If it is `true` → animate the GIF as usual; the book uses `CGAnimateImageAtURLWithBlock`. [@a11y-settings p.345; @a11y-settings p.347]
- To follow a change while the app runs → observe `AccessibilitySettings.animatedImagesEnabledDidChangeNotification` and read the property again. [@a11y-settings pp.353-354]

## How it works

The sample reads the setting once, when its view appears, and loads the GIF through ImageIO [@a11y-settings pp.346-347].

| Step | API | Page |
|---|---|---|
| Read the setting | `AccessibilitySettings.animatedImagesEnabled` | [@a11y-settings p.345] |
| Play the frames | `CGAnimateImageAtURLWithBlock(gifURL as CFURL, nil) { index, image, stop in … }`, which hands over each frame as a `CGImage` | [@a11y-settings p.347] |
| Take the first frame | `CGImageSourceCreateWithURL`, then `CGImageSourceCreateImageAtIndex(source, 0, nil)` | [@a11y-settings p.347] |
| Notice a change | `AccessibilitySettings.animatedImagesEnabledDidChangeNotification` | [@a11y-settings p.353] |

## Implementation

The cited pages show no UIKit code: the sample is a SwiftUI view that wraps each frame in a `UIImage`. The notification pattern for UIKit is on [Reacting to accessibility settings](accessibility-preferences.md).

### SwiftUI

The view keeps the current frame in `@State private var image: UIImage?`, shows it with `Image(uiImage:)`, and calls `loadGifAsset()` in `onAppear` [@a11y-settings p.346]; [full listing](../raw/chapters/a11y-settings.md#p345).

```swift
// Adapted from [@a11y-settings pp.346-347]
private func loadGifAsset() {
    // …
    let gifURL = URL(filePath: filePath)

    if AccessibilitySettings.animatedImagesEnabled {
        CGAnimateImageAtURLWithBlock(gifURL as CFURL, nil) { index, image, stop in
            self.image = UIImage(cgImage: image)
        }
    } else {
        self.image = firstFrame(from: gifURL)
    }
}
```

The still frame comes from an image source [@a11y-settings p.347]:

```swift
private func firstFrame(from url: URL) -> UIImage? {
    guard let source = CGImageSourceCreateWithURL(url as CFURL, nil),
          let frame = CGImageSourceCreateImageAtIndex(source, 0, nil) else {
        print("Unable to extract first frame of GIF.")
        return nil
    }
    return UIImage(cgImage: frame)
}
```

The live check, as the book prints it; read the Pitfalls before you copy it [@a11y-settings pp.353-354]:

```swift
// Adapted from [@a11y-settings pp.353-354]
@State private var prefersGifs: Bool = false

var body: some View {
    Form {
        Text("Prefers GIF: \(prefersGifs)")
            .onChange(of: AccessibilitySettings.animatedImagesEnabledDidChangeNotification) {
                self.prefersGifs = AccessibilitySettings.animatedImagesEnabled
            }
    }
}
```

## Pitfalls

- p.353 says to follow the notification pattern of the notifications chapter, but the live check passes the notification's name, a constant, to `onChange(of:)`. As printed, the closure probably never runs, because the watched value never changes; not run here. [@a11y-settings pp.353-354]
- The live check starts `prefersGifs` at `false` and sets it only inside `onChange`, so the view does not show the current setting when it appears. [@a11y-settings pp.353-354]
- **Not in the book:** the pages do not show how to stop a GIF that is already playing when the setting is switched off (the block's `stop` parameter goes unused), or how to start one when it is switched on. [@a11y-settings p.347; @a11y-settings pp.353-354]
- **Not in the book:** the sample covers one GIF file; the pages do not say what other content the setting should govern. [@a11y-settings pp.345-347]
- p.345 calls `AccessibilitySettings` an iOS 18 API; the chapter's opening dates it differently, see [AccessibilitySettings](accessibilitysettings.md#gotchas). [@a11y-settings p.345]

## How to test

Switch off Settings → Accessibility → Motion → Animated Images, then open the screen: the GIF should hold still on its first frame [@a11y-settings p.345].

## Since the book

- **Book gap:** Apple's article on the setting says it controls animated images like GIFs, on the web and in apps. Register for `animatedImagesEnabledDidChangeNotification` and, when it fires, pause the animations of animated images if `animatedImagesEnabled` is `false`; the article does not say how to stop a running animation. `CGAnimateImageAtURLWithBlock` plays GIF and APNG files. ([Apple: Animated images](https://developer.apple.com/documentation/accessibility/animated-images), [Apple: CGAnimateImageAtURLWithBlock](https://developer.apple.com/documentation/imageio/cganimateimageaturlwithblock(_:_:_:)), checked 2026-12-01)
- **Book gap:** SwiftUI has an environment value for the setting, `accessibilityPlayAnimatedImages` (iOS 17): when it is `false`, any presented image that contains animation should not play automatically. ([Apple: accessibilityPlayAnimatedImages](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityplayanimatedimages), checked 2026-12-01)

## Related

- [AccessibilitySettings](accessibilitysettings.md): the struct, its other preferences and the Settings deep link
- [Reduce Motion](reduce-motion.md): toning down your own animations
- [Reacting to accessibility settings](accessibility-preferences.md): observing a setting's change notification
