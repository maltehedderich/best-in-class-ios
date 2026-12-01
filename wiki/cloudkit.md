---
type: topic
title: CloudKit
summary: "The book calls CloudKit likely the best choice for sync across a user's Apple devices. A sync layer caches locally, checks the account, sets up zones and subscriptions, then pushes and fetches."
aliases: [iCloud sync, CKContainer, sync layer, CloudKit dashboard, development versus production schema, userRecordID, quality of service, Core Data and CloudKit]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-cloudkit pp.1055-1060, tech-cloudkit pp.1066-1068, tech-cloudkit pp.1072-1073, tech-cloudkit pp.1075-1078, tech-cksyncengine p.1078]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# CloudKit

CloudKit is Apple's framework for syncing an app's data across one person's Apple devices: iPhone, iPad, Mac, Apple Watch and Apple TV. A JavaScript library reaches the web as well [@tech-cloudkit p.1055]. The book argues it is the right sync choice for most apps; what holds developers back is the start, with its unfamiliar vocabulary and many moving parts [@tech-cloudkit pp.1055-1057].

## Rules

- If the app should show the same data on all of a user's Apple devices → the book says you should probably sync it with CloudKit, likely the best choice for most apps. [@tech-cloudkit p.1055; @tech-cloudkit p.1057]
- If the app runs on iOS 17 or later → the book says to sync with `CKSyncEngine` rather than build the flow below by hand. Read [Syncing with CKSyncEngine](cksyncengine-rules.md) first. [@tech-cksyncengine p.1078]
- Give the app a single container (`CKContainer`). Several apps can use one container, much like App Groups, but most apps have one of their own. [@tech-cloudkit p.1060]
- Before you sync the private database, check that the iCloud account status is `available`. An app that only uses the public database can skip the check. [@tech-cloudkit p.1059; @tech-cloudkit p.1066]
- If the user is not signed in to iCloud → keep working from the local cache. This step comes from the book's diagram of the steps a sync layer should work in. [@tech-cloudkit pp.1066-1067]
- Build the sync layer in the order under [How it works](#how-it-works): cache, account, zone, subscription, offline changes, deletes and fetch, commit. [@tech-cloudkit pp.1066-1067]
- Deploy the schema to production in the CloudKit dashboard before release. Development creates record types on the fly; in production every operation fails fast until the schema is deployed. Deploying needs no app update. [@tech-cloudkit p.1072]
- If a custom operation takes far too long on a good network → give it a higher `qualityOfService`, such as `.userInitiated`. CloudKit defaults to `.utility`, which can last up to seven days. [@tech-cloudkit p.1073]
- For most apps, the author would subscribe with `CKDatabaseSubscription`, unless the app only uses the default zone: record zone and query subscriptions do not report changes from the shared database. An app that does not support sharing can get away with a record zone subscription, mostly; see [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md). [@tech-cloudkit pp.1076-1077]
- Offer a local export of the user's data. Sync does not protect against data loss. [@tech-cloudkit p.1076]
- Treat the server as the source of truth, and reconcile sync conflicts as well as you can. [@tech-cloudkit p.1078]
- If you need a stable notion of "the same user on another device" without a backend (for lightweight things such as preferences) → use the iCloud user record ID from `userRecordID()`, even if you sync nothing. [@tech-cloudkit pp.1075-1076]
- If the app keeps its data in Core Data → look at `NSPersistentCloudKitContainer`, the automatic Core Data and CloudKit sync. [@tech-cloudkit p.1076]

## How it works

The pieces, in the order a sync layer uses them [@tech-cloudkit p.1066]:

| Piece | What it is | Page |
|---|---|---|
| Account status, `CKAccountStatus` | CloudKit serves one user at a time, the Apple ID the device is signed in to. The status says whether that iCloud account can sync | p.1059 |
| Container, `CKContainer` | The app's own space in CloudKit, closed to other apps' data. It gives access to the databases | pp.1059-1060 |
| Databases, `CKDatabase` | Where data lives and C.R.U.D. happens. Public: every user of the app. Private: the signed-in iCloud account. Shared: someone else's private data shared with you | p.1060 |
| Zones | Logical groups of records inside a database, or just the default zone | p.1066 |
| Records | Your data | p.1066 |
| Operations, or the async functions on each database | How you change records | p.1066 |
| Subscriptions and the server change token | A subscription tells you a change arrived; the token fetches what is new | p.1066 |

Zones, records, change tokens and operations in detail: [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md). Subscriptions and the push they send: [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md).

The book's data-flow diagram for a sync layer [@tech-cloudkit p.1067]:

1. Fetch the local cache and show it.
2. Signed in to iCloud? If not, work with the local cache only.
3. Zone created? If not, create it.
4. Subscription created? If not, create it.
5. Offline changes waiting? If yes, sync them.
6. Process deletes and fetch changes.
7. Commit the result to the cache.

Why the book recommends CloudKit [@tech-cloudkit p.1056]:

- Any data can be shared with other people; see [Sharing CloudKit data](cloudkit-sharing.md) [@tech-cloudkit p.1068].
- The CloudKit dashboard manages schema changes, shows reporting, usage and issues, and creates and manages records.
- Developers cannot look into a user's private database entries, and data can be encrypted.
- It costs little: the author found no pricing for public database usage. CloudKit apps can now be transferred when an app is acquired.

## Implementation

The cited pages show CloudKit calls only, no SwiftUI or UIKit code.

In development, saving a record of a type the server has not seen creates that type in the dashboard, at `icloud.developer.apple.com` [@tech-cloudkit p.1072]:

```swift
let listItem = CKRecord(recordType: "ListItem")
listItem["name"] = "Foo"

let privateDB = CKContainer.default().privateCloudDatabase
try? await privateDB.save(listItem)
```

A long-running modify operation gets a higher priority [@tech-cloudkit p.1073]:

```swift
let modOp = CKModifyRecordsOperation(recordsToSave: [record])
modOp.qualityOfService = .userInitiated
```

The iCloud user record ID, whose `recordName` serves as the user key [@tech-cloudkit p.1075]:

```swift
// Adapted from [@tech-cloudkit p.1075]
Task {
    let container = CKContainer.default()
    let userRecord = try await container.userRecordID()
    print("We've got a user ID: \(userRecord.recordName)")
}
```

## Pitfalls

- The user ID sample binds the result to `userRecord` but prints `userID.recordName`; `userID` is never declared. The snippet above uses the declared name. [@tech-cloudkit p.1075]
- An account status of `temporarilyUnavailable` means the user has not finished iCloud setup. The app can only hint that they finish it in Settings; see [iCloud account status and changes](cloudkit-account-status.md). [@tech-cloudkit p.1075]
- The user record ID tells you nothing except that someone is signed in to iCloud; it is a random identifier with no other use. [@tech-cloudkit p.1076]
- **Not in the book:** the chapter prints no project setup (no iCloud capability or container configuration) and no complete sync layer. It points to Apple's CloudKit sample projects on GitHub and to the open-source Spend Stack app, whose Objective-C sync layer is `SSCloudKitManager`. [@tech-cloudkit p.1058]
- **Not in the book:** the author has not used `NSPersistentCloudKitContainer`, so the book says nothing about how it works or when to prefer it to a hand-built sync layer. [@tech-cloudkit p.1076]

## How to test

- Check record types, records, usage and reported issues in the CloudKit dashboard. [@tech-cloudkit p.1056]
- Before release, confirm in the dashboard that the development schema is deployed to production. [@tech-cloudkit p.1072]

## Since the book

- **Apple docs:** Apple documents a different default than the rule above: a `CKOperation` runs at `QualityOfService.default`, which is discretionary, so the system schedules it by battery level and other factors and pauses it in Low Power Mode on iPhone. The seven days match the default `timeoutIntervalForResource` that `CKOperation.Configuration` refers to. ([Apple: CKOperation](https://developer.apple.com/documentation/cloudkit/ckoperation), [Apple: timeoutIntervalForResource](https://developer.apple.com/documentation/foundation/urlsessionconfiguration/timeoutintervalforresource), checked 2026-12-01)
- **Book gap:** To set up a project, add the iCloud capability under Signing & Capabilities and select CloudKit; Xcode creates a container named after the bundle identifier with the prefix `iCloud.` and adds the Push Notifications capability. A container cannot be deleted or renamed. Check it in CloudKit Console at icloud.developer.apple.com. ([Apple: Enabling CloudKit in Your App](https://developer.apple.com/documentation/cloudkit/enabling-cloudkit-in-your-app), checked 2026-12-01)
- **Book gap:** Apple names three ways to sync model objects: `NSPersistentCloudKitContainer` if you need no granular control over how and when data syncs or already use `NSPersistentContainer` (managed schema, local replica, public, private and shared databases); `CKSyncEngine` to keep control of the data while the engine schedules sync; or `CKDatabase` and operations for full control, with everything done by hand. SwiftData syncs through `NSPersistentCloudKitContainer` and needs the iCloud and Background Modes (Remote notifications) capabilities. ([Apple: Deciding whether CloudKit is right for your app](https://developer.apple.com/documentation/cloudkit/deciding-whether-cloudkit-is-right-for-your-app), [Apple: Syncing model data across a person's devices](https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices), checked 2026-12-01)

## Related

- [Syncing with CKSyncEngine](cksyncengine-rules.md): the high-level engine that runs this flow for you
- [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md): the vocabulary in detail, with record IDs and operations
- [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md): which subscription to use and how to handle its push
- [iCloud account status and changes](cloudkit-account-status.md): the status values and the account-change notification
- [Sharing CloudKit data](cloudkit-sharing.md): hierarchical and zone shares, and the sharing interface
- [Sync data with CloudKit](sync-data-with-cloudkit.md): the steps of a sync layer in order
- [Data import and export](data-import-and-export.md): the local export the book asks for
- Checklists that use this page: [CloudKit sync checklist](cloudkit-sync-checklist.md)
