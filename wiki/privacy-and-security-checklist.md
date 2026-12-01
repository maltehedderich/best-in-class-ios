---
type: checklist
title: Privacy and security checklist
summary: "Checks: permissions re-checked on use, tracking explained and switchable, content types on inputs, secrets in the keychain, sensitive screens gated, URLs validated."
aliases: [privacy review, security review, privacy audit]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-security pp.1257-1275, tech-url-schemes pp.1414-1415, tech-safari p.1290]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Privacy and security checklist

Run this against an app's code and its settings screens before a release, and again whenever it adds a permission, a third-party SDK or a URL scheme. The book's frame for the review: all user data is data to protect, not just some of it [@tech-security p.1275].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app on a device or in the Simulator; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Collecting data

- [ ] The app asks for only the data it needs, and takes it only after the user grants permission. [@tech-security p.1261] → [Privacy principles and permissions](privacy-principles.md)
- [ ] Work that can run on the device runs there, instead of sending the data to a server. [@tech-security pp.1260-1261] → [Privacy principles and permissions](privacy-principles.md)
- [ ] Every third-party SDK, analytics above all, was audited before it went in. [@tech-security pp.1273-1274] → [Privacy principles and permissions](privacy-principles.md)
- [ ] Each data point the app collects has been questioned; a generated identifier stands in where an email address is not needed. [@tech-security p.1274] → [Privacy principles and permissions](privacy-principles.md)
- [ ] People control all of their data in the app and can export it. **Not in the book:** how to build the export; see [Privacy principles and permissions](privacy-principles.md). [@tech-security p.1275] → [Privacy principles and permissions](privacy-principles.md)

### Permissions

- [ ] Every use of a protected API (location, health data, contacts, photos, camera, microphone and the rest) checks the authorization state first, even when access was granted before. [@tech-security p.1260; @tech-security p.1262] → [Privacy principles and permissions](privacy-principles.md)
- [ ] The authorization state is checked again on every read and write of the data. [@tech-security pp.1263-1264] → [Privacy principles and permissions](privacy-principles.md)
- [ ] The app checks the permission during launch without prompting right away. [@tech-security pp.1262-1263] → [Privacy principles and permissions](privacy-principles.md)
- [ ] **Consider:** The authorization check sits in its own function, since the app uses it often; the author finds that helps. [@tech-security p.1262] → [Privacy principles and permissions](privacy-principles.md)
- [ ] The prompt appears where the feature needs the data, together with the reason. [@tech-security p.1263] → [Privacy principles and permissions](privacy-principles.md)
- [ ] Each prompt gives its context, as in the book's examples: it says so when access was lost, and on a first request it names the data and says where it stays. [@tech-security p.1263] → [Privacy principles and permissions](privacy-principles.md)
- [ ] **Run:** After a permission is turned off in Settings under Privacy and Security, the app notices it on return and explains the lost access in context. [@tech-security p.1260; @tech-security p.1263] → [Privacy principles and permissions](privacy-principles.md)
- [ ] **Consider:** If the app needs the user's location only for a moment, it uses the location button, `LocationButton` in SwiftUI or `CLLocationButton` in UIKit, which the book names as an easy, private way to get it. **Not in the book:** a sample; see [Privacy principles and permissions](privacy-principles.md). [@tech-security p.1259] → [Privacy principles and permissions](privacy-principles.md)

### Tracking

- [ ] If the app tracks anything, it asks the user first, says clearly what it collects, links a privacy policy people can read, and makes opting out easy. [@tech-security p.1262] → [Privacy principles and permissions](privacy-principles.md)
- [ ] The app explains exactly what it tracks, beyond the App Store privacy details. [@tech-security pp.1264-1265] → [Privacy principles and permissions](privacy-principles.md)
- [ ] The app's settings have a tracking screen that shows what is tracked, a switch per field, and one button that turns all tracking off. [@tech-security pp.1264-1265] → [Privacy principles and permissions](privacy-principles.md)

### Web content

- [ ] No `SFSafariViewController` is hidden or kept in the background to watch browsing events; the App Store Review Guidelines forbid it, and the app gets rejected. [@tech-safari p.1290] → [In-app browsing with Safari](safari-view-controller.md)

### Text input

- [ ] Every text input whose content has a type sets it, `textContentType` in UIKit and `.textContentType(_:)` in SwiftUI, so privacy features such as Hide My Email and Password AutoFill work. [@tech-security p.1265] → [Text content types](text-content-types.md)

### Stored secrets

- [ ] Passwords, cryptographic keys, certificates and other sensitive data stored on the device go in the keychain. **Not in the book:** reading, updating or deleting a keychain item; see [Keychain storage](keychain.md). [@tech-security p.1266] → [Keychain storage](keychain.md)
- [ ] A keychain write compares the `OSStatus` from `SecItemAdd` with `errSecSuccess` and reports the failure. [@tech-security p.1268] → [Keychain storage](keychain.md)

### Sensitive screens

- [ ] **Consider:** A screen with data people would not want in plain view, such as bank transactions or a locked note, stays covered until Local Authentication succeeds; the book's sample suggests a blur view. [@tech-security p.1268; @tech-security p.1270] → [Biometric authentication with LAContext](lacontext.md)
- [ ] `Info.plist` has `NSFaceIDUsageDescription` with the reason the app uses Face ID. [@tech-security p.1269] → [Biometric authentication with LAContext](lacontext.md)
- [ ] **Consider:** If the app uses Face ID exclusively, a button starts the scan, so the user decides when it happens; the book says a button helps. [@tech-security p.1273] → [Biometric authentication with LAContext](lacontext.md)
- [ ] When the app goes to the background, the cover goes back up, so the app switcher does not reveal the content. **Not in the book:** the code for it; see [Biometric authentication with LAContext](lacontext.md). [@tech-security p.1273] → [Biometric authentication with LAContext](lacontext.md)
- [ ] **Run:** Opening the screen shows the cover and the authentication prompt (a passcode prompt in the Simulator), and the content appears only after success. **Not in the book:** what to show after a failed attempt; see [Biometric authentication with LAContext](lacontext.md). [@tech-security pp.1272-1273] → [Biometric authentication with LAContext](lacontext.md)
- [ ] **Run:** With the screen open, send the app to the background and open the app switcher: it shows the cover, not the content. [@tech-security p.1273] → [Biometric authentication with LAContext](lacontext.md)

### Incoming URLs

- [ ] Every URL the app handles is checked for malformation, and each of its parameters is validated before the app acts on it. [@tech-url-schemes p.1414] → [Custom URL schemes](custom-url-schemes.md) · [Handling incoming URLs](url-scheme-handling.md)
- [ ] No URL, including ones the app never documented, can do damage or reach user data. [@tech-url-schemes p.1414] → [Custom URL schemes](custom-url-schemes.md)
- [ ] No URL scheme deletes or removes an account; the book advises against such schemes, since anyone could call them. [@tech-url-schemes p.1414] → [Custom URL schemes](custom-url-schemes.md)

## Since the book

- **iOS 17:** The text input item: `UITextContentType` gained birthdate and card types (`birthdate`, `creditCardExpiration`, `creditCardSecurityCode` and others), so more inputs now have a type to set. See [Text content types](text-content-types.md). ([Apple: UITextContentType](https://developer.apple.com/documentation/uikit/uitextcontenttype), checked 2026-12-01)
- **Apple docs:** The Incoming URLs items: a reverse DNS identifier does not stop other apps from registering the same scheme and handling its links; Apple strongly recommends Universal Links for links that belong to your website. See [Custom URL schemes](custom-url-schemes.md). ([Apple: Defining a custom URL scheme for your app](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app), checked 2026-12-01)

## Related

- [Privacy principles and permissions](privacy-principles.md): the four pillars, permission checks, tracking controls, SDK audits
- [Keychain storage](keychain.md): storing credentials with `SecItemAdd`
- [Biometric authentication with LAContext](lacontext.md): covering a screen until Face ID, Touch ID or the passcode succeeds
- [Text content types](text-content-types.md): the content types that turn on AutoFill and Hide My Email
- [Custom URL schemes](custom-url-schemes.md): treating every incoming URL as untrusted
- [Handling incoming URLs](url-scheme-handling.md): where the parsing and validation code runs
- [In-app browsing with Safari](safari-view-controller.md): showing web pages without building a browser of your own, and what the App Store forbids
- [Notification checklist](notification-checklist.md): the notification permission, reviewed on its own
- [Choose and build a deep-link strategy](deep-linking.md): choosing between URL schemes and Universal Links, step by step
