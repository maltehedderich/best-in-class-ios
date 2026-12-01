---
type: source
id: design-devices
title: "Device Considerations"
book: design
pages: [572, 585]
frameworks: []
ingested: 2026-11-30
---

# Device Considerations

Raw text: [raw/chapters/design-devices.md](../raw/chapters/design-devices.md) · Digest: [meta/digests/design-devices.json](../meta/digests/design-devices.json)

## Summary

Device-specific design constraints for iPhone and iPad, in a purely conceptual chapter with no code. It covers keeping content inside the safe area around the notch and home indicator, leaving the status bar alone (using a blur material when scrolling content collides with it), and treating iPad as its own design rather than a scaled-up iPhone. The iPad part recommends less modality with more inline editing, persistent information instead of popovers, awareness of Slide Over, Split View and multiple windows, and sidebars to cut taps. It assumes the reader already knows the book's earlier ideas about modality, navigation and gestures.

## Three Key Takeaways

The chapter has no takeaways section; the points below come from its TL;DR.

- Every device has its own constraints (screen size, home button or none, notch), so design for each one individually. [@design-devices p.585]
- Design inside the safe area and leave the status bar visible and untouched; add a blur material under it if scrolling content hurts legibility. [@design-devices pp.573-578]
- Do not ship an enlarged iPhone design on iPad; use the extra space for inline editing, persistent information and keyboard, mouse or Pencil workflows. [@design-devices pp.578-580]
- Think in "lots of space" versus "limited space", since iPad multitasking and size classes put iPhone-sized layouts on iPad too. [@design-devices pp.581-583]
- Flatten navigation, for example with sidebars, and judge it by the number of taps needed to reach a destination. [@design-devices pp.583-584]

## Section map

| Section | Page |
|---|---|
| [Safe Area Layout](../raw/chapters/design-devices.md#p573) | 573 |
| [Status Bar Handling](../raw/chapters/design-devices.md#p575) | 575 |
| [iPhone versus iPad Design](../raw/chapters/design-devices.md#p578) | 578 |
| › [Reduce Modality and Taking Advantage of Space](../raw/chapters/design-devices.md#p579) | 579 |
| › [Remember Multitasking](../raw/chapters/design-devices.md#p581) | 581 |
| › [Flatten Navigation](../raw/chapters/design-devices.md#p583) | 583 |

## Derived pages

<!-- generated:derived -->
- [iPad](../wiki/ipad.md) (updated) · hub · pp.578-583
- [Designing for iPad](../wiki/ipad-design.md) (updated) · topic · p.572, pp.578-583
- [Materials and vibrancy](../wiki/materials-and-vibrancy.md) (updated) · topic · pp.577-578
- [Reducing modality on iPad](../wiki/reducing-modality-on-ipad.md) (updated) · topic · pp.579-580
- [Safe areas](../wiki/safe-area.md) (updated) · topic · pp.572-575
- [Sidebars](../wiki/sidebars.md) (updated) · topic · pp.583-585
- [The status bar and home indicator in design](../wiki/status-bar.md) (updated) · topic · pp.575-578
- [Choose navigation and bars for an app](../wiki/choose-navigation-and-bars.md) (updated) · playbook · pp.583-585
- [Polish an app for iPad](../wiki/polish-for-ipad.md) (updated) · playbook · pp.578-585
- [iPad readiness checklist](../wiki/ipad-readiness-checklist.md) (updated) · checklist · pp.578-585
<!-- /generated:derived -->
