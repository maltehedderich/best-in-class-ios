---
type: topic
title: On-demand resources
summary: "Tag assets that are not needed at first launch so they download later and the app stays small. Choose the tag type by when the asset is needed."
aliases: [ODR, Resource Tags, Initial Install tag, Prefetch Tag Order, Only On Demand, app download size, preservation priority]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-on-demand-resources pp.641-646, ux-on-demand-resources pp.649-653]
currency: superseded
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# On-demand resources

> **Superseded.** Apple deprecated On-Demand Resources in iOS 27; new code should use Background Assets asset packs instead of resource tags. See [Since the book](#since-the-book).

On-demand resources (ODR) let you tag assets that the app fetches later, from Apple's servers or your own, so they are not part of the app's binary and do not add to its download [@ux-on-demand-resources p.642]. The book's case: before the launch, the download is the first experience people have of an app, so keep it slim [@ux-on-demand-resources p.641]. Use this page when the app carries videos, tips, levels or other content that people do not need to get started.

## Rules

- Look for assets that are not needed to get started, such as a how-to video, a tips section, the levels of a game the player has not reached, or cooking videos, and make them ODR. [@ux-on-demand-resources pp.641-642; @ux-on-demand-resources p.653]
- Decide which of those assets to download, and above all when. [@ux-on-demand-resources p.653]
- Tag any file that is not executable code; Swift, Objective-C, C and C++ files cannot be ODR assets. Whole asset catalogs can. [@ux-on-demand-resources p.642]
- Treat ODR assets as transient: they last until the system purges them, and then you fetch them again. If you need one permanently once it arrives → save it yourself. [@ux-on-demand-resources p.643]
- Never write code that relies on an ODR asset still being there. [@ux-on-demand-resources p.653]
- Choose the tag type by when the asset is needed (table below). [@ux-on-demand-resources pp.643-644]
- Put a set of images or media into one asset catalog, tag the catalog, and request it all at once, instead of setting up one tag per file. [@ux-on-demand-resources p.649]
- If assets serve something used once, such as onboarding → consider tagging them Initial Install; the book thinks this tag type may be great for it. They arrive with the app, and once onboarding is done they could be purged, so they no longer count against the app's space. [@ux-on-demand-resources pp.649-650]
- Stay under the limits: 512 MB per tag after app slicing, and 20 GB for all stored ODR assets. [@ux-on-demand-resources p.650]
- If some assets must stay around longer than others → give their tag a higher preservation priority. With one tag for everything it does nothing. The call is on [NSBundleResourceRequest](nsbundleresourcerequest.md). [@ux-on-demand-resources p.651]
- Expect a request to fail without a network connection, and handle the size, tag and space errors as well. [@ux-on-demand-resources pp.651-652]

The tag types [@ux-on-demand-resources pp.643-644; @ux-on-demand-resources pp.649-650]:

| Tag type | When it downloads | Use it for |
|---|---|---|
| Initial Install | With the app; it counts toward the download size | Assets needed right away and only for a while, such as onboarding media |
| Prefetch Tag Order | Automatically once the app is installed, in the order you set | not shown |
| Only On Demand | Only when you fetch it in code | What people usually mean by ODR: assets fetched when the app asks |

## How it works

The flow runs end to end in three steps [@ux-on-demand-resources p.643]:

1. Create tags in Xcode. A tag is a plain string. Open the project settings, choose the Resource Tags tab and click "+"; the overview on p.643 places this Resource Tags section "within the project navigator". [@ux-on-demand-resources pp.643-644]
2. Assign assets to a tag, either from the Resource Tags tab or in the asset's inspector under "On Demand Resource Tags". [@ux-on-demand-resources pp.644-646]
3. In code, fetch the assets by tag with `NSBundleResourceRequest`; the steps are on [NSBundleResourceRequest](nsbundleresourcerequest.md). [@ux-on-demand-resources p.643]

One object, `NSBundleResourceRequest`, handles all of ODR: download progress, priorities, low-disk warnings, telling the system you no longer need an asset, and the request itself [@ux-on-demand-resources p.643; @ux-on-demand-resources p.646]. Asset catalogs add App Slicing: when the App Store processes the app, each device downloads only the assets it needs, so a @3x image never reaches a device that cannot show it [@ux-on-demand-resources p.649].

When the system has to free space, it purges tags in order of their preservation priority; tags with a higher priority stay longer [@ux-on-demand-resources p.651].

## Examples

- **The Tips app:** collections of tips with video cards, the kind of rich how-to content that would weigh down an app's binary. [@ux-on-demand-resources p.642]
- **Resource Tags, empty:** the project editor's Resource Tags tab with its "+" button and the filters All and Prefetched. [@ux-on-demand-resources p.644]
- **Adding assets:** the "Choose items to add" sheet, adding `DemoODRCatalog.xcassets` to the tag `DeviceImages`. [@ux-on-demand-resources p.645]
- **The inspector:** "On Demand Resource Tags" lists `DeviceImages` for the asset, a second place to check or set the tag. [@ux-on-demand-resources p.646]

## Pitfalls

- **Not in the book:** how to serve ODR assets from your own servers; p.642 says you can, but not how. [@ux-on-demand-resources p.642]
- **Not in the book:** how to set the order of Prefetch Tag Order tags; the Resource Tags tab only shows a Prefetched filter. [@ux-on-demand-resources p.644]
- **Not in the book:** when or how soon the system purges assets. [@ux-on-demand-resources p.643]

## How to test

- Run the app and open Xcode's Disk Report from the debug navigator: its On Demand Resources table lists each tag with its size and status. [@ux-on-demand-resources p.652]
- Test without a network connection: ODR assets are then out of reach and the request returns an error. [@ux-on-demand-resources p.651]

## Since the book

- **iOS 27:** Apple deprecated On-Demand Resources: `NSBundleResourceRequest` and `Bundle`'s `setPreservationPriority(_:forTags:)` say "Use Background Assets instead". To migrate, set the "Enable On-Demand Resources" build setting to No, remove the ODR tags and the `NSBundleResourceRequest` code, then adopt the Background Assets framework. ([Apple: Background Assets](https://developer.apple.com/documentation/backgroundassets), [Apple: NSBundleResourceRequest](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest), [Apple: setPreservationPriority(_:forTags:)](https://developer.apple.com/documentation/foundation/bundle/setpreservationpriority(_:fortags:)), checked 2026-12-01)
- **iOS 26:** Managed Background Assets replaces the tags with asset packs, each with a JSON manifest that sets a download policy: `essential` downloads as part of the installation, `prefetch` starts during installation and continues in the background, `onDemand` downloads only when your code requests it. Packs can be Apple-hosted (up to 200 GB compressed) or self-hosted, can be updated without a new app build, and can be tested with a local mock server. ([Apple: Creating managed asset packs](https://developer.apple.com/documentation/backgroundassets/creating-managed-asset-packs), [Apple: Background Assets](https://developer.apple.com/documentation/backgroundassets), [Apple: Testing asset packs locally](https://developer.apple.com/documentation/backgroundassets/testing-asset-packs-locally), [Apple: AssetPackManager](https://developer.apple.com/documentation/backgroundassets/assetpackmanager), checked 2026-12-01)

## Related

- [NSBundleResourceRequest](nsbundleresourcerequest.md): checking, requesting and releasing tagged assets in code, priorities, progress and errors
- [Showing onboarding once](onboarding-state.md): why onboarding must not wait for downloads
- [Loading states](loading-states.md): what to show while an asset downloads
- [Testing App Clips and their size](app-clip-testing-and-size.md): another download that must stay small
- Playbooks that use this page: [Build the first-run experience](first-run-experience.md)
