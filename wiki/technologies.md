---
type: hub
title: iOS technologies and frameworks
summary: "Map of the framework pages: sharing and extensions, CloudKit, deep links and system surfaces, widgets, notifications, windows, privacy, media and machine learning."
aliases: [Book Four, system frameworks, iOS Technologies and Frameworks, Apple frameworks]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-heart pp.1012-1018, tech-epilogue pp.1419-1420]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# iOS technologies and frameworks

Book Four covers the frameworks Apple announces at WWDC each year, plus lesser-known ones such as AirPrint. Each chapter introduces a framework, shows how it works at a high level, then gives tips [@tech-heart p.1017]. It assumes you already build iOS apps, with UIKit or with SwiftUI [@tech-heart p.1016]. Pages filed under design or user experience that teach a framework API (Dark Mode, size classes, `NSUserActivity`, `Transferable`) are listed here too. Frameworks the book leaves out are on [What the book covers and what it leaves out](book-scope.md).

## Start here

| If you need to… | Read |
|---|---|
| let people share, export, AirDrop or print content | [Let people share and export content](share-content.md) |
| sync data across a user's devices | [Sync data with CloudKit](sync-data-with-cloudkit.md) |
| review a CloudKit sync layer before release | [CloudKit sync checklist](cloudkit-sync-checklist.md) |
| open a screen of the app from a link | [Choose and build a deep-link strategy](deep-linking.md) |
| send URLs, Handoff, Spotlight taps and quick actions to the right screen | [Route every entry point through one function](route-user-activities.md) |
| put app content in Spotlight, Siri, widgets or quick actions | [Surface app content across the system](surface-app-content.md) |
| build a widget | [Add a widget](add-a-widget.md) |
| review a widget | [Widget checklist](widget-checklist.md) |
| review notifications before release | [Notification checklist](notification-checklist.md) |
| review permissions, stored secrets and URL handling | [Privacy and security checklist](privacy-and-security-checklist.md) |
| check both appearances of a screen | [Dark Mode checklist](dark-mode-checklist.md) |
| turn an iPhone app into a real iPad app | [Polish an app for iPad](polish-for-ipad.md) |

## Pages

### Sharing, export and extensions

- [Data import and export](data-import-and-export.md): people own their data; where export goes · [Transferable](transferable.md) · [Content types and custom UTTypes](uttype.md)
- [The share sheet](share-sheet.md): the system sheet behind the standard glyph, and the case against rebuilding it
- [AirDrop](airdrop.md): free for simple types, five steps for a custom model · [UIActivityItemSource](uiactivityitemsource.md)
- [AirPrint](airprint.md): printing items or a formatter, presented per device · [UIPrintInteractionController](uiprintinteractioncontroller.md)
- [Share and action extensions](share-and-action-extensions.md): one share extension per app, in a tight process · [Extension activation rules and input handling](nsextensioncontext.md) · [App Groups](app-groups.md)
- [Let people share and export content](share-content.md): the procedure

### Drag and drop

- [Drag and drop](drag-and-drop.md): move, copy and reorder with obvious drop targets · [UIDragInteraction and UIDropInteraction](uidraginteraction.md) · [Drag and drop in SwiftUI](drag-and-drop-swiftui.md) · [Drag and drop in table and collection views](table-view-drag-and-drop.md) · [NSItemProvider](nsitemprovider.md)
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): representables and coordinators where SwiftUI has no view

### CloudKit and sync

- [CloudKit](cloudkit.md): the default for syncing across a user's devices · [CloudKit databases, zones, records and change tokens](cloudkit-data-model.md) · [CloudKit subscriptions and silent pushes](cloudkit-subscriptions.md) · [iCloud account status and changes](cloudkit-account-status.md)
- [Sharing CloudKit data](cloudkit-sharing.md): record hierarchies or whole zones through a `CKShare`
- [Syncing with CKSyncEngine](cksyncengine-rules.md): the engine from iOS 17, and what you still do yourself · [CKSyncEngine](cksyncengine.md) · [A CKSyncEngine sync layer, end to end](cksyncengine-sync-layer.md)
- [Sync data with CloudKit](sync-data-with-cloudkit.md): the procedure · [CloudKit sync checklist](cloudkit-sync-checklist.md)

### Links and entry points

- [Custom URL schemes](custom-url-schemes.md): register, open other apps, treat incoming URLs as untrusted · [Handling incoming URLs](url-scheme-handling.md)
- [Universal Links and the site association file](universal-links.md): links that open your site or your app
- [Choose and build a deep-link strategy](deep-linking.md): the procedure
- [App Clips](app-clips.md): one task from a URL, then the full app · [Testing App Clips and their size](app-clip-testing-and-size.md)
- [Home Screen quick actions](quick-actions.md): up to four shortcuts on the app icon · [UIApplicationShortcutItem](uiapplicationshortcutitem.md)
- [Handoff](handoff.md): continue the main flow on another device · [NSUserActivity](nsuseractivity.md)
- [Where launches and hand-ins arrive](scene-entry-points.md): every callback that brings something in · [Route every entry point through one function](route-user-activities.md)

### Spotlight, Siri and App Shortcuts

- [Spotlight search](spotlight.md): index content and viewed activities, linked by identifier · [Core Spotlight indexing](cssearchableindex.md)
- [App Shortcuts](app-shortcuts.md): a few quick actions as App Intents · [AppIntent](appintent.md) · [AppShortcutsProvider](appshortcutsprovider.md)
- [Surface app content across the system](surface-app-content.md): the procedure

### Widgets

- [Widgets](widgets.md): glanceable content from a budgeted timeline · [TimelineProvider and the widget building blocks](timelineprovider.md) · [Interactive widgets](interactive-widgets.md) · [Smart Stack relevance](smart-stack-relevance.md)
- [Add a widget](add-a-widget.md): the procedure · [Widget checklist](widget-checklist.md)

### Notifications

- [Notifications](notifications.md): earn trust before the prompt, pick the interruption level honestly · [UNUserNotificationCenter and its delegate](unusernotificationcenter.md) · [Local notifications and triggers](local-notifications.md) · [Notification checklist](notification-checklist.md)

### Windows, iPad and device state

- [Multiple windows](multiple-windows.md): independent scenes with their own state · [Scenes in UIKit](multiple-windows-uikit.md) · [Scenes in SwiftUI](multiple-windows-swiftui.md)
- [Adapt with size classes, not device checks](size-classes.md): branch on the horizontal size class
- [Polish an app for iPad](polish-for-ipad.md): the procedure · [iPad readiness checklist](ipad-readiness-checklist.md)
- [Low Power Mode](low-power-mode.md): cut what the user will not miss · [ProcessInfo](processinfo.md)

### Privacy, security and the web

- [Privacy principles and permissions](privacy-principles.md): collect less, re-check permissions before use · [Keychain storage](keychain.md) · [Biometric authentication with LAContext](lacontext.md)
- [Text content types](text-content-types.md): autofill, one-time codes and the right keyboard
- [In-app browsing with Safari](safari-view-controller.md): the Safari view, presented modally · [SFSafariViewController](sfsafariviewcontroller.md)
- [Privacy and security checklist](privacy-and-security-checklist.md): the review

### Appearance

- [Dark Mode](dark-mode.md): design the dark appearance from the start · [Reading the interface style](interface-style.md) · [Dark Mode checklist](dark-mode-checklist.md)
- [Semantic colors](semantic-colors.md): colors named by role, with light, dark and high-contrast values
- [Materials and vibrancy](materials-and-vibrancy.md): blur for depth, vibrancy for legible text on it

### Photos, maps and Apple Pencil

- [Live Photos](live-photos.md): play them in a Live Photo view with the LIVE badge · [Loading and showing Live Photos](phlivephotoview.md)
- [Maps in SwiftUI](maps.md): map content, styles, controls and the logo you must keep · [Map search and marker selection](mklocalsearch.md) · [Look Around previews](lookaroundpreview.md)
- [PencilKit](pencilkit.md): the canvas and tool picker, and what you still handle · [PKCanvasView and PKToolPicker](pkcanvasview.md) · [Apple Pencil interactions](apple-pencil-interactions.md)

### Machine learning

- [Apple's machine learning frameworks](machine-learning-frameworks.md): Core ML, Create ML and the task frameworks, mostly on the device · [Vision requests and bounding boxes](vnimagerequesthandler.md) · [Language identification with Natural Language](nllanguagerecognizer.md) · [Speech recognition](sfspeechrecognizer.md) · [Sound classification](snclassifysoundrequest.md)
- [VisionKit](visionkit.md): ready-made scanning, Live Text and document capture · [DataScannerViewController](datascannerviewcontroller.md) · [Live Text with ImageAnalysisInteraction](imageanalysisinteraction.md) · [Document scanning and text recognition](vndocumentcameraviewcontroller.md)

## Principles

- Treat the frameworks as the heart of the platform: the book calls them the reason people come to iOS and stay, and says you should pay close attention to them. [@tech-heart pp.1014-1016]
- A new framework can change an app's fortunes: Widgetsmith, built on WidgetKit, reached number one in the download charts and passed 100 million downloads. Not every new framework takes hold, but most of what Apple introduces does. [@tech-heart pp.1015-1016]
- There are many frameworks and they change often, so keep up with each release. [@tech-heart p.1018; @tech-epilogue p.1420]
- Nobody knows them all; the book says not to agonize over feeling behind. [@tech-heart p.1018]
- Expect to relearn: SwiftUI is young next to UIKit, as UIKit is next to AppKit, and shifts like that send everyone back to learning from scratch. Curiosity is what keeps you going. [@tech-epilogue pp.1419-1420]

## Related

- [What the book covers and what it leaves out](book-scope.md): frameworks and topics outside the book
- [Accessibility](accessibility.md): assistive technologies and the APIs that serve them
- [Design](design.md): color, layout and the design side of Dark Mode and iPad
- [User experience](user-experience.md): flows, continuity and data I/O
- [iPad](ipad.md): every iPad page in one place
- [Developer tooling](developer-tooling.md): Xcode, the Simulator and command-line tools
