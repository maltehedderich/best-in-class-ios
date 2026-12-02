---
type: topic
title: Accessibility mindset
summary: "Check the accessibility impact of every feature before you design or code it, use your own app with assistive technologies, and never treat the work as finished."
aliases: [accessibility impact check, business case for accessibility, accessibility is never done, deferring accessibility]
domains: [accessibility]
frameworks: []
platforms: [iphone, ipad]
sources: [a11y-mindset pp.16-21, a11y-basics p.21, a11y-epilogue pp.384-386]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility mindset

Apple's frameworks give an app much of its accessibility for free, yet many apps still shut out the people who need assistive features, often for years [@a11y-mindset pp.16-17]. The book's answer starts as a habit, not an API: weigh accessibility before the work begins, learn it in small steps by using your own app, and keep at it as long as the app ships [@a11y-mindset pp.17-19; @a11y-epilogue p.386]. The APIs are on the [Accessibility](accessibility.md) hub.

## Rules

- Before you dive into a task's code, design or specification, weigh its accessibility impact. The book's flow chart (How it works) sends a task that fails the check to proposed changes. [@a11y-mindset p.18]
- Get every discipline on board where you can. Where the team isn't there yet, start with your own work. [@a11y-mindset p.18]
- Treat accessibility as work you are going to get done, not as something that would be nice to have. [@a11y-mindset p.17]
- If "it's the right thing to do" doesn't win the budget → argue competitive advantage: many popular apps do little for accessibility, so supporting it can draw their users to you. [@a11y-mindset p.19]
- If you don't know where to start → start small with the foundations, then add more advanced support as your confidence grows. [@a11y-mindset p.19]
- To choose where to start, sort the work into the book's four areas, each with a typical user complaint: vision (text is hard to read), hearing (no captions), physical and motor skills (a button cannot be touched) and literacy and learning (what is conveyed is unclear). [@a11y-basics p.21]
- Use your own app with assistive technologies such as Screen Curtain, VoiceOver or Voice Control turned on; the book calls it one of the best ways to learn what to support. [@a11y-mindset p.19]
- Don't push accessibility to the next sprint or the next release. Those promises tend to end with the work dropped. [@a11y-epilogue p.385]
- Don't take any milestone as the finish line: zero errors in Accessibility Inspector, a passed audit, a testing budget and feedback from people with disabilities are all steps. [@a11y-epilogue p.386]
- Make the app a little better than it was the day before, every day. [@a11y-epilogue p.386]

## How it works

The book's flow chart sets two ways of taking on a task side by side [@a11y-mindset p.18]:

| Without the mindset | With the mindset |
|---|---|
| Get task → begin work → ship | Get task → consider the accessibility impact → all good? Yes: begin work → ship. No: propose changes → ship |

The caption admits the second path takes longer, and says the product works for a much wider audience [@a11y-mindset p.18].

Almost every developer wants accessible apps, yet many apps lack the basics. The reasons run from not knowing what to do to the work being hard to sell as a product manager [@a11y-mindset p.17], and not knowing where to start [@a11y-mindset p.19].

The reasons the book gives for doing the work:

| Reason | Argument | Page |
|---|---|---|
| It is right | Users with accessibility needs meet needless friction; an accessible app lets everyone in | [@a11y-mindset pp.18-19] |
| It is good business | Many popular apps barely support accessibility; you can win their users and still serve the business | [@a11y-mindset p.19] |
| It pays off from every side | It is moral, raises usage and brings more users | [@a11y-mindset p.21] |

Empathy comes from two things together: knowing the accessibility APIs, and using apps with assistive technologies turned on. Developers who are good at accessibility built it by using those technologies in their own apps [@a11y-mindset p.20].

The epilogue grounds the work in people: imagine being blind, or unable to use your hands or to speak, and finding that the apps you need don't support the accessibility APIs [@a11y-epilogue p.385]. The work matters to those people and is never finished; the book calls never being done a blessing, a privilege and a responsibility [@a11y-epilogue pp.385-386].

## Pitfalls

- Plenty of apps with millions of users handle the accessibility APIs badly or not at all. [@a11y-epilogue p.385]
- Deferral slides by stages: "we can put it on the next sprint" turns into "it's technically challenging" and ends in "we'll keep an eye on it". [@a11y-epilogue p.385]
- You can't cover all of accessibility at once. Cover some of it, and more over time. [@a11y-mindset p.21]
- New APIs appear and old ones change, so what you know about accessibility keeps moving, as programming does. [@a11y-mindset p.19]

## How to test

There is no pass or fail for a mindset. The book's practice is to use the app with assistive technologies turned on [@a11y-mindset pp.19-20]: run a task with [Screen Curtain](screen-curtain.md), follow [Test a screen with assistive technologies](test-accessibility.md), and review each screen with the [Accessibility audit checklist](accessibility-audit-checklist.md). A clean audit is a step, not the end [@a11y-epilogue p.386].

## Since the book

- **HIG, 2025-06:** The App Store product page can show Accessibility Nutrition Labels, an Accessibility section that lists the features an app supports. The HIG suggests evaluating your app's support and communicating it there. ([Apple: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), [Apple: Accessibility updates](https://developer.apple.com/documentation/updates/accessibility), checked 2026-12-01)

## Related

- [Test a screen with assistive technologies](test-accessibility.md): the testing routine with VoiceOver, Voice Control and the Inspector
- [Accessibility audit checklist](accessibility-audit-checklist.md): the review to run on each screen
- [Screen Curtain](screen-curtain.md): using the app with the display off
- [Accessibility](accessibility.md): every accessibility page, by topic
- [VoiceOver](voiceover.md): where accessibility work usually starts
- [Voice Control](voice-control.md): the other technology the book tells you to try on your own app
