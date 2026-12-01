---
type: api
title: Extension activation rules and input handling
summary: "Declare the accepted data in the activation rule, read input items and their item providers by type identifier, then complete or cancel the request."
aliases: [NSExtension, NSExtensionActivationRule, NSExtensionContext, NSExtensionItem, completeRequest, cancelRequest, activation rule, SUBQUERY, NSExtensionJavaScriptPreprocessingFile]
domains: [technologies]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [tech-extensions pp.1312-1317, journal-plist-keys pp.1433-1434]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Extension activation rules and input handling

The three steps every share or action extension takes: declare in the `NSExtension` property list key what data it accepts, read that data from the extension context, and tell the context when it is done [@tech-extensions pp.1312-1316]. Any `UIViewController` has access to the context through `extensionContext`, which is why extensions are centered on view controllers [@tech-extensions p.1314]. Which kind of extension to build is on [Share and action extensions](share-and-action-extensions.md).

## When to use

- If the extension should appear only for some data → write an activation rule in the `NSExtension` dictionary. [@tech-extensions p.1312]
- If you need to read what the host app passes in → read `extensionContext?.inputItems`, then each item's item providers. [@tech-extensions pp.1314-1315]
- If the work is done, failed or cancelled → call `completeRequest(returningItems:)` or `cancelRequest(withError:)`; iOS then dismisses the extension. [@tech-extensions p.1316]
- If the extension should offer a JavaScript file for a share extension → use `NSExtensionJavaScriptPreprocessingFile`; see [Info.plist keys](info-plist-keys.md). [@journal-plist-keys p.1434]

## Setup

- Add the rule under the `NSExtension` key of the extension target's property list. Without one, the default accepts anything. [@tech-extensions p.1312]
- Before you ship, replace `TRUEPREDICATE`; an app with an extension that still uses it is rejected, and Xcode warns about it. [@tech-extensions p.1313]
- The keys `NSExtensionActivationRule`, `NSExtensionPrincipalClass` and `NSExtensionJavaScriptPreprocessingFile` are listed with their value types on [Info.plist keys](info-plist-keys.md). [@journal-plist-keys pp.1433-1434]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `NSExtension` | Info.plist key | Declares the accepted data and other things, such as a default view controller | [@tech-extensions p.1312] |
| `NSExtensionActivationRule` | Info.plist key, dictionary | The rules and conditions for showing the extension in the share sheet; the default value is the string `TRUEPREDICATE` | [@tech-extensions p.1312; @journal-plist-keys p.1433] |
| `NSExtensionActivationSupportsImageWithMaxCount` | rule key, integer | Accepts photos; the demo action extension uses `1` | [@tech-extensions p.1312] |
| `SUBQUERY (…)` | predicate | Apple's way to express niche rules over `extensionItems`, `attachments` and `registeredTypeIdentifiers` with `UTI-CONFORMS-TO`; iOS can create the predicate | [@tech-extensions p.1313] |
| `NSExtensionPrincipalClass` | Info.plist key, string | The view controller the extension uses instead of the template's | [@journal-plist-keys p.1433] |
| `NSExtensionJavaScriptPreprocessingFile` | Info.plist key, string | A JavaScript file for a share extension | [@journal-plist-keys p.1434] |
| `extensionContext` | `UIViewController` property | The `NSExtensionContext?` that holds the lifecycle and the data | [@tech-extensions p.1314] |
| `NSExtensionContext` | class | Tells the system you are done, holds information about the process and the requested data | [@tech-extensions p.1314] |
| `inputItems` | property | The items that match the activation rule | [@tech-extensions p.1314] |
| `NSExtensionItem` | class | One input item; the code reads its `attachments` | [@tech-extensions pp.1314-1315] |
| `hasItemConformingToTypeIdentifier(_:)` | `NSItemProvider` method | Checks that a provider holds the type | [@tech-extensions p.1315] |
| `loadItem(forTypeIdentifier:options:completionHandler:)` | `NSItemProvider` method | Loads the data; the sample's handler continues on the main queue | [@tech-extensions p.1315] |
| `completeRequest(returningItems:)` | method | Finishes the extension, returning items to the host | [@tech-extensions p.1316; @tech-extensions p.1317] |
| `cancelRequest(withError:)` | method | Cancels with an error | [@tech-extensions p.1316] |

## Example

The activation rule for the demo action extension, which accepts one photo [@tech-extensions p.1312]:

```xml
<key>NSExtensionActivationRule</key>
<dict>
    <key>NSExtensionActivationSupportsImageWithMaxCount</key>
    <integer>1</integer>
</dict>
```

Reading the first item provider and loading an image from it [@tech-extensions pp.1314-1315] ([full listing](../raw/chapters/tech-extensions.md#p1314)):

```swift
// Adapted from [@tech-extensions pp.1314-1315]
private let utType: UTType = .image

guard let firstItem = extensionContext?.inputItems.first as? NSExtensionItem,
      let firstItemProvider = firstItem.attachments?.first else {
    cancelExtension(error: .noPhotosFound)
    return
}
guard firstItemProvider.hasItemConformingToTypeIdentifier(utType.identifier) else {
    cancelExtension(error: .noPhotosFound)
    return
}
firstItemProvider.loadItem(forTypeIdentifier: UTType.image.identifier,
                           options: nil,
                           completionHandler: { (imageURL, error) in
    DispatchQueue.main.async {
        // …
    }
})
```

Finishing and cancelling [@tech-extensions p.1316]:

```swift
private func finishExtension() {
    extensionContext?.completeRequest(returningItems: [])
}

private func cancelExtension(error: BICExtensionError) {
    extensionContext?.cancelRequest(withError: error)
}
```

## Gotchas

- Contradiction: the demo's `finishExtension()` returns an empty array, while p.1317 says an action extension returns its items and only a share extension returns an empty array. Both versions and the sample are on [Share and action extensions](share-and-action-extensions.md). [@tech-extensions pp.1316-1317]
- The prose says an item has an `items` array, then an `item` array, but the code reads `attachments`. Trust the code. [@tech-extensions pp.1314-1315]
- The book's custom error type has the cases `noPhotosFound`, `genericError(NSError)` and `cancelled`. [@tech-extensions p.1316]
- Switch back from `TRUEPREDICATE` before you ship; during development it lets everything through. [@tech-extensions p.1313]
- The `SUBQUERY` listing in the book is fenced as Swift, but it is predicate text, not Swift. [@tech-extensions p.1313]
- **Not in the book:** the activation rule keys for other data types besides `NSExtensionActivationSupportsImageWithMaxCount`. The page says the rules can match text, web pages or specific image types but prints no keys for them. [@tech-extensions p.1313]
- **Not in the book:** a sample of `NSExtensionJavaScriptPreprocessingFile`, or the JavaScript file it names. [@journal-plist-keys p.1434]

## Since the book

- **Book gap:** Apple documents the other activation rule keys: `NSExtensionActivationSupportsText`, `NSExtensionActivationSupportsWebURLWithMaxCount`, `NSExtensionActivationSupportsWebPageWithMaxCount`, `NSExtensionActivationSupportsFileWithMaxCount`, `NSExtensionActivationSupportsMovieWithMaxCount`, `NSExtensionActivationSupportsAttachmentsWithMaxCount` and `NSExtensionActivationSupportsAttachmentsWithMinCount`, plus `NSExtensionActivationUsesStrictMatching`. ([Apple: NSExtensionActivationRule](https://developer.apple.com/documentation/bundleresources/information-property-list/nsextension/nsextensionattributes/nsextensionactivationrule), checked 2026-12-01)
- **iOS 27:** Apple's documentation marks `loadItem(forTypeIdentifier:options:completionHandler:)`, which the extension sample calls, deprecated and names `loadObject(ofClass:completionHandler:)` instead. ([Apple: loadItem(forTypeIdentifier:options:completionHandler:)](https://developer.apple.com/documentation/foundation/nsitemprovider/loaditem(fortypeidentifier:options:completionhandler:)), checked 2026-12-01)

## Related

- [Share and action extensions](share-and-action-extensions.md): which extension to build, the hosting controller and memory limits
- [Info.plist keys](info-plist-keys.md): the extension keys with their types
- [NSItemProvider](nsitemprovider.md): loading data from the providers you find
- [Content types and custom UTTypes](uttype.md): the type identifiers the rules and providers match on
