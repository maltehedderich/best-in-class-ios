---
type: api
title: AXMFiHearingDevice
summary: Reports which ears receive streamed audio, which paired hearing devices belong to the app, and whether two-way streaming is supported.
aliases: [AXMFiHearingDevice, streamingEar, streamingEarDidChangeNotification, pairedDeviceIdentifiers, pairedUUIDsDidChangeNotification, supportsBidirectionalStreaming, hearingDevicePairedEarDidChangeNotification, hearing aids, MFi hearing devices]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-convenience pp.292-295, a11y-notifications p.267]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# AXMFiHearingDevice

A small, newer set of APIs for apps built around hearing devices: they report whether audio streams to the devices, which ears it reaches, and which paired devices belong to your app [@a11y-convenience pp.292-293]. The book calls this a very niche use case [@a11y-convenience p.292].

## When to use

- If your app talks to a hearing device (battery reports, health checks, remote fitting) → check the streaming state first, because users can turn streaming off and these features then fail. [@a11y-convenience pp.292-293]
- If you need to know which ears are streaming → call `streamingEar()` and observe its notification. [@a11y-convenience p.293]
- If you need the devices that match your app's entitlements → use `pairedDeviceIdentifiers()`. [@a11y-convenience p.294]
- If you only need to know whether a hearing device is connected to an ear → use the `UIAccessibility` notification on [Accessibility notifications](uiaccessibility-notifications.md). [@a11y-notifications p.267]

## Setup

The app needs the `hearing.aid.app` entitlement, or the paired-device functions will not work. [@a11y-convenience p.294]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `AXMFiHearingDevice.streamingEar()` | static function | Which ears stream: `.both`, `.left`, `.right`, and other values handled by `default` | [@a11y-convenience p.293] |
| `AXMFiHearingDevice.streamingEarDidChangeNotification` | notification name | Posted when `streamingEar()` changes | [@a11y-convenience p.293] |
| `AXMFiHearingDevice.pairedDeviceIdentifiers()` | static function | Unique identifiers of devices that match the app's entitlements | [@a11y-convenience p.294] |
| `AXMFiHearingDevice.pairedUUIDsDidChangeNotification` | notification name | Posted when device identifiers change, such as a new device connecting | [@a11y-convenience p.294] |
| `AXMFiHearingDevice.supportsBidirectionalStreaming()` | static function | Whether the iOS device supports bidirectional streaming | [@a11y-convenience pp.294-295] |
| `UIAccessibility.hearingDevicePairedEarDidChangeNotification` | notification name, consumed | A hearing device connected or disconnected | [@a11y-notifications p.267] |
| `UIAccessibility.hearingDevicePairedEar` | property | Which ear a device is in, or whether one is connected | [@a11y-notifications p.267] |

## Example

Which ears stream audio, as a label [@a11y-convenience p.293]; [full listing](../raw/chapters/a11y-convenience.md#p293).

```swift
let streamingEar: String = {
    switch AXMFiHearingDevice.streamingEar() {
    case .both:
        return "Both Ears"
    case .left:
        return "Exclusively Left"
    case .right:
        return "Exclusively Right"
    default: return ""
    }
}()
```

Find the paired devices that are connected, then connect them from your own manager [@a11y-convenience p.294]; [full listing](../raw/chapters/a11y-convenience.md#p294).

```swift
// Adapted from [@a11y-convenience p.294]
let deviceIDs = AXMFiHearingDevice.pairedDeviceIdentifiers()
let manager = CBCentralManager(delegate: nil, queue: .main)
let connectedDevices = manager.retrievePeripherals(withIdentifiers: deviceIDs).filter{
$0.state == .connected }
connectedDevices.forEach {
    manager.connect($0)
}
```

Listen for identifier changes with a publisher, and ask about two-way streaming [@a11y-convenience pp.294-295].

```swift
// Adapted from [@a11y-convenience pp.294-295]
let nc = NotificationCenter.default
let idChangedNote = AXMFiHearingDevice.pairedUUIDsDidChangeNotification
let idChangedPub = nc.publisher(for: idChangedNote)
let hasBidirectionalStreaming = AXMFiHearingDevice.supportsBidirectionalStreaming()
```

## Gotchas

- The accessibility engine posts `streamingEarDidChangeNotification` when `streamingEar()` changes; the sample's comment says to update the UI or call the function again [@a11y-convenience p.293]. For `pairedUUIDsDidChangeNotification`, the book only says it exists to tell you that device identifiers changed [@a11y-convenience p.294].
- The identifiers only cover devices that match your app's entitlements. [@a11y-convenience p.294]
- The `UIAccessibility` sample on p.267 compares `hearingDevicePairedEar` with `.both` and reads its publisher from `axPublisher.hearingDeviceConnectionStatusChanged`, a name the book does not declare there. [@a11y-notifications p.267]
- **Not in the book:** the values `streamingEar()` returns besides `.both`, `.left` and `.right`, the return type of `pairedDeviceIdentifiers()`, and the frameworks to import (the sample uses `CBCentralManager`). [@a11y-convenience pp.293-294]
- **Not in the book:** how to set up the `hearing.aid.app` entitlement. [@a11y-convenience p.294]

## Since the book

- **Book gap:** The API is part of the Accessibility framework, and Apple documents the same symbols the book shows. `streamingEar()` returns an `AXMFiHearingDevice.Ear` with the constants `both`, `left` and `right`. `pairedDeviceIdentifiers()` returns `[UUID]`, the Core Bluetooth identifiers of hearing-device peripherals whose manufacturer matches the app's `hearing.aid.app` entitlement; for bimodal hearing devices, the entitlement lists several manufacturers. ([Apple: AXMFiHearingDevice](https://developer.apple.com/documentation/accessibility/axmfihearingdevice), [Apple: AXMFiHearingDevice.Ear](https://developer.apple.com/documentation/accessibility/axmfihearingdevice/ear), [Apple: pairedDeviceIdentifiers()](https://developer.apple.com/documentation/accessibility/axmfihearingdevice/paireddeviceidentifiers()), checked 2026-12-01)

## Related

- [UIAccessibility notifications](uiaccessibility-notifications.md): the hearing device status notification and the others the engine posts
