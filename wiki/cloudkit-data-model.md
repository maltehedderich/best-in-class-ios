---
type: api
title: CloudKit databases, zones, records and change tokens
summary: "Records live in zones inside the public, private or shared database. A change token marks how far a device has synced, and operations batch the changes."
aliases: [CKDatabase, CKRecordZone, CKRecord, CKServerChangeToken, CKModifyRecordsOperation, public database, private database, shared database, record zone, change token, record ID]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-cloudkit pp.1060-1064]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# CloudKit databases, zones, records and change tokens

CloudKit stores data as records (`CKRecord`) in zones (`CKRecordZone`), and zones live in one of three databases (`CKDatabase`) that a container (`CKContainer`) gives you [@tech-cloudkit pp.1060-1061]. The framework is not tied to SwiftUI or UIKit. When and why to sync is on [CloudKit](cloudkit.md).

## When to use

- If the data belongs to the signed-in user → pick the private database. Data that someone else shares with the user lives in their private database and shows up in the user's shared database. [@tech-cloudkit p.1060]
- If everyone who uses the app should see the data → use the public database. It has no per-user scope and only the default zone. [@tech-cloudkit pp.1060-1061]
- If you want to delete or share a group of records at once, or fetch only part of a large data set → give the group its own zone in the private database. [@tech-cloudkit p.1061]
- If the model already has an identifier → use it as the record's `recordName`. [@tech-cloudkit pp.1061-1062]
- If a device must catch up after a long absence → pass the cached `CKServerChangeToken` to the fetch. Pass `nil` to get everything. [@tech-cloudkit pp.1062-1063]
- If you change one record once → use a database's convenience call. If you batch changes or need quality of service and error handling → use an operation. [@tech-cloudkit pp.1063-1064]
- If you do not need fine-grained control → prefer the newer `modify…` calls on the database over `CKModifyRecordsOperation`; they use Swift concurrency and give up some configurability. [@tech-cloudkit p.1064]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `CKContainer` | class | The umbrella that only your app works in; most apps use a single one. Several apps may share one, as with App Groups | [@tech-cloudkit p.1060] |
| `CKDatabase` | class | Where records are stored and CRUD happens: public, private or shared | [@tech-cloudkit p.1060] |
| `CKRecordZone` | class | Groups records inside a database. Public: default zone only. Private: as many as you want. Shared: the zones come from what was shared, so you cannot create any | [@tech-cloudkit p.1061] |
| `CKRecord` | class | One row of data, with a record type and a record identifier | [@tech-cloudkit pp.1061-1062] |
| `CKRecordID` | class, as the book spells it | Says what (`recordName`, the unique identifier) and where (`zoneID`). Without a zone it uses the default zone | [@tech-cloudkit p.1062] |
| `CKServerChangeToken` | class | A stamp that says "up to date from this point"; it arrives with every update | [@tech-cloudkit p.1062] |
| `CKOperation` | class | Batches changes to records, zones, subscriptions and more | [@tech-cloudkit p.1063] |
| `CKModifyRecordsOperation(recordsToSave:recordIDsToDelete:)` | initializer | An operation that saves and deletes records | [@tech-cloudkit p.1063] |
| `perRecordSaveBlock` | property | A closure for each saved record's result | [@tech-cloudkit pp.1063-1064] |
| `database.add(_:)` | method | Hands the operation to the database, which runs it | [@tech-cloudkit p.1064] |
| `database.deleteRecord(with:)` | method, async | A convenience call for one-off deletes | [@tech-cloudkit p.1063] |
| `database.modifyRecordZones(saving:deleting:)` | method, async | The Swift-concurrency counterpart of a modify operation | [@tech-cloudkit p.1064] |

## Example

Creating a record whose name is the model's id, in the default zone [@tech-cloudkit p.1062]; [full listing](../raw/chapters/tech-cloudkit.md#p1062).

```swift
// Adapted from [@tech-cloudkit p.1062]
let record = CKRecord(recordType: "Person",
                      recordID: .init(recordName: person.id))
```

Saving a record with an operation. The listing crosses a page break [@tech-cloudkit pp.1063-1064]; [full listing](../raw/chapters/tech-cloudkit.md#p1063).

```swift
// Adapted from [@tech-cloudkit pp.1063-1064]
let modifyOp = CKModifyRecordsOperation(recordsToSave: [someRecord], recordIDsToDelete: nil)

modifyOp.perRecordSaveBlock = { id, result, error in
    // Handle result
}

// Kicks off the operation
database.add(modifyOp)
```

The same change, written with the concurrency API [@tech-cloudkit p.1064]:

```swift
let _ = try await database.modifyRecordZones(saving: [someRecord], deleting: [])
```

## Gotchas

- The sample passes records to `modifyRecordZones(saving:deleting:)`, although the name says zones and the prose calls it the new form of the record operation above it. The prose names the intent: a record-modifying call. Keep the sample's logic and check the signature against Apple's documentation. Not compiled. [@tech-cloudkit p.1064]
- The record sample builds `person.id`, but the struct printed above it is `Game` and no `person` exists. [@tech-cloudkit p.1062]
- The `perRecordSaveBlock` closure takes `id, result, error` in the sample. The book does not say what the closure's parameters are. Not compiled. [@tech-cloudkit pp.1063-1064]
- The book spells the identifier type `CKRecordID`, as printed. [@tech-cloudkit p.1062]
- Zones help only if you plan for them: whether to use one zone per list or the default zone for all of them depends on how you will manipulate the data later. [@tech-cloudkit p.1061]
- **Not in the book:** how to pass a change token to a fetch. The pages explain the token and `nil`, but print no fetch call or operation. [@tech-cloudkit pp.1062-1063]
- **Not in the book:** how to save a new zone to the server with plain CloudKit calls; these pages print no zone sample but the `modifyRecordZones` call above. [@tech-cloudkit p.1064] A `CKRecordZone(zoneName:)` built for a zone share is on [Sharing CloudKit data](cloudkit-sharing.md), and queuing `.saveZone` for the engine is on [CKSyncEngine](cksyncengine.md).
- **Not in the book:** how to store the token between launches. [@tech-cloudkit p.1063]

## Since the book

- **Apple docs:** The concurrency call for records is `modifyRecords(saving:deleting:savePolicy:atomically:)`; `modifyRecordZones(saving:deleting:)` takes `CKRecordZone` objects and zone IDs, and is the call that saves a new zone. The one-off delete is `deleteRecord(withID:)`, and `perRecordSaveBlock` receives two values, the record's `CKRecord.ID` and a `Result<CKRecord, Error>`. In Swift the identifier type is `CKRecord.ID`. All since iOS 15 or earlier. ([Apple: modifyRecords(saving:deleting:savePolicy:atomically:)](https://developer.apple.com/documentation/cloudkit/ckdatabase/modifyrecords(saving:deleting:savepolicy:atomically:)), [Apple: modifyRecordZones(saving:deleting:)](https://developer.apple.com/documentation/cloudkit/ckdatabase/modifyrecordzones(saving:deleting:)), [Apple: deleteRecord(withID:)](https://developer.apple.com/documentation/cloudkit/ckdatabase/deleterecord(withid:)), [Apple: perRecordSaveBlock](https://developer.apple.com/documentation/cloudkit/ckmodifyrecordsoperation/perrecordsaveblock-7yq9d), checked 2026-12-01)
- **Book gap:** To fetch with a token, call `databaseChanges(since:resultsLimit:)` for the changed zones, then `recordZoneChanges(inZoneWith:since:desiredKeys:resultsLimit:)` per zone (or `CKFetchDatabaseChangesOperation` and `CKFetchRecordZoneChangesOperation`); each returns a new token and `moreComing`. Keep database and zone tokens apart, as they are not interchangeable. `CKServerChangeToken` conforms to `NSSecureCoding`, so archive it with `NSKeyedArchiver` and write it to disk. ([Apple: CKServerChangeToken](https://developer.apple.com/documentation/cloudkit/ckserverchangetoken), [Apple: recordZoneChanges(inZoneWith:since:desiredKeys:resultsLimit:)](https://developer.apple.com/documentation/cloudkit/ckdatabase/recordzonechanges(inzonewith:since:desiredkeys:resultslimit:)), [Apple: databaseChanges(since:resultsLimit:)](https://developer.apple.com/documentation/cloudkit/ckdatabase/databasechanges(since:resultslimit:)), checked 2026-12-01)

## Related

- [CloudKit](cloudkit.md): when to sync with CloudKit and how the pieces fit into one flow
- [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md): learn about changes without polling
- [CKSyncEngine](cksyncengine.md): the engine that keeps tokens and operations for you
- [Sharing CloudKit data](cloudkit-sharing.md): sharing records and zones through `CKShare`
- Playbooks that use this page: [Sync data with CloudKit](sync-data-with-cloudkit.md)
