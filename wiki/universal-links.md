---
type: topic
title: Universal Links and the site association file
summary: "Host an apple-app-site-association file and add the Associated Domains capability so links to your site open in the app. Know when they beat a custom scheme."
aliases: [apple-app-site-association, AASA, Associated Domains, applinks, webcredentials, details, shared web credentials]
domains: [technologies, ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-website pp.1004-1006, tech-url-schemes pp.1417-1419, tech-app-clips p.1025, tech-app-clips p.1027]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Universal Links and the site association file

Universal Links are ordinary HTTP or HTTPS links that you create and that, through associated domains, point to your website and your app at the same time [@tech-url-schemes p.1417]. Two halves make them work: a JSON file hosted on your server and the Associated Domains capability in the app. With both in place, links to the site open in the app instead of the browser [@ux-website pp.1004-1006]. The App Clips chapter names the file `apple-app-site-association` [@tech-app-clips p.1025].

## Rules

- If a link has to do more than deep link (work on the web, fall back to the website's content when the app is not installed, help SEO, support App Clips) → use a Universal Link instead of a custom scheme. [@tech-url-schemes pp.1417-1418]
- If the app has a web counterpart, such as a SaaS product or a feature-rich web app → host a site association file, so links and QR codes to the site open the app. [@ux-website pp.1004-1005]
- Route site links with the `applinks` key: its `details` hold one dictionary per app, each with an `appID` and `paths`. [@ux-website pp.1004-1005]
- Write `appID` as the team ID or app ID, a period, then the app's bundle ID. [@ux-website p.1005]
- List in `paths` the parts of the site the app supports; `paths` can also say which parts it does not. [@ux-website p.1005]
- Order `details` on purpose. iOS looks up links in array order, which lets you give one part of the site to a particular app. [@ux-website p.1005]
- Enable Associated Domains under Signing & Capabilities in Xcode. The signed entitlement this generates tells iOS which sites the app wants to be associated with. [@ux-website pp.1005-1006]
- If the app should share logins with the site (password autofill, credentials) → add a `webcredentials` key with an `apps` array of app IDs. [@ux-website p.1006]
- Add only the keys you need. Shared web logins, Handoff, Universal Links and App Clips all rely on associated domains in some way. [@ux-website p.1006]
- After a deploy, check what the domain really serves with `SWCutil`, for example to catch a wrong or missing bundle identifier. [@tech-app-clips p.1027]

## How it works

The keys of the site association file:

| Key | Holds | Page |
|---|---|---|
| `applinks` | The link routing: an `apps` array, empty in every sample, and `details` | [@ux-website pp.1004-1005] |
| `details` | An array of dictionaries, one for each app the site supports, read in order | [@ux-website p.1005] |
| `appID` | Team ID or app ID, a period, and the bundle ID | [@ux-website p.1005] |
| `paths` | Strings that select the supported parts of the site: `"*"` in the first sample, `"/posts/iOS"` and `"/websiteapps/20?/*"` in the second | [@ux-website pp.1005-1006] |
| `webcredentials` | An `apps` array of the app IDs that share credentials with the site | [@ux-website p.1006] |
| `appclips` | An `apps` array with the App Clip's ID, as `SWCutil` prints it for checkcoverage.apple.com | [@tech-app-clips p.1027] |

Once the file and the entitlement are in place, a QR code or a link to the site opens the app, and the features of a web app can run in the iOS app instead [@ux-website p.1005]. Links work in both directions, from the website into the app and back [@tech-url-schemes p.1417]. The same file can help with Handoff from the iOS app to the website [@ux-website p.1005].

## Implementation

The book's second sample hands two path patterns to the app and turns on shared credentials [@ux-website p.1006]:

```json
{
    "applinks": {
    "apps": [],
    "details": [
        {
            "appID":"HSDJGH24.com.bestinclassapp.home",
            "paths": ["/posts/iOS",
            "/websiteapps/20?/*"]
        }
    ]
    },
    "webcredentials": {
        "apps": ["HSDJGH24.com.bestinclassapp.home"]
    }
}
```

The first sample has only `applinks`, with `"paths": ["*"]` and the team ID placeholder `DJGHSDJGH24` [@ux-website pp.1004-1005]; [full listing](../raw/chapters/ux-website.md#p1004).

## Pitfalls

- The key list on p.1005 prints the app key as `details[appid]`; both JSON samples spell it `appID`. [@ux-website p.1005; @ux-website p.1006]
- **Not in the book:** where on the server the file goes. The Website chapter never names the file and calls it a simple `.json` file; the App Clips chapter names it the `apple-app-site-association` file and the AASA (Apple app site association) file. [@ux-website pp.1004-1005; @tech-app-clips p.1025; @tech-app-clips p.1027]
- **Not in the book:** p.1005 says `paths` can exclude parts of the site, but no sample shows an exclusion. [@ux-website p.1005]
- **Not in the book:** pp.1005-1006 say to enable Associated Domains, but do not show which domain entries the capability needs. [@ux-website pp.1005-1006]
- **Not in the book:** what the empty `apps` array under `applinks` is for. [@ux-website pp.1004-1006]
- **Not in the book:** none of the cited pages shows how the app receives a Universal Link: which callback runs or what it is handed. The App Clip launch on [App Clips](app-clips.md) reads its URL from a user activity; the book does not say whether a full app gets Universal Links the same way. The Handoff chapter only lists Universal Links among the features user activities power, with no code; see [NSUserActivity](nsuseractivity.md). [@ux-website pp.1004-1006; @tech-url-schemes pp.1417-1418]

## How to test

- Run `SWCutil dl -d <domain>` to print what the domain's association file declares: the `appclips` and `applinks` entries with their app IDs and paths. [@tech-app-clips p.1027]

The full `SWCutil` output is on [Testing App Clips and their size](app-clip-testing-and-size.md). To open a link in the Simulator, use `simctl openurl`, on [simctl](simctl.md).

## Since the book

- **iOS 13:** Apple's documentation describes each `details` entry with `appIDs` (an array; `appID` still works) and a `components` array of pattern dictionaries keyed `/` (path), `?` (query) and `#` (fragment). It no longer documents `paths`, or an `apps` array under `applinks`. Components are matched in order and the first match wins, so the ordering rule above still applies. ([Apple: applinks.Details](https://developer.apple.com/documentation/bundleresources/applinks/details-swift.dictionary), [Apple: applinks.Details.Components](https://developer.apple.com/documentation/bundleresources/applinks/details-swift.dictionary/components-swift.dictionary), checked 2026-12-01)
- **Book gap:** Name the file `apple-app-site-association`, without an extension, and serve it at `https://<domain>/.well-known/apple-app-site-association` over HTTPS with a valid certificate and no redirects. To exclude part of the site, add a component with `"exclude": true`. In the Associated Domains capability, add one `<service>:<domain>` entry per domain, such as `applinks:example.com`; each subdomain needs its own entry and its own file. ([Apple: Supporting associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains), checked 2026-12-01)
- **iOS 14:** Devices fetch the file from an Apple CDN, not from your server. The CDN requests it within 24 hours, and devices check for updates about once a week. For a server the internet cannot reach, or to skip the CDN while testing, append `?mode=developer` to the entitlement entry. ([Apple: Associated Domains Entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.associated-domains), [Apple: Supporting associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains), checked 2026-12-01)
- **Book gap:** A UIKit app receives a Universal Link as an `NSUserActivity` of type `NSUserActivityTypeBrowsingWeb`, with the URL in `webpageURL`. With scenes it arrives in `scene(_:continue:)`; the app delegate's `application(_:continue:restorationHandler:)` is deprecated since iOS 26. SwiftUI hands a Universal Link to `onOpenURL(perform:)` as a URL, the same modifier that receives custom-scheme URLs. Validate its parameters as you would a scheme URL. ([Apple: Supporting universal links in your app](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app), [Apple: application(_:continue:restorationHandler:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:continue:restorationhandler:)), [Apple: onOpenURL(perform:)](https://developer.apple.com/documentation/swiftui/view/onopenurl(perform:)), checked 2026-12-01)
- **Apple docs:** To test on a device, turn on Developer Mode, then Settings > Developer > Associated Domains Development, and enter a URL under Diagnostics. On a Mac, `sudo swcutil dl -d <domain>` downloads the file and `swcutil verify` checks a URL against it. ([Apple: TN3155: Debugging universal links](https://developer.apple.com/documentation/technotes/tn3155-debugging-universal-links), checked 2026-12-01)

## Related

- [Custom URL schemes](custom-url-schemes.md): the alternative that only deep links
- [The app's website](app-website.md): the rest of the site: voice, press kit, Open Graph tags, Smart Banner
- [App Clips](app-clips.md): clips depend on the association file
- [Choose and build a deep-link strategy](deep-linking.md): when to use which, one router behind both, testing
- [Handoff](handoff.md): the other feature the association file supports
- [Testing App Clips and their size](app-clip-testing-and-size.md): the `SWCutil` check in full
- [simctl](simctl.md): opening a URL in the Simulator
