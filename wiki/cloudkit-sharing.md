---
type: topic
title: Sharing CloudKit data
summary: "Share a record with its children or a whole zone through a CKShare. Use UICloudSharingController for the interface unless you need your own."
aliases: [CKShare, UICloudSharingController, setParent, CKSharingSupported, zone sharing, hierarchical sharing, share participants, custom sharing interface]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-cloudkit pp.1068-1072, tech-cloudkit pp.1073-1074]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Sharing CloudKit data

CloudKit can share any of an app's data with other people who use the app, which makes collaboration possible: a shopping list shared with friends and family [@tech-cloudkit p.1068]. The shared data stays in the owner's private database; the people it is shared with work on it through their own shared database [@tech-cloudkit p.1070].

## Rules

- Turn on the `CKSharingSupported` boolean in the app's Info.plist before anything else. [@tech-cloudkit p.1068]
- Pick hierarchical or zone sharing by the way your database is designed and how much data you share. The book calls neither one better. [@tech-cloudkit p.1068]

| Option | Use when | Cost | Page |
|---|---|---|---|
| Hierarchical: share a root record and its children | The data forms parent-child trees, and people share some parents but rarely all. Apple uses it in Reminders, Notes and iCloud Drive | Every new child must be linked to its parent | [@tech-cloudkit pp.1068-1070] |
| Zone: share a whole zone | Everything in the zone matters to everyone in the share. Apple uses it for HomeKit Secure Video and HomePod multiuser | Everyone in the share gets the whole zone | [@tech-cloudkit pp.1068-1070] |

- Use hierarchical shares inside a zone, or share the whole zone, never both in one zone. [@tech-cloudkit p.1069]
- For a hierarchical share → make each child a child of its parent with `setParent`, every time you create one (each new item of a list), then share the root record. [@tech-cloudkit pp.1068-1069]
- If deleting a parent should delete its children → create the `CKReference` yourself with the `.deleteSelf` action. This helps even when nothing is shared. [@tech-cloudkit p.1069]
- For a zone share → create the `CKShare` from the zone and save it to the database. [@tech-cloudkit p.1069]
- Present `UICloudSharingController` with the share and its container for the sharing interface. [@tech-cloudkit p.1070]
- In SwiftUI, wrap the controller in a `UIViewControllerRepresentable`; SwiftUI has no view for it. [@tech-cloudkit p.1070]
- If participants should only read (a read-only shopping list) → set that in the share's permissions; every participant carries a permission level. [@tech-cloudkit p.1070]
- Accept a share in the scene delegate's `windowScene(_:userDidAcceptCloudKitShareWith:)`, with a `CKAcceptSharesOperation` on the metadata it passes in. A SwiftUI app reaches that callback through `UIApplicationDelegateAdaptor`, as far as the author can tell. [@tech-cloudkit pp.1071-1072]
- If you need your own sharing interface → look up the participant (by email, phone number or record ID), set its permission, add it to the `CKShare` and save the share to the private database. The recipient accepts through the share's `url`. [@tech-cloudkit pp.1073-1074]

## How it works

- Hierarchical sharing is as old as CloudKit sharing: `setParent` creates a `CKReference` between the records, and recipients of the root record get all its edits. Zone sharing is newer and shares many records at once. [@tech-cloudkit pp.1068-1069]
- Every share ends up in a `CKShare`. It knows the owner, whose private database holds the data, and the recipients, whose shared database shows it. Each person in it is a `CKShare.Participant` with a permission level. [@tech-cloudkit p.1070]
- `UICloudSharingController` is the turnkey interface: it makes the participant and permission associations that a custom interface does by hand. [@tech-cloudkit p.1070; @tech-cloudkit p.1074]

## Implementation

### Records and zones

For a hierarchical share, link each child record to the parent [@tech-cloudkit p.1068]. To cascade deletes, the book creates the reference with `CKReference(record: aRecord, action: .deleteSelf)` [@tech-cloudkit p.1069].

```swift
let parentRecord: CKRecord = getParent()
let childRecords: [CKRecord] = getChildren()

childRecords.forEach {
    $0.setParent(parentRecord)
}
```

A zone share is created from the zone and saved like a record [@tech-cloudkit p.1069]:

```swift
let shoppingListZone = CKRecordZone(zoneName: "ShoppingLists")
let listsShare = CKShare(recordZoneID: shoppingListZone)

let (saves, _) = try? await database.modifyRecords(saving: [listsShare])

for (recordID, result) in saves {
    // Handle saves
}
```

### SwiftUI

The book's wrapper comes from Apple's sample code [@tech-cloudkit pp.1070-1071]. Its coordinator, returned by `makeCoordinator()`, adopts `UICloudSharingControllerDelegate` and implements `cloudSharingController(_:failedToSaveShareWithError:)` and `itemTitle(for:)` [@tech-cloudkit p.1071]; [full listing](../raw/chapters/tech-cloudkit.md#p1070). The representable pattern itself is on [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md).

```swift
// Adapted from [@tech-cloudkit pp.1070-1071]
struct CloudSharingView: UIViewControllerRepresentable {
    // …
    let container: CKContainer
    let share: CKShare
    // …
    func makeUIViewController(context: Context) -> some UIViewController {
        let sharingController = UICloudSharingController(share: share, container: container)
        sharingController.availablePermissions = [.allowReadWrite, .allowPrivate]
        sharingController.delegate = context.coordinator
        sharingController.modalPresentationStyle = .formSheet
        return sharingController
    }
    // …
}
```

### UIKit

The scene delegate receives the accepted share [@tech-cloudkit p.1072]:

```swift
func windowScene(_ windowScene: UIWindowScene, userDidAcceptCloudKitShareWith cloudKitShareMetadata: CKShare.Metadata) {
    // Handle share using `CKAcceptSharesOperation` using
    // The passed in metadata
}
```

### Custom sharing interface

The owner looks up the participant by email address, with `CKContainer.default()` as `container`, and adds it to the share [@tech-cloudkit pp.1073-1074]:

```swift
// Adapted from [@tech-cloudkit pp.1073-1074]
// …
let participant = try await container.shareParticipant(forEmailAddress: receiverEmail)

func add(_ participant: CKShare.Participant,
         permission: CKSharingParticipantPermissionOption,
         toShoppingList share: CKShare) throws {
    participant.permission = permission
    share.addParticipant(participant)

    let privateDB = CKContainer.default().privateCloudDatabase
    try await privateDB.save(share)
}
```

The recipient accepts from the share's URL [@tech-cloudkit p.1074]:

```swift
func confirmShare(at shareURL: URL) async throws {
    let container = CKContainer.default()
    let metadata = try await container.shareMetadata(for: shareURL)
    try await container.accept(metadata)
}
```

## Pitfalls

- The zone share sample passes `shoppingListZone`, a `CKRecordZone`, to `CKShare(recordZoneID:)`, while the prose says the share is created from the zone's identifier. It also splits the result of a `try?` call into a tuple. Probably not compilable as printed. [@tech-cloudkit p.1069]
- The `add` function awaits the save but is declared only `throws`; `confirmShare` on the same page is declared `async throws`. Not compiled. [@tech-cloudkit p.1074]
- The author is not sure that `UIApplicationDelegateAdaptor` is the only way for a SwiftUI app to receive the acceptance callback ("as far as I can tell"). [@tech-cloudkit p.1071]
- **Not in the book:** the pages show no code that creates the `CKShare` for a root record in a hierarchical share, only `setParent` on the children and the zone share. [@tech-cloudkit pp.1068-1069]
- **Not in the book:** the acceptance callback's body is a comment that names `CKAcceptSharesOperation`; how to run the operation, and how the recipient then reads the shared database, is not printed. [@tech-cloudkit p.1072]
- **Not in the book:** with a custom interface, how the share's URL reaches the recipient is not shown. [@tech-cloudkit p.1074]

## Since the book

- **iOS 26:** A share can let uninvited people who have its URL ask to join: set `allowsAccessRequests` on the `CKShare` (off by default), and the requester's app sends `CKShareRequestAccessOperation(shareURLs:)`. The owner or an administrator sees `requesters`, can `denyRequesters(_:)` or `blockRequesters(_:)`, and then saves the share. ([Apple: allowsAccessRequests](https://developer.apple.com/documentation/cloudkit/ckshare/allowsaccessrequests), [Apple: requesters](https://developer.apple.com/documentation/cloudkit/ckshare/requesters), [Apple: CKShareRequestAccessOperation](https://developer.apple.com/documentation/cloudkit/cksharerequestaccessoperation), checked 2026-12-01)
- **Book gap:** Create a hierarchical share with `CKShare(rootRecord:)`; `CKShare(recordZoneID:)` takes the zone's `CKRecordZone.ID`. Save the share with `CKModifyRecordsOperation`, in the same save as any records not yet in iCloud. Accept with `CKAcceptSharesOperation`, then fetch. If the app is not running, the metadata arrives in `UIScene.ConnectionOptions.cloudKitShareMetadata` instead of the callback. Apple's route for SwiftUI is a scene delegate plus an app delegate that configures scenes to use it, installed with `UIApplicationDelegateAdaptor`. A custom interface sends the URL by email, message or chat. The Swift name of `CKReference` is `CKRecord.Reference(record:action:)`. ([Apple: Shared Records](https://developer.apple.com/documentation/cloudkit/shared-records), [Apple: windowScene(_:userDidAcceptCloudKitShareWith:)](https://developer.apple.com/documentation/uikit/uiwindowscenedelegate/windowscene(_:userdidacceptcloudkitsharewith:)), [Apple: Accepting Share Invitations in a SwiftUI App](https://developer.apple.com/documentation/coredata/accepting-share-invitations-in-a-swiftui-app), [Apple: CKRecord.Reference](https://developer.apple.com/documentation/cloudkit/ckrecord/reference), checked 2026-12-01)
- **Book gap:** Since iOS 16 a `Transferable` item can offer a `CKShareTransferRepresentation`, so the system share sheet starts or manages a CloudKit share without wrapping `UICloudSharingController`. Its exporter returns `prepareShare(container:allowedSharingOptions:preparationHandler:)` when no share exists yet (the handler creates and saves the `CKShare` and its records, then returns it) or `existing(_:container:allowedSharingOptions:)` for a saved share, whose settings the owner can change and a participant can view. ([Apple: CKShareTransferRepresentation](https://developer.apple.com/documentation/cloudkit/cksharetransferrepresentation), [Apple: prepareShare(container:allowedSharingOptions:preparationHandler:)](https://developer.apple.com/documentation/cloudkit/cksharetransferrepresentation/exportedshare/prepareshare(container:allowedsharingoptions:preparationhandler:)), [Apple: existing(_:container:allowedSharingOptions:)](https://developer.apple.com/documentation/cloudkit/cksharetransferrepresentation/exportedshare/existing(_:container:allowedsharingoptions:)), checked 2026-12-01)

## Related

- [CloudKit](cloudkit.md): containers, databases and the sync layer that sharing builds on; the playbook [Sync data with CloudKit](sync-data-with-cloudkit.md) puts the steps in order
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the representable and coordinator pattern behind `CloudSharingView`
- [Where launches and hand-ins arrive](scene-entry-points.md): the share-acceptance callback next to the app's other entry points
- [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md): private and shared databases, and custom zones
