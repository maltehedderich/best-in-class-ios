---
type: topic
title: Accessible navigation
summary: "Every part of the app must be reachable with VoiceOver; keep navigation clear and concise, without needless steps, obscure gestures or controls where the platform doesn't put them."
aliases: [dead end, VoiceOver cursor, predictable navigation]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-navigation pp.172-177]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessible navigation

Good navigation goes unnoticed; bad navigation is nearly all a user can see [@a11y-navigation p.172]. Most people get past bad navigation with some patience. A user who relies on accessibility APIs may have no way through: they force quit the app and start again, or lose their bearings and spend several steps finding them [@a11y-navigation p.175]. With VoiceOver, every part of the app has to be reachable [@a11y-navigation p.177].

## Rules

- Make every part of the app reachable with VoiceOver. Custom elements, gestures and custom navigation can stay, as long as VoiceOver users have a route to the same things. [@a11y-navigation p.177]
- Keep navigation clear, concise and out of the way. [@a11y-navigation p.175]
- Avoid needless steps between views; the book's example puts an action sheet and then an alert before Settings opens. [@a11y-navigation pp.172-173]
- Obscure gestures are rarely a good choice for navigation; the book's example hides settings behind a two-finger swipe down. See [Gesture-driven controls and navigation](accessible-gesture-controls.md). [@a11y-navigation pp.173-174]
- Controls placed where they don't normally reside on the platform make an app stand out, but not in a good way. [@a11y-navigation pp.174-175]
- Set up the correct values for the book's "Big Three"; with those, the book says, you'll be off and running. The three are on [Labels, hints and values](accessibility-labels-hints-values.md). [@a11y-navigation p.176]
- Hide only what is purely decorative, such as decorative icons; every element that helps navigation must report to VoiceOver. See [VoiceOver reading order and grouping](voiceover-reading-order.md). [@a11y-navigation pp.176-177]
- Group elements logically. VoiceOver reads left to right (depending on the locale), then top to bottom. [@a11y-navigation p.177]
- Add custom rotors and set the right traits, so users can jump to parts of the screen instead of swiping through every element. See [The VoiceOver rotor](voiceover-rotor.md). [@a11y-navigation p.177]

## How it works

VoiceOver users move with the VoiceOver cursor, and only elements that report themselves to the accessibility engine can take it. Good VoiceOver navigation is mostly a matter of what not to do [@a11y-navigation p.176].

The book treats accessible navigation through three APIs [@a11y-navigation pp.175-176]:

| API | See |
|---|---|
| VoiceOver: the cursor, reading order and rotors | [VoiceOver reading order and grouping](voiceover-reading-order.md) |
| The escape gesture | [Dismissing modals with VoiceOver](accessible-modal-dismissal.md) |
| Scrolling custom content | [Accessibility scrolling and page turns](accessibility-scrolling.md) |

Where VoiceOver focus lands when a new screen appears is on [Screen and layout change notifications](screen-change-notifications.md). Navigation from the design and user experience side has its own chapter later in the book [@a11y-navigation p.176]; see [Navigation structure](navigation-structure.md).

## Examples

The book shows three kinds of bad navigation, as screenshots only [@a11y-navigation pp.173-175]:

- Tedious: on a Home screen, opening settings first brings up an action sheet ("Are you sure?"), then an alert ("You are about to open Settings."), before Settings opens. [@a11y-navigation p.173]
- Hidden: the only route to settings is a hint on the empty Home screen to swipe down with two fingers. [@a11y-navigation p.174]
- Out of place: Go Back, Open Profile and Open Settings buttons crowd the navigation bar, where iOS doesn't put such controls. [@a11y-navigation p.175]

## Pitfalls

- Navigation that only costs you some patience can leave a user of assistive technologies no way forward except to force quit. A way out of popups and sheets is on [Dismissing modals with VoiceOver](accessible-modal-dismissal.md). [@a11y-navigation p.175]
- Grouping and spacing that carry meaning on screen may say nothing to a VoiceOver user, who doesn't get the visual cues. [@a11y-navigation p.177]

## How to test

Run a task with [Screen Curtain](screen-curtain.md), and follow [Test a screen with assistive technologies](test-accessibility.md).

## Related

- [VoiceOver reading order and grouping](voiceover-reading-order.md): hiding decorative elements and fixing the order VoiceOver reads in
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): a way out of every popup and sheet
- [Accessibility scrolling and page turns](accessibility-scrolling.md): moving through content inside a custom view
- [Screen and layout change notifications](screen-change-notifications.md): where focus lands after the screen changes
- [Navigation structure](navigation-structure.md): navigation from the design side
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): navigation that only works by a gesture
- [The VoiceOver rotor](voiceover-rotor.md): jumping between categories of elements
- [Labels, hints and values](accessibility-labels-hints-values.md): the three properties to set first
- [Screen Curtain](screen-curtain.md): finding the dead ends with the display off
