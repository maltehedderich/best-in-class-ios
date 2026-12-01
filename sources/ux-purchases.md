---
type: source
id: ux-purchases
title: "In-App Purchases and Subscriptions"
book: ux
pages: [688, 706]
frameworks: []
ingested: 2026-11-30
---

# In-App Purchases and Subscriptions

Raw text: [raw/chapters/ux-purchases.md](../raw/chapters/ux-purchases.md) · Digest: [meta/digests/ux-purchases.json](../meta/digests/ux-purchases.json)

## Summary

User experience of in-app purchases and subscriptions: sell the value of the paid tier instead of stating a price, and choose when and where the paywall appears (inline discoverability, after an onboarding that shows value, or after metered actions). The chapter also covers keeping purchase information inside the app (refund requests, subscription status, offer codes), explaining a free trial as a three-step timeline, and keeping copy honest and consistent with the user's purchase state. It centers on StoreKit's `Transaction.beginRefundRequest` and `subscriptionInfo` and uses shipping apps as examples. It assumes a freemium or subscription business model and says nothing about pricing strategy or conversion tuning.

## Three Key Takeaways

1. Purchase and subscription flows drive revenue, so making them pleasant pays off directly. [@ux-purchases p.706]
2. Balance showing real value against asking for the purchase, and win people over before any monetization screen appears. [@ux-purchases p.706]
3. A good purchase flow takes many failed attempts, so watch how the flows perform and be ready to change them fast. [@ux-purchases p.706]

## Section map

| Section | Page |
|---|---|
| [Clearly Show Selling Points](../raw/chapters/ux-purchases.md#p691) | 691 |
| [Time to Paywall](../raw/chapters/ux-purchases.md#p693) | 693 |
| › [Discoverability](../raw/chapters/ux-purchases.md#p694) | 694 |
| › [Onboarding](../raw/chapters/ux-purchases.md#p697) | 697 |
| › [Action-Based](../raw/chapters/ux-purchases.md#p699) | 699 |
| [Don't Be Boring](../raw/chapters/ux-purchases.md#p700) | 700 |
| [Handling Refunds](../raw/chapters/ux-purchases.md#p701) | 701 |
| [Show Timely Information](../raw/chapters/ux-purchases.md#p702) | 702 |
| [Set Expectations Upfront](../raw/chapters/ux-purchases.md#p703) | 703 |
| [Don't Be Trashy](../raw/chapters/ux-purchases.md#p704) | 704 |
| [Tailor Promotional Copy](../raw/chapters/ux-purchases.md#p704) | 704 |
| [Three Key Takeaways](../raw/chapters/ux-purchases.md#p706) | 706 |

## Notes

- The refund prose says the function reports the request status, but the snippet discards the outcome with `try?` and shows no status handling. [@ux-purchases p.701]
- The Apple free-trial example (7-day trial, reminder on day 5, charge on day 7) exists only in the screenshot; the text names three junctures: Today, Payment Reminder Date, Charge Date. [@ux-purchases p.703]
- The selling-versus-listing comparison, the Castro pitch screens and the "Make it Fun" examples work only with their images. [@ux-purchases pp.690-700]
- Printed typo that flips the meaning: a "want" is missing in the sentence about paying customers, which intends that the author does not want customers to pay for something they did not expect. [@ux-purchases p.699]

## Derived pages

<!-- generated:derived -->
- [Paywall design](../wiki/paywall-design.md) · topic · pp.688-693, pp.700-701, pp.704-706
- [Refunds, subscription status and trial timelines](../wiki/subscription-management.md) (updated) · topic · pp.701-704
- [When to show the paywall](../wiki/paywall-timing.md) · topic · pp.693-700
- [Add a paywall](../wiki/add-a-paywall.md) (updated) · playbook · pp.688-706
- [Build the first-run experience](../wiki/first-run-experience.md) (superseded) · playbook · pp.693-704
- [Paywall checklist](../wiki/paywall-checklist.md) (updated) · checklist · pp.688-706
<!-- /generated:derived -->
