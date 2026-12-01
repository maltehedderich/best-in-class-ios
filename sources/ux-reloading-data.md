---
type: source
id: ux-reloading-data
title: "Reloading Data"
book: ux
pages: [856, 877]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Reloading Data

Raw text: [raw/chapters/ux-reloading-data.md](../raw/chapters/ux-reloading-data.md) · Digest: [meta/digests/ux-reloading-data.json](../meta/digests/ux-reloading-data.json)

## Summary

Reloading data well means showing a loading indicator and animating the change from empty to loaded, or from old to new content, with a short, quiet effect such as an opacity fade. The chapter ranks reload experiences as bad, better and best, explains how SwiftUI (`animation`, `withAnimation`, `transition`) and UIKit diffable data source snapshots make animated reloads easy, and lists cases where animation should be skipped. It then covers empty data views through `ContentUnavailableView` and `UIContentUnavailableConfiguration`, plus hand-built alternatives for both frameworks. It assumes the reader knows basic SwiftUI state, lists, and UIKit collection or table views with diffable data sources.

## Three Key Takeaways

1. Reloading data properly makes an app feel finished and polished. [@ux-reloading-data p.877]
2. Animating changes with the right APIs is a mark of a best-in-class app. [@ux-reloading-data p.877]
3. Animating a reload is sometimes the wrong choice, so recognize those cases. [@ux-reloading-data p.877]

## Section map

| Section | Page |
|---|---|
| [Core APIs](../raw/chapters/ux-reloading-data.md#p861) | 861 |
| [Tips](../raw/chapters/ux-reloading-data.md#p864) | 864 |
| › [When to Not Animate Reloading Data](../raw/chapters/ux-reloading-data.md#p864) | 864 |
| › [Using “Empty Data” Views](../raw/chapters/ux-reloading-data.md#p866) | 866 |
| [Custom Empty Data Views](../raw/chapters/ux-reloading-data.md#p872) | 872 |
| › [Simplify Reloads in SwiftUI with Implicit Modifiers](../raw/chapters/ux-reloading-data.md#p874) | 874 |
| › [Using Transitions in SwiftUI for Interface Elements](../raw/chapters/ux-reloading-data.md#p875) | 875 |
| › [Remember Your App's Voice](../raw/chapters/ux-reloading-data.md#p876) | 876 |
| [Three Key Takeaways](../raw/chapters/ux-reloading-data.md#p877) | 877 |

## Notes

- The text says the UIKit empty-view sample is in `ReloadingDataFig2ViewController.swift`, but the code comment names `ReloadingDataFig3ViewController.swift`, the file also used for the loading configuration sample. [@ux-reloading-data pp.870-873]
- The sketch that checks `data.isEmpty` with an `if/else` shows `List` in the empty branch and `EmptyView` in the other; the branches are swapped. The `ZStack` sketch next to it is pseudocode with a spaced `isEmpty?`. [@ux-reloading-data pp.872-873]
- The three-tier comparison (bad, better, best) is only visible by running `ReloadingDataFig1.swift`; the figures on pp.857-859 are stills, and the second figure's right phone shows the Bad segment selected. [@ux-reloading-data pp.857-859]
- The text prints `UI ContentUnavailableView` once; the class is `UIContentUnavailableView`, as the later sentence spells it. [@ux-reloading-data pp.866-870]
- The `transition` sample's file name is printed as `ReloadingDataFig6.view`. [@ux-reloading-data p.875]

## Derived pages

<!-- generated:derived -->
- [Empty states](../wiki/empty-states.md) (updated) · topic · pp.866-874
- [Reloading data](../wiki/reloading-data.md) · topic · pp.856-861, pp.864-866, pp.876-877
- [Animating list updates](../wiki/animated-list-updates.md) · api · pp.861-864, pp.874-876
- [Polish a list screen](../wiki/polish-a-list-screen.md) (updated) · playbook · pp.856-877
- [Stress-test a design against real data](../wiki/design-robustness-checklist.md) (updated) · checklist · pp.866-867
<!-- /generated:derived -->
