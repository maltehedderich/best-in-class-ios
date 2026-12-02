---
type: source
id: ux-haptics
title: "Haptics"
book: ux
pages: [802, 812]
frameworks: [uikit]
ingested: 2026-11-30
---

# Haptics

## Summary

Haptic feedback gives an app a physical response, and the stock UIKit feedback generators cover most needs in three families: impact (five force levels), notification (success, warning, error) and selection (one pattern). The chapter explains which interaction suits which family, points to Core Haptics and AHAP files for custom patterns, and shows a small `Haptics` wrapper struct with a user-defaults opt-out. Tips cover not skipping iPad, being sparing with haptics on buttons, and keeping haptics optional. It assumes basic UIKit and a feel for where an interface needs reinforcement.

## Three Key Takeaways

1. Haptics bridge a digital interaction to its real-world physical counterpart. [@ux-haptics p.812]
2. Custom haptic patterns are possible (the takeaway names Core Audio), but the stock haptics suit most needs. [@ux-haptics p.812]
3. Haptics should support interactions and never overpower them. [@ux-haptics p.812]

## Section map

| Section | Page |
|---|---|
| Types of Feedback (not in this build) | 805 |
| › Impact (not in this build) | 805 |
| › Notification (not in this build) | 806 |
| › Selection (not in this build) | 807 |
| Core Haptics (not in this build) | 807 |
| Tips (not in this build) | 808 |
| › Don't Skip iPad (not in this build) | 808 |
| › The Button Question (not in this build) | 808 |
| › Haptics Wrapper (not in this build) | 809 |
| › Make Haptics Optional (not in this build) | 810 |
| Three Key Takeaways (not in this build) | 812 |

## Notes

- The second takeaway names Core Audio as the tool for custom haptic patterns, while the Core Haptics section names Core Haptics and `CHHapticEngine`. The takeaway is probably a slip. [@ux-haptics pp.807-812]
- The opt-out sample calls `AppPrefs.hapticsEnabled()`, an app-defined helper the chapter does not show. [@ux-haptics p.810]

## Derived pages

<!-- generated:derived -->
- [Haptics](../wiki/haptics.md) · topic · pp.802-805, pp.807-809, pp.810-812
- [Feedback generators](../wiki/haptic-feedback-generators.md) (updated) · api · pp.805-807, pp.809-811
<!-- /generated:derived -->
