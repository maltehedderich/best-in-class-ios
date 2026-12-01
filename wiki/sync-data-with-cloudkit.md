---
type: playbook
title: Sync data with CloudKit
summary: "The steps for a sync layer, with CKSyncEngine or by hand: container and zone, a model mapped to records, sending and fetching changes, account handling."
aliases: [add iCloud sync, sync across devices, implement CloudKit sync]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-cloudkit pp.1055-1078, tech-cksyncengine pp.1078-1102]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Sync data with CloudKit

When this playbook is done, what someone enters on one Apple device shows up on their others, the app keeps working from its local data when iCloud is not available, and a relaunch does not fetch everything again [@tech-cloudkit p.1055; @tech-cloudkit pp.1066-1067; @tech-cksyncengine p.1098]. The book prints no complete hand-built sync layer; it points to Apple's CloudKit sample projects and the open-source Spend Stack app instead [@tech-cloudkit p.1058]. The `CKSyncEngine` route has a full example on [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md).

## Before you start

- If the app runs on iOS 17 or later → take the `CKSyncEngine` route, which the book says to use for CloudKit sync from iOS 17 on. Do the steps marked (CKSyncEngine) and skip those marked (by hand); the engine handles subscriptions, push coordination and change tokens. [@tech-cksyncengine p.1078; @tech-cksyncengine p.1080]
- If the data lives in the public database or the default zone, or the app must run before iOS 17 → build the layer by hand: do the (by hand) steps and skip step 6. The engine arrived in iOS 17 and does not work with the default zone or the public database. [@tech-cksyncengine p.1079; @tech-cksyncengine p.1099]
- If the app keeps its data in Core Data → the book only names `NSPersistentCloudKitContainer`, the automatic Core Data sync, and does not cover it; this playbook does not apply. See [CloudKit](cloudkit.md). [@tech-cloudkit p.1076]
- If people should share data with each other → also do step 12. [@tech-cloudkit p.1056; @tech-cloudkit p.1068]

## Steps

1. **Plan the container and databases.** Most apps use a single container, `CKContainer`, which keeps their data apart from other apps'. Inside it, the private database holds the signed-in user's data, the shared database shows data others shared with them, and the public database is open to every user. [@tech-cloudkit p.1060] **Not in the book:** the project setup (the iCloud capability, configuring the container); see [CloudKit](cloudkit.md). [@tech-cloudkit p.1058] The terms are on [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md).
2. **Choose the zones.** Zones group records; whole zones can be deleted or shared, and fetching one zone saves network calls. The public database has only the default zone, the private one takes as many as you create, and the shared one gets its zones from the share. [@tech-cloudkit p.1061] `CKSyncEngine` needs a custom zone in the private database, or the shared database. [@tech-cksyncengine p.1081; @tech-cksyncengine p.1099] See [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md) and [Syncing with CKSyncEngine](cksyncengine-rules.md).
3. **Map each model to a record.** A `CKRecord` is like a row in a table and usually mirrors one of your models. Give its `CKRecordID` your model's identifier as `recordName`, so the server's record and the local one match. [@tech-cloudkit pp.1061-1062; @tech-cksyncengine p.1097] Put personal fields you never query with `NSPredicate` in `encryptedValues`. [@tech-cksyncengine pp.1097-1098] With the engine, the book embeds the `CKRecord` in the model: keep its fields current before sending, handle a model that has no record yet, and archive the record with `NSKeyedArchiver` using secure coding. [@tech-cksyncengine pp.1100-1101] See [Syncing with CKSyncEngine](cksyncengine-rules.md) and [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md).
4. **Show the local data first.** The book's data flow for a sync layer starts by loading and showing the local cache, and when nobody is signed in to iCloud the app works with that cache alone. [@tech-cloudkit pp.1066-1067] The engine example keeps a local store and saves every applied change to it. [@tech-cksyncengine p.1085; @tech-cksyncengine p.1087] See [CloudKit](cloudkit.md) and [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md).
5. **Check the iCloud account.** CloudKit serves the Apple ID the device is signed in to, and only an `available` status lets you sync anything but the public database. [@tech-cloudkit p.1059] By hand: check `accountStatus()` when the stack starts, observe `CKAccountChanged`, and start syncing only on a good status; for `temporarilyUnavailable`, at most hint at finishing setup in Settings. [@tech-cloudkit pp.1074-1075] CKSyncEngine: watch `.accountChange`; when the user signs out or switches accounts, clear the engine's state and prepare to create it again. [@tech-cksyncengine p.1099] **Not in the book:** the status handler's body, what to do for other statuses, and the reset itself; see [iCloud account status and changes](cloudkit-account-status.md). [@tech-cloudkit pp.1074-1075; @tech-cksyncengine p.1099]
6. **Create the engine early (CKSyncEngine).** Create and keep it at app launch, in a SwiftUI app where the `App` is defined, from a configuration with the database, the saved `stateSerialization` token and a delegate that adopts `CKSyncEngineDelegate`. [@tech-cksyncengine pp.1080-1081] **Not in the book:** how the example app creates its store and engine, and the iCloud capability; see [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md). [@tech-cksyncengine pp.1090-1093] The API is on [CKSyncEngine](cksyncengine.md).
7. **Create the zone.** The engine manages tokens and subscriptions but never creates your zone: create it early, on every device, the first time the app runs. Queue `.saveZone(CKRecordZone(zoneName:))` as a pending database change in the `.accountChange` event, which also fires when the engine starts. [@tech-cksyncengine p.1086; @tech-cksyncengine p.1097] By hand, the data flow creates the zone when it is missing [@tech-cloudkit p.1067]; **Not in the book:** how to create or save a zone by hand, see [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md). [@tech-cloudkit p.1064] The engine side is on [Syncing with CKSyncEngine](cksyncengine-rules.md) and [CKSyncEngine](cksyncengine.md).
8. **Subscribe to changes (by hand).** Use `CKDatabaseSubscription` on the private and the shared database, unless the app only uses the default zone; record zone and query subscriptions miss shared changes. Take the zone changes it reports and pass them to `CKFetchRecordZoneChangesOperation`. [@tech-cloudkit pp.1076-1077] The push is silent and needs no notification permission. [@tech-cloudkit p.1065] **Not in the book:** creating and saving the subscription, the background setup the push needs, and starting the fetch from the handler; see [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md). [@tech-cloudkit pp.1064-1066]
9. **Send local changes.** CKSyncEngine: queue `.saveRecord(recordID)` for creates and edits and `.deleteRecord(recordID)` for deletions with `state.add(pendingRecordZoneChanges:)`; the engine never infers a deletion. In `nextRecordZoneChangeBatch`, return a batch of updated records for the pending changes in scope, and drop a pending change whose model is gone. [@tech-cksyncengine pp.1081-1083; @tech-cksyncengine p.1098] The engine, not you, picks the time to send. [@tech-cksyncengine p.1082; @tech-cksyncengine p.1098] See [CKSyncEngine](cksyncengine.md). By hand: sync changes made offline before you fetch, and change records with an operation such as `CKModifyRecordsOperation` or with the database's `modify` functions. [@tech-cloudkit pp.1063-1064; @tech-cloudkit p.1067] If a custom operation runs far too long on a good network, set `qualityOfService` to `.userInitiated`. [@tech-cloudkit p.1073] See [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md).
10. **Fetch and apply remote changes.** CKSyncEngine: on `.fetchedRecordZoneChanges`, update or add the model for each modification, matched by `recordName`, remove each deletion, and save locally. Otherwise let the engine run; the book calls `fetchChanges()` or `sendChanges()` itself only for pull to refresh or a retry control in settings. [@tech-cksyncengine p.1085; @tech-cksyncengine p.1099] By hand: fetch with the cached server change token, or `nil` to get everything; process deletes and fetched changes, then commit them to the cache. [@tech-cloudkit pp.1062-1063; @tech-cloudkit p.1067] **Not in the book:** how to pass the token to a fetch; see [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md). [@tech-cloudkit pp.1062-1063] Treat the server as the source of truth and reconcile conflicts as well as you can. [@tech-cloudkit p.1078; @tech-cksyncengine p.1101] p.1100 also says a model that embeds its record holds the source of truth; both versions are on [Syncing with CKSyncEngine](cksyncengine-rules.md). [@tech-cksyncengine pp.1100-1101] The engine side is on [CKSyncEngine](cksyncengine.md).
11. **Save the sync state.** CKSyncEngine: on every `.stateUpdate`, write `stateSerialization` somewhere durable (`UserDefaults`, a file or the keychain), or the engine fetches the whole zone again at the next launch. [@tech-cksyncengine p.1085; @tech-cksyncengine p.1098] **Not in the book:** the bodies of the sample's token helpers; see [CKSyncEngine](cksyncengine.md). [@tech-cksyncengine pp.1083-1085] By hand: keep the server change token for the next fetch. [@tech-cloudkit p.1063] **Not in the book:** how to store it between launches; see [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md). [@tech-cloudkit p.1063]
12. **Add sharing.** Optional. Set `CKSharingSupported` in Info.plist, then share a root record with its children or a whole zone through a `CKShare`, with `UICloudSharingController` or an interface of your own. [@tech-cloudkit pp.1068-1070; @tech-cloudkit pp.1073-1074] The recipient's app gets `userDidAcceptCloudKitShareWith` in the scene delegate. [@tech-cloudkit pp.1071-1072] See [Sharing CloudKit data](cloudkit-sharing.md).
13. **Deploy the schema to production.** Development creates record types on the fly; in production every operation fails fast until you deploy the schema in the CloudKit dashboard. Deploying needs no app update. [@tech-cloudkit p.1072] See [CloudKit](cloudkit.md).
14. **Offer a local export.** Sync does not protect against data loss, so give people a way to get their data out as well. [@tech-cloudkit p.1076] See [CloudKit](cloudkit.md) and [Data import and export](data-import-and-export.md).

## Done when

- Data entered on one device shows up on the user's other Apple devices. [@tech-cloudkit p.1055]
- Signed out of iCloud, the app still works from its local cache. [@tech-cloudkit pp.1066-1067]
- A relaunch does not fetch the whole record zone again. [@tech-cksyncengine p.1098]
- Operations succeed in production because the schema is deployed. [@tech-cloudkit p.1072]
- The [CloudKit sync checklist](cloudkit-sync-checklist.md) passes.

## Related

- [CloudKit](cloudkit.md): why CloudKit, the pieces in order, and the book's data-flow diagram
- [Syncing with CKSyncEngine](cksyncengine-rules.md): the engine's rules, the record mapping and the source-of-truth contradiction
- [CKSyncEngine](cksyncengine.md): configuration, queued changes, record batches and events
- [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md): the National Parks example
- [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md): the hand-built pieces
- [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md): change notifications by hand
- [iCloud account status and changes](cloudkit-account-status.md): account checks and resets
- [Sharing CloudKit data](cloudkit-sharing.md): shares, the sharing controller and accepting a share
- [Data import and export](data-import-and-export.md): the export that sync does not replace
- [CloudKit sync checklist](cloudkit-sync-checklist.md): reviewing the finished layer
- [Let people share and export content](share-content.md): choosing a route for sharing and exporting content
