---
type: source
id: design-navigation
title: "Navigation"
book: design
pages: [450, 469]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Navigation

Raw text: [raw/chapters/design-navigation.md](../raw/chapters/design-navigation.md) · Digest: [meta/digests/design-navigation.json](../meta/digests/design-navigation.json)

## Summary

Navigation structure on iOS: the three types Apple recommends (hierarchical, flat, and context or experience driven), how they combine, and how to pick one from the shape of the app's content. The chapter argues for stock UIKit and SwiftUI navigation controls, because they give correct push direction, locale handling and back-button behavior for free. Its tips cover adapting navigation to iPadOS with size classes and `UISplitViewController`, keeping a tapped row highlighted until the user pops back, and the limits of chevrons, segmented controls and toolbars. It assumes the reader knows navigation controllers, tab bars, table views and basic size-class vocabulary.

## Three Key Takeaways

The chapter has no takeaways section; the points below come from its TL;DR.

- Navigation should stay in the background; if users notice or talk about it, something is wrong. [@design-navigation p.451]
- Derive the navigation type from the content: hierarchical for one central content type, flat (tab bar) for distinct categories, context-driven for games and similar experiences, and combinations where they fit. [@design-navigation pp.452-457]
- Use the stock UIKit and SwiftUI navigation controls and follow their design; they handle push direction, locale and system gestures. [@design-navigation pp.458-461]
- On iPad, reconsider the structure and branch on size classes, not on the device idiom. [@design-navigation pp.461-464]
- Preserve context and use controls for their purpose: deselect rows on pop, chevrons only for pushes, segmented controls and toolbars for data and actions, not navigation. [@design-navigation pp.464-468]

## Section map

| Section | Page |
|---|---|
| [Types of Navigation](../raw/chapters/design-navigation.md#p451) | 451 |
| [Things to Avoid](../raw/chapters/design-navigation.md#p458) | 458 |
| [Tips](../raw/chapters/design-navigation.md#p461) | 461 |
| › [Consider Revisiting Navigation on iPadOS](../raw/chapters/design-navigation.md#p461) | 461 |
| › [Persist Selections in Hierarchical Navigation](../raw/chapters/design-navigation.md#p464) | 464 |
| › [Choosing your Navigational Means](../raw/chapters/design-navigation.md#p466) | 466 |
| › [Don't use Right Chevrons for Modal Presentations](../raw/chapters/design-navigation.md#p467) | 467 |
| › [A Note on Segment and Toolbars Controls](../raw/chapters/design-navigation.md#p467) | 467 |

## Notes

- The text says navigation bars "push the opposite way" in regions where users read left-to-right, which clashes with the earlier statement that left-to-right locales push content in from the right edge. [@design-navigation p.461]
- The split view controller sample declares `splitVc` but then uses `splitVC`, and writes `. supplementary` with a stray space. [@design-navigation p.462]
- The SwiftUI size-class sample uses `TabView()` and `SplitView()`; the chapter never introduces `SplitView` or says how it is built. [@design-navigation pp.463-464]
- The row-highlight persistence is only demonstrated by screenshots; the text says it is hard to show in prose. [@design-navigation pp.464-465]

## Derived pages

<!-- generated:derived -->
- [Adapt with size classes, not device checks](../wiki/size-classes.md) (updated) · topic · pp.463-464
- [Keeping the selected row highlighted](../wiki/row-selection-on-pop.md) · topic · pp.464-466
- [Navigation bars](../wiki/navigation-bars.md) (updated) · topic · p.467
- [Navigation on iPad](../wiki/navigation-on-ipad.md) (updated) · topic · pp.461-464
- [Navigation structure](../wiki/navigation-structure.md) (updated) · topic · pp.450-461, pp.466-469
- [Tab bars](../wiki/tab-bars.md) (updated) · topic · pp.454-455
- [Transition coordinator](../wiki/uiviewcontrollertransitioncoordinator.md) · api · pp.465-466
- [Choose navigation and bars for an app](../wiki/choose-navigation-and-bars.md) (updated) · playbook · pp.450-469
- [Polish an app for iPad](../wiki/polish-for-ipad.md) (updated) · playbook · pp.461-464
<!-- /generated:derived -->
