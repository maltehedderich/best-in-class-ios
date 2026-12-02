---
type: source
id: ux-sf-symbols
title: "SF Symbols"
book: ux
pages: [945, 968]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# SF Symbols

## Summary

SF Symbols are Apple's bundled vector icon set, which is sized and styled through font APIs instead of image frames. The chapter covers weights, variants, localization, the five rendering modes (monochrome, hierarchical, palette, multicolor, automatic) and variable fills, then gives side-by-side UIKit and SwiftUI recipes for each. The tips cover the SF Symbols app, sizing with fonts, variable-value loading indicators, reserved symbols, SwiftUI-only conveniences such as `Label` and `symbolVariant`, symbol effect animations and magic replace. It assumes the reader knows `Image` and `UIImage` and basic SwiftUI modifiers.

## Three Key Takeaways

1. SF Symbols are the best way to bring iconography into an iOS app. [@ux-sf-symbols p.968]
2. Use the available styles, fills and variable colors to make an interface distinctive yet recognizable. [@ux-sf-symbols p.968]
3. Symbols respond to accessibility features automatically, which makes them a safe default. [@ux-sf-symbols p.968]

## Section map

| Section | Page |
|---|---|
| Details, Details, Details (not in this build) | 947 |
| Understanding Rendering Modes (not in this build) | 949 |
| Variable Fills (not in this build) | 951 |
| Basic Usage (not in this build) | 953 |
| SF Symbols Recipes (not in this build) | 955 |
| Tips (not in this build) | 959 |
| › Start with the SF Symbols App (not in this build) | 959 |
| › Sizing Symbols Correctly (not in this build) | 960 |
| › Using Symbols for Loading States (not in this build) | 961 |
| › Check for Reserved Symbols (not in this build) | 963 |
| › SwiftUI APIs (not in this build) | 963 |
| › Animating SFSymbols (not in this build) | 964 |
| › Magic Replace (not in this build) | 966 |
| Three Key Takeaways (not in this build) | 968 |

## Notes

- The Xcode symbol browser shortcut is printed with a stray period (`⌘ + ⇧ +. L`); the intended keys are probably ⌘⇧L. [@ux-sf-symbols p.953]
- The weight and variant listings (`SFSymbolsFig3View.swift`, `SFSymbolsFig2View.swift`) are only referenced; the chapter shows screenshots of the result and no code for them. The effect demos in `SFSymbolsFig4View.swift` are likewise not shown. [@ux-sf-symbols pp.947-949; @ux-sf-symbols p.966]
- The effect list names `.replace.magic`, but the magic replace sample uses `.contentTransition(.symbolEffect)` and a variable called `showSmartReplace`; the chapter does not connect the two spellings. [@ux-sf-symbols pp.965-966]

## Derived pages

<!-- generated:derived -->
- [SF Symbols](../wiki/sf-symbols.md) (updated) · topic · pp.945-949, pp.953-955, pp.959-961, pp.963-964, p.968
- [SF Symbols rendering modes](../wiki/sf-symbols-rendering-modes.md) (updated) · topic · pp.949-951, pp.955-958
- [Text direction and length across languages](../wiki/text-direction-and-length.md) (updated) · topic · pp.947-948
- [Variable-value symbols](../wiki/sf-symbols-variable-value.md) (updated) · topic · pp.951-953, pp.958-959, pp.961-963
- [symbolEffect and magic replace](../wiki/symboleffect.md) (updated) · api · pp.964-968
- [Localize an app](../wiki/localize-an-app.md) (updated) · playbook · p.947
<!-- /generated:derived -->
