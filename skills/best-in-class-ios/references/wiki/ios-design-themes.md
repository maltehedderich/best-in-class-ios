---
type: topic
title: "Clarity, deference and depth"
summary: "An app feels at home on iOS when it follows Apple's three themes: clear text and icons, content ahead of chrome, and layers that show hierarchy. Clarity comes first."
aliases: [clarity, deference, depth, feeling at home, negative space, content first, iOS design themes]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-home pp.585-594]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Clarity, deference and depth

The book sums up its design advice in one phrase: an app should feel at home on iOS. Such an app uses the platform's design paradigms, is easy to navigate and uses system features, and people trust it [@design-home pp.585-586]. Apple's three iOS design themes, clarity, deference and depth, are the compass for getting there; Apple rethought them for iOS with the iOS 7 redesign [@design-home p.586]. Use this page to judge a screen as a whole, or to come back to design after months away, which is what the book suggests the chapter is for [@design-home p.586].

## Rules

- Use the three themes as the compass for design decisions. The book finds it helps to remember them in the order clarity, deference, depth, which is also the order Apple presents them in. [@design-home p.586; @design-home p.593]
- Put clarity first. Without it, following deference and depth will not save the design. The ranking is the book's; the author doubts Apple would ever rank the themes. [@design-home p.589]
- **Clarity:** keep text legible at every size, so type still works when it is set larger. [@design-home pp.586-587]
- **Clarity:** ship crisp icons at the right size. Blurry icons show that design was an afterthought. [@design-home pp.587-588]
- **Clarity:** use negative space in moderation. The right amount makes a screen feel right; too much squeezes the content and the screen feels cramped. [@design-home pp.588-589]
- **Deference:** make the content the hero. Gestures, bezels and shadows have their place, but on iOS they must not be the hero. [@design-home p.590]
- **Deference:** keep bezels, gradients and drop shadows to a minimum; a heavy shadow around a list makes people notice the adornment instead of the content. [@design-home pp.589-591]
- **Depth:** use a navigation stack for drill-down, so people feel they go deeper with each choice and always know how they got there. [@design-home pp.591-592]
- **Depth:** use layers to show what needs attention now: what sits on top is what to act on. An alert on top says there is no other choice. [@design-home p.593]
- **Depth:** use realistic motion to show hierarchy: people know they can drag a presented sheet up and down to see more options. [@design-home p.593]

## How it works

The themes in Apple's definitions, as the book quotes them, and what the book shows for each [@design-home pp.586-593]:

| Theme | Apple's definition, in short | What the book shows | Page |
|---|---|---|---|
| Clarity | Legible text at every size, precise icons, subtle adornments, a focus on function; negative space, color, fonts and graphics highlight content and show interactivity | Type that scales, crisp and blurry icons, right and excessive insets | [@design-home pp.586-589] |
| Deference | Motion and a crisp interface help people with the content without competing with it; content fills the screen, translucency and blur hint at more, few bezels, gradients and shadows | A list drowned in shadow | [@design-home pp.589-591] |
| Depth | Distinct layers and realistic motion convey hierarchy; touch and discoverability give access to more without losing context; transitions give a sense of depth | Settings drill-down, a lifted photo with its menu, alerts and sheets | [@design-home pp.591-593] |

The book's reading of deference: deferring means saying that one thing matters less than another. The adornment still has its place, but it only complements the content [@design-home p.590]. Depth works in two senses: the navigation sense of going from shallow to deep, and the literal sense of layers stacked over each other [@design-home pp.592-593].

## Examples

- **Maps bottom sheet at two text sizes:** at the larger size the text stays legible and the Favorites row reflows. [@design-home p.587]
- **"What's New in Maps" twice:** crisp icons on one phone, blurry ones on the other. [@design-home pp.587-588]
- **The book's Feed list twice:** a modest margin keeps most rows on one line; large side insets wrap them onto two lines and the screen feels cramped. [@design-home pp.588-589]
- **The Feed list in a heavy shadow:** the shadow draws the eye away from the content. [@design-home pp.590-591]
- **Settings, then General, then About:** each push goes one level deeper, and the way back stays clear. [@design-home p.592]
- **A photo context menu:** the photo is lifted above a blurred, dimmed background, with Copy, Share and Favorite below it. [@design-home p.593]

## Pitfalls

- The text says a sheet "like in the Maps photos above" shows realistic motion, but the image above it is the photo context menu; the Maps sheet is the p.587 figure. [@design-home p.587; @design-home p.593]
- **Not in the book:** values for any of this: how much inset is too much, which icon sizes or resolutions to ship, how much shadow is acceptable. [@design-home pp.587-591]

## How to test

- Raise the text size and look at each screen again: the text should stay legible and rows should reflow. [@design-home p.587]
- Look for icons that are blurry or sized wrong. [@design-home pp.587-588]
- Ask what the eye lands on first, the content or the decoration around it. [@design-home pp.590-591]
- Drill into the deepest screen and ask whether you can tell how you got there. [@design-home p.592]

## Since the book

- **HIG, 2026-06:** The HIG's reintroduced Design principles page names eight principles: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft and delight; clarity, deference and depth are not among them. It offers them as tools to weigh competing priorities; simplicity includes establishing hierarchy, and agency staying out of the way. ([Apple: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), checked 2026-12-01)
- **iOS 26:** Controls and navigation such as tab bars and sidebars float in a Liquid Glass layer above the content, which scrolls and peeks through beneath them; standard components adopt it automatically. Don't use Liquid Glass in the content layer, and use it sparingly on custom controls; standard materials (`UIBlurEffect`, `Material`) remain for structure within the content. ([Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 26:** Sheets, action sheets and menus take on Liquid Glass. Half sheets are inset from the display edge so content peeks through and turn more opaque at full height; action sheets originate from the control that opens them; buttons morph into menus and popovers. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **Book gap:** For crisp custom interface icons, the HIG says to use a vector format (PDF or SVG), which the system scales for high-resolution displays, or a custom SF Symbol; a PNG icon needs a version for each resolution. It gives no numbers for insets or shadows. ([Apple: Icons](https://developer.apple.com/design/human-interface-guidelines/icons), checked 2026-12-01)

## Related

- [Breaking conventions tactfully](breaking-conventions.md): when an app can depart from iOS conventions and still feel at home
- [Design review checklist](design-review-checklist.md): the three themes as review items, with the other design checks
- [Navigation structure](navigation-structure.md): drill-down and the other navigation types that carry depth
- [Learning design](learning-design.md): how to build the design sense the themes depend on
- [Dynamic Type](dynamic-type.md): making text legible at every size
- [Context menus](context-menus.md): the layered menu the depth example shows
