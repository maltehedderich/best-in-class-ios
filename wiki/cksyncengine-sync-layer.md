---
type: api
title: A CKSyncEngine sync layer, end to end
summary: "The book's National Parks example: a model that carries its CKRecord, a local store and a sync actor that queues changes and applies what the engine fetches."
aliases: [National Parks example, sync actor, NSSecureCoding model, local store with CKRecord]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-cksyncengine pp.1087-1097]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# A CKSyncEngine sync layer, end to end

The book's example app saves the names of favorite national parks. Three parts make it work: `Park`, a model that is sync-aware and CloudKit-backed; `ParkLocalStore`, a local cache; and `ParkSyncEngine`, the engine setup with the delegate and the sync logic [@tech-cksyncengine p.1087]. The engine calls themselves are on [CKSyncEngine](cksyncengine.md); this page shows how the three parts connect.

## When to use

- If you need a worked shape for a sync layer → the book's example uses what it calls the minimal parts: a model, a store and a sync actor. [@tech-cksyncengine p.1087]
- If you hold the `CKRecord` in the model → archive its system fields on every record that arrives, and rebuild the record from them on decode. [@tech-cksyncengine pp.1088-1090]
- If the store changes → queue saves after a save, and queue the deletion when a park is removed, then save without queuing saves. [@tech-cksyncengine pp.1091-1092]
- If you are choosing how tightly the sync code is coupled to the cache → the book's choice is close coupling, with its disadvantages; the alternatives are a delegate, notifications or weak references. [@tech-cksyncengine pp.1096-1097]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `Park` | class, `NSObject`, `NSSecureCoding` | The model; holds `syncRecord: CKRecord?` and its archived `syncRecordData` | [@tech-cksyncengine p.1087] |
| `updateCKRecord()` | method | Writes the model's fields into the record before sending | [@tech-cksyncengine pp.1087-1088] |
| `update(with:)` | method | Reads a fetched record into the model and keeps it | [@tech-cksyncengine p.1088] |
| `init(record:)` | initializer | Builds a model from a record that came from another device, and archives its system fields | [@tech-cksyncengine p.1088] |
| `ParkLocalStore` | class, `@Observable` | Holds `parks`, caches them in `UserDefaults`, queues saves and deletions | [@tech-cksyncengine pp.1090-1093] |
| `ParkSyncEngine` | `final actor`, `NSObject` | Owns the `CKContainer`, the engine and the token; conforms to `CKSyncEngineDelegate` | [@tech-cksyncengine pp.1093-1096] |
| `queueSaves(for:)`, `queueDeletions(for:)` | methods | Turn parks into pending `.saveRecord` and `.deleteRecord` changes | [@tech-cksyncengine p.1094] |
| `setupZone()` | method | Queues the zone and a save for every cached park | [@tech-cksyncengine p.1095] |
| `NSKeyedArchiver`, `NSKeyedUnarchiver` | classes | Archive the record's system fields and the whole `[Park]` | [@tech-cksyncengine pp.1089-1093] |

## Example

Rebuild the record from its archived system fields when a `Park` is decoded [@tech-cksyncengine pp.1089-1090]. This is the reverse of the archiving in the model's initializer and its `encode(with:)`; [full listing](../raw/chapters/tech-cksyncengine.md#p1089).

```swift
// Adapted from [@tech-cksyncengine pp.1089-1090]
required init?(coder: NSCoder) {
    // …
    let syncRecordData = coder.decodeObject(of: NSData.self, forKey: "syncRecordData") as NSData?
    // …
    if let data = syncRecordData as? Data {
        do {
            let unarchiver = try NSKeyedUnarchiver(forReadingFrom: data)
            unarchiver.requiresSecureCoding = true
            self.syncRecord = .init(coder: unarchiver)
        } catch {
            print(error.localizedDescription)
        }
    }
}
```

A new `Park` builds its record with an encrypted name and a record ID from its own id [@tech-cksyncengine p.1088]; [full listing](../raw/chapters/tech-cksyncengine.md#p1088).

```swift
// Adapted from [@tech-cksyncengine p.1088]
init(name: String) {
    self.name = name
    self.id = ProcessInfo.processInfo.globallyUniqueString
    let zoneID = CKRecordZone.ID(zoneName: Park.zoneName)
    let recordID = CKRecord.ID(recordName: id, zoneID: zoneID)
    let record = CKRecord.init(recordType: Park.recordType, recordID: recordID)
    record.encryptedValues["textName"] = name
    // …
    self.syncRecord = record
    // …
}
```

The store queues saves after a save; a removal queues its own deletion and then saves with `queueChanges: false` [@tech-cksyncengine pp.1091-1092]; [full listing](../raw/chapters/tech-cksyncengine.md#p1091).

```swift
// Adapted from [@tech-cksyncengine pp.1091-1092]
private func saveParks(queueChanges: Bool = true) {
    ParkLocalStore.save(parks)
    if queueChanges {
        Task { await cloudSync.queueSaves(for: parks) }
    }
}
```

The actor loads the token when it builds the configuration, saves it as JSON, and queues saves [@tech-cksyncengine pp.1093-1094]; [full listing](../raw/chapters/tech-cksyncengine.md#p1093).

```swift
// Adapted from [@tech-cksyncengine pp.1093-1094]
private func saveToken(_ token: CKSyncEngine.State.Serialization) {
    if let data = try? JSONEncoder().encode(token) {
        UserDefaults.standard.set(data, forKey: "sync-token")
    }
}
// …
func queueSaves(for parks: [Park]) {
    let changes = parks.compactMap { $0.syncRecord?.recordID }.map { CKSyncEngine.PendingRecordZoneChange.saveRecord($0) }
    engine.state.add(pendingRecordZoneChanges: changes)
}
```

On `.signIn` the delegate creates the zone [@tech-cksyncengine p.1096]. Its batch method and the loop that applies fetched changes follow the ones on [CKSyncEngine](cksyncengine.md), but read the parks from `ParkLocalStore.lastCachedParks()`, call `update(with:)` and save with `ParkLocalStore.save(_:)` [@tech-cksyncengine pp.1095-1096]; [full listing](../raw/chapters/tech-cksyncengine.md#p1095).

```swift
// Adapted from [@tech-cksyncengine p.1096]
case .stateUpdate(let update):
    saveToken(update.stateSerialization)
// …
case .accountChange(let change):
    switch change.changeType {
    case .signIn:
    setupZone()
    default:
        print("Account change: \(change.changeType))
    }
// …
```

## Gotchas

- The model's update method is `update(with:)` in the apply loop and on its declaration [@tech-cksyncengine p.1088; @tech-cksyncengine p.1096]. The apply sample on [CKSyncEngine](cksyncengine.md) prints another name for it.
- `updateCKRecord()` writes the key `name` (p.1087), while the initializers read and write the encrypted key `textName` (p.1088). Keep one key per field; the book does not say which was meant. [@tech-cksyncengine pp.1087-1088]
- The store listens for `.cloudSyncChangesFinished` (p.1091), while the notification is declared as `parkCloudSyncChangesFinished` (p.1093). No listing posts either name. [@tech-cksyncengine pp.1091-1093]
- `setupZone()` builds the zone from `Quote.zoneName`, but the model's constant is `Park.zoneName`. [@tech-cksyncengine pp.1087-1095]
- The `print` in the account-change case is printed without its closing quote, so the lines do not compile as printed; the snippet keeps the printed form. [@tech-cksyncengine p.1096]
- The sample shows `case .signIn:` followed by an unindented `setupZone()`; the layout is the book's. The example ignores sign-out; see [iCloud account status and changes](cloudkit-account-status.md). [@tech-cksyncengine p.1096]
- **Not in the book:** where `parkRemovePublishedParks` and the `Notification` publishers are posted from in the sync actor, and who calls `removeAllCachedParks()`. [@tech-cksyncengine pp.1090-1093]
- **Not in the book:** how the app creates `ParkLocalStore` and `ParkSyncEngine.shared` in SwiftUI, and the iCloud capability the container needs. [@tech-cksyncengine pp.1090-1093]

## Since the book

- **Book gap:** `CKSyncEngine` needs the CloudKit entitlement (the iCloud capability with CloudKit and a container) and the Remote notifications background mode. ([Apple: CKSyncEngine](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5), [Apple: Enabling CloudKit in Your App](https://developer.apple.com/documentation/cloudkit/enabling-cloudkit-in-your-app), checked 2026-12-01)

## Related

- [CKSyncEngine](cksyncengine.md): the configuration, queueing, batch and event API this example uses
- [Syncing with CKSyncEngine](cksyncengine-rules.md): the rules the example follows, such as zone creation and token saving
- [iCloud account status and changes](cloudkit-account-status.md): the sign-out reset the example leaves out
- Playbooks that use this page: [Sync data with CloudKit](sync-data-with-cloudkit.md)
