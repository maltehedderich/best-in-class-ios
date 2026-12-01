---
type: tool
title: "Development assets"
summary: "Put preview images, mock JSON and test files in a development asset catalog. Xcode leaves it out of archives, so none of it ships."
aliases: ["Preview Assets", "Preview Content", "Development Assets", "NSDataAsset", "mock data for previews"]
domains: [tooling]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: ["journal-assets pp.1453-1456"]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Development assets

A development asset catalog is an asset catalog that Xcode ignores when it archives the app, so what you put in it never ships. The book uses it for realistic preview content: images, mock JSON and test files. [@journal-assets pp.1453-1456]

## When to use

- If a preview needs realistic images or media → put them in the development asset catalog and load them like any asset. [@journal-assets pp.1454-1455]
- If a preview or test needs mock `.json` for a `Codable` model, or a raw data file → keep that file there too. [@journal-assets pp.1455-1456]
- If you want the app binary to stay small → keep preview-only content out of the main catalog. [@journal-assets p.1456]

## Setup

1. A new Xcode project has one by default: Preview Assets, inside the Preview Content group. [@journal-assets pp.1453-1454]
2. An existing project, or a new target without one, can add it in the target's General settings, in the Development Assets section near the bottom. [@journal-assets pp.1454-1455]
3. The catalogs are configured per target. [@journal-assets p.1456]

## Usage

Load an image from the catalog as you would any asset [@journal-assets p.1455]:

```swift
Image("MyDevAssetName")
```

Load raw data, such as the book's local `.gif` for testing `.gif` handling code [@journal-assets pp.1455-1456]:

```swift
let gifData = NSDataAsset(name: "Dev_Gif", bundle: .module)!.data
```

The book's habit is to reference development assets only from preview code [@journal-assets p.1456]:

```swift
#Preview {
    Image("MyDevAssetName")
}
```

## Reading the result

| What happens | What it means | What to do | Page |
|---|---|---|---|
| The archive build runs | Xcode ignores development asset catalogs, and strips them from the bundle | Nothing; none of it reaches production | [@journal-assets pp.1455-1456] |

## Tips

- Add as many preview assets as you want while developing; the book's point is that nothing reaches users. [@journal-assets p.1456]
- Previews replaced the code, build, run and navigate loop, which is why mock data and test assets matter more now. [@journal-assets p.1453]
- **Not in the book:** what happens when code that ships loads a development asset; the book only says it references them from `#Preview` code as a habit. [@journal-assets p.1456]

## Since the book

- **Book gap:** Development Assets is the `DEVELOPMENT_ASSET_PATHS` build setting: files and directories used only for development, which archive and install builds exclude. `NSDataAsset(name:bundle:)` returns `nil` when it finds no data set, so code that ships must not count on one. ([Apple: Build settings reference](https://developer.apple.com/documentation/xcode/build-settings-reference), [Apple: init(name:bundle:)](https://developer.apple.com/documentation/uikit/nsdataasset/init(name:bundle:)), [Apple: Adding previews to your interface files](https://developer.apple.com/documentation/xcode/adding-previews-to-your-interface-files), checked 2026-12-01)

## Related

- [Developer tooling](developer-tooling.md): the other developer-facing tool pages
- [Testing Dynamic Type](dynamic-type-testing.md): previews at other sizes
- [Xcode schemes](xcode-schemes.md): schemes per action, and extra schemes for a language or a store
