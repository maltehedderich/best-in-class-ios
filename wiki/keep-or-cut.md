---
type: topic
title: Keep or cut
summary: "Keep what serves the mission statement, closes a security problem or is a rare differentiator. Cut what is out of scope, adds little or is not working yet."
aliases: [scope cutting, feature prioritization, major differentiator, navigating disagreements, release scoping, what ships in 1.0, launch scope]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-keep-or-cut pp.597-603]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Keep or cut

Shipping on time is hard for teams of every size, and deciding what goes into a release, what waits and what goes is part of the designer's job, not only the product manager's [@design-keep-or-cut p.597; @design-keep-or-cut p.601]. The book gives three reasons to keep a design item and three to cut it [@design-keep-or-cut pp.598-600]. Use this page when a release is too big, or when someone proposes a design that may not belong in it.

## Rules

- Benchmark every design item for the next release against the app's mission statement before you start on it: does it help the app do its core job better? [@design-keep-or-cut p.598]
- If an item does not serve the mission statement → make it one of your first proposed cuts. It can still happen later. [@design-keep-or-cut p.598; @design-keep-or-cut p.600]
- If a design does not clearly serve the mission statement → find out why, and whether it can change to fit the app's purpose better. [@design-keep-or-cut p.600]
- If something has security implications (sensitive data leaking, one user seeing another user's data) → ship it and its design quickly, without lowering quality. [@design-keep-or-cut pp.598-599]
- Help with the design side of security fixes: copy, explanations, a modal alert, a way to explain something complex to millions of users. [@design-keep-or-cut p.599]
- Make room for a major differentiator, a hook or novel feature that sets the app apart, but only one or two per release. [@design-keep-or-cut p.599]
- Be strict about what counts as a differentiator. Many such items are only fun or new, do not support the mission statement, and can wait. [@design-keep-or-cut p.599]
- Show a design to developers early, often and openly. They know which parts need more discussion. [@design-keep-or-cut pp.599-600]
- If a developer says an item is out of scope or too hard for this release → take them at their word and cut it for now. [@design-keep-or-cut p.600]
- If a design is not coming together → do not ship it if you can avoid that; work on something else until it does. [@design-keep-or-cut p.600]
- In a disagreement, be agreeable: assume your own view may be less valid than you first thought, and phrase objections as questions. [@design-keep-or-cut p.601]
- If you are vetoed, accept it. [@design-keep-or-cut p.601]

## How it works

The six reasons, as the chapter orders them [@design-keep-or-cut pp.598-600]:

| Decision | Reason | Note |
|---|---|---|
| Keep | It fits the mission statement | The main test; every choice should pass through it |
| Keep | It has security implications | Ship fast, at full quality |
| Keep | It is a major differentiator | One or two per release, if that |
| Cut | A developer says it is out of scope | Cut for now, not for good |
| Cut | It does not truly make the app better | The inverse of the first reason to keep |
| Cut | The design is not working yet | Hold it back until it comes together |

The book's reason to be strict: design, building that design and revising both each take a lot of time [@design-keep-or-cut p.598]. Differentiators usually take a designer a fair amount of time to get right, so do them, but not in bulk [@design-keep-or-cut p.599]. Working with developers runs both ways: they inform your design, and your design often informs their architecture [@design-keep-or-cut p.600].

## Examples

- **A photo editor whose statement is "App X helps beginner photographers edit photos quickly":** an advanced slider for an obscure editing setting is cut material for an early version, and maybe altogether. [@design-keep-or-cut p.598]
- **A corner radius tweak** that looks easy can be very hard to build, and something you assumed too hard can turn out easy. [@design-keep-or-cut p.599]
- **A toggle:** instead of saying it does not work there, ask whether anyone has considered moving it to the right so it flows with the rest of the interface. [@design-keep-or-cut p.601]

## Pitfalls

- It is easy to convince yourself and others that almost anything is a differentiator. [@design-keep-or-cut p.599]
- Security fixes are not only the programmers' job; they often need copy, explanations or alerts. [@design-keep-or-cut p.599]
- "Perfect is the enemy of good" does not always apply to design. The goal is not perfection but your best work, and good design cannot be forced out of you. [@design-keep-or-cut p.600]
- Defending your choices behind walls gets you nowhere; the other side already thinks you are wrong. [@design-keep-or-cut p.601]
- In a job or a team, things outside your control may force a design out before it works; the advice to hold it back applies most when the call is yours. [@design-keep-or-cut p.600]
- **Not in the book:** what to do when reasons clash, such as a differentiator that a developer calls out of scope. The chapter gives no order between the reasons to keep and the reasons to cut. [@design-keep-or-cut pp.598-600]

## Related

- [App mission statement](app-mission-statement.md): writing the statement every item is measured against
- [Scoping version one](version-one-scope.md): the same sorting for a first release, into now, later and never
- [Start an app design from nothing](start-an-app-design.md): the design process that the mission statement starts
