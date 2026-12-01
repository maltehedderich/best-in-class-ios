---
type: source
id: journal-plist-keys
title: "Property List Keys"
book: journal
pages: [1430, 1435]
frameworks: []
ingested: 2026-11-30
---

# Property List Keys

Raw text: [raw/chapters/journal-plist-keys.md](../raw/chapters/journal-plist-keys.md) · Digest: [meta/digests/journal-plist-keys.json](../meta/digests/journal-plist-keys.json)

## Summary

Info.plist property list keys are dictionary-style metadata that iOS frameworks read at runtime, and some of them crash the app when absent. The Journal entry lists thirteen lesser-known keys with value types and purposes, covering Spotlight continuation, Siri app names, status bar and True Tone behavior, document handling, bundle naming, share extensions and the export-compliance prompt. It also shows how to find keys in Xcode and how to scope a key to one platform or device. It assumes familiarity with Xcode projects and app extensions.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- Property list keys are key-value metadata in info.plist that frameworks read at runtime, and a missing key such as a hardware privacy key can crash the app. [@journal-plist-keys p.1430]
- Debug and release builds can use separate plist files through Xcode build settings. [@journal-plist-keys p.1431]
- Keys such as ITSAppUsesNonExemptEncryption, NSExtensionPrincipalClass and CFBundleShortVersionString save work in App Store Connect, extensions and Settings screens. [@journal-plist-keys pp.1433-1434]
- A key can target one platform or device with a suffix after the key name. [@journal-plist-keys p.1435]

## Section map

| Section | Page |
|---|---|
| [CoreSpotlightContinuation](../raw/chapters/journal-plist-keys.md#p1431) | 1431 |
| [INAlternativeAppNames](../raw/chapters/journal-plist-keys.md#p1431) | 1431 |
| [UIViewControllerBasedStatusBarAppearance](../raw/chapters/journal-plist-keys.md#p1431) | 1431 |
| [UIWhitePointAdaptivityStyle](../raw/chapters/journal-plist-keys.md#p1432) | 1432 |
| [UIViewControllerBasedStatusBarAppearance](../raw/chapters/journal-plist-keys.md#p1432) | 1432 |
| [LSSupportsOpeningDocumentsInPlace](../raw/chapters/journal-plist-keys.md#p1432) | 1432 |
| [CFBundleDisplayName](../raw/chapters/journal-plist-keys.md#p1432) | 1432 |
| [CFBundleIdentifier](../raw/chapters/journal-plist-keys.md#p1433) | 1433 |
| [CFBundleShortVersionString](../raw/chapters/journal-plist-keys.md#p1433) | 1433 |
| [NSExtensionActivationRule](../raw/chapters/journal-plist-keys.md#p1433) | 1433 |
| [NSExtensionPrincipalClass](../raw/chapters/journal-plist-keys.md#p1433) | 1433 |
| [UIDocumentPickerModes](../raw/chapters/journal-plist-keys.md#p1434) | 1434 |
| [NSExtensionJavaScriptPreprocessingFile](../raw/chapters/journal-plist-keys.md#p1434) | 1434 |
| [ITSAppUsesNonExemptEncryption](../raw/chapters/journal-plist-keys.md#p1434) | 1434 |
| [.plist Pro](../raw/chapters/journal-plist-keys.md#p1434) | 1434 |

## Notes

- UIViewControllerBasedStatusBarAppearance is listed twice with identical text. [@journal-plist-keys pp.1431-1432]
- The platform syntax is given as key-platform~device, but the only example is UISupportedInterfaceOrientations~ipad, which has no platform part. [@journal-plist-keys pp.1434-1435]
- The text prints "propety list key" in the syntax line, and "Array or strings" for UIDocumentPickerModes. [@journal-plist-keys pp.1434-1435]

## Derived pages

<!-- generated:derived -->
- [Extension activation rules and input handling](../wiki/nsextensioncontext.md) (updated) · api · pp.1433-1434
- [Info.plist keys](../wiki/info-plist-keys.md) (updated) · api · pp.1430-1435
- [Status bar and home indicator preferences](../wiki/system-chrome-preferences.md) (updated) · api · pp.1431-1432
<!-- /generated:derived -->
