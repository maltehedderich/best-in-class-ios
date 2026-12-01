---
type: checklist
title: CloudKit sync checklist
summary: "Checks for a sync layer: schema deployed to production, account states handled, tokens saved, zones created, deletions explicit, a local export available."
aliases: [CloudKit review, iCloud sync review, CloudKit production readiness]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-cloudkit pp.1059-1078, tech-cksyncengine pp.1097-1102]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# CloudKit sync checklist

Run this against a CloudKit sync layer, in code review and on devices, before it ships and again before each release that changes the record types. Building the layer is on [Sync data with CloudKit](sync-data-with-cloudkit.md). Skip the group for the route the app does not use: hand-built or `CKSyncEngine`.

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app, a device or the CloudKit dashboard; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Release and data safety

- [ ] **Run:** The schema is deployed to production in the CloudKit dashboard, and operations in a production build succeed. Undeployed record types make every operation fail quickly in production. [@tech-cloudkit p.1072] → [CloudKit](cloudkit.md)
- [ ] **Consider:** Custom operations that run far too long on a good network set a higher `qualityOfService`, such as `.userInitiated`; the book says it can help, since the default `.utility` can take up to seven days. [@tech-cloudkit p.1073] → [CloudKit](cloudkit.md)
- [ ] **Run:** On a good network, no sync operation takes far too long. [@tech-cloudkit p.1073] → [CloudKit](cloudkit.md)
- [ ] The app offers a local export of the user's data; sync is not its only protection against data loss. [@tech-cloudkit p.1076] → [Data import and export](data-import-and-export.md)

### Account

- [ ] The stack checks `accountStatus()` when it starts and syncs the private database only when the status is `available`. [@tech-cloudkit p.1059; @tech-cloudkit pp.1074-1075] → [iCloud account status and changes](cloudkit-account-status.md)
- [ ] The app reacts to account changes: it observes `CKAccountChanged` when hand-built, or handles `.accountChange` with `CKSyncEngine`. [@tech-cloudkit p.1074; @tech-cksyncengine p.1099] → [iCloud account status and changes](cloudkit-account-status.md)
- [ ] For `temporarilyUnavailable`, the interface at most hints that setup has to be finished in Settings. [@tech-cloudkit p.1075] → [iCloud account status and changes](cloudkit-account-status.md)
- [ ] With `CKSyncEngine`, a sign-out or account switch clears the engine's state and the caches and prepares a new engine. **Not in the book:** the clearing itself and when to create the new engine. [@tech-cksyncengine p.1099] → [Syncing with CKSyncEngine](cksyncengine-rules.md), [iCloud account status and changes](cloudkit-account-status.md)
- [ ] **Run:** Signed out of iCloud, the app still works from its local cache, as the book's data-flow diagram has it. [@tech-cloudkit pp.1066-1067] → [CloudKit](cloudkit.md)

### Records

- [ ] Each record's `recordName` is the identifier of the model it stores. [@tech-cloudkit p.1061; @tech-cksyncengine p.1097] → [Syncing with CKSyncEngine](cksyncengine-rules.md), [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md)
- [ ] Personal fields that no `NSPredicate` query needs are stored in `encryptedValues`. [@tech-cksyncengine pp.1097-1098] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] **Consider:** Where deleting a parent should delete its children, the children reference it through a `CKReference` with the `.deleteSelf` action, which the book says you can create yourself. [@tech-cloudkit p.1069] → [Sharing CloudKit data](cloudkit-sharing.md)
- [ ] If models embed their `CKRecord`: the record's fields are updated before sending, a model that has no record yet is handled, and the record is archived with `NSKeyedArchiver` using secure coding. [@tech-cksyncengine pp.1100-1101] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] Conflicts are resolved in favor of the server, and local data is refreshed from it. The book also says an embedding model holds the source of truth; both versions are on the linked page. [@tech-cloudkit p.1078; @tech-cksyncengine pp.1100-1101] → [Syncing with CKSyncEngine](cksyncengine-rules.md)

### Hand-built sync layer

- [ ] **Consider:** The app subscribes with `CKDatabaseSubscription` to the private and the shared database, the author's choice for most apps; exceptions are an app that only uses the default zone, and one that does not support sharing and gets away with a record zone subscription. [@tech-cloudkit pp.1076-1077] → [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md)
- [ ] The zone changes that the subscription reports are passed to a `CKFetchRecordZoneChangesOperation`. [@tech-cloudkit p.1077] → [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md)
- [ ] Each fetch passes the cached server change token; `nil` is passed only for a deliberate full sync. **Not in the book:** how to pass the token or store it. [@tech-cloudkit pp.1062-1063] → [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md)
- [ ] The sync run follows the book's data flow: missing zones and subscriptions are created, offline changes are sent, then deletes and fetched changes are committed to the cache. [@tech-cloudkit pp.1066-1067] → [CloudKit](cloudkit.md)

### CKSyncEngine

- [ ] The engine syncs a custom zone in the private database, or the shared database; never the default zone or the public database. [@tech-cksyncengine p.1099] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] The app creates its custom zone itself, early and on every device, for example when the account change arrives. [@tech-cksyncengine p.1097] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] Every `.stateUpdate` writes `stateSerialization` to durable storage: `UserDefaults`, a file or the keychain. [@tech-cksyncengine p.1098] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] **Run:** A relaunch does not fetch the whole record zone again. [@tech-cksyncengine p.1098] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] Every deletion is queued explicitly with `.deleteRecord(recordID)`. [@tech-cksyncengine p.1098] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] No code expects a sync right after it queues a change; the system picks the time. [@tech-cksyncengine p.1098] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] Manual `fetchChanges()` and `sendChanges()` calls are limited to cases such as pull to refresh or a retry control in settings. [@tech-cksyncengine p.1099] → [Syncing with CKSyncEngine](cksyncengine-rules.md)
- [ ] The app does not manage change tokens or push subscriptions itself next to the engine. [@tech-cksyncengine p.1102] → [Syncing with CKSyncEngine](cksyncengine-rules.md)

### Sharing

- [ ] `CKSharingSupported` is enabled in the app's Info.plist. [@tech-cloudkit p.1068] → [Sharing CloudKit data](cloudkit-sharing.md)
- [ ] Records are shared either as hierarchies or as a whole zone, never both within one zone. [@tech-cloudkit p.1069] → [Sharing CloudKit data](cloudkit-sharing.md)
- [ ] **Run:** Accepting a share on a second account reaches `userDidAcceptCloudKitShareWith` in the scene delegate. **Not in the book:** how to run `CKAcceptSharesOperation` there. [@tech-cloudkit pp.1071-1072] → [Sharing CloudKit data](cloudkit-sharing.md)

## Since the book

- **Apple docs:** The `qualityOfService` item: Apple documents a different default than the book's `.utility`: a `CKOperation` runs at `QualityOfService.default`, which is discretionary, so the system schedules it by battery level and other factors and pauses it in Low Power Mode on iPhone. See [CloudKit](cloudkit.md). ([Apple: CKOperation](https://developer.apple.com/documentation/cloudkit/ckoperation), checked 2026-12-01)

## Related

- [Sync data with CloudKit](sync-data-with-cloudkit.md): building or fixing the layer step by step
- [CloudKit](cloudkit.md): the pieces, the data-flow diagram and the release tips
- [Syncing with CKSyncEngine](cksyncengine-rules.md): the engine's rules and the record mapping
- [iCloud account status and changes](cloudkit-account-status.md): status checks and account resets
- [Data import and export](data-import-and-export.md): the export that sync does not replace
