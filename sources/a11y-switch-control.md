---
type: source
id: a11y-switch-control
title: "The Switch Control"
book: a11y
pages: [88, 99]
frameworks: [uikit]
ingested: 2026-11-30
---

# The Switch Control

Raw text: [raw/chapters/a11y-switch-control.md](../raw/chapters/a11y-switch-control.md) · Digest: [meta/digests/a11y-switch-control.json](../meta/digests/a11y-switch-control.json)

## Summary

Switch Control lets people with limited mobility operate iOS through external switch hardware, using auto scanning, manual scanning or single-switch step scanning, and an on-screen menu of actions for the focused element. The chapter holds that an app with solid VoiceOver support already mostly works, and adds a few UIKit techniques on top: an error-tolerant interface keyed to `UIAccessibility.isSwitchControlRunning`, navigation order control with `accessibilityNavigationStyle`, flagging interactive elements with `accessibilityRespondsToUserInteraction`, and low-cost actions that run when an element gains or loses accessibility focus. It also recommends relaxed timeouts and show/hide toggles for sensitive data. It assumes the reader knows VoiceOver, accessibility labels, values and hints, and custom actions.

## Three Key Takeaways

1. Switch Control exists so that limited mobility does not keep anyone from using an iOS device. [@a11y-switch-control p.99]
2. Making it work is the developer's job, and a strong VoiceOver implementation gets an app nearly all the way there. [@a11y-switch-control p.99]
3. A few cases need extra work, either for navigation order or for exposing elements to the accessibility APIs. [@a11y-switch-control p.99]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-switch-control.md#p91) | 91 |
| [Tips](../raw/chapters/a11y-switch-control.md#p91) | 91 |
| › [UIAccessibilityNavigationStyle](../raw/chapters/a11y-switch-control.md#p91) | 91 |
| › [accessibilityRespondsToUserInteraction](../raw/chapters/a11y-switch-control.md#p94) | 94 |
| › [Gestures and Actions](../raw/chapters/a11y-switch-control.md#p95) | 95 |
| › [Automatically Performing Actions](../raw/chapters/a11y-switch-control.md#p96) | 96 |
| › [Consider the Navigation Medium](../raw/chapters/a11y-switch-control.md#p98) | 98 |
| [Three Key Takeaways](../raw/chapters/a11y-switch-control.md#p99) | 99 |

## Notes

- The "How it Works" text says only one API was created specifically for Switch Control (`UIAccessibilityNavigationStyle`), yet the introduction already shows `UIAccessibility.isSwitchControlRunning` and `switchControlStatusDidChangeNotification` [@a11y-switch-control pp.90-91].
- The p.90 listing prints the notification constant and the `NotificationCenter` publisher call run together on one line, so it does not compile as printed [@a11y-switch-control p.90].
- The section heading names the type `UIAccessibilityNavigationStyle`, but the code sets the property `accessibilityNavigationStyle` [@a11y-switch-control pp.91-93].
- The layout discussion says the VoiceOver engine would pick "button 2" first, while the figure and caption describe the Switch Control order (2, 1, 0 in the red view); the figure is needed to follow the example [@a11y-switch-control pp.92-93].
- The ordering comment in the sample says 1,2,3 then 4,5,6, but each container's buttons are indexed from 0 [@a11y-switch-control p.94].

## Derived pages

<!-- generated:derived -->
- [Running actions when an element gains focus](../wiki/actions-on-accessibility-focus.md) · topic · pp.96-98
- [Switch Control](../wiki/switch-control.md) (updated) · topic · pp.88-91, pp.94-96, pp.98-99
- [accessibilityNavigationStyle](../wiki/accessibilitynavigationstyle.md) · api · pp.91-94
- [Make a custom control accessible](../wiki/make-a-custom-control-accessible.md) (updated) · playbook · pp.94-95
- [Accessibility audit checklist](../wiki/accessibility-audit-checklist.md) (updated) · checklist · pp.89-90
<!-- /generated:derived -->
