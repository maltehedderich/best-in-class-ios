---
type: topic
title: Micro animations
summary: "Consider a micro animation when it informs, reinforces an action, directs attention or delights. Try to keep it under a second, and typically tie it to an event."
aliases: [micro-interactions, little animations, toaster banner, animation duration, animation timing]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-micro-animations pp.791-802]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Micro animations

"Micro animations" is the book's name for little animations, usually shorter than a second, that make an interaction feel confident and pleasant; the author says it is his term, not an industry one [@ux-micro-animations p.793]. They fill part of the gap that opens when software replaces the feel of hardware, next to haptics, which supply the physical half of that feedback [@ux-micro-animations pp.792-793]. Use this page to decide whether an interaction deserves an animation, and how long it may run.

## Rules

- Consider a micro animation when it fits one of four jobs: it informs, reinforces an action, directs attention to an element, or delights. The book adds that their use goes beyond this list. [@ux-micro-animations p.795]
- Try to keep each one under a second, and snappy. The book's warning: your animations are probably too long. [@ux-micro-animations pp.797-798]
- If the animation answers a pointer hover on iPad → keep it quick. A hover that makes people wait two seconds for the animation does not work. [@ux-micro-animations p.797]
- Don't animate everything. Each micro animation has to be earned and must not distract; an app where every element pops, scales and fades has become a toy. [@ux-micro-animations pp.795-796; @ux-micro-animations p.802]
- Keep the tap fade of stock `UIButton` and `Button`. A button that gives no feedback makes people wonder whether the tap registered, or whether the app froze or broke. [@ux-micro-animations p.796]
- Treat micro animations as additive: the interaction must work without the animation, which only makes it better. [@ux-micro-animations p.797; @ux-micro-animations p.799]
- Typically tie a micro animation to something that happened. If it is not tied to an event, make sure it still helps the user along. [@ux-micro-animations p.800]
- Let one animation do several jobs where it fits, such as a banner that confirms what the user did and reports the result. [@ux-micro-animations pp.798-799]
- Let the [app's voice](app-voice.md) decide how micro animations look and feel, never whether there are any. A serious, all-business app uses them too, styled to match, the way it styles its buttons. [@ux-micro-animations p.799]
- When you look for places to add one, ask whether an animation would make something more informative, ease anxiety ("did I really delete this post?"), clarify navigation, or bring delight. [@ux-micro-animations p.800]
- Where software has replaced a physical control, pair the visual feedback with [haptics](haptics.md); the system keyboard pops each tapped key and, since iOS 16, can play a haptic. [@ux-micro-animations pp.792-793]
- Watch the total: animations are easy to sprinkle in and become too much over time, and nothing drains the user's attention budget faster. [@ux-micro-animations pp.797-798]
- Keep a collection of micro animations you liked: a note with a screenshot, what each was for and why it worked. It shows where people expect them, where they are a pleasant extra, and how other designers solved the same problem. [@ux-micro-animations pp.800-801]

## How it works

- The phone keyboard is the book's starting point. Physical keyboards gave typing a feel; a touch-only keyboard has to give it back through fine-grained feedback on every interaction. [@ux-micro-animations pp.791-792]
- Apple's own micro animations are short and have a single purpose, and they stay out of the way. The book suggests looking for chances like these in your own app. [@ux-micro-animations p.797]
- Not every micro animation answers a tap. Some reveal a tool tip or a banner; judge those by the same four jobs. [@ux-micro-animations p.800]
- Voice sets the style, not the presence: the discussion with your team should look like designing any component. Every app has buttons that do the same job, but their styling varies endlessly. [@ux-micro-animations p.799]

## Examples

| Example | What it does | Page |
|---|---|---|
| The keyboard pops up and enlarges each tapped key | Reinforces the action | [@ux-micro-animations p.793] |
| Like and favorite buttons in social apps pop and scale | Delights | [@ux-micro-animations p.793] |
| The toaster banner ("Jordan's AirPods Max, Connected") slides down and scales its contents | Informs; p.798 adds that such banners usually reinforce an action as well | [@ux-micro-animations pp.793-794; @ux-micro-animations p.798] |
| Messages scales and fades in a small "Delivered" label once the send succeeds, then fades it out after a few seconds | Gives confidence that the message went through | [@ux-micro-animations pp.794-795] |
| A disabled element that jiggles, with a haptic, when tapped (the book's suggestion) | Says the element is not available | [@ux-micro-animations p.795] |
| Stock buttons fade while tapped | Confirms that the tap registered | [@ux-micro-animations p.796] |
| In Settings, the row you came from fades slowly out of selection after you swipe back | Informs: shows where you came from | [@ux-micro-animations p.797] |
| Twitter's "Your Tweet was sent" banner after posting | Reinforces the action and informs of the result | [@ux-micro-animations p.798] |
| Tool tips that point at a new element and say what it does | Directs attention and informs | [@ux-micro-animations p.799] |

## Pitfalls

- An app full of popping, scaling and fading reads as a toy; the book's takeaway is that a little goes a long way. [@ux-micro-animations p.796; @ux-micro-animations p.802]
- **Not in the book:** the chapter prints no code and names no animation API, curve or duration beyond "less than a second". The only types it names are `UIButton` and `Button`, for their built-in fade. [@ux-micro-animations pp.796-797]
- **Not in the book:** this chapter never mentions Reduce Motion. What to do with animations when the setting is on is on [Reduce Motion](reduce-motion.md). [@ux-micro-animations pp.791-802]
- **Not in the book:** p.801 recommends a site for examples, but the printed address stops at `https://www.reddit.com/r/`, with no subreddit name. [@ux-micro-animations p.801]

## Since the book

- **iOS 26:** Standard controls have a refreshed look and come to life when people interact with them: slider and toggle knobs turn into Liquid Glass, and buttons morph into menus and popovers. Rebuild with the current SDK and review `Button` and `UIButton`; for a glass button use the `glass` or `glassProminent` style in SwiftUI, `glass()` or `prominentGlass()` in UIKit. The HIG still says every custom button needs a press state, or it can feel unresponsive. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), checked 2026-12-01)
- **Book gap:** The HIG gives no duration either. It asks for brief, precise feedback animations, little motion on interactions that occur frequently, and motion people can cancel instead of waiting for it. It also says to make motion optional and never the only carrier of important information, supplemented by haptics and audio; system components adjust their own motion to accessibility settings. ([Apple: Motion](https://developer.apple.com/design/human-interface-guidelines/motion), checked 2026-12-01)
- **Book gap:** In SwiftUI, animate a state change with `withAnimation(_:_:)` or `animation(_:value:)`, passing an `Animation` such as the spring presets `smooth`, `snappy` or `bouncy`; `default` is a spring. In UIKit, `UIViewPropertyAnimator` animates view changes and lets you modify them while they run. ([Apple: Animation](https://developer.apple.com/documentation/swiftui/animation), [Apple: withAnimation](https://developer.apple.com/documentation/swiftui/withanimation(_:_:)), [Apple: default](https://developer.apple.com/documentation/swiftui/animation/default), [Apple: UIViewPropertyAnimator](https://developer.apple.com/documentation/uikit/uiviewpropertyanimator), checked 2026-12-01)

## Related

- [Feedback and reinforcement](feedback-and-reinforcement.md): the four kinds of feedback, and why most interactions need none
- [Haptics](haptics.md): the physical feedback that pairs with micro animations
- [Reduce Motion](reduce-motion.md): toning animations down, or skipping them, for users who ask for less motion
- [App voice](app-voice.md): the tone that decides how your micro animations look
- [symbolEffect and magic replace](symboleffect.md): animating SF Symbols
- [Custom view controller transitions](custom-view-controller-transitions.md): when to write a custom transition and which objects it needs
- [Playfulness](playfulness.md): small optional delights that stay out of the way
- [Reloading data](reloading-data.md): loading indicators and animated reloads
