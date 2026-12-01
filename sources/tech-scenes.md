---
type: source
id: tech-scenes
title: "Multiple Windows and Scenes"
book: tech
pages: [1205, 1222]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Multiple Windows and Scenes

Raw text: [raw/chapters/tech-scenes.md](../raw/chapters/tech-scenes.md) · Digest: [meta/digests/tech-scenes.json](../meta/digests/tech-scenes.json)

## Summary

Multiple windows on iPadOS: what they are, the multitasking modes that produce them (Stage Manager, Slide Over, Split View, Picture in Picture), and how to support them in UIKit and SwiftUI. The UIKit side covers the scene manifest in Info.plist, scene configurations, `UIWindowSceneDelegate` and opening extra windows with scene activation requests. The SwiftUI side covers the `App`, `Scene` and `View` composition, `WindowGroup`, `Window` and the `openWindow` environment value. The tips cover adaptive layout instead of idiom checks, syncing state across windows, singletons, context menus, drag and drop and pinch to open. It assumes the reader knows app delegates, view controllers and SwiftUI views.

## Three Key Takeaways

1. Every iPadOS app should support multiple windows. [@tech-scenes p.1222]
2. Architect for windows the way a macOS app would, not the way a single-window iOS app would. [@tech-scenes p.1222]
3. Multiple windows enable flows that power users rely on and other users enjoy discovering. [@tech-scenes p.1222]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-scenes.md#p1210) | 1210 |
| [Tips](../raw/chapters/tech-scenes.md#p1216) | 1216 |
| › [Don't Use Idiom Checks](../raw/chapters/tech-scenes.md#p1216) | 1216 |
| › [React to Data Changes Instantly](../raw/chapters/tech-scenes.md#p1217) | 1217 |
| › [Thoughtfully Consider Singletons](../raw/chapters/tech-scenes.md#p1218) | 1218 |
| › [Context Menu for Opening a New Window](../raw/chapters/tech-scenes.md#p1219) | 1219 |
| › [Leverage Drag and Drop](../raw/chapters/tech-scenes.md#p1220) | 1220 |
| › [Pinch to Open](../raw/chapters/tech-scenes.md#p1221) | 1221 |
| [Three Key Takeaways](../raw/chapters/tech-scenes.md#p1222) | 1222 |

## Notes

- The sample on p.1216 prints the key path as `.\supportsMultipleWindows`; the other samples and the SwiftUI naming imply `\.supportsMultipleWindows`. [@tech-scenes p.1216]
- The author could not confirm at writing time whether `supportsMultipleWindows` returns true on visionOS and says he will update the text. [@tech-scenes p.1216]
- The document sample declares two properties, for `\.newDocument` and `\.openDocument`, and gives both the name `newDocument`; treat the second name as a typo. [@tech-scenes p.1220]
- The prose on p.1213 says `UISceneConnectionOptions`, while the code on pp.1211-1212 uses `UIScene.ConnectionOptions`. [@tech-scenes p.1213]
- The Picture in Picture slide has no text to transcribe; the prose carries everything it shows. [@tech-scenes p.1209]

## Derived pages

<!-- generated:derived -->
- [Adapt with size classes, not device checks](../wiki/size-classes.md) (updated) · topic · pp.1216-1217
- [Drag and drop](../wiki/drag-and-drop.md) (updated) · topic · pp.1220-1221
- [Multiple windows](../wiki/multiple-windows.md) (updated) · topic · pp.1205-1210, pp.1216-1222
- [NSUserActivity](../wiki/nsuseractivity.md) (updated) · api · pp.1213-1214
- [QLPreviewController and quickLookPreview](../wiki/qlpreviewcontroller.md) · api · p.1210
- [Scenes in SwiftUI](../wiki/multiple-windows-swiftui.md) (updated) · api · pp.1214-1216, pp.1219-1220
- [Scenes in UIKit](../wiki/multiple-windows-uikit.md) (updated) · api · pp.1210-1214
- [Polish an app for iPad](../wiki/polish-for-ipad.md) (updated) · playbook · pp.1205-1221
- [iPad readiness checklist](../wiki/ipad-readiness-checklist.md) (updated) · checklist · pp.1205-1222
<!-- /generated:derived -->
