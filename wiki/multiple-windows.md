---
type: topic
title: Multiple windows
summary: "Each window is an independent scene. Lay out adaptively, keep per-window state off singletons, update a window when its data changes elsewhere, and offer ways to open one."
aliases: [multi-window, Stage Manager, Picture in Picture, supportsMultipleWindows, pinch to open, "collectionView(_:sceneActivationConfigurationForItemAt:point:)", singletons and windows, open in new window]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [ipad]
sources: [tech-scenes pp.1205-1210, tech-scenes pp.1216-1222]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Multiple windows

Since iOS 13, an app can open several windows of itself so people can multitask. Each window has its own view and acts on its own [@tech-scenes pp.1205-1206]. People expect this on iPadOS, macOS and visionOS; iOS, tvOS and watchOS have no such concept yet [@tech-scenes p.1206]. The code side differs by framework: see [Scenes in UIKit](multiple-windows-uikit.md) and [Scenes in SwiftUI](multiple-windows-swiftui.md).

## Rules

- Support multiple windows in every iPadOS app. Only very specialized apps have a reason to opt out, such as a medical app that fills the screen with a 3D model of the body. [@tech-scenes p.1205; @tech-scenes p.1210; @tech-scenes p.1222]
- When you weigh architecture choices, it helps to think in terms of macOS rather than iOS. [@tech-scenes p.1222]
- Don't branch on `UIDevice.current.userInterfaceIdiom == .pad`: an iPad window can be small. Build adaptive views instead: Auto Layout rather than hard frame math in UIKit, `ViewThatFits` and size classes in SwiftUI. The code is on [Adapt with size classes](size-classes.md). [@tech-scenes pp.1216-1217]
- Keep state that belongs to one window off singletons. A singleton fits settings that every window honors, such as accessibility settings. [@tech-scenes p.1218]
- If the data a window shows is deleted or changed a lot in another window → notice it (Combine or any other way) and, if the view is on screen, offer to restore the data or close the view automatically. The author shows an alert with a restore option. [@tech-scenes pp.1217-1218]
- Offer "Open in a New Window" in context menus, as Apple's own apps do. In SwiftUI, use `openWindow` and pass the model's identifier, not the model; the sample is on [Scenes in SwiftUI](multiple-windows-swiftui.md). [@tech-scenes p.1219]
- Accept drags and drops on any control that holds user-editable data, such as a profile photo, text or a URL, so people can move data between windows. [@tech-scenes p.1220]
- If you want pinch to open in UIKit → implement `collectionView(_:sceneActivationConfigurationForItemAt:point:)` and return an activation configuration, or install `UIWindowScene.ActivationInteraction` on any other view. A pinch out then opens the window in the prominent style. [@tech-scenes p.1221]

## How it works

The multitasking modes that put your app in a window, and they can combine (Split View with an app in Slide Over) [@tech-scenes pp.1207-1209]:

| Mode | What the user sees |
|---|---|
| Stage Manager | macOS-like windows that the user arranges, overlaps and resizes |
| Slide Over | Another app opened on top of the current one; it can attach to a Split View slot |
| Split View | Two apps share the screen, with a divider that sets their widths |
| Picture in Picture | Video only: a small window keeps playing after the user leaves the app |

- You can think of a window as playing one of two roles. There is always a primary window, from which every part of the app is reachable; there may be an auxiliary window, likely more specialized, perhaps for one task such as editing a photo. [@tech-scenes p.1209]
- UIKit manages windows as scene sessions (`UISceneSession`), each vended through a `UISceneDelegate` and a `UISceneConfiguration`. This departs from the app delegate, which used to manage much of the app's lifecycle. The setup is on [Scenes in UIKit](multiple-windows-uikit.md). [@tech-scenes p.1210]

You can suggest a presentation style for a window [@tech-scenes pp.1209-1210]:

| Style | Behavior | Use when |
|---|---|---|
| Prominent | Front and center, dims the rest and blocks interaction, like a modal | A focused flow the user finishes and dismisses; Quick Look previews use it |
| Standard | Side by side with other windows, all fully interactive | The usual case |
| Automatic | Not a style: the system picks one | You'd rather let the system decide |

## Implementation

The book's warning example of per-window state on a singleton [@tech-scenes p.1218]: with one shared selected profile, a user cannot sign out in one window and use another account in a second.

```swift
struct UserStore {
    static let shared = UserStore()
    public var selectedUserProfileID: String = ""
}
```

### SwiftUI

A multiplatform SwiftUI app can ask whether multiple windows are supported. The value is true for iPad apps on the SwiftUI lifecycle with the scene property list keys, and for macOS apps [@tech-scenes p.1216]:

```swift
// Adapted from [@tech-scenes p.1216]
@Environment(\.supportsMultipleWindows) private var supported
```

### UIKit

The cited pages show no UIKit code for pinch to open (the Quick Look chapter's interaction sample is on [QLPreviewController and quickLookPreview](qlpreviewcontroller.md)); the scene manifest, configuration and activation request are on [Scenes in UIKit](multiple-windows-uikit.md).

## Pitfalls

- Depending on the architecture, a change in one window may or may not show in the other. [@tech-scenes p.1206]
- The book prints the key path as `.\supportsMultipleWindows`; the correct form is `\.supportsMultipleWindows`. [@tech-scenes p.1216]
- The author could not confirm whether `supportsMultipleWindows` is true on visionOS. [@tech-scenes p.1216]
- **Not in the book:** p.1221 names the collection view method but prints no code for it, nor the activation configuration it returns. The Quick Look chapter prints `UIWindowScene.ActivationInteraction` returning a Quick Look activation configuration; see [QLPreviewController and quickLookPreview](qlpreviewcontroller.md). [@tech-scenes p.1221]
- **Not in the book:** pp.1209-1210 say you can suggest a presentation style but name no API for it, apart from Quick Look's `QLPreviewSceneActivationConfiguration`. [@tech-scenes pp.1209-1210]
- **Not in the book:** pp.1217-1218 print no code for noticing that another window deleted or changed the data. [@tech-scenes pp.1217-1218]

## How to test

The book's review questions [@tech-scenes pp.1206-1207]:

- Does the app resize correctly in Stage Manager and the other multitasking modes? [@tech-scenes p.1206]
- Do all open windows show the current data and state? [@tech-scenes p.1206]
- Can users drag and drop between windows, and do context menus open new windows? [@tech-scenes p.1207]
- Can flows that deserve their own window open in one? [@tech-scenes p.1207]

## Since the book

- **iPadOS 26:** The HIG no longer describes Split View and Slide Over. People choose full-screen apps, which they switch between in the app switcher, or windowed apps, which resize freely with macOS-like window controls at the leading edge of the toolbar; move leading toolbar buttons inward when those controls appear. Picture in Picture still works in both, and apps get no indication of the configuration people choose. ([Apple: Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking), [Apple: Windows](https://developer.apple.com/design/human-interface-guidelines/windows), checked 2026-12-01)
- **iOS 17:** `UIWindowScene.PresentationStyle` (`prominent`, `standard`, `automatic`) and `preferredPresentationStyle` are deprecated. Suggest a placement with `placement` on `UIWindowScene.ActivationRequestOptions`: `UIWindowSceneProminentPlacement`, `UIWindowSceneStandardPlacement`, or `nil` to let the system decide. `UIWindowScenePushPlacement` is visionOS only. ([Apple: UIWindowScene.PresentationStyle](https://developer.apple.com/documentation/uikit/uiwindowscene/presentationstyle), [Apple: UIWindowScene.ActivationRequestOptions](https://developer.apple.com/documentation/uikit/uiwindowscene/activationrequestoptions), [Apple: placement](https://developer.apple.com/documentation/uikit/uiwindowscene/activationrequestoptions/placement), [Apple: UIWindowScenePushPlacement](https://developer.apple.com/documentation/uikit/uiwindowscenepushplacement-swift.struct), checked 2026-12-01)
- **Book gap:** For pinch to open, create `UIWindowScene.ActivationInteraction` with a closure that returns a `UIWindowScene.ActivationConfiguration` (a user activity plus optional request options); the collection view method returns one, or `nil` to block the gesture. For an "Open in New Window" menu item in UIKit, use `UIWindowScene.ActivationAction`, which can show an alternate action on iPhone and in apps without multiple windows. ([Apple: UIWindowScene.ActivationInteraction](https://developer.apple.com/documentation/uikit/uiwindowscene/activationinteraction), [Apple: UIWindowScene.ActivationAction](https://developer.apple.com/documentation/uikit/uiwindowscene/activationaction), [Apple: UIWindowScene.ActivationConfiguration](https://developer.apple.com/documentation/uikit/uiwindowscene/activationconfiguration), [Apple: collectionView(_:sceneActivationConfigurationForItemAt:point:)](https://developer.apple.com/documentation/uikit/uicollectionviewdelegate/collectionview(_:sceneactivationconfigurationforitemat:point:)), checked 2026-12-01)
- **Book gap:** Apple documents `supportsMultipleWindows` as `true` on macOS for SwiftUI-lifecycle apps and on iPadOS for SwiftUI-lifecycle apps with `UIApplicationSupportsMultipleScenes` set to `true`, and `false` for all other platforms and configurations; visionOS is not named as an exception. ([Apple: supportsMultipleWindows](https://developer.apple.com/documentation/swiftui/environmentvalues/supportsmultiplewindows), checked 2026-12-01)

## Related

- [Scenes in UIKit](multiple-windows-uikit.md): the scene manifest, scene delegate and activation requests
- [Scenes in SwiftUI](multiple-windows-swiftui.md): `WindowGroup`, `Window` and `openWindow`
- [Adapt with size classes, not device checks](size-classes.md): layout that adapts to the window instead of the device
- [Designing for iPad](ipad-design.md): narrow windows from Slide Over and Split View
- [Drag and drop](drag-and-drop.md): moving data between windows
- [Context menus](context-menus.md): where "Open in a New Window" goes
- [QLPreviewController and quickLookPreview](qlpreviewcontroller.md): Quick Look, which opens previews in a prominent window
- [Navigation on iPad](navigation-on-ipad.md): the iPad structure the book asks you to consider, a split view with a sidebar at regular width
- Playbooks and checklists that use this page: [iPad readiness checklist](ipad-readiness-checklist.md), [Polish an app for iPad](polish-for-ipad.md)
