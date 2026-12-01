---
type: topic
title: System modals
summary: "Alerts, action sheets and the share sheet are iOS's built-in modals for what must be handled now: urgent news, confirming an action of the task in progress, sharing."
aliases: [alert, action sheet, activity view, system modal]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-modality pp.495-498]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# System modals

iOS's own modal controls are modal by default because each one asks the user to deal with something here and now [@design-modality p.495]. The book walks through alerts, the share sheet and action sheets, and names activity views and App Store overlays as further examples [@design-modality pp.495-498]. Use this page to pick the right one. Whether a screen should be modal at all is on [Modality](modality.md).

## Rules

- Use an alert when the user has to learn about something right away and will most likely need to act on it. [@design-modality p.495]
- Typical alert cases: no data connection, a critical error, confirming that a high-value action completed, a permission the user has to grant. [@design-modality p.495]
- Use an action sheet to confirm that the user wants to carry out an action that belongs to a task they just started. Because finishing that task probably has a high impact, the book finds the modal warranted. [@design-modality p.497]
- Use the share sheet when the user needs to share some content and nothing more: a quick, efficient task, as most modals should be. [@design-modality p.497]

## How it works

| Modal | Where it appears | Use it for | Page |
|---|---|---|---|
| Alert | Over everything on screen | Something the user must know now and probably act on | [@design-modality pp.495-496] |
| Action sheet | At the bottom of the view | Confirming an action tied to a task the user just started | [@design-modality p.497] |
| Share sheet | Over the app; the screenshot shows it over Photos | Sharing content | [@design-modality pp.496-497] |
| Activity views, App Store overlays | not shown | not shown | [@design-modality p.498] |

- Alerts and action sheets are alike, and differ in two ways: where they appear, and that an action sheet confirms an action of the task in progress. [@design-modality p.497]
- An alert shows over everything because its content needs the user's attention immediately. [@design-modality p.496]
- The share sheet became an everyday control once extensions widened what iOS apps can share. [@design-modality p.496]

## Examples

- **Maps, location permission:** an alert over the dimmed map with Allow Once, Allow While Using App and Don't Allow. [@design-modality p.496]
- **Photos, share sheet:** one selected photo with a preview, a row of share targets, then actions such as Copy Photo and Add to Album. [@design-modality p.497]
- **Photo viewer, delete:** an action sheet at the bottom with a red Delete Photo button and a separate Cancel button. [@design-modality p.498]

## Pitfalls

- Confirmation appears on both lists: the alert list has a confirmation that a high-value action completed, and the action sheet asks before an action of the current task is carried out. The book draws no further line between them. [@design-modality p.495; @design-modality p.497]
- **Not in the book:** the cited pages print no API or code for alerts, action sheets or the share sheet. The share sheet's API is on [The share sheet](share-sheet.md). The book's only alert code is a SwiftUI `.alert` with `isPresented:` inside an Accessibility Inspector sample ([a11y-inspector p.362](../raw/chapters/a11y-inspector.md#p362)), with no advice on alerts; no action sheet code appears. [@design-modality pp.495-498]
- **Not in the book:** activity views and App Store overlays are only named; the pages do not say what they are for. [@design-modality p.498]

How to word an alert's message and buttons is on [Interface copy](interface-copy.md). VoiceOver dismissal of a custom alert you build yourself is on [Dismissing modals with VoiceOver](accessible-modal-dismissal.md).

## Related

- [Modality](modality.md): when a modal is the right choice, and the exit every modal needs
- [The share sheet](share-sheet.md): presenting the system share sheet in SwiftUI and UIKit
- [Interface copy](interface-copy.md): wording for error messages and buttons
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the escape gesture for custom popups and alerts
