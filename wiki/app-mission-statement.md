---
type: topic
title: App mission statement
summary: "Before any design work, write one sentence that says the single thing the app does. If it holds two ideas, keep the one the other depends on."
aliases: [mission statement, parent-child method, one-liner, elevator pitch, pre-design questions, app purpose]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-your-app pp.398-407, design-keep-or-cut p.598]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# App mission statement

A mission statement is one sentence that defines the one thing an app sets out to do [@design-your-app pp.403-404]. The book writes it before any design work, as the answer to the first of three questions, and from then on judges every feature and design item against it [@design-your-app pp.400-401; @design-your-app p.405; @design-keep-or-cut p.598]. Write one once an app gets serious; check against it when someone proposes a feature.

## Rules

- Before you open Sketch, Figma or even pen and paper, answer three questions: what problem the app solves, who is most likely to use it, and what its smallest version looks like. [@design-your-app pp.400-401]
- Give the three questions thirty minutes to an hour. Longer drifts into analysis paralysis. [@design-your-app p.401]
- Leave details and edge cases for later; they come up anyway once you place elements in the interface. [@design-your-app pp.401-402]
- Learning a new API or hacking on an app "just because" needs no statement; the book encourages both. Once an app starts to get serious, side project or day job alike, decide what it is, or you waste a lot of time. [@design-your-app p.402]
- Define what the app is before you ship it. If users tell you what it is after release, and that is not what you meant, you have a problem. [@design-your-app p.403]
- Keep the statement to one sentence. If it runs longer, narrow it. [@design-your-app p.404]
- It need not be grand or ambitious. Aim for short, easy to take in, and one core responsibility. [@design-your-app p.404]
- If the statement holds two ideas → apply the parent-child method: the idea the other depends on is the parent and stays; the dependent idea is the child and becomes a feature. [@design-your-app pp.404-406]
- If several ideas compete for attention → keep the one at the heart of the app; cut the others, or keep them as features that complement it. Two ideas are already a crowd. [@design-your-app pp.406-407]
- Benchmark every feature and every design item against the statement: does it help the app do its one thing better? [@design-your-app p.405; @design-keep-or-cut p.598]
- When you need to refocus on the app, start by rereading the statement. [@design-your-app p.405]
- Let the statement change later if it has to, but start from one you chose on purpose. [@design-your-app p.407]

## How it works

The book offers three sentence shapes; the author uses the last one most [@design-your-app p.403]:

| Shape | Template |
|---|---|
| Category | `(App Name) is a (category of the app) that does (problem it solves).` |
| Audience | `(App Name) (problem it solves) for (target market or audience).` |
| Shortest | `(App Name) (Value add)` |

The parent-child test asks which idea depends on which. You cannot dig into a stock's history without first seeing the stock, so seeing stocks quickly is the parent and the history is a child [@design-your-app p.404]. The child is not gone; it is a feature, not the core idea [@design-your-app p.405].

Once written, the statement does five jobs: it benchmarks features, it is the first thing to read when you lose focus, it tells you what to cut and what to keep, it brings new designers and developers up to speed, and it is the elevator pitch for promotion [@design-your-app p.405].

The book's case for writing it first: a study it cites puts the waste from poor management or unclear objectives at about 10% of every dollar a business spends, and for an app the cost is sunk time [@design-your-app p.402]. Like a writer who has a thesis, research and an outline before facing the blank page, the three questions lay the foundation before design starts [@design-your-app pp.399-400].

## Examples

MiniStocks, the book's running example, gets its statement in three drafts [@design-your-app p.404]:

| Draft | Verdict |
|---|---|
| Three stocks at once, plus their history, for traders who follow only certain companies | Far too long to take in at a glance |
| "MiniStocks shows three stocks quickly while allowing users to view more historical data." | The second half is a feature, not the core |
| "MiniStocks is a stocks ticker built for quick, short-burst viewing of three stocks." | Final: short, one core responsibility |

- **Spend Stack** never defined its "what": finance app, shopping-list companion or running expense calculator. It was all three, and its users ended up greatly influencing what it was and should be. [@design-your-app p.403]
- **Four overlapping circles** (place a trade, view a few stocks quickly, how-to guides, dig into stock data) show what too many ideas fighting for attention look like. [@design-your-app p.407]
- **A photo editor for beginners who want quick edits:** an advanced slider for an obscure setting is cut material for an early version, perhaps for good. [@design-keep-or-cut p.598]

## Pitfalls

- A long statement defeats its purpose. You will glance at it often, and a long one is hard to grasp quickly. [@design-your-app p.404]
- An idea is not an answer. Everybody has app ideas; few think them through past "this sounds neat". [@design-your-app p.401]
- Getting stuck on details too early stops momentum, and that can end a project before it starts. [@design-your-app pp.401-402]

## Related

- [Target audience and positioning](target-audience.md): the second question, who the app is for
- [Scoping version one](version-one-scope.md): the third question, sorting features into now, later and never with the statement
- [Keep or cut](keep-or-cut.md): judging design items against the statement in later releases
- [Start an app design from nothing](start-an-app-design.md): where the statement fits in the book's design process
- [Learning design](learning-design.md): why answering "what am I making" is the hard part of design
- [App voice](app-voice.md): picking one tone and applying it to copy, color and type
