---
type: source
id: a11y-focus
title: "Focus"
book: a11y
pages: [126, 136]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Focus

Raw text: [raw/chapters/a11y-focus.md](../raw/chapters/a11y-focus.md) · Digest: [meta/digests/a11y-focus.json](../meta/digests/a11y-focus.json)

## Summary

Accessibility focus marks the element that VoiceOver, Switch Control and similar technologies currently sit on, and it is separate from selecting or activating that element. The chapter shows how to observe focus changes with the `UIAccessibilityFocus` methods in UIKit and with `AccessibilityFocusState` plus the `accessibilityFocused` modifier in SwiftUI, and how to move focus from code. It also covers telling Switch Control and VoiceOver apart with `AssistiveTechnologyIdentifier`, querying the focused element, and limiting a focus state to one technology. It assumes the reader knows basic UIKit accessibility overrides and SwiftUI property wrappers, and it leans on the Switch Control chapter for the idea of moving focus automatically.

## Three Key Takeaways

1. Focus lets accessibility users move through the interface and know which element would be acted on if they activated it. [@a11y-focus p.136]
2. There are three focus states an app can react to. [@a11y-focus p.136]
3. Use focus states to speed up navigation by performing sensible actions automatically. [@a11y-focus p.136]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-focus.md#p127) | 127 |
| [Tips](../raw/chapters/a11y-focus.md#p132) | 132 |
| › [Leveraging Identifiers](../raw/chapters/a11y-focus.md#p132) | 132 |
| › [Getting the Currently Focused Element](../raw/chapters/a11y-focus.md#p133) | 133 |
| › [Managing Multiple Focus Controls in SwiftUI](../raw/chapters/a11y-focus.md#p134) | 134 |
| › [Specifying a Certain Accessibility Technology in SwiftUI](../raw/chapters/a11y-focus.md#p134) | 134 |
| [Three Key Takeaways](../raw/chapters/a11y-focus.md#p136) | 136 |

## Notes

- The UIKit sample is named `AccessibilityFocusFig1ViewController` in the prose but `AccessibilityFig1ViewController.swift` in the code comment. [@a11y-focus p.131]
- The `AccessibilityFocusState(for:)` initializer is printed with `where Value == Bool`, yet the example right after it passes an optional enum type. [@a11y-focus p.135]
- The UIKit sample sets label text inside `accessibilityElementIsFocused()` and returns `true`, although the prose treats all three methods as focus-change hooks. [@a11y-focus p.131]
- The printed code comment says "not assisstive technology is active", which means "no assistive technology is active". [@a11y-focus p.132]

## Derived pages

<!-- generated:derived -->
- [Accessibility focus](../wiki/accessibility-focus.md) · topic · pp.126-128, pp.130-133
- [Running actions when an element gains focus](../wiki/actions-on-accessibility-focus.md) · topic · pp.130-131
- [AccessibilityFocusState](../wiki/accessibilityfocusstate.md) (updated) · api · pp.128-131, pp.134-136
<!-- /generated:derived -->
