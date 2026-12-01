---
type: source
id: design-gestures
title: "Gestures"
book: design
pages: [563, 572]
frameworks: []
ingested: 2026-11-30
---

# Gestures

Raw text: [raw/chapters/design-gestures.md](../raw/chapters/design-gestures.md) · Digest: [meta/digests/design-gestures.json](../meta/digests/design-gestures.json)

## Summary

Gesture design on iOS is mostly a matter of avoiding wrong choices: no core action may live behind a gesture alone, and the system's edge gestures stay untouched. The chapter gives a reference list of the commonly expected gestures (swipe, pinch, tap, shake, rotation, tap and hold, scroll and flick, drag), each with an example from a system app, to test whether a new interaction matches an established gesture. It ends with the case for complementary gestures: shortcuts that duplicate an action already reachable through a visible control, such as bulk selection in Mail. It has no code and assumes familiarity with the built-in apps.

## Three Key Takeaways

The chapter has no takeaways section; the points below come from its TL;DR.

- Gestures are inherent to iOS, and using them well is mostly a matter of avoiding the wrong choices. [@design-gestures p.572]
- Never offer a core action only through a gesture: it would be undiscoverable, non-standard and inaccessible. [@design-gestures p.564]
- Leave edge gestures to the system (Notifications, Control Center, Home Screen) unless the app is a game. [@design-gestures p.565]
- If a new interaction does not match an established gesture, take another route. [@design-gestures pp.565-568]
- Add gestures as a complement to visible controls, never as the exclusive path. [@design-gestures p.570]

## Section map

| Section | Page |
|---|---|
| [Gesture Design Rules](../raw/chapters/design-gestures.md#p563) | 563 |
| [Types of Gestures](../raw/chapters/design-gestures.md#p566) | 566 |
| › [Multiple or Single Finger Swipes](../raw/chapters/design-gestures.md#p566) | 566 |
| › [Multiple Finger Pinches](../raw/chapters/design-gestures.md#p566) | 566 |
| › [Multiple or Single Finger Taps](../raw/chapters/design-gestures.md#p566) | 566 |
| › [Shake](../raw/chapters/design-gestures.md#p567) | 567 |
| › [Rotations](../raw/chapters/design-gestures.md#p567) | 567 |
| › [Tap and Hold](../raw/chapters/design-gestures.md#p567) | 567 |
| › [Scrolls and Flicks](../raw/chapters/design-gestures.md#p567) | 567 |
| › [Drag](../raw/chapters/design-gestures.md#p568) | 568 |
| [Complementary Gestures](../raw/chapters/design-gestures.md#p568) | 568 |

## Notes

- The text says the Mail bulk-select swipe uses three fingers, but the figure on p.569 is titled "Two Finger Swipe" and its caption says two fingers. [@design-gestures pp.568-569]
- Page 571 is blank apart from its anchor; the TL;DR appears on p.572. [@design-gestures p.572]

## Derived pages

<!-- generated:derived -->
- [Gesture design](../wiki/gesture-design.md) (updated) · topic · pp.563-572
- [Design review checklist](../wiki/design-review-checklist.md) (updated) · checklist · pp.563-565
<!-- /generated:derived -->
