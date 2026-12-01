---
type: source
id: tech-security
title: "Security and Privacy"
book: tech
pages: [1257, 1275]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Security and Privacy

Raw text: [raw/chapters/tech-security.md](../raw/chapters/tech-security.md) · Digest: [meta/digests/tech-security.json](../meta/digests/tech-security.json)

## Summary

Security and privacy on iOS are a mindset plus a handful of APIs, not one framework. The chapter frames Apple's four privacy pillars (data minimization, on-device processing, transparency and control, security protections) and turns them into tips: re-check permission states on every access (HealthKit as the example), offer tracking controls, set text content types, store secrets with Keychain Services (`SecItemAdd`), gate sensitive screens with Local Authentication (`LAContext`), and audit third-party code. It assumes basic SwiftUI and Info.plist knowledge; UIKit appears only in the `textContentType` and `CLLocationButton` mentions.

## Three Key Takeaways

1. Security and privacy are baseline expectations on iOS. [@tech-security p.1275]
2. Treat all user data as data that needs protection, not only some of it. [@tech-security p.1275]
3. Give users control over all of their data in the app, including a way to export it. [@tech-security p.1275]

## Section map

| Section | Page |
|---|---|
| [Tips](../raw/chapters/tech-security.md#p1262) | 1262 |
| › [Always Check Permission States](../raw/chapters/tech-security.md#p1262) | 1262 |
| › [Offer Tracking Control Settings](../raw/chapters/tech-security.md#p1264) | 1264 |
| › [Use Context Types on Text Controls](../raw/chapters/tech-security.md#p1265) | 1265 |
| › [Store Sensitive Data in the Keychain](../raw/chapters/tech-security.md#p1266) | 1266 |
| › [Local Authentication](../raw/chapters/tech-security.md#p1268) | 1268 |
| › [Don't Add Third Party Code Without Thought](../raw/chapters/tech-security.md#p1273) | 1273 |
| [Three Key Takeaways](../raw/chapters/tech-security.md#p1275) | 1275 |

## Notes

- The sample's `canPerformAuth` checks the biometrics-only policy, but `performAuth` evaluates `.deviceOwnerAuthentication`, which also accepts the device passcode; the prose says whichever method the device has is used. [@tech-security p.1269]
- The printed `SPFig1View` listing repeats the "Recent Transactions" and "Last Purchase" sections twice, which looks like a duplicate in the print. [@tech-security pp.1270-1272]
- The `TextField` line in the text content type sample has an extra closing parenthesis. [@tech-security p.1265]
- Offering data export appears only in the takeaways; no tip covers it. [@tech-security p.1275]

## Derived pages

<!-- generated:derived -->
- [Privacy principles and permissions](../wiki/privacy-principles.md) · topic · pp.1257-1265, pp.1273-1275
- [Text content types](../wiki/text-content-types.md) (updated) · topic · pp.1265-1266
- [Biometric authentication with LAContext](../wiki/lacontext.md) · api · pp.1268-1273
- [Keychain storage](../wiki/keychain.md) · api · pp.1266-1268
- [Privacy and security checklist](../wiki/privacy-and-security-checklist.md) (updated) · checklist · pp.1257-1275
<!-- /generated:derived -->
