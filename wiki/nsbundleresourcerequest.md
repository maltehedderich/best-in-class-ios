---
type: api
title: NSBundleResourceRequest
summary: "Check whether tagged assets are already local, request the missing ones with a priority, load them as if bundled, then end access."
aliases: [NSBundleResourceRequest, conditionallyBeginAccessingResources, beginAccessingResources, endAccessingResources, loadingPriority, NSBundleResourceRequestLoadingPriorityUrgent, setPreservationPriority, NSBundleOnDemandResourceExceededMaximumSizeError, NSBundleOnDemandResourceInvalidTagError, NSBundleOnDemandResourceOutOfSpaceError]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-on-demand-resources pp.646-652]
currency: superseded
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# NSBundleResourceRequest

> **Superseded.** `NSBundleResourceRequest` is deprecated in iOS 27; Apple's replacement is Background Assets (`AssetPackManager`). See [Since the book](#since-the-book).

The class that does all the work for on-demand resources: you create it with a set of tags, and it tells you when the tagged assets are on the device [@ux-on-demand-resources pp.646-648]. It does not hand you the assets; once it says they are there, you load them as if they had shipped with the app [@ux-on-demand-resources p.648]. When and why to use ODR is on [On-demand resources](on-demand-resources.md).

## When to use

- If code needs assets that carry an ODR tag → create a request with their tags before you load them. [@ux-on-demand-resources pp.647-648]
- If the assets may already be on the device → check with `conditionallyBeginAccessingResources()` first, and request only when that returns `false`. [@ux-on-demand-resources p.648]
- If an asset should take precedence over others → raise `loadingPriority`; the book's sample does. [@ux-on-demand-resources p.650]
- If you show a download indicator or progress bar → observe the request's `progress`. [@ux-on-demand-resources p.651]
- If one tag should outlive the others when space runs low → set its preservation priority on `Bundle.main`. [@ux-on-demand-resources p.651]

## Setup

The request finds assets by tag, so the tags must exist and hold assets first; creating them in Xcode is on [On-demand resources](on-demand-resources.md#how-it-works). The book's demo project ships an asset catalog already tagged, in its "On Demand Resources" folder [@ux-on-demand-resources p.647].

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `NSBundleResourceRequest(tags:)` | initializer | A request for the assets of the given tags | [@ux-on-demand-resources p.647] |
| `conditionallyBeginAccessingResources()` | method, awaited, returns `Bool` | Whether the tagged assets are already on the device | [@ux-on-demand-resources pp.647-648] |
| `beginAccessingResources()` | method, `try await` | Requests the tagged assets when they are not local | [@ux-on-demand-resources pp.647-648] |
| `endAccessingResources()` | method | Ends the request; the book calls it after a download from the network | [@ux-on-demand-resources p.648] |
| `loadingPriority` | property, a double from 0.0 to 1.0 | How much precedence the download gets; the default is 0.5 | [@ux-on-demand-resources p.650] |
| `NSBundleResourceRequestLoadingPriorityUrgent` | constant | The highest loading priority; maps to 1.0 | [@ux-on-demand-resources p.650] |
| `progress` | property, a `Progress` object | Download progress, for example its `fractionCompleted` | [@ux-on-demand-resources p.651] |
| `Bundle.main.setPreservationPriority(_:forTags:)` | method of `Bundle`, 0 to 1 | Tags with a higher priority are purged later | [@ux-on-demand-resources p.651] |
| `NSBundleOnDemandResourceExceededMaximumSizeError` | error | The app is at or over the ODR size limits | [@ux-on-demand-resources p.652] |
| `NSBundleOnDemandResourceInvalidTagError` | error | The tag does not exist, most likely a typo in the request | [@ux-on-demand-resources p.652] |
| `NSBundleOnDemandResourceOutOfSpaceError` | error | The device lacks the space for the asset | [@ux-on-demand-resources p.652] |
| no network | error, name not shown | The assets cannot be reached without a connection | [@ux-on-demand-resources p.651] |

## Example

The book's helper, in five steps: create the request with the tags, check whether they are local, if so load the asset as if it were bundled, if not request it, and end the request when you had to fetch it from the network [@ux-on-demand-resources pp.647-648]; [full listing](../raw/chapters/ux-on-demand-resources.md#p647).

```swift
// Adapted from [@ux-on-demand-resources p.647]
struct ODRAssetFetch {
    enum AssetTag: String { case images = "DeviceImages" }
    func fetchAssetWith(tag assetTag:AssetTag) async throws -> UIImage {
        let bundleResource = NSBundleResourceRequest(tags: [assetTag.rawValue])
        let hasResourceLocally: Bool = await bundleResource.conditionallyBeginAccessingResources()
        if hasResourceLocally {
            return imageFromCatalog()
        }
        do {
            bundleResource.loadingPriority = NSBundleResourceRequestLoadingPriorityUrgent
            try await bundleResource.beginAccessingResources()
            bundleResource.endAccessingResources()
            return imageFromCatalog()
        }
    }
    private func imageFromCatalog() -> UIImage {
        return UIImage(named: "DemoImage") ?? UIImage()
    }
}
```

The cited pages print no UIKit caller; the book says the sample project has one [@ux-on-demand-resources p.648].

### SwiftUI

A view starts the fetch when it appears and shows a placeholder until the image arrives [@ux-on-demand-resources pp.648-649]; [full listing](../raw/chapters/ux-on-demand-resources.md#p648).

```swift
// Adapted from [@ux-on-demand-resources pp.648-649]
struct ODRAssetFetchFig1View: View {
    private let odrFetch: ODRAssetFetch = ODRAssetFetch()
    @State var image: UIImage? = nil

    var body: some View {
        VStack {
            if let img = image {
                Image(uiImage: img) // …
            } else {
                Text("Loading Asset...") // …
            }
        }
        .onAppear {
            Task {
                self.image = try await odrFetch.fetchAssetWith(tag: .images)
            }
        }
    }
}
```

To drive a progress bar, the book subscribes to the request's progress with Combine [@ux-on-demand-resources p.651]:

```swift
let sub = bundleResource.progress.publisher(for: \.fractionCompleted).sink { progress in
    // Udpate UI
}
```

To keep one tag longer than others [@ux-on-demand-resources p.651]:

```swift
// 0 to 1
Bundle.main.setPreservationPriority(1.0, forTags: "MyTag")
```

## Gotchas

- The request only informs; it never returns the asset. Load it the usual way, such as `UIImage(named:)`, once the request says it is there. [@ux-on-demand-resources p.648]
- The prose says to call `endAccessingResources()` at the end, and only if the asset had to come from the network; the sample calls it right after `beginAccessingResources()`, before it loads the image. The local path never calls it. The Example keeps the book's order. [@ux-on-demand-resources pp.647-648]
- The sample handles no errors: its `do` block has no `catch`, and the view's `Task` uses `try await` without one. The book says to add error handling before you reuse it. [@ux-on-demand-resources p.647; @ux-on-demand-resources p.649]
- The book prints the type as `ORDAssetFetch`, in its declaration and in the view; its file is `ODRAssetFetch.swift`. The Example uses `ODRAssetFetch`. [@ux-on-demand-resources pp.647-648]
- Preservation priority does nothing when every asset shares one tag. [@ux-on-demand-resources p.651]
- `setPreservationPriority` gets a single string for `forTags:`, while the request on p.647 takes its tags as an array literal. The preservation call probably needs a collection too. Not compiled here. [@ux-on-demand-resources p.647; @ux-on-demand-resources p.651]
- **Not in the book:** the API behind the low-disk warnings that p.646 says the request can check, and the name of the no-network error. [@ux-on-demand-resources p.646; @ux-on-demand-resources p.651]
- **Not in the book:** where to keep the Combine subscription `sub`, and how to retry after an error. [@ux-on-demand-resources p.651]

## Since the book

- **iOS 27:** `NSBundleResourceRequest`, its members and `NSBundleResourceRequestLoadingPriorityUrgent` are deprecated: "Use Background Assets instead". The documented range of `loadingPriority` (0.0 to 1.0, default 0.5) is unchanged. In Background Assets, `AssetPackManager` (iOS 26) does the work: `ensureLocalAvailability(of:requireLatestVersion:)` downloads a pack if needed, `statusUpdates(forAssetPackWithID:)` reports progress, `contents(at:searchingInAssetPackWithID:options:)` reads a file and `remove(assetPackWithID:)` deletes a pack. In iOS 27 you get the pack from the manager's `manifest`, since `assetPack(withID:)` on the manager is deprecated. ([Apple: NSBundleResourceRequest](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest), [Apple: AssetPackManager](https://developer.apple.com/documentation/backgroundassets/assetpackmanager), [Apple: Downloading Apple-hosted asset packs](https://developer.apple.com/documentation/backgroundassets/downloading-apple-hosted-asset-packs), [Apple: loadingPriority](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest/loadingpriority), [Apple: assetPack(withID:)](https://developer.apple.com/documentation/backgroundassets/assetpackmanager/assetpack(withid:)), checked 2026-12-01)
- **Book gap:** The system does not purge a tag's resources while a request manages it. Call `endAccessingResources()` as soon as you have finished using the resources, and only after the begin callback has completed; deallocating the request ends access too. If `conditionallyBeginAccessingResources()` reports the resources are there, do not call `beginAccessingResources()`. ([Apple: NSBundleResourceRequest](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest), [Apple: endAccessingResources()](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest/endaccessingresources()), [Apple: conditionallyBeginAccessingResources](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest/conditionallybeginaccessingresources(completionhandler:)), checked 2026-12-01)
- **Book gap:** The low-disk warning is the `NSBundleResourceRequestLowDiskSpace` notification: release resources you do not need with `endAccessingResources()`, or a backgrounded app may be terminated. `setPreservationPriority(_:forTags:)` is declared with `forTags` as a `Set<String>`. Both are deprecated with the rest of ODR. ([Apple: NSBundleResourceRequestLowDiskSpace](https://developer.apple.com/documentation/foundation/nsnotification/name-swift.struct/nsbundleresourcerequestlowdiskspace), [Apple: setPreservationPriority(_:forTags:)](https://developer.apple.com/documentation/foundation/bundle/setpreservationpriority(_:fortags:)), checked 2026-12-01)

## Related

- [On-demand resources](on-demand-resources.md): what to tag, the tag types, limits and the Disk Report
- [Progress, ProgressView and UIProgressView](progress.md): showing a `Progress` object in a progress bar
- [Loading states](loading-states.md): what to show while an asset downloads
