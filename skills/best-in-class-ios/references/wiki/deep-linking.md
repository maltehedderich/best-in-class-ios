---
type: playbook
title: Choose and build a deep-link strategy
summary: "Use a custom scheme for deep links only and Universal Links when the link must also work on the web. Validate every URL before you navigate, and test with simctl."
aliases: [Universal Links versus URL scheme, open the app from a link, link into a screen]
domains: [technologies, ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-url-schemes pp.1406-1419, ux-website pp.1004-1006, journal-simctl p.1439]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Choose and build a deep-link strategy

When this playbook is done, a link opens the right screen of your app, whether it comes from another app, from text inside the app or from your website, and every incoming URL is checked before the app acts on it [@tech-url-schemes p.1414; @tech-url-schemes p.1419]. Use it before you add the first link into the app, or when you have to pick between a custom scheme and Universal Links.

## Before you start

- If the link only has to open a screen of your app, from your own app or from others → use a custom URL scheme, the book's tool for deep linking into or out of an app. Do steps 1, 2 and 5 to 11; skip 3 and 4. [@tech-url-schemes p.1414; @tech-url-schemes p.1417]
- If the link must do more (work on the web, show the website's content when the app is not installed, help SEO, open an App Clip) → use Universal Links: do steps 3 and 4 as well. Step 5 has a gap for them. [@tech-url-schemes pp.1417-1418]
- If you only open other apps → register nothing: build the URL they document and pass it to `UIApplication.shared.open(_:)`. Only steps 1 and 11 apply. [@tech-url-schemes pp.1407-1408]
- Which API receives the URL depends on the app's lifecycle: the app delegate, a UIKit scene delegate, or SwiftUI's URL open modifiers. Step 5 names each. [@tech-url-schemes p.1408]

## Steps

1. **Design the URLs.** Shape them like web links: the scheme, a path, parameters after `?` and further ones joined with `&`. [@tech-url-schemes p.1406] The book's links carry one named query item whose value names a screen or a model (`chapter`, `open`). [@tech-url-schemes p.1412; @tech-url-schemes p.1416] See [Custom URL schemes](custom-url-schemes.md).
2. **Register the scheme (custom scheme).** Add a URL Types entry in Xcode with the scheme, the role Editor, and an identifier that is a reverse DNS string with your company's domain and the app's name. [@tech-url-schemes pp.1407-1408; @tech-url-schemes p.1410] Several apps can register the same scheme; the outcome can be undefined and nothing ranks your app first. [@tech-url-schemes pp.1408-1409] See [Custom URL schemes](custom-url-schemes.md).
3. **Host the site association file (Universal Links).** Put a JSON file on your server whose `applinks` key holds `details`: one dictionary per app, with `appID` (team ID or app ID, a period, the bundle ID) and the `paths` the app handles. iOS reads `details` in order. [@ux-website pp.1004-1005] To share logins with the site, add `webcredentials`, as the book's second sample does. [@ux-website p.1006] **Not in the book:** where the file goes on the server, and how a path is excluded; the file's name appears only in the App Clips chapter. See [Universal Links and the site association file](universal-links.md). [@ux-website pp.1004-1005]
4. **Enable Associated Domains (Universal Links).** Turn it on under Signing & Capabilities; the signed entitlement tells iOS which sites the app wants to be associated with. [@ux-website pp.1005-1006] **Not in the book:** which domain entries the capability needs; see [Universal Links and the site association file](universal-links.md). [@ux-website pp.1005-1006]
5. **Receive the URL.** UIKit with scenes: implement `scene(_:openURLContexts:)`, which hands you `UIOpenURLContext` values with the URL and its options. [@tech-url-schemes p.1411; @tech-url-schemes p.1413] SwiftUI: the URL open modifiers; the book's app calls a `handle(_:)` function from the `openURL` modifier at the `App` level. [@tech-url-schemes p.1408; @tech-url-schemes p.1416] App delegate lifecycle: the app delegate's URL functions. [@tech-url-schemes p.1408] **Not in the book:** the names of those app delegate functions, and code that calls `handle(_:)` from the modifier; see [Handling incoming URLs](url-scheme-handling.md). [@tech-url-schemes p.1408; @tech-url-schemes p.1416] **Not in the book:** which callback receives a Universal Link; see [Universal Links and the site association file](universal-links.md). [@tech-url-schemes pp.1417-1418]
6. **Validate the URL in one handler before you act.** Treat every URL as untrusted, including undocumented ones: reject malformed URLs and validate each parameter. [@tech-url-schemes p.1414] UIKit: split it with `NSURLComponents`, match the query item's name, build the model from its value, and return `true` only when you handled it. [@tech-url-schemes p.1412] SwiftUI: split it with `URLComponents`, map the query items to a destination or `nil`, and log a URL you could not parse. [@tech-url-schemes pp.1416-1417] If the same callback also gets other payloads, such as AirDrop files, let the URL handler try first and fall through when it returns `false`. [@tech-url-schemes p.1413] See [Handling incoming URLs](url-scheme-handling.md); one router for every entry point is on [Route every entry point through one function](route-user-activities.md).
7. **Navigate to the destination.** UIKit: the book's handler checks that the view hierarchy is what it expects, then pushes the screen, and otherwise returns `false`. [@tech-url-schemes pp.1412-1413] SwiftUI: setting the parsed destination on an observable object presents the screen. [@tech-url-schemes pp.1416-1417] See [Handling incoming URLs](url-scheme-handling.md).
8. **Keep destructive actions out of URLs.** Assume anyone may call your scheme. No URL should delete an account or otherwise do damage or reach user data. [@tech-url-schemes p.1414] See [Custom URL schemes](custom-url-schemes.md).
9. **Link from Markdown text (SwiftUI).** Optional. A `Text` built from an `AttributedString` with the `markdown` initializer can carry inline links in your own scheme, which the handler from step 6 receives. [@tech-url-schemes pp.1415-1416] **Not in the book:** a sample of that `Text`; see [Handling incoming URLs](url-scheme-handling.md). [@tech-url-schemes p.1415]
10. **Document a public scheme.** If other apps should use it, describe it on the app's website or in the app. [@tech-url-schemes pp.1409-1410] See [Custom URL schemes](custom-url-schemes.md).
11. **Test the links.** `xcrun simctl openurl booted` followed by a URL opens it on the booted Simulator. The book shows a web URL (Safari) and another app's scheme, with and without parameters, and offers the command for testing URL schemes as a consumer and as a provider. [@journal-simctl p.1439] A breakpoint in the scene delegate shows the URL and the options iOS passes. [@tech-url-schemes p.1411] See [simctl](simctl.md) and [Handling incoming URLs](url-scheme-handling.md). Checking what your domain serves with `SWCutil` is on [Universal Links and the site association file](universal-links.md).

## Done when

- Each link you publish opens the intended screen when you send it with `simctl openurl`. [@journal-simctl p.1439]
- A malformed URL or an unknown parameter opens nothing, and the handler reports that it did not handle it. [@tech-url-schemes pp.1412-1414]
- No URL can delete data, do damage or reach user data. [@tech-url-schemes p.1414]
- With Universal Links, a link or QR code to your site opens the app. [@ux-website p.1005]
- The URL items of the [Privacy and security checklist](privacy-and-security-checklist.md) pass.

## Since the book

- **Apple docs:** Before you start: Apple calls custom URL schemes an acceptable form of deep linking but strongly recommends Universal Links; a reverse DNS identifier does not stop other apps from registering the same scheme. See [Custom URL schemes](custom-url-schemes.md). ([Apple: Defining a custom URL scheme for your app](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app), checked 2026-12-01)
- **iOS 13:** Step 3: Apple's documentation describes each `details` entry with `appIDs` (an array; `appID` still works) and a `components` array of URL patterns; it no longer documents `paths`. See [Universal Links and the site association file](universal-links.md). ([Apple: applinks.Details](https://developer.apple.com/documentation/bundleresources/applinks/details-swift.dictionary), [Apple: applinks.Details.Components](https://developer.apple.com/documentation/bundleresources/applinks/details-swift.dictionary/components-swift.dictionary), checked 2026-12-01)
- **iOS 14:** Steps 3 and 11: devices request the site association file from an Apple-managed CDN, not from your server. For a development server the internet cannot reach, append `?mode=developer` to the Associated Domains entry to bypass the CDN. See [Universal Links and the site association file](universal-links.md). ([Apple: Associated Domains Entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.associated-domains), checked 2026-12-01)
- **iOS 26:** Step 5: the app delegate's URL function, `application(_:open:options:)`, is deprecated; use the scene life cycle and `scene(_:openURLContexts:)`. Since iOS 27, apps built with the latest SDK must use the scene-based life cycle or they fail to launch. See [Handling incoming URLs](url-scheme-handling.md). ([Apple: application(_:open:options:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:open:options:)), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)

## Related

- [Custom URL schemes](custom-url-schemes.md): registering a scheme, opening other apps, and the security rules
- [Handling incoming URLs](url-scheme-handling.md): parsing and routing in the scene delegate and in SwiftUI
- [Universal Links and the site association file](universal-links.md): the JSON file, Associated Domains and their gaps
- [Route every entry point through one function](route-user-activities.md): URLs next to Handoff, Spotlight and quick actions
- [Where launches and hand-ins arrive](scene-entry-points.md): every callback that brings something into the app
- [App Clips](app-clips.md): the other thing Universal Links open
- [simctl](simctl.md): `openurl` and the other Simulator commands
- [Privacy and security checklist](privacy-and-security-checklist.md): the review that covers URL validation
