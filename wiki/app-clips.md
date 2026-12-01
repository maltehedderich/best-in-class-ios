---
type: topic
title: App Clips
summary: "An App Clip does one task from a URL and then points to the full app. Read the invocation URL from the user activity so one clip serves many contexts."
aliases: [App Clip Codes, App Clip experience, NFC tag, appStoreOverlay, SKOverlay, ASAuthorizationAppleIDProvider, invocation URL]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-app-clips pp.1018-1025, tech-app-clips pp.1030-1031]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# App Clips

An App Clip is a slice of your app that people download on the fly to do one task the app does well, without installing the app itself: the book's examples order food at Panera Bread and unlock a Spin scooter [@tech-app-clips p.1018]. A clip is transient by design. It should give a quick, focused experience that leaves people wanting the full app [@tech-app-clips p.1019]. Technically it is a mini app, and what it should show arrives in an `NSUserActivity`, typically as a URL [@tech-app-clips pp.1023-1024].

## Rules

- Limit the clip to one focused task, a "vertical slice" of something the app already does well. [@tech-app-clips p.1018; @tech-app-clips p.1031]
- Keep it light. The book counts a clip as a success when people want the full app afterwards; in most cases they should not want to keep reusing the clip. [@tech-app-clips p.1019; @tech-app-clips p.1031]
- If the clip shows different content per context (the book's example: one per book in the series) → build one clip target and pick the content from a parameter of the invocation URL in the user activity. Don't create a target per variant. [@tech-app-clips p.1024]
- If the clip needs no parameters → ship the code and interface for its task; there is no launch handling to add. [@tech-app-clips p.1025]
- Handle the launch in the lifecycle callback your app already uses (table below). [@tech-app-clips p.1025]
- Expect the clip to go away: people don't manage clips, and iOS eventually deletes one that has gone unused for some time, along with its keychain data and its shared container. [@tech-app-clips p.1023]
- If data or sign-in state should carry over to the full app → migrate it with care. Sign-in status can be persisted with `ASAuthorizationAppleIDProvider`. [@tech-app-clips p.1023; @tech-app-clips p.1031]
- Don't build the clip on Health or Fitness frameworks; they do not work in a clip, though nearly all other frameworks do. CloudKit's public container is read-only there. Sign in with Apple and Apple Pay are available. [@tech-app-clips p.1023]
- Once the user has done the main task (ordered a coffee), consider offering the full app with StoreKit: `appStoreOverlay` with an `SKOverlay.AppClipConfiguration`. [@tech-app-clips p.1030]
- Before launch, enter the clip's metadata in App Store Connect, optionally design an App Clip card, and update the `apple-app-site-association` file for Universal Link handling. [@tech-app-clips p.1025]
- App Clip Codes are the entry point Apple prefers. [@tech-app-clips pp.1020-1021]

## How it works

A clip has three parts [@tech-app-clips p.1022]:

| Part | What it is |
|---|---|
| Containing app | The full app. An app can exist without a clip, never the reverse; the app exposes parts of itself to the clip |
| App Clip experience | URLs registered in App Store Connect that a clip handles when they are opened. They used to open in a browser as a web page; now both work |
| App Clip extension | The target you supply with a "vertical slice" of the app's core experiences |

People reach a clip through these entry points:

| Entry point | How | Page |
|---|---|---|
| App Clip Codes | Scanned with the Camera app or the Code Scanner in Control Center. They print well on flyers and posters, color and shape can be customized, and the circular dashed pattern belongs to them alone | [@tech-app-clips pp.1020-1021] |
| NFC tags | A tag tied to the clip starts its download when someone taps it | [@tech-app-clips p.1021] |
| Safari | A Smart App Banner can open the clip instead of the app's download | [@tech-app-clips p.1021] |
| Messages | A clip can be sent and works much like a shared link | [@tech-app-clips p.1022] |
| QR codes | The old standard: unloved, but effective and well understood | [@tech-app-clips p.1022] |
| Maps | A clip tied to a location is offered when someone views that place | [@tech-app-clips p.1022] |
| Spotlight | Siri can suggest the clip for a related search | [@tech-app-clips p.1022] |

The launch arrives where any user activity arrives [@tech-app-clips p.1025]:

| App lifecycle | Callback |
|---|---|
| SwiftUI | `onContinueUserActivity(_:perform:)` |
| UIKit with scenes | `scene(_:willContinueUserActivityWithType:)` |
| `UIApplicationDelegate` | `application(_:continue:restorationHandler:)` |

Apart from that, a clip is your app: there are no special lifecycle notes, and few of the memory limits and other constraints you plan for in an extension [@tech-app-clips p.1023]. Most of the remaining work is administrative [@tech-app-clips p.1025].

## Implementation

The cited pages show no UIKit code for a clip; p.1025 only names the UIKit callbacks [@tech-app-clips p.1025].

### SwiftUI

One clip target serves every book in the series: the App takes the `webpageURL` of the browsing-web activity and maps its first query item onto a `Book` [@tech-app-clips p.1024]; [full listing](../raw/chapters/tech-app-clips.md#p1024).

```swift
// Adapted from [@tech-app-clips p.1024]
@StateObject private var bookWrapper: BookWrapper = .init()

var body: some Scene {
    WindowGroup {
        ContentView()
            .environmentObject(bookWrapper)
            .onContinueUserActivity(NSUserActivityTypeBrowsingWeb) { activity in
                guard let appClipURL = activity.webpageURL,
                      let components = URLComponents(string: appClipURL.absoluteString),
                      let queryItems = components.queryItems else { return }

                if let bookQueryItem = queryItems.first?.value,
                   let bookModel: Book = .init(rawValue: bookQueryItem.capitalized) {
                    self.bookWrapper.book = bookModel
                }
            }
    }
}
```

A coffee-ordering clip shows the full app's download banner once the user has bought a coffee [@tech-app-clips p.1030]:

```swift
struct ContentView : View {
    @StateObject private var purchaseData = PurchaseData()

    var body: some View {
        NavigationStack {
            CoffeeListView()
                .environmentObject(purchaseData)
        }
        .appStoreOverlay(isPresented:$purchaseData.hasBoughtCoffee) {
            SKOverlay
                .AppClipConfiguration(position: .bottom)
        }
    }
}
```

## Pitfalls

- **Not in the book:** p.1025 names `scene(_:willContinueUserActivityWithType:)` and `application(_:continue:restorationHandler:)`, but the cited pages print no UIKit code that reads the invocation URL in them. [@tech-app-clips p.1025]
- **Not in the book:** how to register the App Clip experience URLs, build the App Clip card or create App Clip Codes. p.1025 calls this administrative work and stops there. [@tech-app-clips pp.1020-1022; @tech-app-clips p.1025]
- **Not in the book:** p.1023 says data can move from the clip to the app and sign-in status can persist through `ASAuthorizationAppleIDProvider`, but prints no code for either. [@tech-app-clips p.1023]
- **Not in the book:** p.1023 gives Health and Fitness only as examples of frameworks that fail in a clip; the full list is not given. [@tech-app-clips p.1023]

## How to test

- Run the clip's target straight from Xcode. [@tech-app-clips p.1025]

Test URLs through `_XCAppClipURL`, Local Experiences on a device, the `SWCutil` check of the association file and the size report are on [Testing App Clips and their size](app-clip-testing-and-size.md).

## Since the book

- **iOS 26:** An App Clip can now also be a demo version of the app or game, not only an in-the-moment task. App Store Connect generates an App Clip demo link that allows a clip of up to 100 MB that physical invocations can still launch, and clips can download extra content with Background Assets. ([Apple: App Clips updates](https://developer.apple.com/documentation/updates/appclips), [Apple: App Clips (HIG)](https://developer.apple.com/design/human-interface-guidelines/app-clips), checked 2026-12-01)
- **iOS 16.4:** Apple requires a default App Clip experience in App Store Connect, with the card's header image, subtitle and call-to-action verb; keep the card title to 30 characters and the subtitle to 56. Its generated default App Clip link needs no changes to your server. Associate the website (the `apple-app-site-association` file) for advanced experiences, which Maps invocations and clips tied to a physical location need, for a Smart App Banner or card on your site, or to support iOS 16.3 and earlier. ([Apple: Configuring App Clip experiences](https://developer.apple.com/documentation/appclip/configuring-the-launch-experience-of-your-app-clip), [Apple: App Clips (HIG)](https://developer.apple.com/design/human-interface-guidelines/app-clips), checked 2026-12-01)
- **iOS 26:** `application(_:continue:restorationHandler:)` is deprecated; use the scene life cycle and `scene(_:continue:)`. Since iOS 27, apps built with the latest SDK must use the scene-based life cycle or they fail to launch. ([Apple: application(_:continue:restorationHandler:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:continue:restorationhandler:)), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **Book gap:** With scenes, Apple reads the invocation in `scene(_:willConnectTo:options:)` at first launch and in `scene(_:willContinueUserActivityWithType:)` when the suspended clip is launched again; check that the activity type is `NSUserActivityTypeBrowsingWeb`, then parse its `webpageURL`. The full app replaces the clip once installed and must handle every invocation URL. A clip reopened from a notification or the App Switcher gets no URL, so save and restore its state. Apple's article still uses `onContinueUserActivity(_:perform:)` for SwiftUI, while that modifier's reference says SwiftUI delivers Universal Links to `onOpenURL(perform:)`. ([Apple: Responding to invocations](https://developer.apple.com/documentation/appclip/responding-to-invocations), [Apple: onContinueUserActivity(_:perform:)](https://developer.apple.com/documentation/swiftui/view/oncontinueuseractivity(_:perform:)), checked 2026-12-01)
- **Book gap:** Apple lists the frameworks that give a clip no functionality at runtime: App Intents, Assets Library, Background Tasks, CallKit, Contacts, Core Motion, EventKit, File Provider, HealthKit, HomeKit, Media Player, Messages, Nearby Interaction, PhotoKit, SensorKit and Speech, among others. Clips can't run in the background or use Face ID. To carry data to the full app, use an App Group container or shared `UserDefaults`, the keychain (shared with the full app since iOS 15.4) or Sign in with Apple. ([Apple: Choosing the right functionality for your App Clip](https://developer.apple.com/documentation/appclip/choosing-the-right-functionality-for-your-app-clip), [Apple: Sharing data between your App Clip and your full app](https://developer.apple.com/documentation/appclip/sharing-data-between-your-app-clip-and-your-full-app), checked 2026-12-01)

## Related

- [Testing App Clips and their size](app-clip-testing-and-size.md): test URLs, Local Experiences, SWCutil, size reports and the APPCLIP compiler flag
- [Universal Links and the site association file](universal-links.md): the association file a clip's URLs rely on
- [NSUserActivity](nsuseractivity.md): the object that carries the invocation URL
- [Where launches and hand-ins arrive](scene-entry-points.md): the clip's launch callbacks next to every other entry point
- Playbooks that use this page: [Choose and build a deep-link strategy](deep-linking.md)
