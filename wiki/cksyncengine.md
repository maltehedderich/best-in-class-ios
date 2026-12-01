---
type: api
title: CKSyncEngine
summary: "Build the engine early from a configuration, queue local changes as pending record zone changes, supply record batches on request and handle its events."
aliases: [CKSyncEngine, CKSyncEngine.Configuration, CKSyncEngineDelegate, stateSerialization, pendingRecordZoneChanges, pendingDatabaseChanges, nextRecordZoneChangeBatch, CKSyncEngine.RecordZoneChangeBatch, handleEvent, CKSyncEngine.Event, sync engine]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-cksyncengine pp.1080-1087, tech-cksyncengine pp.1093-1094, tech-cksyncengine p.1098]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# CKSyncEngine

`CKSyncEngine` is CloudKit's high-level sync API from iOS 17. You build it from a configuration, tell it what changed locally, and answer its delegate: send records when it asks, apply changes when they arrive [@tech-cksyncengine pp.1080-1082]. The calls belong to neither SwiftUI nor UIKit. The rules around it are on [Syncing with CKSyncEngine](cksyncengine-rules.md).

## When to use

- If you sync CloudKit data on iOS 17 or later → use the engine instead of change tokens, subscriptions and operations by hand. [@tech-cksyncengine p.1080]
- If you create the engine → do it early, at app launch, from a configuration with a database, a cached state token and a delegate. [@tech-cksyncengine pp.1080-1081]
- If something changed locally → add it to the engine's pending changes; the engine syncs when its heuristics say so, not at once. [@tech-cksyncengine p.1082]
- If the engine asks for data → return a batch of `CKRecord`s from `nextRecordZoneChangeBatch`. [@tech-cksyncengine pp.1082-1084]
- If something comes in, a token changes or the account changes → handle it in `handleEvent`. [@tech-cksyncengine pp.1084-1086]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `CKSyncEngine.Configuration(database:stateSerialization:delegate:)` | initializer | Describes the engine. The database can be neither the `default` nor the `public` one | [@tech-cksyncengine pp.1080-1081] |
| `stateSerialization` | configuration argument | The cached token that tells the engine what already synced. `nil` on first launch is not shown | [@tech-cksyncengine p.1081] |
| `CKSyncEngine(_:)` | initializer | Builds the engine from the configuration, via `.init(config)` | [@tech-cksyncengine p.1081] |
| `engine.state.add(pendingRecordZoneChanges:)` | method | Queues `.saveRecord(recordID)` or `.deleteRecord(recordID)` | [@tech-cksyncengine pp.1081-1082] |
| `engine.state.add(pendingDatabaseChanges:)` | method | Queues database-level changes such as `.saveZone(CKRecordZone(zoneName:))` | [@tech-cksyncengine p.1086] |
| `state.pendingRecordZoneChanges` | property | The queue the delegate reads when asked to send | [@tech-cksyncengine p.1083] |
| `state.remove(pendingRecordZoneChanges:)` | method | Drops a queued change that has no local data | [@tech-cksyncengine p.1083] |
| `CKSyncEngineDelegate` | protocol | Provide data to send; respond to changes from iCloud | [@tech-cksyncengine p.1082] |
| `nextRecordZoneChangeBatch(_:syncEngine:)` | delegate method, async | Called when the engine is ready to send; returns `CKSyncEngine.RecordZoneChangeBatch?` | [@tech-cksyncengine pp.1082-1083] |
| `CKSyncEngine.SendChangesContext` | type | Its `options.scope` says which pending changes this send covers | [@tech-cksyncengine p.1083] |
| `CKSyncEngine.RecordZoneChangeBatch(pendingChanges:)` | initializer | Builds the batch; its closure maps a record ID to the `CKRecord` to send, or `nil` | [@tech-cksyncengine p.1083] |
| `handleEvent(_:syncEngine:)` | delegate method, async | The catch-all for `CKSyncEngine.Event` | [@tech-cksyncengine p.1084] |
| `.stateUpdate`, `.accountChange`, `.fetchedRecordZoneChanges` | event cases | New token to save; account change (also at start); incoming changes to apply | [@tech-cksyncengine pp.1084-1086] |
| `.fetchedDatabaseChanges`, `.sentRecordZoneChanges`, `.sentDatabaseChanges` | event cases | Database changes arrived; record zone or database changes were sent | [@tech-cksyncengine p.1086] |
| `.willFetchChanges`, `.didFetchChanges`, `.willFetchRecordZoneChanges`, `.didFetchRecordZoneChanges`, `.willSendChanges`, `.didSendChanges` | event cases | Lifecycle events; the book only logs them | [@tech-cksyncengine p.1086] |

## Example

Build the engine from a configuration [@tech-cksyncengine pp.1080-1081]; [full listing](../raw/chapters/tech-cksyncengine.md#p1080).

```swift
// Adapted from [@tech-cksyncengine pp.1080-1081]
private(set) lazy var engine: CKSyncEngine = {
    let token: ChangeToken? = cachedToken()
    let config = CKSyncEngine.Configuration(database: container.privateCloudDatabase,
                                            stateSerialization: token,
                                            delegate: self)
    return .init(config)
}()
```

Queue edits and deletions as pending changes [@tech-cksyncengine pp.1081-1082]; [full listing](../raw/chapters/tech-cksyncengine.md#p1081).

```swift
// Adapted from [@tech-cksyncengine pp.1081-1082]
let recordIDs = parks.map { $0.syncRecord.recordID }
let changes = recordIDs.map { .saveRecord($0) }
engine.state.add(pendingRecordZoneChanges: changes)

let deletions = recordIDs.map { .deleteRecord($0) }
engine.state.add(pendingRecordZoneChanges: deletions)
```

Supply the batch when the engine asks [@tech-cksyncengine pp.1082-1083]; [full listing](../raw/chapters/tech-cksyncengine.md#p1082).

```swift
// Adapted from [@tech-cksyncengine pp.1082-1083]
func nextRecordZoneChangeBatch(
  _ context: CKSyncEngine.SendChangesContext,
  syncEngine: CKSyncEngine
) async -> CKSyncEngine.RecordZoneChangeBatch? {
  let changes = syncEngine.state.pendingRecordZoneChanges.filter { context.options.scope.contains($0) }

  let batch = await CKSyncEngine.RecordZoneChangeBatch(pendingChanges: changes) { recordID in
    guard let park = store.park(for: recordID.recordName) else {
      syncEngine.state.remove(pendingRecordZoneChanges: [.saveRecord(recordID)])
      return nil
    }
    park.updateCKRecord()
    return park.syncRecord
  }
  return batch
}
```

Handle the events that matter [@tech-cksyncengine p.1084]; [full listing](../raw/chapters/tech-cksyncengine.md#p1084). Applying the fetched changes (p.1085) is in [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md).

```swift
func handleEvent(_ event: CKSyncEngine.Event, syncEngine: CKSyncEngine) async {
  switch event {
  case .stateUpdate(let state):
    store.saveSyncToken(state.stateSerialization)
  case .fetchedRecordZoneChanges(let changes):
    apply(changes: changes)
  case .accountChange(let change):
    // This is also called when the sync engine is fired up
    // So, you should create your zone here too.
    handleAccountChange(change)
  default:
    break
  }
}
```

Queue the zone, the way the book creates it on an account change [@tech-cksyncengine p.1086], and save the token the tip's way [@tech-cksyncengine p.1098]:

```swift
mySyncEngine.state.add(pendingDatabaseChanges: [ .saveZone(CKRecordZone(zoneName: MyZone))])

case .stateUpdate(let state):
    let data = state.stateSerialization
    try? data.write(to: syncTokenURL)
```

## Gotchas

- Persist the `stateSerialization` of every `.stateUpdate`; without it the engine fetches the whole record zone at the next launch. Read the saved token back into the configuration. [@tech-cksyncengine p.1081; @tech-cksyncengine p.1098]
- The book stores the token two ways: the tip writes `stateSerialization` straight to a file (`write(to:)`), and the example JSON-encodes the token into `UserDefaults`. It does not say which is right or whether the type supports the first. [@tech-cksyncengine p.1098; @tech-cksyncengine p.1094]
- The setup snippet types the token `ChangeToken?` and reads it with `cachedToken()`. The example types it `CKSyncEngine.State.Serialization?`. Neither `ChangeToken` nor `cachedToken()` is defined. [@tech-cksyncengine p.1080; @tech-cksyncengine p.1093]
- **Not in the book:** the bodies of `cachedToken()`, `store.saveSyncToken`, `handleAccountChange` and `store.park(for:)`. The listings call them without printing them. [@tech-cksyncengine pp.1083-1085]
- The zone snippet calls the engine `mySyncEngine` with `MyZone`, where other samples use `engine`. [@tech-cksyncengine p.1086]
- The book prints the model's update method as `updateWith(record:)` in the apply example (p.1085); the full example names it differently, see the linked page. [@tech-cksyncengine p.1085]
- Queuing does not sync. The system picks the moment. [@tech-cksyncengine p.1082]

## Related

- [Syncing with CKSyncEngine](cksyncengine-rules.md): the rules, tips and pitfalls around the engine
- [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md): the National Parks example that wires these calls together
- [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md): the records, zones and tokens the engine hides
- [iCloud account status and changes](cloudkit-account-status.md): account events and the reset on sign-out
- Playbooks that use this page: [Sync data with CloudKit](sync-data-with-cloudkit.md)
