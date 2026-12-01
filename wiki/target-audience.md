---
type: topic
title: Target audience and positioning
summary: "Decide who the app is for before choosing features. A narrow audience shows which pain points matter, how to stand out and which apps to learn from."
aliases: [who is it for, niche audience, North Star apps, saturated market, reference apps]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-your-app pp.407-409, design-your-app pp.413-416]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Target audience and positioning

Who the app is for is the second question to answer before design; it works together with the mission statement to give the app its identity [@design-your-app pp.407-408]. The audience seldom changes the mission statement, but it changes how you carry it out [@design-your-app p.409]. The chapter's bonus questions add positioning: standing out in a crowded market, shipping on iPad, and the apps to look up to [@design-your-app pp.413-415].

## Rules

- Think through who is most likely to use the app: their habits, how they like to be addressed, what matters to them and what does not. [@design-your-app pp.407-408]
- Prefer a focused audience to a catch-all one. If the app turns out not to be for everyone, the book calls that better. [@design-your-app p.408]
- Do not infer a general audience from a universal subject: everyone handles money, yet a finance app need not be for everyone. [@design-your-app p.408]
- Spend some time on the question, without getting hyper-specific. [@design-your-app p.408]
- Narrow the audience as far as you can, but leave room for people just above or below that group. Some overlap between audiences is fine. [@design-your-app pp.408-409]
- If you think the app is for everyone → reconsider. It probably is not, and even a very large audience has overlaps and shared traits to find and design for. [@design-your-app p.409]
- Use the audience to find pain points sooner, and to see what not to build as clearly as what to build. [@design-your-app p.409]
- Keep the mission statement and change the execution for the audience (table below). [@design-your-app pp.408-409]
- If the reason for the app is "this exists already, but I can do it better" → go ahead; the book counts that as a good reason. Respect the saturation, be realistic about your chances, and make up in execution what you lack in originality. [@design-your-app p.413]
- Plan for iPad: the author thinks the answer to shipping on iPad should nearly always be yes, in version one or shortly after. The book defers a lean way to do it, without skimping on design, to its Device Considerations chapter; the iPad design rules are on [Designing for iPad](ipad-design.md). [@design-your-app p.414]
- Pick a few North Star apps that you look up to, keep them on your Home Screen, and go back to them early and whenever you are stuck. [@design-your-app p.415]

## How it works

The same MiniStocks mission statement, carried out for three audiences [@design-your-app pp.408-409]:

| Audience | What the design might add |
|---|---|
| General | Educational features or content on what stocks are and how the market works |
| Established traders or novice investors | Higher information density in places, trusting that users already understand stocks and trading |
| Highly experienced traders | Power-user features that help them judge whether to trade that day |

What looked like a general audience for MiniStocks was really an audience who might be beginners in the finance world [@design-your-app p.409].

The bonus questions supplement the three main ones and never replace them; the author keeps asking them throughout the process [@design-your-app p.413]. The book's reason to plan for iPad: Auto Layout, SwiftUI and UIKit make it easier than ever, and adapting to many form factors is part of good iOS design even on iPhone alone [@design-your-app p.414].

## Examples

- **MiniStocks**, a stocks app, could target everyday users, established traders or novice investors, or highly experienced traders; each needs different design affordances. [@design-your-app p.408]
- **Apple's screen geometry table**, which stops at iPhone X, shows how far apart the smallest and largest iPhones already are. The image is cropped, and the text gives no figures. [@design-your-app p.414]

## Pitfalls

- An "I can do it better" app is probably the hardest kind to make succeed, and several of the author's close colleagues disagree that it is a good reason at all. The book's answer: timeless design can overcome market saturation. [@design-your-app p.413]
- **Not in the book:** how to find out who the users are, or how to check the guess (research, interviews, data). The chapter only asks you to think it through. [@design-your-app pp.407-409]
- **Not in the book:** the chapter names no North Star apps and gives no criteria for choosing them. [@design-your-app p.415]

## Since the book

- **HIG, 2026-06:** The reintroduced design principles say, under Purpose, to investigate existing solutions and avoid re-creating them, and to define what sets the product apart. That leans against the book's view that "I can do it better" is a good reason on its own; both ask you to make the difference clear. ([Apple: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), checked 2026-12-01)
- **iPadOS 26:** Opting out of iPad multitasking and resizing is deprecated (`UIRequiresFullScreen`); iPad apps are expected to handle dynamic resizing, with `UISceneSizeRestrictions` and `prefersInterfaceOrientationLocked` for what limits remain. Plan the iPad layout for resizable windows. ([Apple: UIRequiresFullScreen](https://developer.apple.com/documentation/bundleresources/information-property-list/uirequiresfullscreen), checked 2026-12-01)
- **HIG, 2026-09:** The size spread has grown well past the iPhone X table: the HIG added a page for iPhone Duo (2026-09-09), which has a wide, short outer display and a larger inner one. The HIG's Layout page (updated 2026-09-09) no longer prints a device dimension table; it asks for layouts built on size classes, safe areas and margins, tested at the largest and smallest sizes. ([Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), [Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), checked 2026-12-01)

## Related

- [App mission statement](app-mission-statement.md): the first question, which the audience shapes in execution but seldom changes
- [Scoping version one](version-one-scope.md): the third question, which features ship first
- [App voice](app-voice.md): choosing a tone from the audience and the app's purpose
- [Designing for iPad](ipad-design.md): shipping on iPad without losing design quality
- [Learning design](learning-design.md): keeping favorite apps in sight as a habit for learning design
- [Start an app design from nothing](start-an-app-design.md): where the audience question fits in the design process
