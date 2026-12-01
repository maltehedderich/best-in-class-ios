---
type: source
id: ux-controllers
title: "Controller Considerations"
book: ux
pages: [987, 999]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Controller Considerations

Raw text: [raw/chapters/ux-controllers.md](../raw/chapters/ux-controllers.md) · Digest: [meta/digests/ux-controllers.json](../meta/digests/ux-controllers.json)

## Summary

View controllers can change system chrome such as the status bar, the home indicator, pointer lock and edge-gesture deferral through "preference" overrides. Each preference is a `prefers…` property that the controller overrides, plus a `setNeeds…Update` call that tells UIKit to re-read it. When the app's root is a container such as a navigation controller, the container must forward the decision to the child controller with `childFor…` overrides, and modally presented controllers need `modalPresentationCapturesStatusBarAppearance`. The chapter also covers status bar animation, the SwiftUI `persistentSystemOverlays` modifier, and the advice to hide chrome only for immersive content. It assumes working knowledge of UIKit view controllers, navigation controllers and scene setup.

## Three Key Takeaways

1. View controllers are the basic building block of every UIKit app. [@ux-controllers p.999]
2. UIKit lets you override system behaviors and chrome, but only do so when the context justifies it. [@ux-controllers p.999]
3. These preferences only work when the right controller is in charge of the API in question, so work out which one that is. [@ux-controllers p.999]

## Section map

| Section | Page |
|---|---|
| [The General Flow](../raw/chapters/ux-controllers.md#p988) | 988 |
| [Tips](../raw/chapters/ux-controllers.md#p994) | 994 |
| › [Context is King](../raw/chapters/ux-controllers.md#p994) | 994 |
| › [Animations and the Status Bar](../raw/chapters/ux-controllers.md#p996) | 996 |
| › [SwiftUI](../raw/chapters/ux-controllers.md#p997) | 997 |
| › [Understanding Preferences](../raw/chapters/ux-controllers.md#p998) | 998 |
| [Three Key Takeaways](../raw/chapters/ux-controllers.md#p999) | 999 |

## Notes

- The scene setup code builds the root with `UINavController(rootViewController:)`, while the class defined next is `CustomNavController`; the book keeps both names. [@ux-controllers pp.990-991]
- The first status bar sample is abbreviated and shows only `prefersStatusBarHidden`, though the prose says the full sample file also changes the status bar style (light or dark). [@ux-controllers pp.989-991]
- The prose writes `.persistentSystemOverlays()` with empty parentheses, but the sample passes `.visible` or `.hidden`. [@ux-controllers pp.997-998]
- The status bar animation sample calls `self?.setNeedsStatusBarAppearanceUpdate()` inside the animation closure without showing where `self` is captured. [@ux-controllers pp.996-997]

## Derived pages

<!-- generated:derived -->
- [The status bar and home indicator in design](../wiki/status-bar.md) (updated) · topic · pp.994-996
- [Status bar and home indicator preferences](../wiki/system-chrome-preferences.md) (updated) · api · pp.987-999
<!-- /generated:derived -->
