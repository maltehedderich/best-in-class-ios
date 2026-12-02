---
type: topic
title: Modality
summary: "Present modally only for a short, self-contained task that differs from the current context. You gain focus and lose context, and every modal needs an exit."
aliases: [modal, modal view, when to present modally, focus versus context, exit control]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-modality pp.492-495, design-modality pp.498-501, design-modality p.505]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Modality

Presenting modally means putting content on top of other content, so the user's attention goes to one thing and distractions drop away [@design-modality p.493]. A modal should tell the user one thing: here is an item to act on, and here is the way out [@design-modality p.492]. Use this page to decide whether a screen should be modal at all. How to present it is on [Modal presentation styles](modal-presentation-styles.md), the built-in modals are on [System modals](system-modals.md).

## Rules

- Keep modality for a single context that needs the user's attention, and try not to use it for anything else. [@design-modality p.505]
- Choose modality on purpose instead of reaching for it by default. [@design-modality p.492]
- Ask two questions: does the user need to get a focused task done, and is that task different enough from the current context? If both answers are yes, modality likely fits. [@design-modality pp.498-499]
- If the app is universal → also ask whether the iPad has room to inline or flatten the content. If it does, the book would not use a modal there; see [Reducing modality on iPad](reducing-modality-on-ipad.md). [@design-modality p.499]
- Make the modal self-sufficient: it holds all the information the user needs to finish the task. [@design-modality p.493]
- If the screen you cover matters to the task (the existing events while the user creates a new one) → the book names two ways out: show that information inside the modal somehow, or don't present modally. Either way, make sure the modal has all the task needs. [@design-modality p.494]
- Give a modal one contained task with a beginning and an end, and dismiss it when the task ends. [@design-modality pp.499-500]
- Don't build a modal that stays up for a long time and offers several paths; the author considers that a wrong use. [@design-modality p.492]
- Weigh focus against context for each modal: decide where you present it and why. [@design-modality pp.500-501]
- Always include an exit. If the presentation brings no way out by default → add an explicit close control. [@design-modality p.501]

## How it works

The book frames modality as a constant pull between two things [@design-modality pp.500-501]:

| You gain | You lose | Page |
|---|---|---|
| Focus: everything else is hidden, so the task at hand is all the user can attend to | Context: whatever the covered screen offered is out of reach while the modal is up | [@design-modality pp.500-501] |

A modal takes over the interface, and that cost cannot be avoided, even when the modal itself is a good idea, as Calendar's New Event screen is [@design-modality p.494]. Sometimes the takeover is exactly what you want: iOS has many built-in modal controls for important flows and for errors [@design-modality p.494]. The ones the book covers are on [System modals](system-modals.md).

The book's Apple examples share a shape: each modal shows a contained "thing" to begin and to finish, and it is dismissed when that thing ends [@design-modality p.500].

## Examples

- **Calendar, What's New:** a sheet of new features with a single Continue button, shown over the app. [@design-modality p.493]
- **Calendar, New Event:** a modal form with Cancel and Add that hides the events before and after, which the user may need while planning. [@design-modality pp.493-494]
- **Reminders, New List:** a modal for a new, focused task with a clear beginning and end, with Cancel and Done. [@design-modality p.499]
- **Shortcuts, new shortcut:** the editor opens as a full screen modal; the screenshot shows a close button at its top right. [@design-modality p.500]

## Pitfalls

- A missing exit is easy to overlook while programming. On a presentation that takes the whole screen, the user is then trapped with no escape. [@design-modality p.501]
- Covering context has a price even when the modal is well made: in Calendar, the user can no longer check the previous or next day while adding an event. [@design-modality p.494]
- **Not in the book:** p.494 suggests showing the covered events inside the modal "somehow", but gives no design for it. [@design-modality p.494]
- **Not in the book:** there is no test for "different enough" beyond the Reminders and Shortcuts examples. [@design-modality pp.498-500]

## How to test

- Open each modal and find its way out; a full-screen one without a close button leaves the user stuck. [@design-modality p.501]
- For each modal, check that it ends in a dismissal once its task is done. [@design-modality p.500]

The VoiceOver side of the exit (the escape gesture and the close button) is on [Dismissing modals with VoiceOver](accessible-modal-dismissal.md).

## Since the book

- **Book gap:** The HIG gives no test for "different enough" either. It lists what modality is for: critical information people may need to act on, confirming or changing their most recent action, a distinct, narrowly scoped task, and an immersive experience or a complex task. It says to present modally only when there is a clear benefit, to keep modal tasks simple, short and streamlined, and suggests a full-screen modal for in-depth content or a multistep task such as editing a photo. ([Apple: Modality](https://developer.apple.com/design/human-interface-guidelines/modality), checked 2026-12-01)
- **HIG, 2026-03:** The exit now has a set place in a sheet: in a single-view sheet, Cancel (or Close) goes on the leading edge of the top toolbar and Done on the trailing edge, and a Done button always comes with Cancel or Back. People also expect to swipe a sheet down to dismiss it. ([Apple: Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), checked 2026-12-01)

## Related

- [System modals](system-modals.md): alerts, action sheets and the share sheet, the modals iOS provides
- [Modal presentation styles](modal-presentation-styles.md): sheet, full screen or popover, and which ones need a close button
- [Half-height sheets and detents](sheets-and-detents.md): a modal that leaves the content behind it in view
- [Reducing modality on iPad](reducing-modality-on-ipad.md): inline editing and persistent information instead of modals
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the escape gesture and an exit that works without sight
- [Navigation structure](navigation-structure.md): hierarchical, flat and experience-driven navigation
- [In-app browsing with Safari](safari-view-controller.md): showing web pages in the Safari view controller
- [Navigation on iPad](navigation-on-ipad.md): the iPad structure the book asks you to consider, a split view with a sidebar at regular width
- Playbooks and checklists that use this page: [Design review checklist](design-review-checklist.md), [Choose navigation and bars for an app](choose-navigation-and-bars.md)
