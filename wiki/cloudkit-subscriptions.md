---
type: api
title: CloudKit subscriptions and silent pushes
summary: "A database subscription sends a silent push when data changes, with no permission prompt. Handle the push in the background and fetch the changes."
aliases: [CKDatabaseSubscription, CKNotification, silent push, didReceiveRemoteNotification, background push, which subscription]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-cloudkit pp.1064-1066, tech-cloudkit pp.1076-1078]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# CloudKit subscriptions and silent pushes

A subscription tells your app, in near realtime, that CloudKit data changed. The author sees changes within a few seconds. The push is silent, so the user is never asked for notification permission. [@tech-cloudkit pp.1064-1065] The book prints the handler as a UIKit `application(_:didReceiveRemoteNotification:fetchCompletionHandler:)` method, which takes a `UIApplication`; it shows no SwiftUI form.

## When to use

- If you sync a private database and may support sharing → for most apps the author would stick with `CKDatabaseSubscription`, on both the private and the shared database. [@tech-cloudkit pp.1076-1077]
- If you know the app does not support sharing → you can get away with a `CKRecordZoneSubscription`, mostly. [@tech-cloudkit pp.1076-1077]
- If you watch one piece of data, mostly in the public database → use `CKQuerySubscription`. [@tech-cloudkit pp.1065-1066]
- If you want every change, as most indie apps do → use subscriptions rather than queries. [@tech-cloudkit pp.1065-1066]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `CKDatabaseSubscription` | class | Reports custom zone changes and changes in a shared database | [@tech-cloudkit p.1064; @tech-cloudkit p.1076] |
| `CKRecordZoneSubscription` | class | Reports changes of one zone; cannot see shared database changes | [@tech-cloudkit p.1064; @tech-cloudkit p.1076] |
| `CKQuerySubscription` | class | Reports changes to the results of a query; suited to the public database | [@tech-cloudkit pp.1064-1066; @tech-cloudkit p.1076] |
| `CKNotification(fromRemoteNotificationDictionary:)` | initializer | Reads the push payload; returns `nil` if it is not a CloudKit notification | [@tech-cloudkit p.1065] |
| `notificationType` | property | `.query`, `.recordZone` or `.database` | [@tech-cloudkit p.1065] |
| `application(_:didReceiveRemoteNotification:fetchCompletionHandler:)` | method, takes a `UIApplication` | Receives the silent push | [@tech-cloudkit p.1065] |
| `UIBackgroundFetchResult` | enum | `.newData` or `.noData`, passed to the completion handler | [@tech-cloudkit p.1065] |
| `CKFetchRecordZoneChangesOperation` | class | Takes the changed zones and fetches their record changes | [@tech-cloudkit p.1077] |

## Example

Handling an incoming push [@tech-cloudkit p.1065]; [full listing](../raw/chapters/tech-cloudkit.md#p1065). The book prints a log line in each case, which is where you would process the changes.

```swift
// Adapted from [@tech-cloudkit p.1065]
func application(_ application: UIApplication, didReceiveRemoteNotification userInfo: [AnyHashable : Any], fetchCompletionHandler
completionHandler: @escaping (UIBackgroundFetchResult) -> Void) {

    if let incomingNotification = CKNotification(fromRemoteNotificationDictionary: userInfo) {
        switch incomingNotification.notificationType {
        case .database:
            print("Push notification came in for database, processing updates.")
        // …
        default:
            print("Spend Stack - Received unknown CKNotification type.")
        }
        completionHandler(.newData)
    } else {
        completionHandler(.noData)
    }
}
```

## Gotchas

- The flow for a shared-capable app has four steps: subscribe to database changes in the private and the shared database, read the changed zones from the database subscription, pass them to a `CKFetchRecordZoneChangesOperation`, and you get both shared and custom zone changes. [@tech-cloudkit p.1077]
- The book calls subscriptions classes that "inherit from `CKDatabaseOperation`". The subscription classes it names are not operations, so the sentence looks like a slip; it is printed as is. Not compiled. [@tech-cloudkit p.1064]
- **Not in the book:** how to create and save a subscription. No sample builds a `CKDatabaseSubscription` or saves it to a database. [@tech-cloudkit pp.1064-1066]
- **Not in the book:** which subscription an app that only uses the default zone should use; p.1076 exempts it from `CKDatabaseSubscription` without naming another. [@tech-cloudkit p.1076]
- **Not in the book:** the capabilities the silent push needs, such as background modes. [@tech-cloudkit p.1065] The book's call that registers for remote notifications at launch is on [UNUserNotificationCenter and its delegate](unusernotificationcenter.md).
- **Not in the book:** the handler's `print` lines stand in for the real work; how to start the fetch from inside it is not printed. [@tech-cloudkit p.1065]

## Since the book

- **Book gap:** Create subscriptions on first launch: a `CKDatabaseSubscription` with a `notificationInfo` whose `shouldSendContentAvailable` is true sends a silent push that needs no permission. Save it with `CKModifySubscriptionsOperation` or `modifySubscriptions(saving:deleting:)` and record on the device that you did. For silent pushes add the Background Modes capability with Background fetch and Remote notifications; the CloudKit capability adds the push entitlement. ([Apple: CKDatabaseSubscription](https://developer.apple.com/documentation/cloudkit/ckdatabasesubscription), [Apple: modifySubscriptions(saving:deleting:)](https://developer.apple.com/documentation/cloudkit/ckdatabase/modifysubscriptions(saving:deleting:)), checked 2026-12-01)
- **Book gap:** The system coalesces notifications, so treat one as a sign that something changed: fetch the changed zones with `CKFetchDatabaseChangesOperation`, then their records with `CKFetchRecordZoneChangesOperation`. The default zone of the private database does not take part in database subscriptions; a record zone subscription needs a custom zone in the private database; a query subscription works in the public and private databases. ([Apple: Remote Records](https://developer.apple.com/documentation/cloudkit/remote-records), [Apple: CKDatabaseSubscription](https://developer.apple.com/documentation/cloudkit/ckdatabasesubscription), checked 2026-12-01)
- **Book gap:** The handler also has an `async` form that returns the `UIBackgroundFetchResult`. Call the completion handler within 30 seconds. The system does not launch an app that the user force-quit to deliver the push. ([Apple: application(_:didReceiveRemoteNotification:fetchCompletionHandler:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:didreceiveremotenotification:fetchcompletionhandler:)), checked 2026-12-01)

## Related

- [CloudKit](cloudkit.md): the sync flow these pushes feed, and the one-line subscription rule
- [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md): the databases, zones and tokens a subscription reports on
- [Syncing with CKSyncEngine](cksyncengine-rules.md): the engine route, which manages subscriptions for you
- [Notifications](notifications.md): permission-based alert pushes, which these silent pushes do not need
- Playbooks and checklists that use this page: [Notification checklist](notification-checklist.md), [Sync data with CloudKit](sync-data-with-cloudkit.md)
