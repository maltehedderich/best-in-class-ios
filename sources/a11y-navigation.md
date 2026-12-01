---
type: source
id: a11y-navigation
title: "Navigation and Interactions"
book: a11y
pages: [172, 191]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Navigation and Interactions

Raw text: [raw/chapters/a11y-navigation.md](../raw/chapters/a11y-navigation.md) · Digest: [meta/digests/a11y-navigation.json](../meta/digests/a11y-navigation.json)

## Summary

Accessible navigation means that VoiceOver users can reach every part of an app and always find a way back out of it. The chapter centers on three UIKit hooks: VoiceOver cursor order and element grouping, the escape gesture (`accessibilityPerformEscape`), and accessibility scrolling for custom controls (`accessibilityScroll` with the `.causesPageTurn` trait and the `.pageScrolled` notification). Its Tips cover reading order with `shouldGroupAccessibilityChildren`, moving focus with the `.screenChanged` notification (which crashes with SwiftUI elements), testing with Screen Curtain, and gesture-driven navigation. It assumes the reader knows VoiceOver basics, the accessibility properties from the Basics chapter and rotors.

## Three Key Takeaways

1. Navigation should be dependable and predictable, so it is rarely the place to experiment. [@a11y-navigation p.191]
2. Accessibility users depend on clear buttons and icons plus the right accessibility APIs for navigation to feel predictable. [@a11y-navigation p.191]
3. Without them, users get frustrated or trapped in parts of the app. [@a11y-navigation p.191]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-navigation.md#p176) | 176 |
| [Tips](../raw/chapters/a11y-navigation.md#p184) | 184 |
| › [Grouping Accessibility Elements](../raw/chapters/a11y-navigation.md#p184) | 184 |
| › [Alert VoiceOver of Significant Content Changes](../raw/chapters/a11y-navigation.md#p186) | 186 |
| › [Attempt Navigation with Screen Curtain](../raw/chapters/a11y-navigation.md#p189) | 189 |
| › [Look for Custom Gesture Based Navigation](../raw/chapters/a11y-navigation.md#p189) | 189 |
| [Three Key Takeaways](../raw/chapters/a11y-navigation.md#p191) | 191 |

## Notes

- The three bad-navigation examples (extra confirmation steps, a gesture-only entry to Settings, controls placed where iOS does not put them) exist only as screenshots; the text just introduces them. [@a11y-navigation pp.173-175]
- The "Implicit Escape" and "VoiceOver Order" slides carry the exact scenario (a dimmed popup with no close control; two buttons and a label); the prose alone does not show the layout. [@a11y-navigation p.178; @a11y-navigation p.184]
- The SwiftUI sample on pp.185-186 says VStack already yields the wanted reading order, yet the text then points to `.accessibilityElement(children: .contain)` for the same effect; the book does not reconcile the two. [@a11y-navigation p.186]

## Derived pages

<!-- generated:derived -->
- [Accessibility scrolling and page turns](../wiki/accessibility-scrolling.md) · topic · pp.180-184
- [Accessible navigation](../wiki/accessible-navigation.md) · topic · pp.172-177
- [Dismissing modals with VoiceOver](../wiki/accessible-modal-dismissal.md) (updated) · topic · pp.177-180
- [Gesture-driven controls and navigation](../wiki/accessible-gesture-controls.md) · topic · pp.189-191
- [Screen and layout change notifications](../wiki/screen-change-notifications.md) (updated) · topic · pp.186-188
- [VoiceOver gestures](../wiki/voiceover-gestures.md) · topic · pp.177-178, pp.180-184
- [VoiceOver reading order and grouping](../wiki/voiceover-reading-order.md) (updated) · topic · pp.176-177, pp.184-186
- [Test a screen with assistive technologies](../wiki/test-accessibility.md) (updated) · playbook · p.189
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.172-191
- [Screen Curtain](../wiki/screen-curtain.md) · tool · p.189
<!-- /generated:derived -->
