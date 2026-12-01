---
type: topic
title: Syncing with CKSyncEngine
summary: "CKSyncEngine schedules sync for you. You still create the zone, save every state token, delete explicitly, match record IDs to model ids and encrypt personal fields."
aliases: [encryptedValues, recordName, fetchChanges, sendChanges, encodeSystemFields, delta sync, sync timing, source of truth, unsupported zones]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-cksyncengine pp.1078-1080, tech-cksyncengine pp.1085-1086, tech-cksyncengine pp.1097-1102]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Syncing with CKSyncEngine

`CKSyncEngine` arrived in iOS 17 as a high-level API on top of CloudKit that removes most of the boilerplate of a hand-built sync layer [@tech-cksyncengine pp.1078-1079]. Apple uses it, at least in Freeform and `NSUbiquitousKeyValueStore` as far as the author knows [@tech-cksyncengine p.1079]. You declare what changed locally and react to what comes in; the engine decides when to talk to iCloud [@tech-cksyncengine p.1079; @tech-cksyncengine p.1102].

## Rules

- If you sync with CloudKit and the app runs on iOS 17 or later → use `CKSyncEngine`. The book calls it the easiest and most reliable way to sync private CloudKit data. [@tech-cksyncengine p.1078; @tech-cksyncengine p.1102]
- Create the engine early and keep it, typically at app launch; in a SwiftUI app, where the `App` is defined. [@tech-cksyncengine p.1080]
- Don't push records to CloudKit yourself. Tell the engine what changed and answer its delegate callbacks. [@tech-cksyncengine pp.1079-1080]
- Sync a custom zone in the private database, or the shared database. The default zone and the public database do not work with the engine. [@tech-cksyncengine p.1099]
- Create the custom zone yourself, early, on every device the first time the app runs: the engine manages change tokens and subscriptions, not the zone. [@tech-cksyncengine p.1097]
- A good place to create the zone is the account-change event, which the engine also sends when it first starts. [@tech-cksyncengine p.1086; @tech-cksyncengine p.1097]
- Set each record ID's `recordName` to your model's identifier, so the server's record and the local one match. [@tech-cksyncengine p.1097]
- Store personal fields that you never query with `NSPredicate` (names, toggles, notes) in `encryptedValues`. They stay encrypted at rest, on Apple's servers too, and need no setup. [@tech-cksyncengine pp.1097-1098]
- On every `.stateUpdate` event, save the `stateSerialization` token somewhere durable: `UserDefaults`, a local file or the keychain. Without it, the engine fetches your whole record zone again at the next launch. [@tech-cksyncengine p.1098]
- Mark every deletion explicitly with `.deleteRecord(recordID)`; the engine never infers one. Creates and edits share one call. [@tech-cksyncengine p.1098]
- Don't expect a sync right after you queue a change. The system waits for good conditions: battery state, network, user activity and similar signals. [@tech-cksyncengine p.1098]
- If the user pulls to refresh, or uses a control in settings to retry when sync seems off → call `fetchChanges()` or `sendChanges()`. Otherwise let the engine run on its own. [@tech-cksyncengine p.1099]
- On an `.accountChange` event where the user signed out or switched accounts → clear the engine's state and your caches, and prepare to create the engine again. [@tech-cksyncengine p.1099]
- If your model embeds its `CKRecord` (the book's approach) → update the record's fields before sending, handle a missing record (a new object that never synced), and archive with secure coding. [@tech-cksyncengine pp.1100-1101]
- Treat the server as the source of truth, and keep local data hydrated from it. [@tech-cksyncengine p.1101]

## How it works

- The engine tracks the local changes you queue, sends them to CloudKit when asked, and reacts to changes from other devices or iCloud. It is event-driven. [@tech-cksyncengine p.1079]
- Your part: create the engine with your container and zone, adopt `CKSyncEngineDelegate`, answer its callbacks by sending updated records or applying incoming ones, and tie each model to its own record. [@tech-cksyncengine p.1080]
- The engine's part: push notification coordination, change token management, subscriptions and the scheduling of operations. [@tech-cksyncengine p.1080]
- Every sync produces a new state token. Saving it lets the engine skip what already synced; that is how the engine does delta syncing. [@tech-cksyncengine p.1085]
- The account-change event fires for anything that happens to the account: sign-in, sign-out, a permission change. [@tech-cksyncengine p.1086]

How you connect records to models is your design decision, as is how tightly the sync code and the local cache are coupled (directly, a delegate, notifications, weak references) [@tech-cksyncengine p.1097; @tech-cksyncengine p.1100]. The book embeds the `CKRecord` in the model [@tech-cksyncengine pp.1100-1101]:

| Gain | Cost | Page |
|---|---|---|
| The record can be archived with `NSKeyedArchiver` and cached, so a cold start needs no fetch | The model becomes very CloudKit-aware; the author finds that worth it for sync-focused apps | [@tech-cksyncengine p.1100] |
| In the author's opinion, sync logic gets simpler: no rebuilding full records on the fly when syncing | The model must keep the record's fields current itself | [@tech-cksyncengine pp.1100-1101] |

The engine's API (configuration, queued changes, record batches, events) is on [CKSyncEngine](cksyncengine.md). The whole National Parks example is on [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md).

## Implementation

The cited pages show engine and record calls only, no SwiftUI or UIKit code.

An encrypted field is written like a plain key [@tech-cksyncengine p.1097]:

```swift
record.encryptedValues["isFavorite"] = true
```

To flush by hand, for pull to refresh [@tech-cksyncengine p.1099]:

```swift
engine.fetchChanges()
engine.sendChanges()
```

When a record arrives from iCloud, archive its system fields, so the record can be rebuilt later without asking CloudKit again [@tech-cksyncengine p.1100]. The reverse, with `NSKeyedUnarchiver`, is in the model on [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md).

```swift
let archiver = NSKeyedArchiver(requiringSecureCoding: true)
record.encodeSystemFields(with: archiver)
syncRecordData = archiver.encodedData as NSData
```

Saving the state token on `.stateUpdate`, and reading it back into the engine's configuration, is on [CKSyncEngine](cksyncengine.md). Resetting on sign-out is on [iCloud account status and changes](cloudkit-account-status.md).

## Pitfalls

- The zone tip names the place to create the zone `accountChanged`; the event case is `.accountChange`. [@tech-cksyncengine p.1097; @tech-cksyncengine p.1099]
- What happens with the default zone or the public database is unclear to the author: probably an error, or worse, a silent failure. [@tech-cksyncengine p.1099]
- The book says both that the model "is always holding the source of truth" when it embeds the record (p.1100) and that the server is the source of truth (p.1101). The Source of Truth tip and the rule above are the second one. [@tech-cksyncengine pp.1100-1101]
- The record-mapping tip points to an `.update(text:updateRecord:)` method in the park example to keep fields current; no listing in the book prints a method of that name. [@tech-cksyncengine p.1101]
- `fetchChanges()` and `sendChanges()` are printed without `try` or `await`; the cited page does not say whether they are asynchronous or can throw. Not compiled. [@tech-cksyncengine p.1099]
- **Not in the book:** the clearing after a reset, and when to create the new engine; see [iCloud account status and changes](cloudkit-account-status.md#gotchas). [@tech-cksyncengine p.1099]

## Since the book

- **Book gap:** By default the engine schedules sync through the system scheduler, and Apple suggests keeping that. To take over, set `automaticallySync` to false in the configuration and call `fetchChanges(_:)` and `sendChanges(_:)` yourself. Both are `async throws`, take options, and return once your delegate has handled the related events. ([Apple: automaticallySync](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/configuration/automaticallysync), [Apple: fetchChanges(_:)](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/fetchchanges(_:)), [Apple: sendChanges(_:)](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/sendchanges(_:)), checked 2026-12-01)
- **Book gap:** Apple says not to use `CKSyncEngine` for the public database; it syncs private and shared databases, one engine per database. It does not say what happens with the default zone. The engine retries transient errors itself (network, rate limit, account temporarily unavailable, zone busy), but app-specific errors such as `serverRecordChanged` are yours to handle. ([Apple: CKSyncEngine](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5), checked 2026-12-01)
- **Book gap:** Encrypt only new fields: CloudKit does not allow encryption on fields already in the schema or on records in the public database, and cannot index encrypted fields. `CKAsset` is encrypted by default and `CKRecord.Reference` is never encrypted. ([Apple: encryptedValues](https://developer.apple.com/documentation/cloudkit/ckrecord/encryptedvalues), checked 2026-12-01)

## Related

- [CKSyncEngine](cksyncengine.md): the configuration, queued changes, record batches and events, with code
- [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md): the book's National Parks model, store and sync actor
- [CloudKit](cloudkit.md): containers, databases, zones and records, which the engine builds on
- [iCloud account status and changes](cloudkit-account-status.md): account states and what to do on sign-out
- [CloudKit sync checklist](cloudkit-sync-checklist.md): the review of a finished sync layer
- [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md): silent pushes from database subscriptions
- Playbooks that use this page: [Sync data with CloudKit](sync-data-with-cloudkit.md)
