---
type: source
id: tech-dark-mode
title: "Dark Mode"
book: tech
pages: [1102, 1115]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Dark Mode

## Summary

Dark Mode support in UIKit and SwiftUI, treated as a user preference for interface brightness that apps must follow. The chapter shows how to read and observe the current style (`UIUserInterfaceStyle`, `UITraitCollection`, the `colorScheme` environment value), and why semantic colors and system controls give most of the support for free. It then covers custom colors (asset catalogs, dynamic color providers), contrast targets, materials and vibrancy, the style flips that occur when an app is backgrounded, elevation, and dark variants of images. It assumes familiarity with semantic colors from the Color chapter of the Design book.

## Three Key Takeaways

1. Dark Mode switches the whole system, including the app, to a darker interface. [@tech-dark-mode p.1115]
2. Stock components and semantic colors deliver most of the support without extra work. [@tech-dark-mode p.1115]
3. Custom colors must adapt to the interface style as well. [@tech-dark-mode p.1115]

## Section map

| Section | Page |
|---|---|
| How it Works (not in this build) | 1104 |
| Tips (not in this build) | 1109 |
| › Leverage Materials (not in this build) | 1109 |
| › Trait Collections and Backgrounding Apps (not in this build) | 1113 |
| › Elevation (not in this build) | 1113 |
| › Don't Forget Images (not in this build) | 1114 |
| Three Key Takeaways (not in this build) | 1115 |

## Notes

- The UIKit sample writes "Light" as the label for any non-light style, while the prose says the label reads "regular" or dark mode. [@tech-dark-mode p.1105]
- The prose names `.systemLabel` as an example of an adaptive `system`-prefixed color, while the code in the same chapter uses `.label`. [@tech-dark-mode p.1107]
- The SwiftUI snippet that picks white or black by `colorScheme` has an unterminated string literal as printed. [@tech-dark-mode p.1109]

## Derived pages

<!-- generated:derived -->
- [Color contrast](../wiki/color-contrast.md) · topic · p.1109
- [Dark Mode](../wiki/dark-mode.md) (updated) · topic · pp.1102-1104, p.1106, pp.1113-1115
- [Materials and vibrancy](../wiki/materials-and-vibrancy.md) (updated) · topic · pp.1109-1113
- [Semantic colors](../wiki/semantic-colors.md) (updated) · topic · p.1104, pp.1106-1109
- [Reading the interface style](../wiki/interface-style.md) (updated) · api · pp.1104-1106, p.1113
- [Dark Mode checklist](../wiki/dark-mode-checklist.md) (updated) · checklist · pp.1102-1115
<!-- /generated:derived -->
