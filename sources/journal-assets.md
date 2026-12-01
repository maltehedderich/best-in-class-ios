---
type: source
id: journal-assets
title: "Development Assets"
book: journal
pages: [1453, 1456]
frameworks: [swiftui]
ingested: 2026-11-30
---

# Development Assets

Raw text: [raw/chapters/journal-assets.md](../raw/chapters/journal-assets.md) · Digest: [meta/digests/journal-assets.json](../meta/digests/journal-assets.json)

## Summary

Development asset catalogs hold images, mock JSON and raw data files that only matter while building and previewing, and Xcode leaves them out of archived builds. The chapter shows where the default catalog (Preview Assets inside Preview Content) lives, how to add one to an existing project or new target, and how to load its contents with `Image` and `NSDataAsset`. It assumes the reader uses Xcode Previews and SwiftUI and keeps mocks and test data for them.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- A development asset catalog stores preview and test content that Xcode drops when the app is archived, so it adds nothing to the shipped bundle. [@journal-assets pp.1453-1455]
- New Xcode projects include one by default; an existing project or new target gets one under the target's General settings, Development Assets. [@journal-assets pp.1454-1455]
- Its contents load like any asset (`Image("name")`), and it can also hold mock .json files and raw data loaded with `NSDataAsset`. [@journal-assets pp.1455-1456]
- Catalogs are configured per target; the book's habit is to reference them only from `#Preview` code. [@journal-assets p.1456]

## Section map

The chapter has no sections in `raw/toc.yaml`.

## Derived pages

<!-- generated:derived -->
- [Development assets](../wiki/development-assets.md) · tool · pp.1453-1456
<!-- /generated:derived -->
