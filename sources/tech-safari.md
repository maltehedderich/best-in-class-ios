---
type: source
id: tech-safari
title: "Safari Services"
book: tech
pages: [1275, 1291]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Safari Services

Raw text: [raw/chapters/tech-safari.md](../raw/chapters/tech-safari.md) · Digest: [meta/digests/tech-safari.json](../meta/digests/tech-safari.json)

## Summary

Safari Services and `SFSafariViewController` give an app an in-app Safari browser that users already know and trust, replacing hand-built web views that imitate Safari. The chapter shows how to present it from UIKit and, through a `UIViewControllerRepresentable` wrapper, from SwiftUI. It covers modal presentation, `SFSafariViewController.Configuration`, tint colors, connection prewarming, the delegate and URL entry fields. It closes with the case against custom browsers and the App Store risk of hiding the Safari view. Readers need basic UIKit presentation and SwiftUI view-representable wrapping.

## Three Key Takeaways

1. Use `SFSafariViewController` to offer web viewing inside an app. [@tech-safari p.1291]
2. Outside of tracking, there are few reasons to build a custom browsing experience. [@tech-safari p.1291]
3. Present it modally and never inside another navigation controller. [@tech-safari p.1291]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-safari.md#p1276) | 1276 |
| [Tips](../raw/chapters/tech-safari.md#p1282) | 1282 |
| › [Configuration Options](../raw/chapters/tech-safari.md#p1282) | 1282 |
| › [Preloading Content](../raw/chapters/tech-safari.md#p1285) | 1285 |
| › [Use Safari View Controller's Delegate](../raw/chapters/tech-safari.md#p1286) | 1286 |
| › [Make URL Entry Easy](../raw/chapters/tech-safari.md#p1287) | 1287 |
| › [Avoid Building Custom Browsers](../raw/chapters/tech-safari.md#p1289) | 1289 |
| › [Don't Obscure the Safari Browser](../raw/chapters/tech-safari.md#p1290) | 1290 |
| [Three Key Takeaways](../raw/chapters/tech-safari.md#p1291) | 1291 |

## Notes

- The navigation-link example presents `SafariWebView`, but the wrapper defined in the chapter is `SafariBrowserView`. [@tech-safari pp.1279-1281]
- The `Identifiable` extension on `URL` returns a fresh UUID on every `id` access, so the id is not stable. The `fullScreenCover(item:)` sample relies on it. [@tech-safari p.1279]
- The UIKit sample constrains `urlTF.heightAnchor` to itself, which is not a meaningful constraint. [@tech-safari p.1277]
- The effect of custom bar and control tint colors is shown only in an image; the text gives no color values. [@tech-safari p.1285]

## Derived pages

<!-- generated:derived -->
- [In-app browsing with Safari](../wiki/safari-view-controller.md) (updated) · topic · pp.1275-1276, pp.1280-1282, pp.1289-1291
- [Text content types](../wiki/text-content-types.md) (updated) · topic · pp.1287-1289
- [SFSafariViewController](../wiki/sfsafariviewcontroller.md) (updated) · api · pp.1276-1280, pp.1282-1289
- [Wrapping UIKit controllers and views for SwiftUI](../wiki/uiviewcontrollerrepresentable.md) (updated) · api · pp.1278-1280
- [Privacy and security checklist](../wiki/privacy-and-security-checklist.md) (updated) · checklist · p.1290
<!-- /generated:derived -->
