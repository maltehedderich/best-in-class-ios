---
type: api
title: iCloud account status and changes
summary: "Check the account status at startup before any sync, handle the case of no iCloud account, and observe account changes."
aliases: [CKAccountStatus, CKAccountChanged, iCloud account change, signed out of iCloud, no iCloud account]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-cloudkit p.1059, tech-cloudkit pp.1074-1075, tech-cksyncengine p.1086, tech-cksyncengine p.1096, tech-cksyncengine pp.1099-1100]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# iCloud account status and changes

CloudKit works for one user at a time: the Apple ID the device is signed in with. `CKAccountStatus` reports the state of that account, and the `CKAccountChanged` notification tells you when it changes [@tech-cloudkit p.1059; @tech-cloudkit p.1074]. Nothing here belongs to SwiftUI or UIKit.

## When to use

- If you sync with the private database → read the status when the sync stack starts, and begin only on `available`. [@tech-cloudkit p.1059; @tech-cloudkit p.1074]
- If the status is not `available` → do not sync, unless it is to a public database. [@tech-cloudkit p.1059]
- If the status is `temporarilyUnavailable` → the user has to finish setup in iOS. You can only hint, in your interface, that they visit Settings. [@tech-cloudkit p.1075]
- If you use the private database → subscribe to `CKAccountChanged`; the book's observer calls a `handleStatus` selector whose body is not printed (see Gotchas). [@tech-cloudkit pp.1074-1075]
- If you use `CKSyncEngine` and the user signs out or switches accounts → set the engine to nil, and clear caches and the store. [@tech-cksyncengine p.1099]
- If you use `CKSyncEngine` and the account becomes signed in → create your zone. [@tech-cksyncengine p.1096; @tech-cksyncengine p.1086]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `CKAccountStatus` | enum | `couldNotDetermine`, `available`, `restricted`, `noAccount`, `temporarilyUnavailable` | [@tech-cloudkit p.1059] |
| `CKContainer.default().accountStatus()` | async method | Returns the status of the current iCloud account | [@tech-cloudkit p.1059; @tech-cloudkit p.1075] |
| `Notification.Name.CKAccountChanged` | notification name | Posted when the account changes; observe it with `NotificationCenter` | [@tech-cloudkit pp.1074-1075] |
| `.accountChange(let change)` | `CKSyncEngine.Event` case | The engine's account event: sign-in, sign-out, permission change. It also fires when the engine starts | [@tech-cksyncengine p.1086; @tech-cksyncengine p.1099] |
| `change.changeType` | property | `.signIn` is the case the example handles | [@tech-cksyncengine p.1096] |

## Example

Check the status at startup and observe changes [@tech-cloudkit pp.1074-1075]; [full listing](../raw/chapters/tech-cloudkit.md#p1074). The book prints the observer across a page break.

```swift
// Adapted from [@tech-cloudkit pp.1074-1075]
let defaultCenter = NotificationCenter.default
let notification = Notification.Name.CKAccountChanged

defaultCenter.addObserver(self,
                          selector: #selector(handleStatus),
                          name: notification,
                          object: nil)

let status = try await CKContainer.default().accountStatus()
```

With `CKSyncEngine`, reset on a sign-out [@tech-cksyncengine p.1099]; [full listing](../raw/chapters/tech-cksyncengine.md#p1099).

```swift
case .accountChange(let change):
    syncEngine = nil
    // Clear caches, reset store, etc.
```

## Gotchas

- The `CKSyncEngine` example reacts only to `.signIn` (it creates the zone) and only prints other account changes, while the tip resets the engine on sign-out. The book does not reconcile the two. [@tech-cksyncengine p.1096; @tech-cksyncengine p.1099]
- The status query is printed as `try?` on p.1059 and `try` on p.1075. Both forms read the same status; the first drops the error. [@tech-cloudkit p.1059; @tech-cloudkit p.1075]
- **Not in the book:** the body of the `handleStatus` selector, and what to do for `restricted` or `noAccount` beyond not syncing. [@tech-cloudkit pp.1074-1075]
- **Not in the book:** the clearing itself ("clear caches, reset store") and when to create the new engine after the reset. [@tech-cksyncengine p.1099]

## Since the book

- **Book gap:** `restricted` means Parental Controls or device management block the account; `noAccount` means the device has no iCloud account. On `temporarilyUnavailable`, do not delete cached data and do not queue CloudKit operations; wait for `CKAccountChanged` to report `available`. After each `CKAccountChanged`, call `accountStatus()` again. The container posts the notification on an arbitrary queue, and only once you have created a `CKContainer`. ([Apple: CKAccountStatus.temporarilyUnavailable](https://developer.apple.com/documentation/cloudkit/ckaccountstatus/temporarilyunavailable), [Apple: CKAccountStatus.restricted](https://developer.apple.com/documentation/cloudkit/ckaccountstatus/restricted), [Apple: CKAccountChanged](https://developer.apple.com/documentation/foundation/nsnotification/name-swift.struct/ckaccountchanged), checked 2026-12-01)
- **Book gap:** With `CKSyncEngine`, the change type is `signIn(currentUser:)`, `signOut(previousUser:)` or `switchAccounts(previousUser:currentUser:)`. On any account change the engine resets its own state and drops pending database and record zone changes, so queue them again where the new account needs them. Changes while the app was quit arrive as one event. The engine can be created with no account; it stays dormant until one signs in. ([Apple: CKSyncEngine.Event.AccountChange](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange), [Apple: CKSyncEngine.Event.AccountChange.ChangeType](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange/changetype-swift.enum), [Apple: CKSyncEngine](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5), checked 2026-12-01)

## Related

- [CloudKit](cloudkit.md): the sync flow whose first step is the account check
- [Syncing with CKSyncEngine](cksyncengine-rules.md): the rules around the account-change event
- [CKSyncEngine](cksyncengine.md): the engine, its configuration and its events
- [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md): the book's full `CKSyncEngine` example, from model to sync actor
- Playbooks and checklists that use this page: [CloudKit sync checklist](cloudkit-sync-checklist.md), [Sync data with CloudKit](sync-data-with-cloudkit.md)
