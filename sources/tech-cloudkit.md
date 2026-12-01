---
type: source
id: tech-cloudkit
title: "CloudKit"
book: tech
pages: [1055, 1078]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# CloudKit

Raw text: [raw/chapters/tech-cloudkit.md](../raw/chapters/tech-cloudkit.md) · Digest: [meta/digests/tech-cloudkit.json](../meta/digests/tech-cloudkit.json)

## Summary

CloudKit is Apple's framework for syncing and sharing app data across a user's Apple devices, and the chapter argues it is the default choice for iOS sync. It is a vocabulary-first chapter: it explains account status, containers, the public, private and shared databases, zones, records and record IDs, change tokens, operations and subscriptions, then how they fit into one sync flow. It also covers sharing with `CKShare` and `UICloudSharingController` (hierarchical versus zone-based), and a set of tips on schema deployment, quality of service, custom share UIs, account-change handling and which subscription to use. The chapter has little runnable setup code and points to Apple's sample projects and the open-source Spend Stack sync layer for full implementations; it assumes familiarity with async/await, notifications and background push handling.

## Three Key Takeaways

1. CloudKit is a built-in, low-friction way to sync data across a user's devices. [@tech-cloudkit p.1078]
2. The sharing APIs let the same data appear for several people. [@tech-cloudkit p.1078]
3. The server is always the source of truth, so reconcile sync conflicts as well as possible. [@tech-cloudkit p.1078]

## Section map

| Section | Page |
|---|---|
| [How We'll Tackle CloudKit](../raw/chapters/tech-cloudkit.md#p1057) | 1057 |
| [How it Works](../raw/chapters/tech-cloudkit.md#p1059) | 1059 |
| › [Putting It All Together](../raw/chapters/tech-cloudkit.md#p1066) | 1066 |
| › [Sharing Data](../raw/chapters/tech-cloudkit.md#p1068) | 1068 |
| [Tips](../raw/chapters/tech-cloudkit.md#p1072) | 1072 |
| › [Development versus Production](../raw/chapters/tech-cloudkit.md#p1072) | 1072 |
| › [Quality of Service](../raw/chapters/tech-cloudkit.md#p1073) | 1073 |
| › [Custom Sharing Experiences](../raw/chapters/tech-cloudkit.md#p1073) | 1073 |
| › [Listening to Account Changes](../raw/chapters/tech-cloudkit.md#p1074) | 1074 |
| › [iCloud Accounts that Aren't Setup](../raw/chapters/tech-cloudkit.md#p1075) | 1075 |
| › [Using iCloud's Unique Identifier](../raw/chapters/tech-cloudkit.md#p1075) | 1075 |
| › [CoreData and CloudKit](../raw/chapters/tech-cloudkit.md#p1076) | 1076 |
| › [Don't Skip on Local Exports](../raw/chapters/tech-cloudkit.md#p1076) | 1076 |
| › [Which Subscription to Use](../raw/chapters/tech-cloudkit.md#p1076) | 1076 |
| [Three Key Takeaways](../raw/chapters/tech-cloudkit.md#p1078) | 1078 |

## Notes

- The sync-layer flow chart (check sign-in, create zone, create subscription, push offline changes, fetch and delete, commit to cache; work from the local cache when signed out) appears only as an image, and the prose lists the steps more briefly. [@tech-cloudkit p.1067]
- The batch-modify sample passes records to `modifyRecordZones(saving:deleting:)`, while the prose says the new API is the record-modifying counterpart of the operation shown just above it. The prose intent wins. [@tech-cloudkit p.1064]
- The user-ID sample binds the result to `userRecord` but prints `userID.recordName`; `userID` is never declared. [@tech-cloudkit p.1075]
- The book writes `CKRecordID` for the record identifier type, as printed. [@tech-cloudkit p.1062]

## Derived pages

<!-- generated:derived -->
- [CloudKit](../wiki/cloudkit.md) (updated) · topic · pp.1055-1060, pp.1066-1068, pp.1072-1073, pp.1075-1078
- [Data import and export](../wiki/data-import-and-export.md) (updated) · topic · p.1076
- [Sharing CloudKit data](../wiki/cloudkit-sharing.md) (updated) · topic · pp.1068-1072, pp.1073-1074
- [CloudKit databases, zones, records and change tokens](../wiki/cloudkit-data-model.md) (updated) · api · pp.1060-1064
- [CloudKit subscriptions and silent pushes](../wiki/cloudkit-subscriptions.md) · api · pp.1064-1066, pp.1076-1078
- [iCloud account status and changes](../wiki/cloudkit-account-status.md) · api · p.1059, pp.1074-1075
- [Where launches and hand-ins arrive](../wiki/scene-entry-points.md) (updated) · api · pp.1071-1072
- [Wrapping UIKit controllers and views for SwiftUI](../wiki/uiviewcontrollerrepresentable.md) (updated) · api · pp.1070-1071
- [Sync data with CloudKit](../wiki/sync-data-with-cloudkit.md) (updated) · playbook · pp.1055-1078
- [CloudKit sync checklist](../wiki/cloudkit-sync-checklist.md) (updated) · checklist · pp.1059-1078
<!-- /generated:derived -->
