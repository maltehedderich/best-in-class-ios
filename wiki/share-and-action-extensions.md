---
type: topic
title: Share and action extensions
summary: "A share extension sends data to your app or service, an action extension transforms it and can hand it back. Both run in a tight, separate process, and an app gets one share extension."
aliases: [share extension, action extension, ShareViewController, ActionViewController, SLComposeServiceViewController, NSExtensionPrincipalClass, UIHostingController, extension memory limit, SwiftUI in extensions]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-extensions pp.1308-1312, tech-extensions pp.1316-1320, tech-extensions pp.1321-1325]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Share and action extensions

Share and action extensions are extra targets in your project that put your app into the system share sheet, so people can use it on data from other apps [@tech-extensions pp.1308-1309]. They have existed since iOS 8 and run in their own process, separate from the app [@tech-extensions p.1308; @tech-extensions p.1311]. People may not know the terms, but they know the share sheet and what it can do [@tech-extensions p.1309].

## Rules

- If data from elsewhere should reach your app or a service → build a share extension. [@tech-extensions p.1311]
- If the extension should change the data it gets and hand it back → build an action extension. [@tech-extensions p.1311]
- Stretching the definitions is fine: most apps ship only a share extension that behaves more like an action extension. [@tech-extensions p.1310]
- Spend your one share extension on a critical workflow. Apple allows one per app target; action extensions have no such limit. [@tech-extensions pp.1321-1322]
- If the share extension needs more over the years → add an optional step to its flow rather than change what it does. People build muscle memory with these flows. [@tech-extensions p.1322]
- Do what the extension needs and little more: the process is constrained, and long-running tasks don't suit either type. [@tech-extensions pp.1311-1312]
- Don't use APIs marked `NS_EXTENSION_UNAVAILABLE`. The book names `UIApplication.sharedApplication`, the microphone, and HealthKit and EventKit UI. [@tech-extensions p.1312]
- Keep memory low: downsample or shrink large assets from the extension context before you use them. [@tech-extensions pp.1322-1323]
- If the default compose UI (`SLComposeServiceViewController`) is too rigid → make `ShareViewController` inherit from `UIViewController` instead. [@tech-extensions p.1317]
- To build the UI without a storyboard → remove `NSExtensionMainStoryboard` and add `NSExtensionPrincipalClass` with the view controller's class name, prefixed with `$(PRODUCT_MODULE_NAME).` in Swift. [@tech-extensions p.1318]
- For a SwiftUI UI → host it in a `UIHostingController`, either as a child of the extension's view controller or presented from `viewDidLoad`. [@tech-extensions pp.1319-1320]
- If the SwiftUI view must end the extension → pass it the extension context, or signal through Combine or a similar mechanism. [@tech-extensions p.1320]
- If you process the items before showing the view → show an activity indicator while that takes time. [@tech-extensions p.1320]
- Enable App Groups on the extension targets to share user defaults with the app. [@tech-extensions p.1320]
- Consider telling people the extension exists, with TipKit or another modal view; a short set of setup steps is not a bad idea either. [@tech-extensions pp.1323-1324]

## How it works

An extension is launched by the person from the share sheet, works on some data, and closes so they return to what they were doing [@tech-extensions pp.1311-1312]. The two types differ in little beyond their purpose:

| What | Share extension | Action extension | Page |
|---|---|---|---|
| Purpose | Send data to your app, a service or a feed | Change the data it gets, and return it | [@tech-extensions pp.1309-1311] |
| In the share sheet | Higher up, with the app's icon | Lower down, with a grayscale icon you provide | [@tech-extensions pp.1310-1311] |
| Template view controller | `ShareViewController`, a `SLComposeServiceViewController` subclass | `ActionViewController` | [@tech-extensions p.1317] |
| Items returned on completion | An empty array | The items it worked on, new or as received | [@tech-extensions p.1317] |
| How many per app | One per app target | No limit | [@tech-extensions pp.1321-1322] |
| How people turn it on | Share sheet, then Edit | End of the actions list, then "Edit Actions…" | [@tech-extensions p.1310; @tech-extensions p.1324] |

The book's how-to copy for a share extension: tap the share icon, scroll to "Edit", choose the app [@tech-extensions p.1324]. Declaring the accepted data, reading the input items and completing or cancelling the request are on [Extension activation rules and input handling](nsextensioncontext.md).

## Implementation

Only the SwiftUI hosting code lives here. The UIKit code that reads the input and completes or cancels the request is on [Extension activation rules and input handling](nsextensioncontext.md).

### SwiftUI

The book's share extension loads an image, then embeds a SwiftUI view as a child controller [@tech-extensions pp.1319-1320] ([full listing](../raw/chapters/tech-extensions.md#p1319)):

```swift
// Adapted from [@tech-extensions pp.1319-1320]
let hostingController  = UIHostingController(rootView: ImageSizeView(image: fullImage))
self.addChild(hostingController)
self.view.addSubview(hostingController.view)
hostingController.didMove(toParent: self)

hostingController.view.translatesAutoresizingMaskIntoConstraints = false
hostingController.view.backgroundColor = UIColor.clear

NSLayoutConstraint.activate([
    hostingController.view.heightAnchor.constraint(equalTo: self.view.heightAnchor),
    // … width, centerX and centerY pinned to self.view the same way
])
```

## Pitfalls

- An action extension returns its items, says p.1317, but the book's `BICActionExtension` demo completes with `completeRequest(returningItems: [])`, the share extension's empty array. [@tech-extensions pp.1316-1317]
- The sample for presenting the hosting controller assigns `.currentContext` to `hostingController` itself, not to a property of it, so it is incomplete as printed. Not compiled. [@tech-extensions p.1320]
- A large photo can crash an image extension: the book's 20 MB photo did. The limit is undocumented; the book has seen 10 to 15 MB reported, with crashes anywhere around that. Downsampling: [Image decoding and downsampling](image-downsampling.md). [@tech-extensions pp.1322-1323]
- **Not in the book:** how the SwiftUI view gets the extension context, or the Combine signal that ends the extension. Both are named without a sample. [@tech-extensions p.1320]
- **Not in the book:** downsampling code for an extension. The book's own optimization is commented out for the demo and not printed. [@tech-extensions pp.1322-1323]

## How to test

- Share the largest photo in the library to your extension; if it crashes right away, its memory use is too high. [@tech-extensions pp.1322-1323]

## Since the book

- **HIG:** For a share extension, the HIG prefers the system-provided composition view, because people already know it; the rule above replaces `SLComposeServiceViewController` when it is too rigid. The class is not deprecated. ([Apple: Activity views](https://developer.apple.com/design/human-interface-guidelines/activity-views), [Apple: SLComposeServiceViewController](https://developer.apple.com/documentation/social/slcomposeserviceviewcontroller), checked 2026-12-01)
- **HIG:** The system already shows an extension in a modal view; the HIG says to avoid placing another modal view above it, an alert aside. That weighs against the route that presents the SwiftUI hosting controller from `viewDidLoad`. ([Apple: Activity views](https://developer.apple.com/design/human-interface-guidelines/activity-views), checked 2026-12-01)

## Related

- [Extension activation rules and input handling](nsextensioncontext.md): the activation rule, reading input items, completing and cancelling
- [App Groups](app-groups.md): sharing user defaults and files between the app and its extensions
- [The share sheet](share-sheet.md): the system sheet the extensions appear in
- [Image decoding and downsampling](image-downsampling.md): keeping large images within the memory limit
- [Let people share and export content](share-content.md): when an extension is the right sharing route
