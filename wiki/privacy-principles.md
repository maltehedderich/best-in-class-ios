---
type: topic
title: Privacy principles and permissions
summary: "Collect less, process on the device, tell users what you track and let them switch it off. Check a permission before every use, because it can be revoked at any time."
aliases: [privacy pillars, data minimization, permission state, tracking controls, App Tracking Transparency, third-party SDK audit, LocationButton, HealthKit authorization]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-security pp.1257-1265, tech-security pp.1273-1275]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Privacy principles and permissions

People expect security and privacy from every iOS app; Apple advertises both, and Tim Cook calls them a fundamental human right [@tech-security p.1257; @tech-security p.1275]. No single framework covers them: they are a way of thinking about the code you write, plus the right APIs [@tech-security p.1261]. Apple's stance is that people should know what data an app uses and control how much of it they share [@tech-security p.1259].

## Rules

- Treat all user data as data to protect, not just some of it. [@tech-security p.1275]
- Ask only for what you need, and take it only once you have permission. [@tech-security p.1261]
- Process data on the device rather than sending it to a server whenever you can. [@tech-security pp.1260-1261]
- Check the authorization state every time before you use a protected API, even if the user granted access before: any permission can be turned off in Settings at any time. [@tech-security p.1260; @tech-security p.1262]
- Check the permission during launch, but don't prompt right away: ask where it makes the most sense, and say why. The author finds it helps to put the authorization check in its own function, since you use it often. [@tech-security pp.1262-1263]
- Give each prompt its context; the book says contextualized prompts always work better. Its examples, for a caffeine app: one says access was lost, and a first request names the data and says it stays on the device. [@tech-security p.1263]
- Check the authorization status again on every read and write; HealthKit can check each data type on its own. [@tech-security pp.1263-1264]
- If the app tracks anything → ask the user, say clearly what you collect, link a privacy policy people can read, and make opting out easy. [@tech-security p.1262]
- Explain exactly what you track, beyond the App Store privacy details, and offer a tracking screen in settings: a toggle per field and a button that turns all tracking off. [@tech-security pp.1264-1265]
- Set the text content type on every text input that has one, so iOS privacy features such as Hide My Email and Password AutoFill work. The details are on [Text content types](text-content-types.md). [@tech-security p.1265]
- If you need the user's location only for a moment → consider the location button, `LocationButton` in SwiftUI or `CLLocationButton` in UIKit. [@tech-security p.1259]
- Audit every third-party SDK before you add it, analytics above all. Question each data point: a generated identifier may do where you thought you needed an email address. [@tech-security pp.1273-1274]
- Give users control over all of their data in the app, including a way to export it. [@tech-security p.1275]

Storing secrets is on [Keychain storage](keychain.md). Local Authentication lets an app use on-device checks such as Touch ID and Face ID [@tech-security p.1259]; see [Biometric authentication with LAContext](lacontext.md).

## How it works

Apple's four privacy pillars [@tech-security p.1261]:

| Pillar | What it asks of the app |
|---|---|
| Data minimization | Ask for and take only what you need, after permission |
| On-device processing | Keep on the device what you can compute there |
| Transparency and control | Make what you track obvious, and let people change all of it |
| Security protections | Use the right APIs and practices to avoid leaks and careless mistakes |

What needs the user's permission before you access it [@tech-security p.1260]:

| Category | Examples |
|---|---|
| Personal data | Location, health and financial data, contacts, other identifying information |
| User-generated content | Email, messages, calendar, gameplay, Apple Music activity, HomeKit data, audio, video, photos |
| Protected resources | Bluetooth peripherals, home automation, Wi-Fi, local network |
| Device capabilities | Camera, microphone |
| visionOS | A Full Space, ARKit data such as hand tracking and world tracking |
| Advertising | The device's advertising identifier |

- Since iOS 14.5, an app that asks for the device identifier for tracking triggers a system alert (App Tracking Transparency) where the user can decline. [@tech-security pp.1257-1258]
- The App Store shows each app's privacy details (the "nutrition labels") before download: data used to track you, data linked to you, data not linked to you. [@tech-security pp.1258-1259]

## Implementation

The book's HealthKit sample shows the pattern every permission follows: a request helper, then a status check before each read [@tech-security pp.1262-1264]. The request helper [@tech-security pp.1262-1263]:

```swift
// Adapted from [@tech-security pp.1262-1263]
func requestHealthPermissions () async -> Bool {
    guard !isMocked else { return false }
    let write: Set<HKSampleType> = [
        HKQuantityType(.dietaryCaffeine)
    ]
    let read: Set<HKObjectType> = [
        .quantityType(forIdentifier: .dietaryCaffeine)!
    ]
    let res: ()? = try? await health.requestAuthorization(toShare: write, read: read)
    guard res != nil else {
        return false
    }
    return true
}
```

Each read checks the status of its data type first [@tech-security pp.1263-1264] ([full listing](../raw/chapters/tech-security.md#p1263)):

```swift
// Adapted from [@tech-security pp.1263-1264]
func getTodaysCaffeine() async throws -> Double {
    guard !isMocked, health.authorizationStatus(for: HKQuantityType(.dietaryCaffeine)) == .sharingAuthorized else { return 0.0 }
    // …
}
```

## Pitfalls

- Access granted once can be gone on the next launch: a user may allow the photo library, then turn it off in Settings under Privacy and Security before returning. [@tech-security p.1260]
- Privacy and analytics pull in opposite directions: one asks you to stop hoarding data, the other to collect as much as possible. [@tech-security pp.1273-1274]
- **Not in the book:** the HealthKit sample uses `isMocked`, `health` and `sumQuery()` without printing them. [@tech-security pp.1262-1264]
- **Not in the book:** the pages show the tracking alert but no code that requests tracking authorization. [@tech-security pp.1257-1258]
- **Not in the book:** `LocationButton` and `CLLocationButton` are named, but no sample is printed. [@tech-security p.1259]
- **Not in the book:** the takeaways ask for a data export, but no tip says how to build one. [@tech-security p.1275]
- **Not in the book:** the pages do not say which Info.plist usage descriptions the permission prompts need. [@tech-security pp.1260-1264]

## How to test

- Revoke a permission in Settings under Privacy and Security, then return to the app: it should notice the lost access and say so in context, not fail silently. [@tech-security p.1260; @tech-security p.1263]

## Since the book

- **Book gap:** Every protected resource needs a purpose string (the matching `Info.plist` usage description key, entered in the Signing and Capabilities editor). Without it, access fails and may crash the app, and App Review rejects code, including third-party SDK code, that references the resource without one. Tracking authorization is requested with `ATTrackingManager.requestTrackingAuthorization(completionHandler:)` and needs `NSUserTrackingUsageDescription`. ([Apple: Requesting access to protected resources](https://developer.apple.com/documentation/uikit/requesting-access-to-protected-resources), [Apple: requestTrackingAuthorization(completionHandler:)](https://developer.apple.com/documentation/apptrackingtransparency/attrackingmanager/requesttrackingauthorization(completionhandler:)), [Apple: NSUserTrackingUsageDescription](https://developer.apple.com/documentation/bundleresources/information-property-list/nsusertrackingusagedescription), checked 2026-12-01)
- **Book gap:** `LocationButton` (SwiftUI) and `CLLocationButton` (UIKit) are in the Core Location UI framework and grant one-time location authorization. ([Apple: LocationButton](https://developer.apple.com/documentation/corelocationui/locationbutton), [Apple: CLLocationButton](https://developer.apple.com/documentation/corelocationui/cllocationbutton), checked 2026-12-01)
- **Book gap:** For the SDK audit, apps and third-party SDKs carry a privacy manifest, `PrivacyInfo.xcprivacy`, that records the data they collect and the required-reason APIs they use; the App Store privacy details must also cover the data your third-party partners collect. ([Apple: Privacy manifest files](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files), [Apple: App privacy details on the App Store](https://developer.apple.com/app-store/app-privacy-details/), checked 2026-12-01)

## Related

- [Keychain storage](keychain.md): storing passwords, keys and other secrets
- [Biometric authentication with LAContext](lacontext.md): gating sensitive screens behind Face ID, Touch ID or the passcode
- [Text content types](text-content-types.md): content types that turn on AutoFill and Hide My Email
- [Privacy and security checklist](privacy-and-security-checklist.md): what to verify before you ship
- [Notifications](notifications.md): another permission to ask for in context, with the benefit first
- [In-app browsing with Safari](safari-view-controller.md): why tracking is no reason to build a custom browser or hide the Safari view
- [What the book covers and what it leaves out](book-scope.md): what the book covers and the frameworks it leaves out
- [Apple's machine learning frameworks](machine-learning-frameworks.md): which machine learning framework does what
- [Speech recognition](sfspeechrecognizer.md): transcribing speech with the Speech framework
- Checklists that use this page: [Notification checklist](notification-checklist.md)
