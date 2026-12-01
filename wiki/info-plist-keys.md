---
type: api
title: "Info.plist keys"
summary: "The lesser-known Info.plist keys from the Journal, each with its type and purpose, plus pointers to the keys other pages require."
aliases: ["INAlternativeAppNames", "UIWhitePointAdaptivityStyle", "LSSupportsOpeningDocumentsInPlace", "CFBundleDisplayName", "CFBundleIdentifier", "CFBundleShortVersionString", "UIDocumentPickerModes", "ITSAppUsesNonExemptEncryption", "Info.plist", "property list keys", "plist"]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: ["journal-plist-keys pp.1430-1435"]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Info.plist keys

Property list keys are key and value metadata, stored as a dictionary in the app's `info.plist`, and frameworks read them at runtime. A missing key can crash the app, for instance when it touches a hardware resource without the matching key. [@journal-plist-keys p.1430] This page lists the keys the Journal describes; other keys live on the pages named below.

## When to use

- If you need Siri to recognize your app by another name → set `INAlternativeAppNames`. [@journal-plist-keys p.1431]
- If you want to handle Spotlight searches inside your app → set `CoreSpotlightContinuation`; see [Spotlight search](spotlight.md). [@journal-plist-keys p.1431]
- If an extension must appear in the share sheet → set `NSExtensionActivationRule`; see [Extension activation rules and input handling](nsextensioncontext.md). [@journal-plist-keys p.1433]
- If the status bar style should come from the view controller → use `UIViewControllerBasedStatusBarAppearance`; see [Status bar and home indicator preferences](system-chrome-preferences.md). [@journal-plist-keys p.1431]
- If the app touches hardware or a protected resource → add its privacy key first. Face ID is on [Biometric authentication with LAContext](lacontext.md), quick actions on [Home Screen quick actions](quick-actions.md), and activity types on [NSUserActivity](nsuseractivity.md). [@journal-plist-keys p.1430]
- If you need a plist as code or JSON, or need to lint one → use [plutil](plutil.md); the file is plain XML under the hood. [@journal-plist-keys p.1430]

## Setup

- A modern SwiftUI template may not show an `info.plist`; adding a privacy key, such as camera access, creates one. [@journal-plist-keys p.1430]
- Open the file in Xcode and click the plus icon for a menu of hundreds of keys, shown as human-readable names rather than raw keys. [@journal-plist-keys p.1434]
- Separate `.plist` files for debug and release builds are possible; set the paths in the build settings. [@journal-plist-keys p.1431]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `CoreSpotlightContinuation` | Boolean | Enables Core Spotlight continuation, so the app can handle searches that come from Spotlight | [@journal-plist-keys p.1431] |
| `INAlternativeAppNames` | Array | Other names Siri recognizes the app by | [@journal-plist-keys p.1431] |
| `UIViewControllerBasedStatusBarAppearance` | Boolean | Whether the view controller present determines the status bar style | [@journal-plist-keys pp.1431-1432] |
| `UIWhitePointAdaptivityStyle` | String: `UIWhitePointAdaptivityStyleStandard`, `…Reading`, `…Photo`, `…Video`, `…Game` | Changes True Tone behavior, for apps that do not mesh with color shifts | [@journal-plist-keys p.1432] |
| `LSSupportsOpeningDocumentsInPlace` | Boolean | `YES` means the app handles the original of a file passed to it, not a copy | [@journal-plist-keys p.1432] |
| `CFBundleDisplayName` | String | The user-visible app name on the Home Screen, recognized by Siri | [@journal-plist-keys p.1432] |
| `CFBundleIdentifier` | String | The app's bundle identifier | [@journal-plist-keys p.1433] |
| `CFBundleShortVersionString` | String | The current version, for a Settings screen or debugging files | [@journal-plist-keys p.1433] |
| `NSExtensionActivationRule` | Dictionary | The rules for showing an app extension in the share sheet | [@journal-plist-keys p.1433] |
| `NSExtensionPrincipalClass` | String | The view controller the extension presents itself with, to replace the template's default | [@journal-plist-keys p.1433] |
| `UIDocumentPickerModes` | Array of strings: `UIDocumentPickerModeImport`, `…Open`, `…ExportToService`, `…MoveToService` | The document picker modes the app supports | [@journal-plist-keys p.1434] |
| `NSExtensionJavaScriptPreprocessingFile` | String | A JavaScript file for a Share extension | [@journal-plist-keys p.1434] |
| `ITSAppUsesNonExemptEncryption` | Boolean | Says the app does not use encryption, so you skip the App Store Connect prompt | [@journal-plist-keys p.1434] |

## Example

The file is XML under the hood. Here is the skeleton the book prints, whose last line is on the next page [@journal-plist-keys pp.1430-1431]:

```xml
<!-- Adapted from [@journal-plist-keys p.1430] -->
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
<! -- plist contents -->
</dict>
</plist>
```

A key can apply to one platform or device. The book's example is `UISupportedInterfaceOrientations~ipad UIInterfaceOrientationPortrait`, which limits the iPad app to portrait. The syntax it gives is `[propety list key]-[Apple platform]~[Apple Device]`; platforms are `iphoneos` and `macos`, devices are `iphone` and `ipad`. [@journal-plist-keys pp.1434-1435]

## Gotchas

- The book lists `UIViewControllerBasedStatusBarAppearance` twice, with the same text. [@journal-plist-keys pp.1431-1432]
- The platform syntax has a hyphen and a platform part, but the only example, `UISupportedInterfaceOrientations~ipad`, has none. The printed syntax also has the typo "propety". [@journal-plist-keys pp.1434-1435]
- The book says "Array or strings" for `UIDocumentPickerModes`; read it as an array of strings. [@journal-plist-keys p.1434]
- The book calls it a bad idea to limit the iPad app to portrait; its example is only an example. [@journal-plist-keys pp.1434-1435]
- **Not in the book:** on these pages, more than one line per key, a sample for any of them, or the iOS version that introduced them. [@journal-plist-keys pp.1431-1434] Other chapters go further for three keys: `NSExtensionActivationRule` on [Extension activation rules and input handling](nsextensioncontext.md), `NSExtensionPrincipalClass` on [Share and action extensions](share-and-action-extensions.md), and `CoreSpotlightContinuation` on [Spotlight search](spotlight.md).

## Since the book

- **Apple docs:** Xcode generates the information property list from the target's build settings (`INFOPLIST_KEY_` plus the key name), so most projects contain no `Info.plist` file. Edit the keys in the target's Info pane and the purpose strings in Signing & Capabilities; supply your own file only if you need it. ([Apple: Managing your app's information property list values](https://developer.apple.com/documentation/bundleresources/managing-your-app-s-information-property-list), checked 2026-12-01)
- **Apple docs:** Siri recognizes alternative app names only for apps with an Intents app extension that supports at least one intent. `INAlternativeAppNames` is an array of at most three dictionaries per localization, each with `INAlternativeAppName` and an optional `INAlternativeAppNamePronunciationHint`. ([Apple: Specifying Synonyms for Your App Name](https://developer.apple.com/documentation/sirikit/specifying-synonyms-for-your-app-name), checked 2026-12-01)
- **Apple docs:** SiriKit, Intents and IntentsUI now give legacy support; for modern Siri and Apple Intelligence integration Apple points to the App Intents framework. ([Apple: SiriKit](https://developer.apple.com/documentation/sirikit), checked 2026-12-01)
- **Book gap:** Set `ITSAppUsesNonExemptEncryption` to `NO` when the app, with its libraries, uses no encryption or only exempt encryption; `YES` means non-exempt encryption and usually comes with `ITSEncryptionExportComplianceCode`. Without the key, App Store Connect asks the export compliance questions on every upload. ([Apple: ITSAppUsesNonExemptEncryption](https://developer.apple.com/documentation/bundleresources/information-property-list/itsappusesnonexemptencryption), checked 2026-12-01)
- **Apple docs:** The qualified key syntax is `[key name]-[platform]~[device]`, and both qualifiers are optional, so `UISupportedInterfaceOrientations~ipad` is valid. Platforms now include `iphoneos`, `macos`, `tvos`, `visionos` and `watchos`; devices `iphone`, `ipad`, `mac`, `appletv`, `applewatch` and `applevision`. ([Apple: Managing your app's information property list values](https://developer.apple.com/documentation/bundleresources/managing-your-app-s-information-property-list), checked 2026-12-01)
- **Book gap:** Apple gives these releases: `CFBundleShortVersionString` iOS 2.0, `UIViewControllerBasedStatusBarAppearance` iOS 7.0, `UIWhitePointAdaptivityStyle` iOS 9.3. `CFBundleShortVersionString` must be three period-separated integers, such as 10.14.1. ([Apple: CFBundleShortVersionString](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleshortversionstring), [Apple: UIViewControllerBasedStatusBarAppearance](https://developer.apple.com/documentation/bundleresources/information-property-list/uiviewcontrollerbasedstatusbarappearance), [Apple: UIWhitePointAdaptivityStyle](https://developer.apple.com/documentation/bundleresources/information-property-list/uiwhitepointadaptivitystyle), checked 2026-12-01)

## Related

- [plutil](plutil.md): convert, edit and lint the file from Terminal
- [Spotlight search](spotlight.md): `CoreSpotlightContinuation` in use
- [Extension activation rules and input handling](nsextensioncontext.md): the activation rule and the principal class
- [Status bar and home indicator preferences](system-chrome-preferences.md): the status bar key in code
- [NSUserActivity](nsuseractivity.md): the activity types declared in `Info.plist`
- [Home Screen quick actions](quick-actions.md): static quick actions in `Info.plist`
- [Biometric authentication with LAContext](lacontext.md): the Face ID usage key
- [Speech recognition](sfspeechrecognizer.md): transcribing speech with the Speech framework
