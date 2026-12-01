---
type: source
id: a11y-voice-control
title: "Voice Control"
book: a11y
pages: [99, 112]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Voice Control

Raw text: [raw/chapters/a11y-voice-control.md](../raw/chapters/a11y-voice-control.md) · Digest: [meta/digests/a11y-voice-control.json](../meta/digests/a11y-voice-control.json)

## Summary

Voice Control lets users operate iOS by speech alone, which matters most to people who cannot touch the device, and it cannot run together with VoiceOver. It shows item names, numbers or a grid over the screen, and the item-names overlay takes its text from each element's accessibility label. The chapter centers on `accessibilityUserInputLabels` (UIKit) and `accessibilityInputLabels` (SwiftUI), which give an element several spoken names or a shorter one than its label. Tips cover shortening labels on flattened cells, localizing input labels, and using the overlays as a quick accessibility check. It assumes the reader has set up labels, values and traits and knows the flattening technique.

## Three Key Takeaways

1. Voice Control lets users who have trouble touching a device navigate and operate their iPhone. [@a11y-voice-control p.112]
2. Sensible accessibility elements already give most of the support, as with other iOS accessibility technologies. [@a11y-voice-control p.112]
3. The `accessibilityUserInputLabels` array lets users navigate more efficiently. [@a11y-voice-control p.112]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-voice-control.md#p104) | 104 |
| [Tips](../raw/chapters/a11y-voice-control.md#p106) | 106 |
| › [Evaluate Interfaces for Verbose Accessibility Labels](../raw/chapters/a11y-voice-control.md#p106) | 106 |
| › [Localizing Descriptions](../raw/chapters/a11y-voice-control.md#p110) | 110 |
| › [Faster Accessibility Testing](../raw/chapters/a11y-voice-control.md#p110) | 110 |
| [Three Key Takeaways](../raw/chapters/a11y-voice-control.md#p112) | 112 |

## Notes

- The Evaluate Interfaces tip sends the reader to the "Voice-Control" chapter for the flattening tip, which is this chapter; the pointer is probably meant for another chapter. [@a11y-voice-control p.106]
- The UIKit sample has a truncated argument label (`trailingTex model.amount`) and will not compile as printed. [@a11y-voice-control p.108]
- The SwiftUI localization sample passes `[inputLabels]`, an array that is already an array, and declares `struct HeaderView: some View`. [@a11y-voice-control p.110]
- Image transcriptions keep the printed typo "Inspring". [@a11y-voice-control p.100]

## Derived pages

<!-- generated:derived -->
- [Accessibility input labels](../wiki/accessibility-input-labels.md) (updated) · topic · pp.104-110
- [Switch Control](../wiki/switch-control.md) (updated) · topic · p.111
- [Voice Control](../wiki/voice-control.md) (updated) · topic · pp.99-104, pp.110-112
- [Make a custom control accessible](../wiki/make-a-custom-control-accessible.md) (updated) · playbook · pp.104-106
- [Make a list cell accessible](../wiki/make-a-list-cell-accessible.md) (updated) · playbook · pp.106-110
- [Test a screen with assistive technologies](../wiki/test-accessibility.md) (updated) · playbook · pp.100-103, pp.110-111
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.106-111
<!-- /generated:derived -->
