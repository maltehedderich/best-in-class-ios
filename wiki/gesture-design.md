---
type: topic
title: Gesture design
summary: "Never put a core action behind a gesture alone, leave the system's edge gestures untouched, and use gestures as shortcuts to actions that have a visible control."
aliases: [gestures, system edge gestures, complementary gestures, long press, tap and hold, swipe, pinch, standard gestures, shake]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-gestures pp.563-572]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Gesture design

The iPhone has no buttons on its front, so gestures carry every interaction on iOS [@design-gestures p.563]. The book's view is that designing them well is mostly a matter of avoiding the wrong choices [@design-gestures p.563; @design-gestures p.572]. Use this page when a design adds a swipe, a long press or any other gesture. What VoiceOver users need in place of a gesture is on [Gesture-driven controls and navigation](accessible-gesture-controls.md).

## Rules

- Never make a core interaction available only through a gesture. The book's example: a shopping list whose only way to add an item is a swipe on a button-like "New Item" cell. [@design-gestures pp.563-564]
- Avoid obscure gestures and gestures that make people relearn the familiar ones: the book says that direction rarely works on iOS. [@design-gestures p.563]
- Avoid gestures near the screen edges as much as you can, unless the app is a game. An override there almost certainly takes a system capability away. [@design-gestures p.564]
- Leave the system gestures alone, such as Control Center and the swipe up to go home; the p.565 figure marks their zones (see Examples). [@design-gestures p.565]
- If a new interaction does not match one of the established gestures in the table below → the book calls it a clear sign to probably go another route. [@design-gestures pp.565-566]
- Use shake only for Undo and Redo; the book calls it exclusively reserved for them ([Undo and redo](undo-and-redo.md)). [@design-gestures p.567]
- A gesture can supplement a flow that already works through a visible control; it should never be the flow's only path. [@design-gestures p.568; @design-gestures p.570]
- If an action is easy to reach through an obvious control → add a gesture for it anyway, even one few people will find. It is often much faster. [@design-gestures p.570]
- Coaching people toward a complementary gesture with a tool tip is welcome, but not required. [@design-gestures p.570]

## How it works

The book's reference list of the gestures people expect, used to test an unusual interaction; it does not claim the list is complete [@design-gestures pp.565-568]:

| Gesture | What it is | Where iOS uses it | Page |
|---|---|---|---|
| Swipe, one or more fingers | Fingers swiping | Mail: swipe three fingers up or down to select many messages (see Pitfalls) | [@design-gestures p.566] |
| Pinch, several fingers | A pinch in or out | Zooming images in Photos and most apps that show media | [@design-gestures p.566] |
| Tap, one or more fingers | One or more discrete taps | Three-finger double tap shows the Zoom magnifier, if the Accessibility Zoom shortcut is on | [@design-gestures p.566] |
| Shake | A light physical shake of the iPhone | Undo and Redo, nothing else | [@design-gestures p.567] |
| Rotation | Fingers moving in a circle | Rotating a photo with two fingers while editing it | [@design-gestures p.567] |
| Tap and hold | A tap, then fingers held down for a set time | Holding on words to bring up the editing menu | [@design-gestures p.567] |
| Scroll and flick | The basic swipe in any direction, mostly to offset content | Any content larger than the screen, such as the long list in Settings | [@design-gestures pp.567-568] |
| Drag | A persistent glide from one area of the screen to another | Drag and drop (iOS 11): an image dragged out of Photos into a note | [@design-gestures p.568] |

Why the system gestures matter: people expect Control Center and the swipe home to work as they do in every other app. Most people who are not designers or developers do not know an app can take those gestures over, so an override confuses them more [@design-gestures p.565].

Why complementary gestures work: the visible control keeps the action discoverable, and the gesture adds speed. The objection that such a gesture isn't discoverable misses the point when it is not the only way [@design-gestures p.570]. Once people find such gestures, they tend to build them into their workflow [@design-gestures p.570].

## Examples

- **Shopping list with a "New Item" cell** styled like a button above Pickles, Carrots and Pizza: if a swipe on that cell were the only way to add an item, it would be undiscoverable, untraditional and inaccessible at once. [@design-gestures p.564]
- **A feed with circles over the system zones:** Notifications at the top-left corner, Control Center at the top right, Home Screen on the home indicator. [@design-gestures p.565]
- **Bulk select in Mail** (added in iOS 13): a three-finger swipe down the inbox selects every message it passes, the fastest way to select many. The figure shows two fingers. [@design-gestures pp.568-569]
- **Mail's Edit button** at the top right: the route most people take to select messages, which the gesture complements. [@design-gestures pp.569-570]

## Pitfalls

- The book disagrees with itself on Mail's bulk select. The text says three fingers (pp.566 and 568); the figure on p.569 is titled "Two Finger Swipe" and its caption says two fingers. [@design-gestures p.566; @design-gestures pp.568-569]
- One flaw of the three (undiscoverable, untraditional, inaccessible) is already a problem; a gesture-only core action has all three. [@design-gestures p.564]
- A gesture near the edge gets in front of the system's: people who reach for Control Center or the Home Screen the way they do in other apps end up frustrated. [@design-gestures pp.564-565]
- With the Accessibility Zoom shortcut on, a three-finger double tap brings up the Zoom magnifier. [@design-gestures p.566] If one of your gestures clashes with Zoom, see [Supporting Zoom](zoom-support.md).
- **Not in the book:** the chapter allows edge gestures in games but does not say how a game claims an edge from the system. [@design-gestures p.564]
- **Not in the book:** how long "tap and hold" lasts; the book says only "a specified amount of time". [@design-gestures p.567]
- **Not in the book:** how a coaching tool tip should look or when it should appear. [@design-gestures p.570]

## Since the book

- **HIG:** Besides the standard gestures, the HIG lists gestures people expect on iOS and iPadOS: a three-finger swipe left or right for undo and redo, a three-finger pinch for copy and paste, a four-finger swipe to switch apps (iPadOS only), and shake for undo and redo. The three-finger swipe clashes with the book's Mail example. The HIG also says to add custom gestures only when necessary and to make them discoverable, straightforward, distinct, and never the only way to perform an important action. ([Apple: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures), checked 2026-12-01)
- **Book gap:** A long press is recognized after 0.5 seconds by default: `minimumPressDuration` on `UILongPressGestureRecognizer`, and the `minimumDuration` parameter of `onLongPressGesture(minimumDuration:maximumDistance:perform:onPressingChanged:)` in SwiftUI. ([Apple: minimumPressDuration](https://developer.apple.com/documentation/uikit/uilongpressgesturerecognizer/minimumpressduration), [Apple: onLongPressGesture](https://developer.apple.com/documentation/swiftui/view/onlongpressgesture%28minimumduration:maximumdistance:perform:onpressingchanged:%29), checked 2026-12-01)
- **Book gap:** TipKit (iOS 17) shows coaching tips: define a `Tip` with display `rules`, show it inline with `TipView` or attached to a control with `popoverTip(_:arrowEdge:action:)`, and limit how often tips appear with `displayFrequency(_:)`. Apple says to use tips sparingly, for features people have not found on their own, and not to guide people through the app. ([Apple: TipKit](https://developer.apple.com/documentation/tipkit), [Apple: popoverTip](https://developer.apple.com/documentation/swiftui/view/popovertip%28_:arrowedge:action:%29), [Apple: displayFrequency](https://developer.apple.com/documentation/tipkit/tips/configurationoption/displayfrequency%28_:%29), checked 2026-12-01)

## Related

- [Gesture-driven controls and navigation](accessible-gesture-controls.md): the accessible route VoiceOver users need for every gesture
- [Context menus](context-menus.md): what a long press on content should show
- [Playfulness](playfulness.md): playful gestures and physical metaphors, kept optional
- [Supporting Zoom](zoom-support.md): telling the system when your gesture clashes with Zoom
- [Undo and redo](undo-and-redo.md): shake and the other system entry points for undo
- [Drag and drop](drag-and-drop.md): designing what the drag gesture moves
- [Breaking conventions tactfully](breaking-conventions.md): when a custom interaction such as Things 3's drag and drop still feels at home
- Checklists that use this page: [Design review checklist](design-review-checklist.md)
