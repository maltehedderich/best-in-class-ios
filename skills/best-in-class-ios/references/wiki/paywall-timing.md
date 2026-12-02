---
type: topic
title: When to show the paywall
summary: "Try to avoid a pitch at launch. Consider paid features shown in place that open the paywall on tap, an onboarding that proves value before the offer, or a paywall after metered actions."
aliases: [time to paywall, action-based paywall, discoverable paid features, paywall in onboarding, demo mode, freemium, metered paywall, Explore Pro banner]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-purchases pp.693-700, design-scattering pp.421-422]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# When to show the paywall

"Time to paywall" is the book's name for the span from launching the app to the first sales prompt. There is no single right length; it depends on the experience the app offers [@ux-purchases p.694]. The book gives three techniques that respect the user: discoverable paid features, a paywall at the end of onboarding, and a paywall after metered actions [@ux-purchases p.694]. What the paywall itself says is on [Paywall design](paywall-design.md).

## Rules

- Try to avoid a pitch right after launch: even a well-made paywall is received worse there, and people feel bad about an app that opens with a sales pitch. [@ux-purchases pp.693-694]
- If paying is the only option (no free trial, no freemium version) → there is still a way to sell. Try to avoid the pitch at launch all the same. [@ux-purchases pp.693-694]
- Pick the time to paywall for your app's experience, starting from the three techniques below. Others exist. [@ux-purchases p.694]

**Discoverability** (the app has a free tier or freemium parts):

- Show paid options in the interface next to the free ones, and present the paywall when people interact with one. [@ux-purchases pp.694-695]
- The author thinks it a good idea to mark each paid feature clearly as paid, perhaps with a lock icon or a "pro" label, so it stays discoverable and nobody feels tricked. [@ux-purchases p.695]
- To go further, offer a setting that hides paid features altogether. [@ux-purchases p.695]
- Consider natural touch points for paid offerings: a Settings view, or the end of the release notes for a large update. [@ux-purchases pp.695-696]
- Keep it tasteful: prominent without being plainly front and center. Remind people who use the app a lot that it can be even better. [@ux-purchases p.697]

**Onboarding** (the app needs a subscription to work, such as a SaaS product with no free option):

- Deliver value fast: welcome and feature screens first, the paid offer last. Tell people why they would want the service before the payment. [@ux-purchases pp.697-698]
- If you can, add a read-only demo mode or tour so people can try the product before they pay or start a trial. [@ux-purchases p.698]
- Don't assume every user already pays through your web app. Some will find the app on their own; design for them too. [@ux-purchases p.699]

**Action-based** (meter use, like a ratings prompt):

- Track the relevant metrics locally: key actions (a number of posts in a social app), time or days of use, or both. Show the paywall once the threshold is reached. [@ux-purchases p.694; @ux-purchases p.699]
- Consider a subtle banner or call to action in a prominent view ("Explore Pro") instead of a modal paywall people did not ask for. [@ux-purchases p.699]

The book's own app sketch, MiniStocks, brings in monetization only after the app has proven its value, and defers sign-up too ([Deferring sign-up and login](deferred-login.md)) [@design-scattering p.422].

## How it works

| Technique | Use when | How | Cost | Page |
|---|---|---|---|---|
| Discoverability | The app has a free tier or freemium parts | Paid features appear in place and open the paywall on tap | A bit of work if you also let people hide them | [@ux-purchases pp.694-695] |
| Onboarding | The app needs a subscription to work | Feature screens, then the offer; a demo mode if you can | Several people drop off at the paywall | [@ux-purchases pp.697-698] |
| Action-based | You want confidence that people already enjoy the app | Count actions or days locally, then show the paywall or a banner | An unrequested modal frustrates | [@ux-purchases p.699] |

The book's reasoning:

- People want to feel in control of the whole buying experience, and not forced into a purchase. [@ux-purchases p.695; @ux-purchases p.700]
- A paid feature that is not marked as paid feels like a "gotcha", and annoyed people are hard to sell to. [@ux-purchases p.695]
- A paywall in onboarding gives newcomers no way to feel out the product, so many leave right there. A demo lets them confirm it is what they expected, or leave. Both outcomes are fine: you want paying customers who get what they expected. [@ux-purchases pp.698-699]
- Apps that put the paywall in onboarding often assume their users came from a web app with a paid account. Organic discovery breaks that assumption. [@ux-purchases p.699]
- Once the threshold is reached, you can be fairly confident that people already enjoy the app. [@ux-purchases p.699]

## Examples

| Example | What it shows | Page |
|---|---|---|
| Photo editor (hypothetical) | Premium filters shown with the free ones; the paywall opens when one is used | [@ux-purchases pp.694-695] |
| Castro | A "Castro Plus, Unlock All Features" row at the top of Settings | [@ux-purchases pp.695-696] |
| Apollo | The paid tier, with its yearly price and a Get Apollo Ultra button, at the end of the release notes of a big update | [@ux-purchases p.696] |
| Onboarding wireframe | Four screens: a welcome with the first feature, two more features, then the offer of paid features | [@ux-purchases p.697] |
| Buffer | "Take a Tour" on the sign-up screen opens a read-only demo with a fake shoe brand and Demo and Exit buttons | [@ux-purchases p.698] |
| MiniStocks sketches | Splash, Sign Up and Subs flows drawn side by side to compare openings ([Flow sketching](flow-sketching.md)) | [@design-scattering p.421] |

## Pitfalls

- A modal paywall that pops up without the user asking can frustrate. [@ux-purchases p.699]
- A paywall in onboarding without a demo loses people who could not try the product first. [@ux-purchases p.698]
- p.699 is missing a word: the sentence means the author does *not* want customers paying for something other than what they expected. [@ux-purchases pp.698-699]
- **Not in the book:** thresholds. The book says "X posts" and "X amount of time or days" and gives no numbers. [@ux-purchases p.699]
- **Not in the book:** code for any of the three techniques: how to store the metered counts, label paid features or build the option to hide them. [@ux-purchases pp.694-699]

## Related

- [Paywall design](paywall-design.md): what the paywall says once it appears
- [Onboarding](onboarding.md): the onboarding flow a subscription offer would close
- [Deferring sign-up and login](deferred-login.md): letting people in before asking for an account
- [Add a paywall](add-a-paywall.md): the steps from placement to refunds, in order
- [Sketching flows at low fidelity](flow-sketching.md): the MiniStocks sketches where the monetization choice is made
- [Refunds, subscription status and trial timelines](subscription-management.md): refunds, renewal status and trial timelines inside the app
- Playbooks and checklists that use this page: [Paywall checklist](paywall-checklist.md), [Build the first-run experience](first-run-experience.md)
