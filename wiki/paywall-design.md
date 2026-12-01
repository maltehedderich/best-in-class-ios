---
type: topic
title: Paywall design
summary: "Explain why the paid tier is worth it, with a free versus paid comparison, in the app's own voice, and with honest copy that matches the user's purchase state."
aliases: [paywall, upsell screen, subscription screen, free versus paid table, dark patterns, promotional copy, pro upgrade screen]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-purchases pp.688-693, ux-purchases pp.700-701, ux-purchases pp.704-706]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Paywall design

In-app purchases and subscriptions drive revenue for most iOS apps, and the book treats them as user experience: a good experience also sells [@ux-purchases pp.688-689]. A paywall should take people through why they would love the product, not just put a price in front of them [@ux-purchases pp.689-691]. Use this page when you design or review the screen that asks for money. When it appears is on [When to show the paywall](paywall-timing.md).

## Rules

- Sell the product: show why people would love it and be glad to pay. A screen with only a price and a Subscribe button tells people what they can buy, which is not selling. [@ux-purchases pp.689-691]
- Draw a clear line between what people *have* on the free plan and what they would *get* by paying. [@ux-purchases p.691]
- List what is free and what is paid, side by side and easy to understand, so people can decide on information they trust. The book's examples are tables with one column per tier. [@ux-purchases pp.691-693]
- Don't run down the free tier. Keep its value and move the focus to how good the paid features are. [@ux-purchases p.692]
- Consider tags on paid-only rows ("Flighty Exclusive", "Best-in-Class") to push their value further. [@ux-purchases p.692]
- If you can make the buying experience more fun, do it, and tailor it to the app's voice ([App voice](app-voice.md)). [@ux-purchases p.700]
- Consider graphics that show what each feature does, rather than a plain list of what subscribing gets you (Castro, below). [@ux-purchases p.700]
- Never hide the paywall's close button, and never write dishonest copy. [@ux-purchases p.704]
- Track the purchase state each person is in (in a trial, not in a trial, up for reactivation and their combinations) and take extra care that the copy holds up in several flows. [@ux-purchases pp.704-705]
- If the user is eligible for a free trial → prompt them to use it ("Try it Free for 7 Days"). Once they have used it and it no longer applies → stop showing it. [@ux-purchases p.705]
- You can keep tabs on that state with StoreKit's APIs and notifications. [@ux-purchases p.705]
- Try to win people over before any monetization screen appears, and balance showing the app's value against asking them to convert. [@ux-purchases p.706]
- Watch how the purchase flows perform and be ready to change them quickly; getting them right takes many misses. [@ux-purchases p.706]

## How it works

The book's reasoning behind the rules:

- People like being sold to. The problem in many apps is that they state what is for sale and stop there. [@ux-purchases p.689]
- The bar is low: scam apps, gamed ratings and fake reviews have taught customers to put up with poor purchase flows. [@ux-purchases p.689]
- The chapter is about making the flow feel right. Better conversion often follows as a byproduct. [@ux-purchases p.689]
- A table of what is free and what is paid lets people make an informed decision about converting, which the book counts as good user experience in itself. [@ux-purchases p.693]
- Shortcuts with apps and payments are the quickest way to a bad reputation. [@ux-purchases p.704]
- Wrong copy for the purchase state costs trust: customers doubt you can get more important things right, and they forgive less than developers do. [@ux-purchases p.705]
- Purchase flows drive revenue, so making them pleasant pays off directly. [@ux-purchases p.706]

## Examples

| App | What it shows | Page |
|---|---|---|
| "Amazing App" (the bad example) | A welcome line, "Unlock all features today for one low price", a Subscribe Now button and $4.99/month: a price and nothing else | [@ux-purchases pp.689-690] |
| Castro | Full-screen, colorful pitch screens, one per feature (per-show settings, Trim Silence, support and extras) | [@ux-purchases pp.690-691] |
| Flighty | A Compare Features sheet with Free and Pro columns. The first two rows are checked in both, every other row only in Pro, several tagged "Flighty Exclusive" or "Best in Class" | [@ux-purchases pp.691-692] |
| Craft | A Personal versus Pro sheet that compares usage limits (blocks, file uploads, storage, version history) and then features | [@ux-purchases pp.692-693] |
| Castro ("Make it Fun") | A playful headline about an ad that sells an ad-free experience, and a "Support Great Software" screen with a large heart. It made the author reconsider subscribing | [@ux-purchases pp.700-701] |

## Pitfalls

- Even a well-made comparison lands badly when it appears right after launch. [@ux-purchases p.693]
- A trial offer shown to someone who has already used the trial is the kind of state mistake that customers forgive less readily than developers do. [@ux-purchases p.705]
- Hidden close buttons and dishonest copy are what the book calls trashy or scammy. [@ux-purchases p.704]
- **Not in the book:** pricing, conversion tuning and copy tweaks for more activations. The chapter leaves them out on purpose. [@ux-purchases p.689]
- **Not in the book:** how to read trial eligibility or the purchase state from StoreKit. p.705 names StoreKit's APIs and notifications but prints no code. [@ux-purchases pp.704-705]

## How to test

- Ask of the paywall: does it only say "here is a price", or does it tell people why they would love the product? [@ux-purchases p.691]
- Walk the copy through each purchase state (eligible for a trial, trial used, in a trial, up for reactivation). The book says StoreKit 2 makes these states easier to test than before. [@ux-purchases pp.704-705]

## Related

- [When to show the paywall](paywall-timing.md): the time to paywall, and where paid features appear in the app
- [Refunds, subscription status and trial timelines](subscription-management.md): refunds, renewal dates, offer codes and the free trial timeline
- [App voice](app-voice.md): the tone the buying screens should share with the rest of the app
- [Add a paywall](add-a-paywall.md): the steps from placement to refunds, in order
- [Paywall checklist](paywall-checklist.md): review items for a purchase flow
