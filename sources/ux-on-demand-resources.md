---
type: source
id: ux-on-demand-resources
title: "On-Demand Resources"
book: ux
pages: [641, 653]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# On-Demand Resources

Raw text: [raw/chapters/ux-on-demand-resources.md](../raw/chapters/ux-on-demand-resources.md) · Digest: [meta/digests/ux-on-demand-resources.json](../meta/digests/ux-on-demand-resources.json)

## Summary

On-demand resources (ODR) let an app tag non-code assets and download them after install, so the initial download stays small. The chapter centers on `NSBundleResourceRequest`: creating tags in Xcode, choosing a tag type, checking for local assets, requesting missing ones and ending access. It also covers loading and preservation priorities, download progress, size limits and the common ODR errors. It assumes basic Xcode asset catalogs and Swift concurrency; samples are given in SwiftUI with a UIKit twin in the sample project.

## Three Key Takeaways

1. Look for assets that are not needed at the start of app use and fetch them later, so the download stays as small as possible. [@ux-on-demand-resources p.653]
2. Decide which of those assets to download and, more importantly, when. [@ux-on-demand-resources p.653]
3. Plan around the ODR asset lifecycle, because the system can purge assets and code must not rely on them still being there. [@ux-on-demand-resources p.653]

## Section map

| Section | Page |
|---|---|
| [Tags](../raw/chapters/ux-on-demand-resources.md#p643) | 643 |
| [Fetching Assets](../raw/chapters/ux-on-demand-resources.md#p646) | 646 |
| [Tips](../raw/chapters/ux-on-demand-resources.md#p649) | 649 |
| › [Use Asset Catalogs](../raw/chapters/ux-on-demand-resources.md#p649) | 649 |
| › [Automatically Prefetch Critical Assets](../raw/chapters/ux-on-demand-resources.md#p649) | 649 |
| › [Be Wary of Limits](../raw/chapters/ux-on-demand-resources.md#p650) | 650 |
| › [Making the Most of Bundle Requests](../raw/chapters/ux-on-demand-resources.md#p650) | 650 |
| › [Preservation Tags](../raw/chapters/ux-on-demand-resources.md#p651) | 651 |
| › [Debugging On Demand Resource States](../raw/chapters/ux-on-demand-resources.md#p651) | 651 |
| [Three Key Takeaways](../raw/chapters/ux-on-demand-resources.md#p653) | 653 |

## Notes

- The sample type is spelled `ORDAssetFetch` in the code while the file is named `ODRAssetFetch.swift` (a typo in the type name). [@ux-on-demand-resources p.647]
- The prose says to call `endAccessingResources()` only after a network fetch, and the sample does so before it loads the image from the catalog. [@ux-on-demand-resources pp.647-648]
- The SwiftUI sample is split across a page break and the book warns it has no error handling. [@ux-on-demand-resources pp.648-649]

## Derived pages

<!-- generated:derived -->
- [On-demand resources](../wiki/on-demand-resources.md) (superseded) · topic · pp.641-646, pp.649-653
- [NSBundleResourceRequest](../wiki/nsbundleresourcerequest.md) (superseded) · api · pp.646-652
<!-- /generated:derived -->
