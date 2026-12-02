---
type: topic
title: Refunds, subscription status and trial timelines
summary: "Keep purchase information inside the app if you can: the system refund sheet, renewal date and tier, offer codes, and a three-step timeline of what a free trial will do."
aliases: [Transaction.beginRefundRequest, subscriptionInfo, Transaction.RefundRequestStatus, StoreKit, refund request, free trial timeline, offer codes]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-purchases pp.701-704]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Refunds, subscription status and trial timelines

Once someone pays, or is about to start a trial, the book wants the rest of the purchase life cycle inside the app: requesting a refund, seeing the subscription's state, and knowing what a free trial will do and when [@ux-purchases pp.701-703]. Keeping these in the app avoids needless friction [@ux-purchases p.702]. The StoreKit calls the book prints are one line each.

## Rules

- Expect refunds, and make them easy to request. [@ux-purchases p.701]
- Start a refund from the app with `Transaction.beginRefundRequest`, which presents the system's refund interface. It beats answering a support ticket or sending people to Apple's refund page with a URL. [@ux-purchases p.701]
- Use the result of the refund request to tailor the app's copy, or to offer more help. [@ux-purchases p.701]
- Make important purchase information available inside the app, and keep it there if you can: it feels easier and adds no needless friction. [@ux-purchases p.702]
- If you have offer codes (for example for reactivation) → list them in the app. [@ux-purchases p.702]
- Show the subscription's status: when it renews and which tier the person is on. [@ux-purchases p.702]
- Read the renewal date, status and more from StoreKit, through the product's `subscriptionInfo`. [@ux-purchases p.702]
- Before someone signs up or starts a trial, consider stating the timeframes, the price and what will happen. This matters most when the paywall is part of onboarding. [@ux-purchases p.703]
- Break the trial down into three junctures: today, the payment reminder date and the charge date. [@ux-purchases pp.703-704]
- On the reminder date, send a push notification. If you have a backend, consider email too: the user may not have granted notification permission. [@ux-purchases pp.703-704]

## How it works

The refund request reports one of two statuses, as the book lists them [@ux-purchases p.701]:

| Status | Meaning |
|---|---|
| `Transaction.RefundRequestStatus.userCancelled` | The user cancelled the request |
| `Transaction.RefundRequestStatus.success` | The refund was processed |

The trial timeline. The text names the three junctures; the slide shows Apple's example, Ocean Journal, with a 7-day trial [@ux-purchases pp.703-704]:

| Juncture | What to tell people | Ocean Journal slide | Page |
|---|---|---|---|
| Today | They are on the trial, and the relevant features are free to try | Start the subscription to unlock the whole app | [@ux-purchases p.703] |
| Payment reminder date | A few days of the trial are left (push notification, maybe email) | Day 5: a reminder that the trial will end | [@ux-purchases pp.703-704] |
| Charge date | The trial has ended; without a cancellation they now pay, with everything unlocked | Day 7: the charge, cancel any time before | [@ux-purchases p.704] |

The book calls this flow honest, and says Apple itself now recommends it. With so many dishonest apps, honesty is an easy win. [@ux-purchases pp.703-704]

## Implementation

Present the system refund interface for a transaction [@ux-purchases p.701]:

```swift
try? Transaction.beginRefundRequest(aTransaction)
```

Read a product's subscription information, for the renewal date and status [@ux-purchases p.702]:

```swift
let info = myProduct.subscriptionInfo
```

## Pitfalls

- The prose says the function reports the status of the refund, but the sample discards the outcome with `try?` and shows no status handling. [@ux-purchases p.701]
- **Not in the book:** where `aTransaction` comes from, how the call returns the status, and what presents the interface. p.701 prints the one line only. [@ux-purchases p.701]
- **Not in the book:** which properties `subscriptionInfo` has, and how to get the renewal date and the tier from it. [@ux-purchases p.702]
- **Not in the book:** how to list or redeem offer codes; p.702 says to list them and names no API. [@ux-purchases p.702]
- **Not in the book:** how to check, after the permission request, whether the user still allows notifications, which decides whether the email fallback is needed. [@ux-purchases pp.703-704]

Scheduling a local notification for a date, and asking for notification permission, are on [Local notifications and triggers](local-notifications.md) and [UNUserNotificationCenter and its delegate](unusernotificationcenter.md).

## Since the book

- **Book gap:** Apple documents the refund call as async and throwing, returning a `Transaction.RefundRequestStatus`: `beginRefundRequest(in:)` on a transaction, or the static `beginRefundRequest(for:in:)` with a transaction ID, both presented in a `UIWindowScene`. In SwiftUI, Apple says to use `refundRequestSheet(for:isPresented:onDismiss:)` instead. Refund requests in the app are not available for multiseat subscriptions; send the group purchaser to the web. ([Apple: beginRefundRequest(for:in:)](https://developer.apple.com/documentation/storekit/transaction/beginrefundrequest(for:in:)-65tph), [Apple: refundRequestSheet(for:isPresented:onDismiss:)](https://developer.apple.com/documentation/swiftui/view/refundrequestsheet(for:ispresented:ondismiss:)), [Apple: beginRefundRequest(in:)](https://developer.apple.com/documentation/storekit/transaction/beginrefundrequest(in:)-9k0pj), checked 2026-12-01)
- **Book gap:** The status reports the request, not the refund: `success` means the App Store has received the request, and it takes up to 48 hours to approve or deny it. The HIG says not to speculate about whether people will get their refund, to title the action simply "Refund" or "Request a Refund", and not to make people scroll or open another screen to reach it. Apple's refund page for customers is [Request a refund for apps or content that you bought from Apple](https://support.apple.com/en-us/118223); the older HT204084 address redirects there. ([Apple: RefundRequestStatus.success](https://developer.apple.com/documentation/storekit/transaction/refundrequeststatus/success), [Apple: beginRefundRequest(in:)](https://developer.apple.com/documentation/storekit/transaction/beginrefundrequest(in:)-9k0pj), [Apple: Apple In-App Purchase](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase), checked 2026-12-01)
- **Book gap:** A product's subscription information is its `subscription` property, a `Product.SubscriptionInfo` that is `nil` for anything but an auto-renewable subscription. Its async `status` returns a `Product.SubscriptionInfo.Status` per subscription (more than one with Family Sharing), with a `state` and `renewalInfo`: `renewalDate`, `currentProductID`, and `autoRenewPreference` for the product that renews after the current period (the same as `currentProductID` if it renews unchanged, `nil` if it won't renew). `groupLevel` ranks the tiers of a group. ([Apple: subscription](https://developer.apple.com/documentation/storekit/product/subscription), [Apple: status](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.property), [Apple: RenewalInfo](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo), [Apple: groupLevel](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/grouplevel), [Apple: autoRenewPreference](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/autorenewpreference), checked 2026-12-01)
- **Book gap:** StoreKit presents the system sheet where people upgrade, downgrade or cancel a subscription: `AppStore.showManageSubscriptions(in:)` in UIKit, `manageSubscriptionsSheet(isPresented:)` in SwiftUI. The HIG suggests showing the upcoming renewal date near that option, and says to always make cancelling easy. ([Apple: showManageSubscriptions(in:)](https://developer.apple.com/documentation/storekit/appstore/showmanagesubscriptions(in:)), [Apple: manageSubscriptionsSheet(isPresented:)](https://developer.apple.com/documentation/swiftui/view/managesubscriptionssheet(ispresented:)), [Apple: Apple In-App Purchase](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase), checked 2026-12-01)
- **iOS 27:** Offer codes are redeemed in the app through a system sheet, now `offerCodeRedemption(options:isPresented:onCompletion:)` in SwiftUI and `AppStore.presentOfferCodeRedeemSheet(from:options:)` in UIKit, which deliver the resulting transaction; Apple marks the earlier `offerCodeRedemption(isPresented:onCompletion:)` and `presentOfferCodeRedeemSheet(in:)` deprecated in iOS 27. The app's own UI is only the button that opens the sheet (the HIG suggests a "Redeem Code" button on the paywall, in onboarding or in settings). Codes redeemed in the App Store or by URL arrive through `Transaction.updates`. ([Apple: Supporting offer codes in your app](https://developer.apple.com/documentation/storekit/supporting-offer-codes-in-your-app), [Apple: offerCodeRedemption(isPresented:onCompletion:)](https://developer.apple.com/documentation/swiftui/view/offercoderedemption(ispresented:oncompletion:)), [Apple: Apple In-App Purchase](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase), [Apple: offerCodeRedemption(options:isPresented:onCompletion:)](https://developer.apple.com/documentation/swiftui/view/offercoderedemption(options:ispresented:oncompletion:)), [Apple: presentOfferCodeRedeemSheet(in:)](https://developer.apple.com/documentation/storekit/appstore/presentoffercoderedeemsheet(in:)), checked 2026-12-01)

## Related

- [Paywall design](paywall-design.md): copy that matches the purchase state, including trial offers
- [When to show the paywall](paywall-timing.md): the onboarding paywall, where a clear trial timeline matters most
- [Add a paywall](add-a-paywall.md): where refunds and subscription status fit in the whole task
- [Local notifications and triggers](local-notifications.md): scheduling the payment reminder for a date
- [UNUserNotificationCenter and its delegate](unusernotificationcenter.md): asking for notification permission
- Checklists that use this page: [Paywall checklist](paywall-checklist.md)
