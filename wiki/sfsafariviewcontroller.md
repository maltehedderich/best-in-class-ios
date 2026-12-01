---
type: api
title: SFSafariViewController
summary: "Create it with a URL and an optional configuration, tint its bars, prewarm slow sites, and wrap it in a representable for SwiftUI."
aliases: [SFSafariViewController, SFSafariViewController.Configuration, preferredBarTintColor, prewarmConnections, SFSafariViewControllerDelegate, primaryAction, reader mode]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-safari pp.1276-1280, tech-safari pp.1282-1289]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# SFSafariViewController

`SFSafariViewController` is the Safari Services view controller: give it a valid URL and present it [@tech-safari p.1276]. SwiftUI has no browser view of its own, so SwiftUI code wraps it in a `UIViewControllerRepresentable` [@tech-safari p.1276; @tech-safari p.1278]. Why to use it and how to present it is on [In-app browsing with Safari](safari-view-controller.md).

## When to use

- If the app shows a web page the user came to read → create `SFSafariViewController(url:)`. Users get AutoFill, history and website data, and your app cannot see what they do in it. [@tech-safari p.1278]
- If the user should sign in with a service they already use → the book points to `ASWebAuthenticationSession`, which it says makes this easier; no sample is printed. [@tech-safari p.1278]
- If the page should open in reader mode or collapse the bars on scroll → pass a `SFSafariViewController.Configuration`. [@tech-safari p.1282]
- If you know a slow page is next → prewarm its connection. Only do this for something that takes more than a few seconds on a solid connection. [@tech-safari p.1285]
- If you need to know when the user is done or the first load finished → set a `SFSafariViewControllerDelegate`. [@tech-safari p.1286]
- If the user types the URL → make entry easy: URL content type and keyboard, a placeholder, no capitalization, and the return key loads the page. [@tech-safari pp.1287-1288]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `SFSafariViewController(url:)` | initializer | Creates the controller for a URL | [@tech-safari pp.1276-1277; @tech-safari p.1279] |
| `SFSafariViewController(url:configuration:)` | initializer | Creates it with a configuration | [@tech-safari p.1283] |
| `SFSafariViewController.Configuration` | class | Options for the presentation | [@tech-safari p.1282] |
| `entersReaderIfAvailable` | property of the configuration | Always enter reader mode when available | [@tech-safari p.1283] |
| `barCollapsingEnabled` | property of the configuration | Collapse the bars on scroll | [@tech-safari p.1283] |
| `preferredBarTintColor` | property | Bar tint; the system may override it | [@tech-safari pp.1282-1283] |
| `preferredControlTintColor` | property | Control tint; the system may override it | [@tech-safari pp.1282-1283] |
| `SFSafariViewController.prewarmConnections(to:)` | class method | Prewarms connections to `[URL]`; returns a token | [@tech-safari p.1285] |
| `SFSafariViewControllerDelegate` | protocol | Hooks for page loads, finishing and the share sheet | [@tech-safari p.1286] |
| `safariViewControllerDidFinish(_:)` | delegate method | The user is done | [@tech-safari p.1286] |
| `safariViewController(_:didCompleteInitialLoad:)` | delegate method | The first load finished, successfully or not | [@tech-safari p.1286] |
| `delegate` | property | Set to `self` in UIKit or to `context.coordinator` in SwiftUI | [@tech-safari p.1286] |
| `UIViewControllerRepresentable` | protocol | Wraps the controller for SwiftUI | [@tech-safari p.1279] |
| `makeCoordinator()` | method | Returns the `Coordinator` that receives delegate calls | [@tech-safari p.1287] |
| `.textContentType(.URL)`, `.keyboardType(.URL)`, `.textInputAutocapitalization(.never)`, `.autocorrectionDisabled()`, `.onSubmit` | SwiftUI modifiers | URL entry | [@tech-safari p.1289] |
| `textContentType`, `keyboardType`, `autocapitalizationType`, `placeholder`, `primaryAction` | UIKit properties | The same for `UITextField` | [@tech-safari p.1288] |

## Example

### SwiftUI

The smallest wrapper takes a URL and returns the controller [@tech-safari pp.1278-1279]; [full listing](../raw/chapters/tech-safari.md#p1278).

```swift
// Adapted from [@tech-safari pp.1278-1279]
import SwiftUI
import SafariServices

struct SafariBrowserView: UIViewControllerRepresentable {
    let url: URL
    func makeUIViewController(context: Context) -> SFSafariViewController {
        return SFSafariViewController(url: url)
    }
    func updateUIViewController(_ uiViewController: SFSafariViewController,
                                context: Context) {
    }
}
```

The configuration version takes options and tints, then applies them when it makes the controller; a small model builds the configuration with `entersReaderIfAvailable` and `barCollapsingEnabled` [@tech-safari p.1283]. The book keeps `init` and the stored properties (`options`, `barTint`, `controlTint`) in the struct and elides the rest [@tech-safari pp.1282-1283]; [full listing](../raw/chapters/tech-safari.md#p1282).

```swift
// Adapted from [@tech-safari p.1283]
func makeUIViewController(context: Context) -> SFSafariViewController {
    let safariVC =  SFSafariViewController(url: url, configuration: options)
    safariVC.delegate = context.coordinator
    safariVC.preferredBarTintColor = UIColor(barTint)
    safariVC.preferredControlTintColor = UIColor(controlTint)
    return safariVC
}
```

For delegate callbacks, add a coordinator to the wrapper [@tech-safari pp.1286-1287]; [full listing](../raw/chapters/tech-safari.md#p1286).

```swift
// Adapted from [@tech-safari pp.1286-1287]
// …
func makeCoordinator() -> Coordinator {
    Coordinator(parent: self)
}

class Coordinator: NSObject, SFSafariViewControllerDelegate {
    let parent: SafariBrowserView
    init(parent: SafariBrowserView) {
        self.parent = parent
    }
    func safariViewController(_ controller: SFSafariViewController,
                              didCompleteInitialLoad didLoadSuccessfully: Bool) {
        print(#function)
    }
}
```

### UIKit

Create the controller from the text field's `primaryAction`, so the return key loads the page, and present it modally [@tech-safari p.1288]; [full listing](../raw/chapters/tech-safari.md#p1288).

```swift
private lazy var urlTF: UITextField = .init(frame: .zero,
                                      primaryAction: .init(handler: { _ in
    guard let address = URL(string: self.urlTF.text ?? "") else {
        return
    }
    let webVC = SFSafariViewController(url: address)
    self.present(webVC, animated: true)
}))
```

Set `webVC.delegate = self` and adopt `SFSafariViewControllerDelegate` in an extension [@tech-safari p.1286]. Prewarm connections and keep the token; the framework prewarms only while you hold a strong reference [@tech-safari p.1285]:

```swift
let prewarmedURLs: [URL] = [.init(string: "https://www.bestinclassiosapp.com")!]
let token = SFSafariViewController
            .prewarmConnections(to: prewarmedURLs)

self.token = token
```

## Gotchas

- Presenting with `fullScreenCover(item:)` needs the book's `extension URL: Identifiable`, whose `id` returns a new `UUID` on every read, so the id is not stable. The code is on p.1279 ([full listing](../raw/chapters/tech-safari.md#p1279)); the cover itself is on [In-app browsing with Safari](safari-view-controller.md). [@tech-safari p.1279]
- Tint and bar colors are the classic APIs with a "preferred" prefix, so the system can override them. Pick legible colors. The effect is shown only in an image, with no color values in the text. [@tech-safari pp.1282-1285]
- The configuration listing assigns `context.coordinator` as the delegate, but the printed struct has no coordinator ("Rest of implementation"). The coordinator on pp.1286-1287 is in a listing without the configuration. [@tech-safari p.1283; @tech-safari pp.1286-1287]
- The printed `Coordinator` stores `parent` and implements one of the delegate methods; take only the methods you need. [@tech-safari p.1287]
- Prewarming can still hit an HTTP timeout. [@tech-safari p.1285]
- The UIKit sample constrains `urlTF.heightAnchor` to `urlTF.heightAnchor`, which looks like a constraint to itself. Not compiled here; shown for context only. [@tech-safari p.1277]
- **Not in the book:** the type of the prewarm token and the call that cancels it; p.1285 says only that you get a token to cancel with. [@tech-safari p.1285]
- **Not in the book:** how to add `UIActivity` items to the share sheet; p.1286 says the delegate can, with no sample. [@tech-safari p.1286]
- **Not in the book:** how `ASWebAuthenticationSession` is called. [@tech-safari p.1278]

## Since the book

- **iOS 26:** `preferredBarTintColor` and `preferredControlTintColor` are deprecated: tinting the bars and controls interferes with the background effects the system provides. Leave the Safari view's bars untinted. ([Apple: preferredBarTintColor](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller/preferredbartintcolor), [Apple: preferredControlTintColor](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller/preferredcontroltintcolor), checked 2026-12-01)
- **iOS 26:** SwiftUI can now open links in an in-app browser without a wrapper: `onOpenURL(prefersInApp:)` sets an open-URL action that prefers one, a custom `OpenURLAction` can return `systemAction(_:prefersInApp:)`, and the `openURL` action takes `callAsFunction(_:prefersInApp:)`. WebKit also adds a SwiftUI `WebView` for web content inside your own views. The book's line that SwiftUI has no browser view describes iOS 18. ([Apple: onOpenURL(prefersInApp:)](https://developer.apple.com/documentation/swiftui/view/onopenurl(prefersinapp:)), [Apple: callAsFunction(_:prefersInApp:)](https://developer.apple.com/documentation/swiftui/openurlaction/callasfunction(_:prefersinapp:)), [Apple: WebView](https://developer.apple.com/documentation/webkit/webview-swift.struct), checked 2026-12-01)
- **Book gap:** `prewarmConnections(to:)` returns an `SFSafariViewController.PrewarmingToken`, which has an `invalidate()` method. Share-sheet services come from the delegate's `safariViewController(_:activityItemsFor:title:)`, which returns `[UIActivity]`. `ASWebAuthenticationSession` (iOS 12) runs a web sign-in in a secure embedded browser and hands the callback URL with its token to your completion handler; it shares cookies with the user's browser session unless you set `prefersEphemeralWebBrowserSession`. ([Apple: prewarmConnections(to:)](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller/prewarmconnections(to:)), [Apple: PrewarmingToken](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller/prewarmingtoken), [Apple: safariViewController(_:activityItemsFor:title:)](https://developer.apple.com/documentation/safariservices/sfsafariviewcontrollerdelegate/safariviewcontroller(_:activityitemsfor:title:)), [Apple: ASWebAuthenticationSession](https://developer.apple.com/documentation/authenticationservices/aswebauthenticationsession), [Apple: prefersEphemeralWebBrowserSession](https://developer.apple.com/documentation/authenticationservices/aswebauthenticationsession/prefersephemeralwebbrowsersession), checked 2026-12-01)

## Related

- [In-app browsing with Safari](safari-view-controller.md): when to use it, modal presentation, and why not to build a browser
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the wrapper protocol
- [Text content types](text-content-types.md): `.URL` and the other content types for inputs
- [Tint and accent color](tint-and-accent-color.md): tinting in general
