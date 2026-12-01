---
type: topic
title: Supporting Zoom
summary: "Tell the system when one of your gestures clashes with Zoom, move the Zoom window to content users would miss, and offer a zoom action for people who cannot pinch."
aliases: [registerGestureConflictWithZoom, zoomFocusChanged, ZoomType, accessibilityZoomAction, screen magnifier, Zoom window]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-convenience pp.295-302, a11y-swiftui pp.339-340]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Supporting Zoom

Zoom is the system magnifier: a window the user moves around the screen to enlarge whatever lies below it. The user switches it on under Settings → Accessibility → Zoom, and a three-finger double tap then brings it up [@a11y-convenience p.295]. An app meets Zoom in three places: a gesture of its own that collides with Zoom's, content that appears where the Zoom window isn't, and pinch-to-zoom content that some users cannot pinch [@a11y-convenience pp.295-301; @a11y-swiftui p.339].

## Rules

- If one of your gestures matches Zoom's (two taps with three fingers) → the author suggests avoiding the clash: unless the gesture has become muscle memory for your users, it is best to shift to another one. [@a11y-convenience p.295; @a11y-convenience p.298]
- If you keep the clashing gesture → call `UIAccessibility.registerGestureConflictWithZoom()` once, when the view loads. The system then asks the user whether the gesture should go to Zoom or to your app. No matching unregister call is needed. [@a11y-convenience pp.295-297]
- Rely on Zoom's own focus following where it works: a form whose fields take first responder in turn needs no call. [@a11y-convenience p.298]
- If a custom text control doesn't get Zoom's focus when it should, or something important appears that a Zoom user could miss (an error banner after a failed send) → call `UIAccessibility.zoomFocusChanged(zoomType:toFrame:in:)` with that element's frame. [@a11y-convenience pp.298-301]
- Move the Zoom window sparingly. You override where the user chose to put it, so be sure the gain is worth it. [@a11y-convenience p.301]
- If SwiftUI content can be zoomed with a pinch (an image) → add `.accessibilityZoomAction` so that people who struggle with pinch gestures can zoom through assistive technologies. [@a11y-swiftui p.339]
- In each zoom direction, post an announcement of the zoom level. [@a11y-swiftui p.340]
- If a SwiftUI app needs affordances for Zoom → fall back to a UIKit representable view. The focus API is UIKit-only, and no API reports whether Zoom is on. [@a11y-convenience p.301]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Report a gesture conflict | `UIAccessibility.registerGestureConflictWithZoom()` | No use: SwiftUI's `.onTap` and other gesture modifiers can't create Zoom's gesture | [@a11y-convenience pp.296-298] |
| Move the Zoom window | `UIAccessibility.zoomFocusChanged(zoomType:toFrame:in:)` | None; UIKit-only API | [@a11y-convenience p.298; @a11y-convenience p.301] |
| Zoom without a pinch | not shown | `.accessibilityZoomAction { action in … }` | [@a11y-swiftui pp.339-340] |
| Check whether Zoom is on | None | None | [@a11y-convenience p.301] |

- The conflict call makes the system show an alert ("Gesture conflict with System Zoom") when the gesture happens, with No and Yes buttons. [@a11y-convenience p.296]
- `ZoomType`, the first argument of `zoomFocusChanged`, has one case, `.insertionPoint`. The name suggests text controls, but the author has seen it used, and Zoom users have asked for it, on elements that need no input. [@a11y-convenience pp.298-299]
- The zoom action's handler gets `action.direction`, `.zoomIn` or `.zoomOut`. The user reaches it by picking the zoom option in the rotor. [@a11y-swiftui pp.339-340]

## Implementation

### SwiftUI

An image scaled by a state value, zoomed one step per action [@a11y-swiftui pp.339-340] ([full listing](../raw/chapters/a11y-swiftui.md#p339)):

```swift
// Adapted from [@a11y-swiftui pp.339-340]
@State private var zoomValue = 1.0
// …
Image("Sky")
    .scaleEffect(zoomValue)
    .accessibilityZoomAction { action in
        let zoomQuantity = "\(Int(zoomValue)) x zoom"
        switch action.direction {
        case .zoomIn:
            zoomValue += 1.0
            AccessibilityNotification.Announcement(zoomQuantity).post()
        case .zoomOut:
            zoomValue -= 1.0
            AccessibilityNotification.Announcement(zoomQuantity).post()
        }
    }
```

### UIKit

An image view whose gesture toggles editing chrome registers the conflict in `viewDidLoad()` [@a11y-convenience p.297]:

```swift
// Adapted from [@a11y-convenience p.297]
let tapForChrome = UITapGestureRecognizer(target: self, action: #selector(toggleChrome))
tapForChrome.numberOfTapsRequired = 2
tapForChrome.numberOfTouchesRequired = 3
imageView.addGestureRecognizer(tapForChrome)
imageView.isUserInteractionEnabled = true

UIAccessibility.registerGestureConflictWithZoom()
```

A send button shows an error banner on failure and moves the Zoom window to it [@a11y-convenience pp.300-301] ([full listing](../raw/chapters/a11y-convenience.md#p300)):

```swift
// Adapted from [@a11y-convenience pp.300-301]
let sendButton = UIButton(configuration: config, primaryAction: UIAction() { [weak self] _ in
    guard let self = self else { return }
    let showError = self.errorView.alpha == 0.0

    UIView.animate(withDuration: 1.0) {
        self.errorView.alpha = showError ? 1.0 : 0.0
    } completion: { _ in

    }
    if showError {
        UIAccessibility.zoomFocusChanged(zoomType:.insertionPoint,
                                         toFrame: self.errorView.frame,
                                         in: self.view)
    }
})
```

## Pitfalls

- The prose on p.296 and the figure on p.297 call the sample's gesture a triple tap with two fingers. The code sets two taps and three touches, which is Zoom's own gesture as p.295 describes it. [@a11y-convenience pp.295-297]
- p.295 names Zoom's reserved gesture a `UITapGesture`; the sample's class is `UITapGestureRecognizer`. [@a11y-convenience pp.295-297]
- The book prints `.accessibilityZoonAction` in the prose and `AccessibilityNotificatio` in the code; the names are `accessibilityZoomAction` and `AccessibilityNotification`. [@a11y-swiftui p.340]
- The zoom sample builds `zoomQuantity` before it changes `zoomValue`, so as printed the announcement probably states the level from before the step. It also lowers `zoomValue` without a floor. Not run here. [@a11y-swiftui pp.339-340]
- **Not in the book:** what the `in:` argument does. p.298 says the rect is scoped to the screen's coordinates, yet both samples pass the banner's `frame` together with `in: self.view`. [@a11y-convenience p.298; @a11y-convenience p.301]
- **Not in the book:** a Zoom sample for the UIKit representable view that p.301 recommends for a SwiftUI app. [@a11y-convenience p.301] Wrapping a UIKit view in a `UIViewRepresentable` in general is shown on [AXCustomContent and accessibilityCustomContent](axcustomcontent.md).

## How to test

- Switch Zoom on in Settings → Accessibility → Zoom and bring it up with a three-finger double tap. Test on a device: screenshots don't show the magnified content. [@a11y-convenience p.295]
- Perform your clashing gesture: the system should ask which action you want. [@a11y-convenience p.296]
- With the Zoom window elsewhere, trigger the error: the window should move over the banner. [@a11y-convenience p.300]
- For the zoom action, pick the zoom option in the [VoiceOver rotor](voiceover-rotor.md) and zoom in and out. [@a11y-swiftui p.340]

## Since the book

- **Book gap:** UIKit's counterpart of the zoom action is the `supportsZoom` trait (iOS 17). An element with the trait also implements `accessibilityZoomIn(at:)` and `accessibilityZoomOut(at:)`, so that the VoiceOver zoom action does what its expand and pinch gestures do. ([Apple: supportsZoom](https://developer.apple.com/documentation/uikit/uiaccessibilitytraits/supportszoom), [Apple: accessibilityZoomIn(at:)](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityzoomin(at:)), [Apple: accessibilityZoomOut(at:)](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilityzoomout(at:)), checked 2026-12-01)

## Related

- [Gesture design](gesture-design.md): choosing gestures, and the system gestures to leave alone
- [VoiceOver announcements](voiceover-announcements.md): posting the announcement that ends each zoom step
- [The VoiceOver rotor](voiceover-rotor.md): the dial the zoom option is picked from
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): other features that only work by gesture
