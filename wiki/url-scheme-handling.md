---
type: api
title: Handling incoming URLs
summary: "Parse the URL with URLComponents in the scene delegate, or in the handle(_:) that the book's SwiftUI app calls from the openURL modifier. Validate, then navigate. Markdown links can use the scheme."
aliases: [UIOpenURLContext, openURL, URLComponents, AttributedString, Markdown deep link, parse a deep link]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-url-schemes p.1408, tech-url-schemes pp.1411-1418]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Handling incoming URLs

When iOS hands your app a URL for a scheme you registered, a UIKit app with scenes receives a `UIOpenURLContext` in its scene delegate, and a SwiftUI app uses the URL open modifiers; the book's app handles the URL in a function that it calls from one [@tech-url-schemes p.1408; @tech-url-schemes p.1411; @tech-url-schemes pp.1416-1417]. Either way the job is the same: read the URL's components, check them, and navigate or report that you did not handle it. Registering the scheme is on [Custom URL schemes](custom-url-schemes.md).

## When to use

- If the app is UIKit with scenes → implement `scene(_:openURLContexts:)` and parse the URL in a helper that returns whether it handled it. [@tech-url-schemes pp.1411-1413]
- If the app is SwiftUI → receive the URL with the URL open modifiers. The book's app parses it in a `handle(_:)` function that it calls from "the `openURL` modifier", at the `App` level. [@tech-url-schemes p.1408; @tech-url-schemes p.1416]
- If the same delegate method also receives other payloads (the book's example: AirDrop files) → try the URL scheme first and fall through when the helper returns `false`. [@tech-url-schemes p.1413]
- If Markdown text in a SwiftUI `Text` should link into the app → give its inline links your scheme and route them like any other incoming URL. [@tech-url-schemes p.1415]
- If the link should also work on the web or without the app installed → see [Universal Links](universal-links.md), not a custom scheme. [@tech-url-schemes pp.1417-1418]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `scene(_:openURLContexts:)` | scene delegate method | Receives a `Set<UIOpenURLContext>` when the app is opened with a URL | [@tech-url-schemes p.1413] |
| `UIOpenURLContext` | class | Holds the URL, its options and more; its description shows the URL and a `UISceneOpenURLOptions` with `sourceApp`, `annotation` and `openInPlace` | [@tech-url-schemes p.1411; @tech-url-schemes p.1413] |
| `context.url` | property | The fully qualified URL | [@tech-url-schemes pp.1411-1412] |
| `context.options.sourceApplication` | property | The app that sent the URL; the sample falls back to `"N/A"` | [@tech-url-schemes p.1412] |
| `NSURLComponents(url:resolvingAgainstBaseURL:)` | initializer | Splits the URL; the UIKit sample reads `queryItems` | [@tech-url-schemes p.1412] |
| `URLComponents(url:resolvingAgainstBaseURL:)` | initializer | The same in the SwiftUI sample | [@tech-url-schemes p.1416] |
| `URLQueryItem` | type | A name and a value; match on the name, then on the value | [@tech-url-schemes p.1416] |
| `openURL` modifier | SwiftUI modifier | Where the book's SwiftUI app calls its `handle(_:)`; named in prose only, no call printed (see Gotchas) | [@tech-url-schemes p.1416] |
| `Text` with `AttributedString` | SwiftUI view and type | Shows Markdown text, built with an initializer that takes a `markdown` parameter | [@tech-url-schemes p.1415] |

## Example

A SwiftUI app that lets a link open its paywall or a feature comparison. A small `DeepLinker` maps the `open` query item to a destination; `handle(_:)` parses, logs and sets the property that drives a presentation [@tech-url-schemes pp.1416-1417]; [full listing](../raw/chapters/tech-url-schemes.md#p1416).

### SwiftUI

```swift
// Adapted from [@tech-url-schemes pp.1416-1417]
// …
class DeepLinker: ObservableObject {
    @Published var linkedView: DeepLinks? = nil
    func destinationFor(queryItems: [URLQueryItem]) -> DeepLinks? {
        // …
    }
}

private func handle(_ url: URL) {
    guard let components = URLComponents(url: url, resolvingAgainstBaseURL: true),
        let params = components.queryItems,
        let destination = deepLinker.destinationFor(queryItems: params) else {
        Logs.deepLinks.warning("Couldn't parse incoming URL: \(url)")
        return
    }
    // …
    deepLinker.linkedView = destination
}
```

Setting `linkedView` presents a full-screen cover, switching on the destination: `.paywall` shows `PaywallView()` and `.featureComparison` shows `WhatsIncludedView()` [@tech-url-schemes p.1417].

### UIKit

The scheme handler returns `true` when it handled the URL [@tech-url-schemes pp.1412-1413]; [full listing](../raw/chapters/tech-url-schemes.md#p1412).

```swift
// Adapted from [@tech-url-schemes pp.1412-1413]
private func openURLContextIfPossible(_ context: UIOpenURLContext) -> Bool {
    let requestingApp = context.options.sourceApplication ?? "N/A"
    let url = context.url
    if let components = NSURLComponents(url: url, resolvingAgainstBaseURL: true),
       let parameters = components.queryItems  {
        if let selectedChapter = parameters.first(where: { $0.name == "chapter" })?.value,
           let model = BookChapter(rawValue: selectedChapter) {
            // …
            glossaryVC.pushBookChapter(chapter: model, with: .SwiftUISample)
            return true
        }
    }
    return false
}
```

The scene delegate gets the URL, gives the scheme handler the first chance, and only then treats the URL as an AirDrop file [@tech-url-schemes p.1413]:

```swift
// Adapted from [@tech-url-schemes p.1413]
func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
    guard let firstURL = URLContexts.first else { return }
    guard !openURLContextIfPossible(firstURL) else { return }
    // AirDrop …
}
```

## Gotchas

- Treat every URL as untrusted: check that it is well formed and validate each parameter before you act. [@tech-url-schemes p.1414] The samples do this by matching the `chapter` or `open` name and building a model from the value, and returning `false` or `nil` otherwise. [@tech-url-schemes p.1412; @tech-url-schemes p.1416]
- The UIKit helper checks its view hierarchy before it navigates and returns `false` with a log line when it is not what it expects. [@tech-url-schemes p.1412]
- The scene delegate method runs for other URL payloads too. The book's app already used it for AirDrop, which is why the helper must say whether it handled the URL. [@tech-url-schemes p.1413]
- The UIKit sample uses `NSURLComponents` and the SwiftUI one `URLComponents`. The book prints both spellings. [@tech-url-schemes p.1412; @tech-url-schemes p.1416]
- **Not in the book:** the code that calls `handle(_:)`. p.1416 says it runs from "the `openURL` modifier" and p.1408 names "the URL open modifiers"; neither prints the modifier. The AirDrop chapter prints a receiving modifier, `.onOpenURL { url in … }`, for AirDropped files; both names are on [Where launches and hand-ins arrive](scene-entry-points.md). [@tech-url-schemes p.1408; @tech-url-schemes p.1416]
- **Not in the book:** where the `deepLinker` property and `Logs.deepLinks` are declared; the samples print the `DeepLinks` enum and `DeepLinker` class only. [@tech-url-schemes pp.1415-1417]
- **Not in the book:** a sample of the Markdown `Text`. The page describes the `markdown` initializer and says the author's app uses a custom scheme in the links, but prints no code for it. [@tech-url-schemes p.1415]
- **Not in the book:** the app delegate's URL functions, which p.1408 says apps on that lifecycle get, are not named. [@tech-url-schemes p.1408]

## Since the book

- **Book gap:** SwiftUI's modifier for incoming URLs is `onOpenURL(perform:)` (iOS 14). It also receives Universal Links, as URLs. The scene that gets a URL depends on the app's structure, its active scenes and other configuration; Apple points to `handlesExternalEvents(matching:)` for more. ([Apple: onOpenURL(perform:)](https://developer.apple.com/documentation/swiftui/view/onopenurl(perform:)), checked 2026-12-01)
- **Book gap:** Markdown links in `Text`, links in attributed strings and `Link` open through the `openURL` environment value. Set your own `OpenURLAction` with `environment(_:_:)` to handle such a link inside the app; its handler returns `handled`, `discarded` or `systemAction`. Foundation builds the string with `AttributedString(markdown:options:baseURL:)`. ([Apple: openURL](https://developer.apple.com/documentation/swiftui/environmentvalues/openurl), [Apple: OpenURLAction](https://developer.apple.com/documentation/swiftui/openurlaction), [Apple: OpenURLAction.Result](https://developer.apple.com/documentation/swiftui/openurlaction/result), [Apple: init(markdown:options:baseURL:)](https://developer.apple.com/documentation/foundation/attributedstring/init(markdown:options:baseurl:)-52n3u), checked 2026-12-01)
- **Book gap:** When UIKit creates a scene to open a URL, the URL comes in `connectionOptions.urlContexts` of `scene(_:willConnectTo:options:)`, so handle it there as well as in `scene(_:openURLContexts:)`. ([Apple: UIScene.ConnectionOptions](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions), [Apple: urlContexts](https://developer.apple.com/documentation/uikit/uiscene/connectionoptions/urlcontexts), checked 2026-12-01)
- **iOS 26:** The app delegate's URL function, `application(_:open:options:)`, is deprecated in favor of `scene(_:openURLContexts:)`. ([Apple: application(_:open:options:)](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:open:options:)), checked 2026-12-01)

## Related

- [Custom URL schemes](custom-url-schemes.md): registering a scheme, opening other apps, and the security rules for incoming URLs
- [Where launches and hand-ins arrive](scene-entry-points.md): the scene callbacks for URLs next to the other entry points
- [Route every entry point through one function](route-user-activities.md): one router for URLs, activities and quick actions
- [simctl](simctl.md): `openurl` to send a URL to the Simulator
- [Choose and build a deep-link strategy](deep-linking.md): when a custom scheme fits and when Universal Links do
- Checklists that use this page: [Privacy and security checklist](privacy-and-security-checklist.md)
