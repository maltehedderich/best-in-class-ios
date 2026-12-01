---
type: topic
title: Reducing modality on iPad
summary: "On iPad, prefer inline editing and information that stays on screen to modals and popovers; designs that start on iPhone bring modals the iPad does not need."
aliases: [inline editing, edit in place, persistent information, fewer popovers]
domains: [design]
frameworks: []
platforms: [ipad]
sources: [design-modality pp.501-502, design-devices pp.579-580]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Reducing modality on iPad

iPad has more room, so a design should lean on modals less: a modal covers a lot of information, and on iPad you can often keep that information on screen [@design-modality p.501]. Designs usually start on iPhone and grow into iPad, and they bring modals along that the larger screen does not need [@design-modality p.502]. When a modal is right in the first place is on [Modality](modality.md).

## Rules

- On iPad, prefer inline content to a modal wherever the space lets you keep the context. [@design-modality p.501]
- If a sidebar can hold what a modal used to show → consider inlining it there, as many of Apple's apps did once iPadOS 14 brought the sidebar. In the book's Calendar example the calendars show persistently in a sidebar from a toggle button, and at compact sizes it falls back to the modal. [@design-modality pp.501-502]
- Consider letting people rename items, change quantities and edit other text in place instead of presenting a view to edit them; where you can edit inline, the book says do it. This holds on iPhone too. [@design-modality p.502; @design-devices p.579]
- Consider moving information to a place where it stays on screen, to use the extra room. If you can show more information tactfully, the book recommends doing it. [@design-devices p.579]
- Design for how iPad is used, as [Designing for iPad](ipad-design.md) describes: people there want to see and do more. [@design-devices p.580]

## How it works

- The book gives three reasons to reduce modality in general: a modal covers the context already on screen, it can make navigation flows confusing, and it is meant for focused tasks yet often used for other things. [@design-devices p.579]
- Inline and persistent information speeds up workflows and makes things clearer, both goals for an iPad design. [@design-devices p.580]
- People on iPad often use a keyboard, a mouse or Apple Pencil, which gives them flexibility in getting things done. [@design-devices p.580]
- The iPadOS sidebar, new in iOS 14, is where many of Apple's apps moved their former modals. [@design-modality p.501]

## Examples

- **Calendar before iOS 14:** creating an event on iPad opened a popover listing every calendar the event could belong to. [@design-modality p.502]
- **Calendar at the time of the book:** the calendars stay visible in a sidebar shown from a toggle button; at compact sizes it falls back to the modal. [@design-modality p.502]
- **Calendar, side by side:** the book's figure puts the calendar list in a permanent sidebar next to the same list in a Show Calendars popover. [@design-devices pp.579-580]

## Pitfalls

- It is easy to present editing or showing data modally because the design began on iPhone; on iPad that is baggage you probably don't need. [@design-modality p.502]
- **Not in the book:** the cited pages print no API or code for inline editing, a sidebar, or the switch to the modal at compact sizes. [@design-modality pp.501-502; @design-devices p.579]

Branching the layout by size class is on [Adapt with size classes, not device checks](size-classes.md); building a sidebar is on [Sidebars](sidebars.md).

## How to test

- Look through the iPad layout for modals and popovers that edit or show data. Each one that came over from the iPhone design is a candidate to inline. [@design-modality p.502]

## Since the book

- **iPadOS 26:** Windows resize fluidly down to a minimum size instead of between preset sizes, and sidebars float above content on Liquid Glass. Inline content, and its fallback to a modal at compact widths, has to work at any window size; standard split views reflow for every size. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), checked 2026-12-01)
- **Book gap:** SwiftUI's `inspector(isPresented:content:)` (iOS 17) gives the book's Calendar pattern: a trailing column in a horizontally regular size class that adapts to a sheet in a compact one. For a sidebar, the HIG points to `NavigationSplitView` or `UISplitViewController`. ([Apple: inspector(isPresented:content:)](https://developer.apple.com/documentation/swiftui/view/inspector(ispresented:content:)), [Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), checked 2026-12-01)
- **iPadOS 26:** `UISplitViewController` has an `inspector` column, hidden until you call `show(_:)`; when the interface collapses, it shows the inspector as a sheet over the secondary column. ([Apple: UISplitViewController.Column.inspector](https://developer.apple.com/documentation/uikit/uisplitviewcontroller/column/inspector), [Apple: UISplitViewController](https://developer.apple.com/documentation/uikit/uisplitviewcontroller), checked 2026-12-01)

## Related

- [Modality](modality.md): when a modal is the right choice, and the questions to ask in a universal app
- [Designing for iPad](ipad-design.md): the other iPad design principles, multitasking included
- [Sidebars](sidebars.md): the persistent place where former modals can live
- [Adapt with size classes, not device checks](size-classes.md): branching the layout on the horizontal size class
- [Modal presentation styles](modal-presentation-styles.md): sheet, full-screen and popover styles, and how each is dismissed
- Playbooks that use this page: [Polish an app for iPad](polish-for-ipad.md)
