---
type: topic
title: Custom URL schemes
summary: "Register a scheme to deep link into your app, open other apps through their documented schemes, and treat every incoming URL as untrusted."
aliases: [URL scheme, deep link, URL Schemes, URL Types, UIApplication, mailto, URL scheme security, open another app]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-url-schemes pp.1406-1411, tech-url-schemes pp.1414-1415]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Custom URL schemes

A custom URL scheme is an app-specific URL, such as `twitter://` or the demo's `bic://`, that deep links into an app, from your own app or from other apps [@tech-url-schemes p.1406; @tech-url-schemes p.1410]. An app that documents its scheme lets others open its content without an SDK or any third-party code, which is why the book thinks of a scheme as an extension point [@tech-url-schemes p.1406]. "Deep linking", "URL schemes" and "custom URL schemes" are often used for the same thing [@tech-url-schemes p.1407].

## Rules

- If you only open another app's URL → register nothing. Build the URL and pass it to `UIApplication.shared.open(_:)`; iOS routes it to the right app. [@tech-url-schemes p.1407; @tech-url-schemes p.1408]
- To open a screen of another app, look for the scheme it documents; that needs no SDK. [@tech-url-schemes p.1406; @tech-url-schemes p.1409]
- If your app should handle a scheme → register it in Xcode as a URL Types entry: identifier, scheme and role. [@tech-url-schemes p.1407; @tech-url-schemes p.1410]
- Make the identifier a reverse DNS string with your company's domain and the app's name. [@tech-url-schemes p.1408]
- Set the role to Editor for a scheme you create. Viewer is the role for consuming a scheme that exists already. [@tech-url-schemes p.1407]
- Shape scheme URLs like web links: a path after the scheme, parameters after `?`, further parameters joined with `&`. [@tech-url-schemes p.1406]
- If several apps register the same scheme → the result can be undefined, and there is no API to rank your app above the others. The book adds that hijacking is rare and generally not an issue. [@tech-url-schemes pp.1408-1409]
- If the scheme is meant for others → document it on the app's website, or inside the app. [@tech-url-schemes p.1410]
- Assume anyone can call your scheme, including URLs you never documented. Reject malformed URLs and validate every parameter. [@tech-url-schemes p.1414]
- Make the handling foolproof: no URL may do damage or reach user data. [@tech-url-schemes p.1414]
- Don't expose destructive actions, such as deleting an account, through a scheme. [@tech-url-schemes p.1414]
- Receive URLs through the API that matches the app's lifecycle: the app delegate's URL functions, the scene's URL functions in a UIKit app with scenes, or the URL open modifiers in SwiftUI. Parsing and routing are on [Handling incoming URLs](url-scheme-handling.md). [@tech-url-schemes p.1408]
- If Markdown text in a SwiftUI `Text` should link to screens of your app → give its inline links your custom scheme. [@tech-url-schemes p.1415]

## How it works

The book's sequence [@tech-url-schemes pp.1407-1408]:

1. The app registers the scheme in Xcode.
2. It declares a role: Editor if it created the scheme, Viewer if it consumes an existing one.
3. It gives an identifier, a reverse DNS string, much as you would register a custom uniform type identifier.
4. iOS then calls the URL opening and handling API that fits the app's lifecycle.

The identifier lets iOS tell apart apps that register the same scheme, yet such a clash can still end in undefined behavior. A very few apps try to hijack other apps' schemes this way; the book says that is generally not an issue [@tech-url-schemes pp.1408-1409]. Many apps publish their schemes; Ivory, for example, lists `ivory://acct/...` URLs on its support page [@tech-url-schemes p.1409].

The demo registers its scheme in the target's Info tab [@tech-url-schemes p.1410]:

| Field | Demo value |
|---|---|
| Identifier | `com.bestinclass.demoapp` |
| URL Schemes | `bic` |
| Role | Editor |

Apple documents schemes for its own apps; the book prints them in this form [@tech-url-schemes pp.1409-1410]:

| Task | URL as printed |
|---|---|
| Compose an email | `mailto:[email address]` |
| Email with subject and body | `mailto:[email address?&subject=[subject]&body=[body]` (see Pitfalls) |
| Call a number | `tel:[the phone number]` |
| Open Messages for a number | `sms:[the phone number]` |

Custom schemes against Universal Links: [Universal Links and the site association file](universal-links.md).

## Implementation

Opening a URL takes two lines, whichever app owns the scheme [@tech-url-schemes p.1407; @tech-url-schemes pp.1410-1411]:

```swift
let bicAnnounceTweet = URL(string: "twitter://status?id=1397894126432030722")!

UIApplication.shared.open(bicAnnounceTweet)
```

The cited pages show no UIKit view that opens a URL. The UIKit scene delegate that receives one is on [Handling incoming URLs](url-scheme-handling.md).

### SwiftUI

The demo's form builds a `bic://` URL for the chapter the picker selects and opens it [@tech-url-schemes pp.1410-1411]; [full listing](../raw/chapters/tech-url-schemes.md#p1410).

```swift
// Adapted from [@tech-url-schemes pp.1410-1411]
// …
@State private var chapter: BookChapter = .AXNotifications
// …
Section("Opening our own custom URL Scheme") {
    Button("Open Selected Chapter") {
        let chapterURL = URL(string: "bic://open?chapter=\(chapter.rawValue)")!
        UIApplication.shared.open(chapterURL)
    }
    Picker("Chapter to open:", selection: $chapter) {
        ForEach(BookChapter.allCases) { c in
            Text(c.rawValue)
        }
    }
    .pickerStyle(.navigationLink)
}
```

## Pitfalls

- The prose says to call `UIApplication`'s `openURL` function; every sample calls `UIApplication.shared.open(_:)`. [@tech-url-schemes p.1407; @tech-url-schemes pp.1410-1411]
- The printed `mailto:` template with subject and body has an unbalanced bracket and a stray `?&` after the address, and the book gives no corrected form. [@tech-url-schemes p.1410]
- The text suggests `com.bestinclassiosapp.codesamples` as the identifier; the screenshot registers `com.bestinclass.demoapp`. Both follow the reverse DNS pattern. [@tech-url-schemes p.1408; @tech-url-schemes p.1410]
- **Not in the book:** p.1407 only covers the case where the other app is installed. The cited pages do not say what `open(_:)` does when no installed app handles the scheme, or how to check first. [@tech-url-schemes p.1407]
- **Not in the book:** the app delegate's URL functions for apps on that lifecycle; see [Handling incoming URLs](url-scheme-handling.md#gotchas). [@tech-url-schemes p.1408]

## How to test

- Set a breakpoint in the scene delegate's URL handler and open a link. The debugger shows the `UIOpenURLContext` with the URL and its options, such as the app that sent it. [@tech-url-schemes p.1411]

To open a URL in the Simulator from Terminal, use `simctl openurl`, on [simctl](simctl.md).

## Since the book

- **Apple docs:** Apple calls custom schemes an acceptable form of deep linking but strongly recommends Universal Links. A reverse DNS identifier does not stop other apps from registering the same scheme; Universal Links are tied to your website. ([Apple: Defining a custom URL scheme for your app](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app), checked 2026-12-01)
- **iOS 27:** `canOpenURL(_:)` is deprecated: Apple says to attempt the open and handle the failure instead of checking first. When no installed app handles the scheme, `open(_:options:completionHandler:)` calls its completion handler with `false` (an async variant returns the `Bool`). Apps linked on iOS 27 may list at most 25 schemes under `LSApplicationQueriesSchemes`. ([Apple: canOpenURL(_:)](https://developer.apple.com/documentation/uikit/uiapplication/canopenurl(_:)), [Apple: open(_:options:completionHandler:)](https://developer.apple.com/documentation/uikit/uiapplication/open(_:options:completionhandler:)), checked 2026-12-01)
- **iOS 26:** The app delegate's URL function is `application(_:open:options:)`, and it is deprecated; use the scene life cycle and `scene(_:openURLContexts:)`. Since iOS 27, apps built with the latest SDK must use the scene-based life cycle or they fail to launch. ([Apple: application(_:open:options:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:open:options:)), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **Book gap:** In SwiftUI, open a URL with the `openURL` environment value, an `OpenURLAction`; call it with a completion handler to learn whether it was accepted. ([Apple: openURL](https://developer.apple.com/documentation/swiftui/environmentvalues/openurl), checked 2026-12-01)
- **Book gap:** Apple's archived URL Scheme Reference writes an email with fields as `mailto:foo@example.com?cc=bar@example.com&subject=…&body=…`, following RFC 2368. ([Apple: Mail Links](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/MailLinks/MailLinks.html), checked 2026-12-01)

## Related

- [Handling incoming URLs](url-scheme-handling.md): parsing the URL in the scene delegate or the SwiftUI handler, and Markdown links in `Text`
- [Universal Links and the site association file](universal-links.md): web links that open the app and still work without it
- [Choose and build a deep-link strategy](deep-linking.md): choosing between the two, one router behind both, testing
- [Privacy and security checklist](privacy-and-security-checklist.md): review items for incoming URLs
- [simctl](simctl.md): opening a URL in the Simulator
- [Content types and custom UTTypes](uttype.md): the registration the book compares a scheme's identifier with
- [Where launches and hand-ins arrive](scene-entry-points.md): each way into the app and the callback that receives it
- Playbooks that use this page: [Route every entry point through one function](route-user-activities.md)
