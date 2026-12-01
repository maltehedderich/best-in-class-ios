---
type: source
id: ux-loading-states
title: "Loading States"
book: ux
pages: [722, 736]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Loading States

Raw text: [raw/chapters/ux-loading-states.md](../raw/chapters/ux-loading-states.md) · Digest: [meta/digests/ux-loading-states.json](../meta/digests/ux-loading-states.json)

## Summary

Loading feedback for network fetches and large data loads: when to show determinate progress, when a spinner is enough, and which system control fits each case (progress bar, refresh control, activity indicator). It sets three goals for any loading interface (informational, sensible, truthful) and adds tips on chunking work to get measurable progress, adding text once a load drags on, writing readable labels, and avoiding loading in the first place through background updates. It is wary of skeleton placeholders and prefers system controls over custom loading screens. The code models progress with Foundation's `Progress`, bound to `ProgressView` in SwiftUI and `UIProgressView` in UIKit. It assumes basic SwiftUI and UIKit and some familiarity with Combine.

## Three Key Takeaways

1. Know both loading styles, determinate and indeterminate, and choose between them on purpose. [@ux-loading-states p.736]
2. Whichever style you pick, hold it to the three goals: informational, sensible and truthful. [@ux-loading-states p.736]
3. Reach for the system loading controls rather than custom ones; custom experiences suit games better. [@ux-loading-states p.736]

## Section map

| Section | Page |
|---|---|
| [Loading Controls](../raw/chapters/ux-loading-states.md#p725) | 725 |
| › [Progress Bars](../raw/chapters/ux-loading-states.md#p725) | 725 |
| › [Refresh Control](../raw/chapters/ux-loading-states.md#p726) | 726 |
| › [Activity Indicators](../raw/chapters/ux-loading-states.md#p727) | 727 |
| › [Custom Loading Controls or Experiences](../raw/chapters/ux-loading-states.md#p728) | 728 |
| [Handling Failures and Empty States](../raw/chapters/ux-loading-states.md#p728) | 728 |
| [Tips](../raw/chapters/ux-loading-states.md#p729) | 729 |
| › [Determinate versus Indeterminate Loading](../raw/chapters/ux-loading-states.md#p729) | 729 |
| › [The “Skeleton UI” Approach](../raw/chapters/ux-loading-states.md#p730) | 730 |
| › [Indicate if Loading is Long Winded](../raw/chapters/ux-loading-states.md#p732) | 732 |
| › [Use Human Language](../raw/chapters/ux-loading-states.md#p732) | 732 |
| › [Leverage Background Updates](../raw/chapters/ux-loading-states.md#p733) | 733 |
| › [Modeling Progress in Code](../raw/chapters/ux-loading-states.md#p733) | 733 |
| [Three Key Takeaways](../raw/chapters/ux-loading-states.md#p736) | 736 |

## Notes

- The section "Handling Failures and Empty States" breaks off after one unfinished sentence at the page end, and the next printed page starts the Tips; the chapter gives no guidance on failures or empty states beyond the intro line that loading will fail and must be reported gracefully. [@ux-loading-states p.722; @ux-loading-states pp.728-729]
- The Tips set several thresholds that do not line up exactly: determinate loading is "the only way" past 10 seconds, indeterminate is fine for loads of "a few seconds", and extra text is advised after about 5 seconds. [@ux-loading-states p.724; @ux-loading-states p.729; @ux-loading-states p.732]
- The delayed-label snippet calls `loader.begin()` and reads `loader.isLoading` without `self` inside a closure, while the `Loader` shown later has `start()` and no such property; treat it as a sketch, not compilable code. [@ux-loading-states pp.732-733]
- Printed spellings "determinant" and "indeterminant" appear for the determinate/indeterminate terms. [@ux-loading-states pp.723-724]

## Derived pages

<!-- generated:derived -->
- [Dates, numbers and plurals in copy](../wiki/formatting-dates-numbers-plurals.md) · topic · pp.732-733
- [Empty states](../wiki/empty-states.md) (updated) · topic · pp.728-729
- [Loading controls](../wiki/loading-controls.md) (updated) · topic · pp.725-728
- [Loading states](../wiki/loading-states.md) (updated) · topic · pp.722-725, pp.728-733
- [Widgets](../wiki/widgets.md) (updated) · topic · p.731
- [Progress, ProgressView and UIProgressView](../wiki/progress.md) (updated) · api · pp.733-736
- [Polish a list screen](../wiki/polish-a-list-screen.md) (updated) · playbook · pp.722-733
<!-- /generated:derived -->
