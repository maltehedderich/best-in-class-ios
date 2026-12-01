---
type: source
id: tech-app-clips
title: "App Clips"
book: tech
pages: [1018, 1031]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# App Clips

Raw text: [raw/chapters/tech-app-clips.md](../raw/chapters/tech-app-clips.md) · Digest: [meta/digests/tech-app-clips.json](../meta/digests/tech-app-clips.json)

## Summary

App Clips are small slices of an app that download on demand to do one focused task and then steer people toward the full app. The chapter lists the ways a clip is discovered (App Clip Codes, NFC tags, Smart App Banners, Messages, QR codes, Maps, Spotlight), the three parts of a clip, and which frameworks and system features it can use. It shows how the launch URL reaches the clip through `NSUserActivity`, then gives tips on local testing with `_XCAppClipURL` and Local Experiences, checking the apple-app-site-association file with `SWCutil`, measuring and shrinking clip size, an `APPCLIP` compiler flag, and prompting a full-app download with StoreKit. It assumes familiarity with app lifecycle events, user activities, universal links and Xcode schemes.

## Three Key Takeaways

1. A clip is a focused vertical slice of the app. [@tech-app-clips p.1031]
2. Keep the clip light and limited to one job. [@tech-app-clips p.1031]
3. When it makes sense, carry data or sign-in state over from the clip to the full app, and do it carefully. [@tech-app-clips p.1031]

## Section map

| Section | Page |
|---|---|
| [Entry Points](../raw/chapters/tech-app-clips.md#p1019) | 1019 |
| [Anatomy of an App Clip](../raw/chapters/tech-app-clips.md#p1022) | 1022 |
| [How it Works](../raw/chapters/tech-app-clips.md#p1023) | 1023 |
| [Tips](../raw/chapters/tech-app-clips.md#p1025) | 1025 |
| › [Testing App Clips](../raw/chapters/tech-app-clips.md#p1025) | 1025 |
| › [Confirming Universal Link Information](../raw/chapters/tech-app-clips.md#p1027) | 1027 |
| › [Test App Clips Sizes](../raw/chapters/tech-app-clips.md#p1027) | 1027 |
| › [Reducing App Clip Sizes](../raw/chapters/tech-app-clips.md#p1028) | 1028 |
| › [Leverage Compiler Flags](../raw/chapters/tech-app-clips.md#p1029) | 1029 |
| › [Encourage an App Download](../raw/chapters/tech-app-clips.md#p1030) | 1030 |
| [Three Key Takeaways](../raw/chapters/tech-app-clips.md#p1031) | 1031 |

## Notes

- The `#if !APPCLIP` sample closes the block with `#end`; Swift needs `#endif`. [@tech-app-clips p.1030]
- The scheme-editor screenshot also shows an "App Clip Invocation URL" field, which the text does not mention. The text sets the test URL only through the `_XCAppClipURL` environment variable. [@tech-app-clips p.1026]

## Derived pages

<!-- generated:derived -->
- [App Clips](../wiki/app-clips.md) (updated) · topic · pp.1018-1025, pp.1030-1031
- [Universal Links and the site association file](../wiki/universal-links.md) (updated) · topic · p.1025, p.1027
- [Where launches and hand-ins arrive](../wiki/scene-entry-points.md) (updated) · api · pp.1024-1025
- [Testing App Clips and their size](../wiki/app-clip-testing-and-size.md) (updated) · tool · pp.1025-1030
<!-- /generated:derived -->
