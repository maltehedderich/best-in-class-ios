---
type: source
id: tech-url-schemes
title: "URL Schemes"
book: tech
pages: [1406, 1419]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# URL Schemes

Raw text: [raw/chapters/tech-url-schemes.md](../raw/chapters/tech-url-schemes.md) · Digest: [meta/digests/tech-url-schemes.json](../meta/digests/tech-url-schemes.json)

## Summary

Custom URL schemes are app-specific URLs (such as `twitter://status?id=...` or the demo's `bic://open?chapter=...`) used to deep link into an app, either from your own app or from other apps. The chapter shows how to open another app's documented scheme with `UIApplication`, how to register your own scheme in Xcode (identifier, scheme name, Editor role), and how to receive and parse incoming URLs in a UIKit scene delegate or a SwiftUI `openURL` handler. The tips cover security (validate every URL, never expose destructive actions), inline Markdown links in SwiftUI `Text` that route to in-app screens, and when Universal Links are the better tool. It assumes familiarity with scene delegates, the SwiftUI app lifecycle and URL query strings.

## Three Key Takeaways

1. Custom URL schemes let you deep link into parts of your app. [@tech-url-schemes p.1419]
2. You can define your own URLs or use other apps' publicly documented schemes to open those apps. [@tech-url-schemes p.1419]
3. Treat incoming URLs as untrusted: consider the security impact and validate every URL you receive. [@tech-url-schemes p.1419]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-url-schemes.md#p1407) | 1407 |
| [Tips](../raw/chapters/tech-url-schemes.md#p1414) | 1414 |
| › [Consider Attack Vectors](../raw/chapters/tech-url-schemes.md#p1414) | 1414 |
| › [Deep Links and Markdown](../raw/chapters/tech-url-schemes.md#p1415) | 1415 |
| › [Universal Links versus Deep Links](../raw/chapters/tech-url-schemes.md#p1417) | 1417 |
| [Three Key Takeaways](../raw/chapters/tech-url-schemes.md#p1419) | 1419 |

## Notes

- The prose says to open a URL with the `openURL` function on `UIApplication`, but every code sample calls `UIApplication.shared.open(_:)` instead. [@tech-url-schemes pp.1407-1411]
- The printed `mailto:` template with subject and body has an unbalanced bracket and a stray `?&` after the address; the book's own text gives no corrected form. [@tech-url-schemes p.1410]
- The text names `com.bestinclassiosapp.codesamples` as an example identifier, while the Xcode screenshot registers the demo app as `com.bestinclass.demoapp`. [@tech-url-schemes pp.1408-1410]
- The app delegate and SwiftUI handling paths are listed but not named or shown; only the scene-based `UIOpenURLContext` route and the `openURL` modifier appear in code. [@tech-url-schemes pp.1408-1416]

## Derived pages

<!-- generated:derived -->
- [Custom URL schemes](../wiki/custom-url-schemes.md) (updated) · topic · pp.1406-1411, pp.1414-1415
- [Universal Links and the site association file](../wiki/universal-links.md) (updated) · topic · pp.1417-1419
- [Handling incoming URLs](../wiki/url-scheme-handling.md) (updated) · api · p.1408, pp.1411-1418
- [Where launches and hand-ins arrive](../wiki/scene-entry-points.md) (updated) · api · pp.1412-1414, p.1416
- [Choose and build a deep-link strategy](../wiki/deep-linking.md) (updated) · playbook · pp.1406-1419
- [Route every entry point through one function](../wiki/route-user-activities.md) (updated) · playbook · pp.1412-1416
- [Privacy and security checklist](../wiki/privacy-and-security-checklist.md) (updated) · checklist · pp.1414-1415
<!-- /generated:derived -->
