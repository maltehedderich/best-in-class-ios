---
type: topic
title: In-app browsing with Safari
summary: "Show web pages in the Safari view controller, presented modally and never pushed. Do not build a look-alike browser and do not cover the Safari view."
aliases: [in-app browser, SafariServices, WKWebView, custom browser, fullScreenCover, double navigation bar]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-safari pp.1275-1276, tech-safari pp.1280-1282, tech-safari pp.1289-1291]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# In-app browsing with Safari

Before iOS 9, apps that showed web pages built their own browsers on WebKit, from bare web views to full browsers that looked nothing like Safari, and users were confused by the many variations [@tech-safari pp.1275-1276]. The Safari Services framework fixed that with `SFSafariViewController`, a Safari browser view an app presents; its main gains are familiarity and trust [@tech-safari p.1276]. SwiftUI has no browser view of its own, so SwiftUI apps wrap the controller [@tech-safari p.1276].

## Rules

- To show web pages inside the app → use `SFSafariViewController`. [@tech-safari p.1276; @tech-safari p.1291]
- Present it modally: a sheet or full-screen cover in SwiftUI, a form sheet or another modal presentation in UIKit. [@tech-safari p.1282]
- Never push it onto a navigation stack, and never show it through a `NavigationLink`. It comes inside its own navigation controller, so pushing it gives a double navigation bar. [@tech-safari pp.1280-1281; @tech-safari p.1291]
- Don't build your own browser. Apart from tracking, the book finds few reasons to, and Apple's Human Interface Guidelines call copying Safari unnecessary and discouraged. [@tech-safari pp.1289-1291]
- If a one-off interaction needs full access to a web page → use WebKit's `WKWebView`. [@tech-safari p.1290]
- Don't hide the Safari view or keep it in the background to watch browsing events. It breaks the App Store Review Guidelines: the app gets rejected, and you could lose your developer account. [@tech-safari p.1290]

## How it works

Your options for showing the web [@tech-safari pp.1275-1276; @tech-safari pp.1289-1290]:

| Option | Use when | Cost |
|---|---|---|
| `SFSafariViewController` | People should browse a page without leaving the app | None the book names; users get their logins, passwords, history and cookies in a browser they know |
| `WKWebView` | A one-off interaction needs full access to the page | not shown |
| A custom browser | Tracking is the book's main reason; it sees few others | Confuses users; the HIG discourages it |

Apps could always send a link out to Safari itself, which takes the user out of the app [@tech-safari p.1275].

## Implementation

The configuration, tint colors, prewarming and the `UIViewControllerRepresentable` wrapper are on [SFSafariViewController](sfsafariviewcontroller.md).

### SwiftUI

Present the wrapper from a full-screen cover; the book's entry screen sets `destination` when the user submits a URL [@tech-safari p.1280] ([full listing](../raw/chapters/tech-safari.md#p1280)):

```swift
// Adapted from [@tech-safari p.1280]
// …
.fullScreenCover(item: $destination) { url in
    SafariBrowserView(url: url)
        .ignoresSafeArea()
}
```

Not like this: a navigation link pushes the controller and doubles the bar [@tech-safari p.1281].

```swift
// Adapted from [@tech-safari p.1281]
// …
NavigationStack {
    NavigationLink("Show Best-in-Class Website") {
        SafariBrowserView(url: bicLink)
    }
}
```

### UIKit

Not like this [@tech-safari p.1281]:

```swift
navigationController?.pushViewController(webVC,
                                         animated: true)
```

The modal presentation in UIKit is on [SFSafariViewController](sfsafariviewcontroller.md).

## Pitfalls

- The book's navigation-link sample presents `SafariWebView`; the wrapper the chapter uses elsewhere is `SafariBrowserView`. [@tech-safari pp.1280-1281]
- **Not in the book:** the pages don't say when to prefer a sheet over a full-screen cover; both are allowed. [@tech-safari p.1282]
- **Not in the book:** `WKWebView` is named but no sample is printed. [@tech-safari p.1290]
- **Not in the book:** p.1275 says apps could always deep link out to Safari, but prints no code for opening a URL in Safari itself. [@tech-safari p.1275]

## How to test

- Open a link and look at the top of the screen: one bar with Done, the address and reload means the presentation is right; a Back bar above it means the controller was pushed. [@tech-safari pp.1280-1281]

## Since the book

- **iOS 26:** SwiftUI can now open links in an in-app browser without a wrapper: `onOpenURL(prefersInApp:)` sets an open-URL action that prefers one, and a custom `OpenURLAction` can return `systemAction(_:prefersInApp:)`. WebKit also adds a SwiftUI `WebView` (with `WebPage`) for web content inside your own views. ([Apple: onOpenURL(prefersInApp:)](https://developer.apple.com/documentation/swiftui/view/onopenurl(prefersinapp:)), [Apple: WebView](https://developer.apple.com/documentation/webkit/webview-swift.struct), checked 2026-12-01)
- **Apple docs:** Apple says to present the controller with `present(_:animated:completion:)` in the default style, which gives a full-screen experience. It allows `formSheet` or `pageSheet` only for lightweight content such as terms of service, not for content from websites, while the book allows a sheet. Both agree on never embedding it as a child or putting it in your view controller hierarchy. ([Apple: SFSafariViewController](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller), checked 2026-12-01)
- **Book gap:** Use `WKWebView` when you need to customize the controls or interact with the content. To leave the app, open the URL with `open(_:options:completionHandler:)` in UIKit or the `openURL` action in SwiftUI; the default action opens a Universal Link in its app, otherwise the user's default web browser. ([Apple: SFSafariViewController](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller), [Apple: open(_:options:completionHandler:)](https://developer.apple.com/documentation/uikit/uiapplication/open(_:options:completionhandler:)), [Apple: OpenURLAction](https://developer.apple.com/documentation/swiftui/openurlaction), checked 2026-12-01)

## Related

- [SFSafariViewController](sfsafariviewcontroller.md): creating, configuring and wrapping the controller, prewarming, the delegate and URL entry
- [Modality](modality.md): when a modal presentation fits
- [Privacy principles and permissions](privacy-principles.md): why tracking is no reason to build your own browser or hide this one
- Checklists that use this page: [Privacy and security checklist](privacy-and-security-checklist.md)
