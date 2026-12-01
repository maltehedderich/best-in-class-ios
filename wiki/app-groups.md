---
type: api
title: App Groups
summary: "Enable the same app group on the app and its extensions or widgets so they can share user defaults and other stores."
aliases: [App Groups, shared UserDefaults, app group container, shared defaults]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-extensions pp.1320-1321, tech-widgetkit pp.1393-1396]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# App Groups

A capability that gives an app and its other targets access to shared group containers, such as shared user defaults [@tech-extensions pp.1320-1321]. It applies to share and action extensions and to every other target you add, including widget extensions [@tech-extensions p.1321]. Building the extensions themselves is on [Share and action extensions](share-and-action-extensions.md).

## When to use

- If an extension or widget needs data the main app owns → enable App Groups on both targets and read shared user defaults. [@tech-extensions p.1320; @tech-widgetkit p.1393]
- Expect an extension to need the app's data. Extensions seldom work apart from the main app, and the book calls having its data at hand in your targets, cached identifiers or not, usually a requirement. [@tech-extensions p.1321]
- If the extension needs the app's model layer → the author pairs App Groups with separate Swift packages or frameworks, so the targets can pull in the models and share data as needed. [@tech-extensions p.1321]
- If a widget button changes state the app also shows → the book's interactive widget sample keeps that count in shared defaults; see [Interactive widgets](interactive-widgets.md). [@tech-widgetkit p.1393]

## Setup

- In the project's Signing & Capabilities tab, select the extension target, add the App Groups capability and enable it. Do the same on the main app target. [@tech-extensions p.1321; @tech-widgetkit p.1393]
- The sample project does not ship with App Groups enabled, because it needs team identifiers; to run the widget sample, enable it on the app and the widget extension first. [@tech-widgetkit p.1393]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| App Groups | capability | Allows access to group containers shared among related apps, and some interprocess communication | [@tech-extensions p.1321] |
| `UserDefaults(suiteName:)` | initializer | Opens the shared defaults for the group's name | [@tech-widgetkit p.1394] |
| `integer(forKey:)` | method | Reads a stored number | [@tech-widgetkit p.1394] |
| `set(_:forKey:)` | method | Writes a value | [@tech-widgetkit p.1394] |

## Example

The widget sample keeps a count in the shared defaults, so the app and the widget read the same number [@tech-widgetkit p.1394] ([full listing](../raw/chapters/tech-widgetkit.md#p1394)). The sample is not tied to one UI framework:

```swift
// Adapted from [@tech-widgetkit p.1394]
private static let sharedDefaults: UserDefaults = UserDefaults(suiteName: "CHANGE_TO_YOUR_APP_GROUP_NAME")!
// …
var count = sharedDefaults.integer(forKey: "count")
// …
sharedDefaults.set(count, forKey: "count")
```

## Gotchas

- The sample passes a placeholder as the group name and force-unwraps the defaults. Replace the name with your group's. [@tech-widgetkit p.1394]
- The book enables the capability on both the app and the extension target "so you'll have access" to the shared defaults. [@tech-widgetkit p.1393]
- **Not in the book:** how to create or name the group identifier, and how to reach the group's file container. The book names "other stores" and group containers but prints no sample. [@tech-extensions p.1321]
- The widget sample sets the `.never` reload policy: the book says the timeline reloads from within the app or when the button is tapped, and prints no reload call for this sample. The app reads the count when the scene phase changes. [@tech-widgetkit pp.1394-1396] Reloading widgets from the app with `WidgetCenter` is on [TimelineProvider and the widget building blocks](timelineprovider.md).

## Since the book

- **Book gap:** On iOS a group identifier has the form `group.<group name>`; Apple makes the name unique when you register the group on the developer website. Enable the App Groups capability in Xcode and add the groups the target belongs to. ([Apple: App Groups Entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.security.application-groups), checked 2026-12-01)
- **Book gap:** For shared files, `FileManager`'s `containerURL(forSecurityApplicationGroupIdentifier:)` returns the group's shared directory; on iOS it returns nil for an invalid identifier. `UserDefaults(suiteName:)` is Apple's route for settings shared between an app and its extension. ([Apple: containerURL(forSecurityApplicationGroupIdentifier:)](https://developer.apple.com/documentation/foundation/filemanager/containerurl(forsecurityapplicationgroupidentifier:)), [Apple: init(suiteName:)](https://developer.apple.com/documentation/foundation/userdefaults/init(suitename:)), checked 2026-12-01)

## Related

- [Share and action extensions](share-and-action-extensions.md): the extensions that rely on shared defaults
- [Interactive widgets](interactive-widgets.md): the full counter sample that reads and writes the shared count
- [TimelineProvider and the widget building blocks](timelineprovider.md): the widget side that vends the count
- [Widgets](widgets.md): timelines, the refresh budget and a first widget
- Playbooks and checklists that use this page: [Widget checklist](widget-checklist.md), [Add a widget](add-a-widget.md)
