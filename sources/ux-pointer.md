---
type: source
id: ux-pointer
title: "The Pointer on iPadOS"
book: ux
pages: [897, 913]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# The Pointer on iPadOS

Raw text: [raw/chapters/ux-pointer.md](../raw/chapters/ux-pointer.md) · Digest: [meta/digests/ux-pointer.json](../meta/digests/ux-pointer.json)

## Summary

The iPadOS pointer is a fingertip-sized circle that morphs into the elements it hovers over, and stock controls already get most of its behavior for free. The chapter centers on UIKit's UIPointerInteraction, UIPointerInteractionDelegate, UIPointerStyle and UIPointerShape, and on SwiftUI's hoverEffect and onHover. It covers the highlight, lift, hover and automatic effects, custom shapes, band selection, revealing elements on hover and Simulator testing. It assumes the reader knows UIKit views, buttons and collection views, and that the work is mostly auditing padding and custom controls.

## Three Key Takeaways

1. The iPadOS pointer is its own input mechanism, built for touch, and not a ported desktop mouse pointer. [@ux-pointer p.913]
2. Apply pointer effects with care, and check where defaults look wrong. [@ux-pointer p.913]
3. Lower-level APIs for custom pointer shapes can signal what an element does. [@ux-pointer p.913]

## Section map

| Section | Page |
|---|---|
| [Understanding the Pointer's Capabilities](../raw/chapters/ux-pointer.md#p902) | 902 |
| › [Highlight](../raw/chapters/ux-pointer.md#p903) | 903 |
| › [Lift](../raw/chapters/ux-pointer.md#p903) | 903 |
| › [Hover](../raw/chapters/ux-pointer.md#p903) | 903 |
| › [Automatic](../raw/chapters/ux-pointer.md#p903) | 903 |
| [Tips](../raw/chapters/ux-pointer.md#p908) | 908 |
| › [Supporting Multi band Selection](../raw/chapters/ux-pointer.md#p908) | 908 |
| › [Revealing Elements based on Pointer Movement](../raw/chapters/ux-pointer.md#p909) | 909 |
| › [Use Pointer Effects Correctly](../raw/chapters/ux-pointer.md#p911) | 911 |
| › [Using the Simulator for Testing](../raw/chapters/ux-pointer.md#p911) | 911 |
| [Three Key Takeaways](../raw/chapters/ux-pointer.md#p913) | 913 |

## Notes

- The prose names the button opt-in property `allowsPointerInteraction`, but the sample code sets `isPointerInteractionEnabled`. [@ux-pointer p.905]
- The text points to `CursorFig4ViewController.swift` for band selection, but the code listing is headed `CursorFig5ViewController.swift`. [@ux-pointer p.908]
- The width fix for a button-like text control is shown only as a before-and-after screenshot, with no code. [@ux-pointer p.901]

## Derived pages

<!-- generated:derived -->
- [Pointer support](../wiki/pointer-support.md) (updated) · topic · pp.897-904, pp.907-913
- [Band selection](../wiki/band-selection.md) · api · pp.908-909
- [UIPointerInteraction](../wiki/uipointerinteraction.md) · api · pp.904-907, pp.909-911
- [Polish an app for iPad](../wiki/polish-for-ipad.md) (updated) · playbook · pp.900-908
- [iPad readiness checklist](../wiki/ipad-readiness-checklist.md) (updated) · checklist · pp.897-913
<!-- /generated:derived -->
