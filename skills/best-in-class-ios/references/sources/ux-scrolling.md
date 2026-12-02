---
type: source
id: ux-scrolling
title: "Scrolling Performance"
book: ux
pages: [653, 675]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Scrolling Performance

## Summary

Smooth scrolling depends on finishing each frame inside the render loop's deadline (8.33 ms on 120 Hz displays) on the main thread, and a missed deadline shows up as a hitch. The chapter explains that loop and its three phases, then gives a list of tips: keep work off the main queue, use the prefetching and cell-reuse machinery of collection and table views, prefer lazy stacks in SwiftUI, avoid costly computed properties, split large text, weigh Auto Layout against manual layout with cached heights, use opaque backgrounds, and downsample images before display. It also introduces two diagnostic tools, the Simulator's Color Blended Layers option and the Animation Hitches template in Instruments. It assumes working knowledge of UIKit lists, SwiftUI views and basic Grand Central Dispatch.

## Three Key Takeaways

1. Smooth scrolling is arguably the most important ingredient of a good iOS user experience. [@ux-scrolling p.675]
2. It is hard to get right because so many different things can degrade it. [@ux-scrolling p.675]
3. Knowing what to avoid lets Apple's capable APIs deliver smooth scrolling. [@ux-scrolling p.675]

## Section map

| Section | Page |
|---|---|
| How Rendering Works (not in this build) | 655 |
| Tips (not in this build) | 658 |
| › Blocking the Main Queue (not in this build) | 658 |
| › Leverage Collection and Table Views APIs (not in this build) | 660 |
| › Lazy VStack and HStack (not in this build) | 662 |
| › Avoid Expensive Computed Properties in SwiftUI (not in this build) | 664 |
| › Text Measurement (not in this build) | 665 |
| › Interface Layout Techniques (not in this build) | 666 |
| › Background Choices (not in this build) | 668 |
| › Animation Hitch Instrument (not in this build) | 670 |
| › Image Decoding (not in this build) | 671 |
| Three Key Takeaways (not in this build) | 675 |

## Notes

- The sample that hops back to the main queue is printed as `DispatchQueue.global.main.async`; the prose says the interface must be updated on the main queue. [@ux-scrolling p.658]
- The collection view property is printed `prefetchDatasource` in the prose (digest keeps the printed spelling). [@ux-scrolling p.660]
- The prose calls the downsampling functions "Core Image APIs", while the sample calls `CGImageSource…` functions. [@ux-scrolling p.673]
- The decoded size of the 1718 x 2048 image is given as about 14 MB in the prose and as 13.42 MB in the calculation. [@ux-scrolling p.672]

## Derived pages

<!-- generated:derived -->
- [Cell layout cost and blended layers](../wiki/cell-layout-and-blending.md) (updated) · topic · pp.666-670
- [Image decoding and downsampling](../wiki/image-downsampling.md) · topic · pp.671-675
- [Prefetching, cell reuse and lazy stacks](../wiki/list-prefetching-and-lazy-stacks.md) (updated) · topic · pp.660-664
- [Scrolling performance](../wiki/scrolling-performance.md) (updated) · topic · pp.653-660, pp.664-666, pp.670-671
- [Polish a list screen](../wiki/polish-a-list-screen.md) (updated) · playbook · pp.660-664
- [Launch and scrolling performance checklist](../wiki/performance-checklist.md) (updated) · checklist · pp.653-675
<!-- /generated:derived -->
