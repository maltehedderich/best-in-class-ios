---
type: topic
title: Playfulness
summary: "Add small, optional delights only where they are not critical and stay out of the way, and offer a conventional route to what they reveal."
aliases: [delight, whimsy, physical metaphors, surprise and delight, novelty, Easter eggs, UIKitDynamics, UIKit Dynamics, playful copy]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-playfulness pp.551-563]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Playfulness

Playfulness is a small dose of fun: a micro animation here, an unexpected interaction there, that helps people feel connected to the app and in a way "seen" by it [@design-playfulness p.551]. It is not a feature and nothing depends on it, but it lifts people's mood for a moment; the book's model is the iOS 7 Lock Screen, which bounced when dropped halfway up [@design-playfulness p.551]. Use this page when deciding whether, where and how much delight to add.

## Rules

- Add playfulness where it feels right for the context, and don't force it where it makes no sense. [@design-playfulness p.551]
- Follow the book's rule: "Use as much as needed, but as little as possible." [@design-playfulness p.561]
- Keep it rare. Seen too often, playfulness saturates and stops adding to the experience; a little now and then is the sweet spot. [@design-playfulness pp.561-562]
- Before you add a playful touch, check the author's three boxes: it is not a critical feature, so nothing is lost if nobody discovers it; it does not get in the way and is not annoying; there is probably another way to get its effect. [@design-playfulness p.557]
- If the playful interaction reveals something people may want → also offer the conventional route. For a clipped image, let people swipe left or right; showing more of it only when they tilt the device would be a mistake. [@design-playfulness p.557]
- Play off physical expectations: something pushed with force should slide, something dropped should gain speed and fall. [@design-playfulness p.553]
- Consider small physical responses, such as a button that scales down while pressed and back on release. Feedback like that often helps usability as much as it adds fun. [@design-playfulness p.554]
- Let elements settle like objects: a Picture-in-Picture window swiped across the screen sticks to a corner. [@design-playfulness pp.554-555]
- If a developer builds such physics-style interactions → you can refer them to UIKit Dynamics (printed "UIKitDynamics"). [@design-playfulness p.555]
- Surprise people: give them a little punch of fun when they are not looking for it, best of all one they stumble upon. [@design-playfulness p.555]
- Build novelty on the UI you already have and on the moment: a Christmas greeting as the first row of an existing notifications feed, balloons on the profile on the user's birthday. [@design-playfulness pp.558-559]
- Keep novelty ignorable and scarce. People open the app to get something done, and too many novel touches turn annoying, then into a roadblock. [@design-playfulness p.559]
- Consider Easter eggs and small rewards, such as an extra app icon to unlock. People like to share them, and done right they can build community. [@design-playfulness p.559]
- Don't come off as patronizing when an error occurred; it only upsets people who are already upset. [@design-playfulness p.560]
- Try lighter tones and low-impact moments for playful copy instead, such as "Happy Birthday!" on a sign-up form when the birth date entered is today. [@design-playfulness pp.560-561]
- Think twice before committing to playful copy; the author has seen many attempts that did not land. [@design-playfulness p.561]

## How it works

The book's four sources of playfulness [@design-playfulness pp.551-561]:

| Source | What it is | Book's examples | Page |
|---|---|---|---|
| Physical metaphors | Elements respond the way real objects would | Lock Screen bounce, a button that scales down, Picture-in-Picture sticking to a corner | [@design-playfulness pp.551-555] |
| Surprise and delight | A bonus people did not ask for and may stumble upon | Tilting the device reveals the clipped parts of a full-screen image, read from the accelerometer | [@design-playfulness pp.555-558] |
| Novelty | Copy or features that are fun but not needed for the app's mission | A Christmas row in the feed, birthday balloons, a secret area in Settings | [@design-playfulness pp.558-560] |
| Copy | Lighter wording in low-impact moments | A birthday greeting on a sign-up form | [@design-playfulness pp.560-561] |

Physical metaphors first helped people over to a new kind of device. A full-screen glass display without buttons was new and intimidating to some people, and metaphors let them apply what they knew; hence skeuomorphic touches such as felt table tops for Game Center and leather-bound contacts [@design-playfulness pp.552-553]. Metaphors for physical laws came with them; the author counts a scrolling list, whose content slides out of view as you swipe, as probably the greatest example. The look of physical objects has mostly gone, but small physical responses remain [@design-playfulness p.553].

Most apps exist for a focused purpose, and people want the app to do its job far more than they want it to play. That is why the dose matters [@design-playfulness p.561]. When it is right, a discovered interaction shows craftsmanship and care, which many people appreciate [@design-playfulness p.558].

## Examples

- **The iOS 7 Lock Screen:** slide it up toward the camera, drop it halfway, and the image bounces. [@design-playfulness p.551]
- **A leather-textured screen from earlier iOS** with stitched edges and embossed icons: skeuomorphic design. [@design-playfulness p.553]
- **A Continue button scaled down while pressed**, exaggerated on purpose in the figure. [@design-playfulness p.554]
- **A Picture-in-Picture window** pinned to the top-right corner of the Home Screen. [@design-playfulness p.555]
- **A clipped full-screen photo of water**, with blue areas past the screen edges marking what tilting would reveal. [@design-playfulness pp.556-557]
- **"Merry Christmas" as the first row of a Feed** of ordinary notifications. [@design-playfulness p.558]
- **Twitter's profile filled with balloons** on the user's birthday. [@design-playfulness p.559]
- **A SECRET AREA section with an Enter Password field** in Settings, an Easter egg that invites curiosity. [@design-playfulness p.559]
- **Two Sign Up screens:** the second shows a blue "Happy Birthday!" above the birth date because it matches today. [@design-playfulness p.561]

## Pitfalls

- Searching for the right places to be playful seldom pays off; the good ones tend to come from a feeling for the context. [@design-playfulness p.551]
- Knowing when to be novel, and what people will see as novel, is hard and takes experience. [@design-playfulness p.560]
- Playful copy is hard to get right and very easy to get wrong. [@design-playfulness p.560]
- **Not in the book:** code for any of this. The chapter says it is not meant to show programming examples, and names only UIKit Dynamics and the accelerometer, without an API. [@design-playfulness pp.555-556]
- **Not in the book:** how far to scale a pressed button, or how fast; the figure exaggerates on purpose. [@design-playfulness p.554]

## How to test

- Test playful copy with people before you commit to it. [@design-playfulness p.561]
- Walk through the app as someone who opened it to get a task done: any novel touch that slows the task down is a roadblock. [@design-playfulness p.559]

## Since the book

- **Book gap:** UIKit Dynamics is a `UIDynamicAnimator` that runs behaviors on views: `UIAttachmentBehavior`, `UICollisionBehavior`, `UIDynamicItemBehavior`, `UIGravityBehavior`, `UIPushBehavior` and `UISnapBehavior`. Tilt comes from Core Motion: one `CMMotionManager` per app, with accelerometer or device-motion updates. In SwiftUI, a custom button style can change the button while `isPressed` is true. Apple gives no scale or duration for a pressed button. ([Apple: UIDynamicAnimator](https://developer.apple.com/documentation/uikit/uidynamicanimator), [Apple: CMMotionManager](https://developer.apple.com/documentation/coremotion/cmmotionmanager), [Apple: isPressed](https://developer.apple.com/documentation/swiftui/buttonstyleconfiguration/ispressed), checked 2026-12-01)

## Related

- [App voice](app-voice.md): the tone that decides how much play fits the app
- [Micro animations](micro-animations.md): the small animations that carry much of an app's playfulness
- [Haptics](haptics.md): physical feedback for touches and outcomes
- [Gesture design](gesture-design.md): why a gesture should not be the only way to an action
- [Interface copy](interface-copy.md): the copy rules playful copy builds on
- [Feedback and reinforcement](feedback-and-reinforcement.md): highlight states and other cues that confirm a touch
- [Breaking conventions tactfully](breaking-conventions.md): when departing from a standard iOS pattern is acceptable
- [Voice types](voice-types.md): five example voices and the apps that use them
