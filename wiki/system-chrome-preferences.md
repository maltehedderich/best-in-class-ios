---
type: api
title: Status bar and home indicator preferences
summary: Override a prefers property and call the matching setNeeds update. A container must forward the decision to its child through a childFor override.
aliases: [prefersStatusBarHidden, setNeedsStatusBarAppearanceUpdate, childForStatusBarStyle, childForStatusBarHidden, prefersHomeIndicatorAutoHidden, setNeedsUpdateOfHomeIndicatorAutoHidden, preferredStatusBarUpdateAnimation, modalPresentationCapturesStatusBarAppearance, persistentSystemOverlays, View controller-based status bar appearance, UIViewControllerBasedStatusBarAppearance, system chrome]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-controllers pp.987-999, journal-plist-keys pp.1431-1432]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Status bar and home indicator preferences

A UIKit view controller can state preferences for system chrome: the status bar's appearance, hiding it and animating that, hiding the home indicator, locking the pointer, and deferring system gestures at the screen edges [@ux-controllers pp.988-989]. The pattern is one override that holds your preference and one call that says it changed [@ux-controllers p.989]. In SwiftUI, `.persistentSystemOverlays` is a loose corollary [@ux-controllers p.997]. When to hide chrome at all is on [The status bar and home indicator in design](status-bar.md).

## When to use

- If the app is immersive and full screen (photo, movie, game) → it is likely fine to hide the home indicator or status bar. Otherwise it rarely makes sense; earn the right to override. [@ux-controllers pp.995-996; @ux-controllers p.999]
- If the app is a game with touch controls → you likely want system gestures deferred at the screen edges, so a swipe up does not go home when the player meant an action. The book names no API for it (Gotchas). [@ux-controllers p.996]
- If the controller whose preference should count sits inside a navigation or tab bar controller → the container must forward the question with a `childFor…` override. [@ux-controllers pp.990-993]
- If the controller is presented modally and changes the status bar → also override `modalPresentationCapturesStatusBarAppearance`. [@ux-controllers p.994]
- If the controller is the root → the overrides in the controller are enough. [@ux-controllers p.994]
- If you use SwiftUI → `.persistentSystemOverlays` on the view. [@ux-controllers pp.997-998]

## Setup

- For status bar changes, set the "View controller-based status bar appearance" key in `info.plist` to `YES`. It is the one exception to the general flow. [@ux-controllers p.988]
- The journal lists `UIViewControllerBasedStatusBarAppearance`, a Boolean that decides whether the view controller sets the status bar style [@journal-plist-keys p.1431]; the book does not tie it to the Xcode row by name. See [Info.plist keys](info-plist-keys.md).

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `prefersStatusBarHidden` | `Bool` property to override | Your preference for hiding the status bar | [@ux-controllers pp.989-990] |
| `setNeedsStatusBarAppearanceUpdate()` | method | Tells UIKit to ask again; call it after the preference changes | [@ux-controllers p.990] |
| `childForStatusBarStyle`, `childForStatusBarHidden` | `UIViewController?` properties to override on a container | Name the controller that decides; a navigation controller returns `viewControllers.last` | [@ux-controllers pp.991-992] |
| `modalPresentationCapturesStatusBarAppearance` | property to override | Needed on a modally presented controller that changes the status bar | [@ux-controllers p.994] |
| `preferredStatusBarUpdateAnimation` | `UIStatusBarAnimation` property to override | Hide and show with `.fade`, `.slide` or `.none` | [@ux-controllers p.997] |
| `prefersHomeIndicatorAutoHidden` | `Bool` property to override | Your preference for hiding the home indicator | [@ux-controllers p.996] |
| `setNeedsUpdateOfHomeIndicatorAutoHidden()` | method | Says the home indicator preference changed | [@ux-controllers p.996] |
| `prefersPointerLocked`, `setNeedsUpdateOfPrefersPointerLocked()`, `childViewControllerForPointerLock` | property, method, property | The same three parts for the pointer lock | [@ux-controllers p.994] |
| `.persistentSystemOverlays(_:)` | SwiftUI modifier, `.visible` or `.hidden` | Controls the home indicator, the SharePlay indicator, the multitasking indicator and Picture in Picture on iPad | [@ux-controllers pp.997-998] |

## Example

### SwiftUI

The modifier takes `.visible` or `.hidden`; here a button toggles it, which hides and shows the home indicator when SharePlay, Picture in Picture and the multitasking indicator are not in play [@ux-controllers pp.997-998]; [full listing](../raw/chapters/ux-controllers.md#p997).

```swift
// Adapted from [@ux-controllers pp.997-998]
struct ControllerConsiderationsFig1View: View {
    @State private var showSystemChrome: Bool = true
    var body: some View {
        ZStack {
            Color.red
            Button("Toggle System Chrome") {
                showSystemChrome.toggle()
            }
        }
        .persistentSystemOverlays(showSystemChrome ? .visible : .hidden)
    }
}
```

### UIKit

Keep the preference in a variable, change it, then ask UIKit to update [@ux-controllers pp.989-990]; [full listing](../raw/chapters/ux-controllers.md#p989).

```swift
// Adapted from [@ux-controllers pp.989-990]
private var showStatusBar: Bool = true

override func viewDidLoad() {
    super.viewDidLoad()
    showStatusBar.toggle()
    setNeedsStatusBarAppearanceUpdate()
}

override var prefersStatusBarHidden: Bool {
    return !showStatusBar
}
```

With a navigation controller at the root, that does nothing until the navigation controller forwards the decision to the controller on top [@ux-controllers p.990; @ux-controllers p.991]; [full listing](../raw/chapters/ux-controllers.md#p991).

```swift
class CustomNavController: UINavigationController {
    override var childForStatusBarStyle: UIViewController? {
        return self.viewControllers.last
    }

    override var childForStatusBarHidden: UIViewController? {
        return self.viewControllers.last
    }
}
```

The home indicator follows the same flow: call the update in `viewDidLoad()` and return the preference [@ux-controllers pp.995-996]; [full listing](../raw/chapters/ux-controllers.md#p995).

```swift
// Adapted from [@ux-controllers pp.995-996]
// …
override func viewDidLoad() {
    super.viewDidLoad()
    // …
    setNeedsUpdateOfHomeIndicatorAutoHidden()
}
// …
override var prefersHomeIndicatorAutoHidden: Bool {
    return true
}
```

To animate a status bar change, call the update inside an animation block. For hiding and showing, override the update animation [@ux-controllers pp.996-997].

```swift
// Adapted from [@ux-controllers pp.996-997]
UIView.animate(withDuration: 0.4, animations: {
    self?.setNeedsStatusBarAppearanceUpdate()
})

override var preferredStatusBarUpdateAnimation: UIStatusBarAnimation {
    return .fade // Or .slide, or .none
}
```

## Gotchas

- These are preferences: UIKit does not promise to honor them. The author has not seen one ignored, and the status bar may still show when the system insists. [@ux-controllers p.998]
- The pattern in Apple's docs has three parts: the property, the function that says it changed, and an optional child override. [@ux-controllers pp.993-994]
- The API expects the root controller to decide, which is usually not what you want; without the `childFor…` overrides the first sample "wouldn't work at all" in a navigation-based project. [@ux-controllers p.990; @ux-controllers pp.991-992]
- The status bar sample hides the bar on the first `toggle()`, because `showStatusBar` starts as `true`. [@ux-controllers pp.989-990]
- The status bar sample is abbreviated and shows only `prefersStatusBarHidden`, though the prose says the full file also changes light or dark. [@ux-controllers pp.989-991]
- Names: the scene delegate builds `UINavController(rootViewController:)` while the class printed is `CustomNavController`. The Example prints the class as the book does. [@ux-controllers pp.990-991]
- The prose writes `.persistentSystemOverlays()` with empty parentheses; the sample passes `.visible` or `.hidden`. [@ux-controllers pp.997-998]
- The animation sample writes `self?` without showing where `self` is captured weakly; not compiled here. [@ux-controllers pp.996-997]
- The plist key is listed twice, with the same text. [@journal-plist-keys pp.1431-1432]
- **Not in the book:** the `childFor…` override for the home indicator and the status bar style property itself (`preferredStatusBarStyle`) are not printed; the book names only `childForStatusBarStyle` and `childForStatusBarHidden`. [@ux-controllers pp.991-992]
- **Not in the book:** a sample for `modalPresentationCapturesStatusBarAppearance`, and an API for deferring system gestures at the screen edges, which the list names. [@ux-controllers pp.989-990; @ux-controllers p.994]

## Since the book

- **Book gap:** To defer system gestures at the screen edges in UIKit, override `preferredScreenEdgesDeferringSystemGestures` to return the edges where your gestures take precedence, and call `setNeedsUpdateOfScreenEdgesDeferringSystemGestures()` when they change; in SwiftUI, use `defersSystemGestures(on:)` (iOS 16). Apple says to let the system gestures take precedence whenever possible. ([Apple: preferredScreenEdgesDeferringSystemGestures](https://developer.apple.com/documentation/uikit/uiviewcontroller/preferredscreenedgesdeferringsystemgestures), [Apple: defersSystemGestures(on:)](https://developer.apple.com/documentation/swiftui/view/deferssystemgestures(on:)), checked 2026-12-01)
- **iOS 27.1:** `preferredVerticalBarBehavior` follows the same preference pattern, with `childForPreferredVerticalBarBehavior` and `setNeedsUpdateOfVerticalBarConfiguration()`; when the vertical bar configuration changes, the status bar changes axis. Disable the vertical bar only for screens that horizontal bars serve better, as a stable choice, and use the visibility APIs to hide the bars and the status bar instead. ([Apple: preferredVerticalBarBehavior](https://developer.apple.com/documentation/uikit/uiviewcontroller/preferredverticalbarbehavior), [Apple: childForPreferredVerticalBarBehavior](https://developer.apple.com/documentation/uikit/uiviewcontroller/childforpreferredverticalbarbehavior), [Apple: setNeedsUpdateOfVerticalBarConfiguration()](https://developer.apple.com/documentation/uikit/uiviewcontroller/setneedsupdateofverticalbarconfiguration()), checked 2026-12-01)
- **Apple docs:** `UIViewControllerBasedStatusBarAppearance` defaults to `YES`, so the Info.plist step is needed only where a project set it to `NO`; with `NO`, the system uses the status bar style of the `UIApplication` object. ([Apple: UIViewControllerBasedStatusBarAppearance](https://developer.apple.com/documentation/bundleresources/information-property-list/uiviewcontrollerbasedstatusbarappearance), checked 2026-12-01)

## Related

- [The status bar and home indicator in design](status-bar.md): when hiding system chrome makes sense
- [Info.plist keys](info-plist-keys.md): `UIViewControllerBasedStatusBarAppearance` among the other keys
- [Safe areas](safe-area.md): content that must stay clear of the status bar and the home indicator
