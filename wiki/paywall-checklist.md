---
type: checklist
title: Paywall checklist
summary: "Checks for a purchase flow: value before price, a visible close button, an honest trial timeline, copy that matches the purchase state, refunds inside the app."
aliases: [paywall review, purchase flow review, subscription flow audit]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-purchases pp.688-706]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Paywall checklist

Run this against an app's purchase flow, from the first place a paid feature shows up to the refund, in code review or in the running app, before it ships. Items for one kind of paywall (in onboarding, metered) are not applicable to the others. Pricing and conversion are not part of it: the book leaves them out on purpose [@ux-purchases p.689].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### When and where the paywall appears

- [ ] **Consider:** The paywall is not presented right after launch, before the app has shown any of its value; the book says to try to avoid that. [@ux-purchases pp.693-694] → [When to show the paywall](paywall-timing.md)
- [ ] **Consider:** Paid features shown in the interface are clearly marked as paid, perhaps with a lock icon or a "pro" label. [@ux-purchases p.695] → [When to show the paywall](paywall-timing.md)
- [ ] A marked paid feature opens the paywall when people interact with it. [@ux-purchases pp.694-695] → [When to show the paywall](paywall-timing.md)
- [ ] **Consider:** The paid offer also appears at natural touch points, such as a Settings view or the end of a large update's release notes. [@ux-purchases pp.695-696] → [When to show the paywall](paywall-timing.md)
- [ ] An onboarding paywall comes after the welcome and feature screens, not right at the start. [@ux-purchases pp.697-698] → [When to show the paywall](paywall-timing.md)
- [ ] **Consider:** An onboarding paywall offers a read-only demo or tour, if you can swing one. [@ux-purchases p.698] → [When to show the paywall](paywall-timing.md)
- [ ] An onboarding paywall also works for people who found the app on their own and have no account from a web app. [@ux-purchases p.699] → [When to show the paywall](paywall-timing.md)
- [ ] A metered paywall counts key actions or days of use locally and appears only once the threshold is reached. **Not in the book:** the threshold values; see the page. [@ux-purchases p.694; @ux-purchases p.699] → [When to show the paywall](paywall-timing.md)
- [ ] **Consider:** A metered prompt is a subtle banner or call to action, such as "Explore Pro", rather than a modal nobody asked for, since such a modal can frustrate. [@ux-purchases p.699] → [When to show the paywall](paywall-timing.md)

### The paywall screen

- [ ] The paywall says why people would love the paid tier, not only its price and a Subscribe button. [@ux-purchases pp.689-691] → [Paywall design](paywall-design.md)
- [ ] What is free and what is paid is listed side by side, in a form that is easy to understand. [@ux-purchases pp.691-693] → [Paywall design](paywall-design.md)
- [ ] The comparison does not run down the free tier. [@ux-purchases p.692] → [Paywall design](paywall-design.md)
- [ ] The buying screens fit the app's voice, and are fun where they can be. [@ux-purchases p.700] → [Paywall design](paywall-design.md) · [App voice](app-voice.md)
- [ ] The paywall's close button is visible, not hidden. [@ux-purchases p.704] → [Paywall design](paywall-design.md)
- [ ] The purchase copy is honest; none of it misleads. [@ux-purchases p.704] → [Paywall design](paywall-design.md)

### Trials and purchase state

- [ ] **Consider:** Before someone signs up or starts a trial, the app states the timeframe, the price and what will happen. [@ux-purchases p.703] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] **Consider:** The trial is broken down into three junctures: today, the payment reminder date and the charge date. [@ux-purchases pp.703-704] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] **Consider:** A reminder goes out as a push notification before the charge date and, if the app has a backend, by email too, for people who did not grant notification permission. **Not in the book:** checking later whether notifications are still allowed; the page links the scheduling and permission pages. [@ux-purchases pp.703-704] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] A free-trial offer ("Try it Free for 7 Days") is shown only to people who are still eligible for it. [@ux-purchases p.705] → [Paywall design](paywall-design.md)
- [ ] **Consider:** The app keeps tabs on the purchase state with StoreKit's APIs and notifications. **Not in the book:** code that reads it; see the page. [@ux-purchases p.705] → [Paywall design](paywall-design.md)
- [ ] **Run:** With StoreKit testing, the purchase copy holds up in every state the app tracks: eligible for a trial, in a trial, trial used, up for reactivation. [@ux-purchases pp.704-705] → [Paywall design](paywall-design.md)

### Refunds and subscription status

- [ ] People can request a refund inside the app through `Transaction.beginRefundRequest`, not only through a support ticket or a link to Apple's refund page. [@ux-purchases p.701] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] **Consider:** The app reacts to the refund result, `Transaction.RefundRequestStatus.userCancelled` or `.success`, with fitting copy or an offer of help. **Not in the book:** how the status comes back; the printed line discards it with `try?`. [@ux-purchases p.701] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] **Run:** The refund entry in the app opens the system refund interface. [@ux-purchases p.701] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] The app shows when the subscription renews. [@ux-purchases p.702] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] The app shows which subscription tier people are on. [@ux-purchases p.702] → [Refunds, subscription status and trial timelines](subscription-management.md)
- [ ] Offer codes, if the app has any, are listed in the app. **Not in the book:** an API for them. [@ux-purchases p.702] → [Refunds, subscription status and trial timelines](subscription-management.md)

## Since the book

- **iOS 27:** The offer codes item: offer codes are redeemed through a system sheet, `offerCodeRedemption(options:isPresented:onCompletion:)` in SwiftUI and `AppStore.presentOfferCodeRedeemSheet(from:options:)` in UIKit; Apple marks the earlier `offerCodeRedemption(isPresented:onCompletion:)` deprecated in iOS 27. Codes redeemed outside the app arrive through `Transaction.updates`. See [Refunds, subscription status and trial timelines](subscription-management.md). ([Apple: Supporting offer codes in your app](https://developer.apple.com/documentation/storekit/supporting-offer-codes-in-your-app), [Apple: offerCodeRedemption(isPresented:onCompletion:)](https://developer.apple.com/documentation/swiftui/view/offercoderedemption(ispresented:oncompletion:)), checked 2026-12-01)
- **Book gap:** The refund result item: `.success` means the App Store has received the refund request, not that it granted the refund, so the copy should treat it as pending. In SwiftUI, Apple presents the refund sheet with `refundRequestSheet(for:isPresented:onDismiss:)`. See [Refunds, subscription status and trial timelines](subscription-management.md). ([Apple: RefundRequestStatus.success](https://developer.apple.com/documentation/storekit/transaction/refundrequeststatus/success), [Apple: refundRequestSheet(for:isPresented:onDismiss:)](https://developer.apple.com/documentation/swiftui/view/refundrequestsheet(for:ispresented:ondismiss:)), checked 2026-12-01)

## Related

- [Add a paywall](add-a-paywall.md): building the flow step by step, and fixing a failed item in order
- [When to show the paywall](paywall-timing.md): the three ways to time a paywall
- [Paywall design](paywall-design.md): the screen that sells, and copy that matches the purchase state
- [Refunds, subscription status and trial timelines](subscription-management.md): the StoreKit calls and the trial timeline
- [Build the first-run experience](first-run-experience.md): where a paywall sits in the first launch
