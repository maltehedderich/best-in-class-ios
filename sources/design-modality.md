---
type: source
id: design-modality
title: "Modality"
book: design
pages: [492, 505]
frameworks: []
ingested: 2026-11-30
---

# Modality

Raw text: [raw/chapters/design-modality.md](../raw/chapters/design-modality.md) · Digest: [meta/digests/design-modality.json](../meta/digests/design-modality.json)

## Summary

Modality on iOS covers content with a self-contained view so the user can finish one focused task and then leave. The chapter shows built-in system modals (alerts, the share sheet, action sheets) and Apple apps (Calendar, Reminders, Shortcuts, Notes) as examples, and gives a short checklist for deciding when to present modally. It names the central tradeoff as focus against lost context, and its tips cover exit controls, iPadOS where inline content often replaces a modal, the main presentation styles, and half-height sheets as a compromise. It is a design chapter with no code and assumes the reader knows basic iOS presentation terms such as sheets and popovers.

## Three Key Takeaways

The chapter has no takeaways section; the points below come from its TL;DR.

- Modality is for a single focused context that needs the user's attention and ends with dismissal; avoid it for anything else [@design-modality p.505]
- Present modally only if the task is focused and different enough from the current context, and on iPad only when there is no room to inline it [@design-modality pp.498-499]
- Every modal trades focus for context, because it hides the screen underneath [@design-modality pp.500-501]
- Always give the user an exit; fullscreen presentations need an explicit close button [@design-modality pp.501-502]
- On iPadOS prefer inline content, and use a half-height sheet when the data should stay visible [@design-modality pp.502-504]

## Section map

| Section | Page |
|---|---|
| [Defining Modality on iOS](../raw/chapters/design-modality.md#p493) | 493 |
| [System Modals](../raw/chapters/design-modality.md#p495) | 495 |
| › [Alerts](../raw/chapters/design-modality.md#p495) | 495 |
| › [Share Sheet](../raw/chapters/design-modality.md#p496) | 496 |
| › [Action Sheet](../raw/chapters/design-modality.md#p497) | 497 |
| › [And More](../raw/chapters/design-modality.md#p498) | 498 |
| [When Modality Makes Sense](../raw/chapters/design-modality.md#p498) | 498 |
| [Focus versus Context](../raw/chapters/design-modality.md#p500) | 500 |
| [Tips](../raw/chapters/design-modality.md#p501) | 501 |
| › [Always Include an Exit Control](../raw/chapters/design-modality.md#p501) | 501 |
| › [iPadOS versus iOS](../raw/chapters/design-modality.md#p501) | 501 |
| › [Modal Presentation Techniques](../raw/chapters/design-modality.md#p502) | 502 |
| › [Meeting Halfway](../raw/chapters/design-modality.md#p503) | 503 |

## Derived pages

<!-- generated:derived -->
- [Half-height sheets and detents](../wiki/sheets-and-detents.md) (updated) · topic · pp.503-505
- [Modal presentation styles](../wiki/modal-presentation-styles.md) (updated) · topic · pp.501-503
- [Modality](../wiki/modality.md) (updated) · topic · pp.492-495, pp.498-501, p.505
- [Reducing modality on iPad](../wiki/reducing-modality-on-ipad.md) (updated) · topic · pp.501-502
- [System modals](../wiki/system-modals.md) (updated) · topic · pp.495-498
- [The share sheet](../wiki/share-sheet.md) (updated) · topic · pp.496-497
- [Design review checklist](../wiki/design-review-checklist.md) (updated) · checklist · pp.498-501
<!-- /generated:derived -->
