---
type: playbook
title: Add a paywall
summary: "Decide where the paywall appears, build the screen that sells the value, state the trial timeline, then add refunds and subscription status."
aliases: [build a paywall, sell a subscription, monetize the app]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-purchases pp.688-706]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Add a paywall

When this playbook is done, the app asks for money at a moment people accept, on a screen that explains honestly why the paid tier is worth it, and it keeps trials, refunds and subscription status inside the app. The book treats the purchase flow as user experience, because a good experience also sells [@ux-purchases pp.688-689]. Use it when you add in-app purchases or a subscription, or rework a paywall.

## Before you start

- If the app has a free tier or freemium parts → step 1 picks discoverability (step 2), an onboarding offer (step 3), metering (step 4) or a mix of them. Discoverability needs that free tier. [@ux-purchases p.694]
- If the app needs a subscription to work (no free option) → skip step 2, which needs a free tier. The book places the paywall of such apps in the onboarding: do step 3, and give step 7 extra care. [@ux-purchases p.694; @ux-purchases p.697; @ux-purchases p.703]
- **Not in the book:** pricing, conversion tuning and copy tweaks for more activations. The chapter leaves them out on purpose, so settle them elsewhere; see [Paywall design](paywall-design.md). [@ux-purchases p.689]
- The book prints one StoreKit line for refunds and one for subscription information, and no other purchase code; steps 8 to 10 link the page that lists what is missing. [@ux-purchases pp.701-702]

## Steps

1. **Choose when the paywall appears.** Try to avoid a pitch right after launch: people feel bad about an app that opens with a sales pitch, even when paying is the only option. [@ux-purchases pp.693-694] Pick a technique that fits the app's experience: discoverability, onboarding or action-based; others exist. [@ux-purchases p.694] See [When to show the paywall](paywall-timing.md).
2. **Show paid features where they belong (free tier).** Put paid options next to the free ones and open the paywall when people tap one. Consider marking each clearly as paid, perhaps with a lock icon or a "pro" label, so nobody feels tricked; the author thinks it a good idea. [@ux-purchases pp.694-695] Consider natural touch points too: a Settings view, or the end of the release notes after a large update. [@ux-purchases pp.695-696] **Not in the book:** code for the labels, or for a setting that hides paid features; see [When to show the paywall](paywall-timing.md).
3. **Close the onboarding with the offer (onboarding technique).** Apps that require a subscription show the paywall here. [@ux-purchases p.697] Welcome and feature screens first, the offer last, and a read-only demo or tour if you can. [@ux-purchases pp.697-698] Design it for people who found the app on their own, not only for customers of a web app. [@ux-purchases p.699] See [When to show the paywall](paywall-timing.md) and [Onboarding](onboarding.md).
4. **Meter use before you ask (action-based).** Count key actions or days of use locally and show the paywall at the threshold; consider an "Explore Pro" banner in a prominent view instead of a modal nobody asked for. [@ux-purchases p.694; @ux-purchases p.699] **Not in the book:** the thresholds, and code that stores the counts; see [When to show the paywall](paywall-timing.md).
5. **Build a screen that sells.** Tell people why they would love the paid tier instead of only stating a price. [@ux-purchases pp.689-691] List what is free and what is paid side by side, without running down the free tier. [@ux-purchases pp.691-693] If you can make buying fun, in the app's voice, do it. [@ux-purchases p.700] See [Paywall design](paywall-design.md).
6. **Keep it honest.** Never hide the close button, and never write dishonest copy. [@ux-purchases p.704] See [Paywall design](paywall-design.md).
7. **Show the trial timeline.** Before people sign up or start a trial, consider showing the timeframe, the price and what will happen: today, the payment reminder date, the charge date. Send the reminder as a push notification, and consider email as well if you have a backend. [@ux-purchases pp.703-704] **Not in the book:** checking later whether notifications are still allowed; see [Refunds, subscription status and trial timelines](subscription-management.md). Scheduling the reminder and the permission request are on [Local notifications and triggers](local-notifications.md) and [UNUserNotificationCenter and its delegate](unusernotificationcenter.md).
8. **Match the copy to the purchase state.** Offer the free trial only while people are eligible, and take extra care that the copy holds up across the states: in a trial, not in one, up for reactivation. StoreKit's APIs and notifications can keep tabs on the state. [@ux-purchases pp.704-705] **Not in the book:** code that reads trial eligibility or the purchase state; see [Paywall design](paywall-design.md).
9. **Handle refunds in the app.** `Transaction.beginRefundRequest` presents the system refund interface. Tailor the copy to the result, `Transaction.RefundRequestStatus.userCancelled` or `.success`, or offer more help. [@ux-purchases p.701] **Not in the book:** where the transaction comes from and how the status comes back; the printed line discards the result with `try?`. See [Refunds, subscription status and trial timelines](subscription-management.md).
10. **Show the subscription's status.** Show when it renews and which tier people are on, read through the product's `subscriptionInfo`, and list any offer codes. [@ux-purchases p.702] **Not in the book:** the properties of `subscriptionInfo`, and an API for offer codes; see [Refunds, subscription status and trial timelines](subscription-management.md).
11. **Watch it and change it.** A good purchase flow takes many misses: watch how it performs and be ready to change it quickly. [@ux-purchases p.706] See [Paywall design](paywall-design.md).

## Done when

- The app does not open with a sales pitch; the book says to try to avoid one right after launch. [@ux-purchases pp.693-694]
- If paid features appear in the interface, they are clearly marked as paid, as the author suggests. [@ux-purchases p.695]
- The paywall explains the paid tier's value, lists free and paid side by side, and has a visible close button. [@ux-purchases pp.691-693; @ux-purchases p.704]
- People see what a trial will do before it starts, and a used trial is no longer offered. [@ux-purchases pp.703-705]
- Refunds, the renewal date and the tier are reachable inside the app. [@ux-purchases pp.701-702]
- The [Paywall checklist](paywall-checklist.md) passes.

## Since the book

- **iOS 27:** Step 10: offer codes are redeemed through a system sheet, `offerCodeRedemption(options:isPresented:onCompletion:)` in SwiftUI and `AppStore.presentOfferCodeRedeemSheet(from:options:)` in UIKit; Apple marks the earlier `offerCodeRedemption(isPresented:onCompletion:)` deprecated in iOS 27. Codes redeemed outside the app arrive through `Transaction.updates`. See [Refunds, subscription status and trial timelines](subscription-management.md). ([Apple: Supporting offer codes in your app](https://developer.apple.com/documentation/storekit/supporting-offer-codes-in-your-app), [Apple: offerCodeRedemption(isPresented:onCompletion:)](https://developer.apple.com/documentation/swiftui/view/offercoderedemption(ispresented:oncompletion:)), checked 2026-12-01)
- **Book gap:** Step 9: `.success` means the App Store has received the refund request, not that it granted the refund, so word the copy for a pending request. In SwiftUI, Apple presents the refund sheet with `refundRequestSheet(for:isPresented:onDismiss:)`. See [Refunds, subscription status and trial timelines](subscription-management.md). ([Apple: RefundRequestStatus.success](https://developer.apple.com/documentation/storekit/transaction/refundrequeststatus/success), [Apple: refundRequestSheet(for:isPresented:onDismiss:)](https://developer.apple.com/documentation/swiftui/view/refundrequestsheet(for:ispresented:ondismiss:)), checked 2026-12-01)

## Related

- [When to show the paywall](paywall-timing.md): discoverability, onboarding and action-based paywalls, with their costs
- [Paywall design](paywall-design.md): selling instead of listing, the free versus paid comparison, honest copy per purchase state
- [Refunds, subscription status and trial timelines](subscription-management.md): the two StoreKit calls and the three-step trial timeline
- [Onboarding](onboarding.md): the flow a required subscription closes
- [Build the first-run experience](first-run-experience.md): the paywall in order with launch, onboarding and login
- [Paywall checklist](paywall-checklist.md): reviewing the finished flow
