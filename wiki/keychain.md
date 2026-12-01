---
type: api
title: Keychain storage
summary: "Store passwords, keys and other credentials in the keychain with SecItemAdd, and report the error when a write fails."
aliases: [SecItemAdd, kSecClassInternetPassword, Keychain Services, credential storage, store a password]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-security pp.1266-1268]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Keychain storage

Keychain Services is the book's choice for storing sensitive user data on the device: an encrypted database, which makes it a very secure option from an API perspective. Notes, cryptographic keys, certificates and identifiers are good candidates [@tech-security p.1266]. The sample's keychain calls (`SecItemAdd` and the `kSec…` keys) use no UI framework; the book wraps them in a SwiftUI form [@tech-security pp.1266-1268].

## When to use

- If the app stores a password, key, certificate or other secret locally → put it in the keychain. [@tech-security p.1266]
- If a screen should only show sensitive data after the user proves who they are → gate it with [Biometric authentication with LAContext](lacontext.md). The two do different jobs: this page stores, that one asks. [@tech-security pp.1266-1268]
- For the principles around what to store at all, see [Privacy principles and permissions](privacy-principles.md). [@tech-security p.1266]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `SecItemAdd(_:_:)` | function | Adds the item described by a `CFDictionary`; returns an `OSStatus` | [@tech-security p.1268] |
| `kSecClass` | attribute key | The item class | [@tech-security p.1267] |
| `kSecClassInternetPassword` | class value | An internet password, used with a server | [@tech-security p.1267] |
| `kSecAttrServer` | attribute key | The server or domain the credential belongs to | [@tech-security p.1268] |
| `kSecAttrAccount` | attribute key | The account name | [@tech-security p.1268] |
| `kSecValueData` | attribute key | The secret as `Data` | [@tech-security p.1268] |
| `errSecSuccess` | status | The `OSStatus` that means the add worked | [@tech-security p.1268] |

## Example

Describe the failures and the credential type [@tech-security p.1266]; [full listing](../raw/chapters/tech-security.md#p1266).

```swift
// Adapted from [@tech-security p.1266]
enum KeychainAdditionError: Error {
    case invalidData
    case osError(status: OSStatus)
}

struct UserLoginInfo {
    var accountName: String
    var password: String
    // …
    static let serviceDomain = "www.bestinclassiosapp.com"
}
```

Then build the dictionary, call `SecItemAdd` and throw when the status is not `errSecSuccess`. The book's `addToKeychain()` sits on the form view, which this listing leaves out [@tech-security pp.1267-1268]; [full listing](../raw/chapters/tech-security.md#p1267).

```swift
// Adapted from [@tech-security pp.1267-1268]
private func addToKeychain() throws {
    guard let passwordData = userData.password.data(using: String.Encoding.utf8),
          userData.accountName.count > 2 else {
        return
    }
    let name = userData.accountName

    let credentialInfo: [String: Any] = [kSecClass as String: kSecClassInternetPassword,
                                kSecAttrServer as String: UserLoginInfo.serviceDomain,
                                kSecAttrAccount as String: name,
                                kSecValueData as String: passwordData]

    let keychainAdditionStatus = SecItemAdd(credentialInfo as CFDictionary, nil)

    guard keychainAdditionStatus == errSecSuccess else {
        throw KeychainAdditionError.osError(status: keychainAdditionStatus)
    }
    result = "Credentials added to keychain!"
}
```

The view calls the function in a `do`/`catch` and shows `error.localizedDescription` in a status row; on success the function sets that row's `result` text [@tech-security pp.1267-1268].

## Gotchas

- The guard returns without throwing when the password cannot become UTF-8 data or the account name has two characters or fewer, so the view shows no error in that case. `KeychainAdditionError.invalidData` is declared but the printed code never throws it. [@tech-security pp.1266-1268]
- The sample's status row shows `error.localizedDescription` of the thrown error. Whether that text carries the `OSStatus` is not shown. [@tech-security pp.1267-1268]
- The sample collects the password in a plain `TextField`. The pages do not comment on that. [@tech-security p.1267]
- **Not in the book:** reading, updating and deleting items, what happens when the item already exists, and which accessibility attribute to set. The pages print only `SecItemAdd`. [@tech-security pp.1266-1268]
- **Not in the book:** whether Keychain Services needs a capability or entitlement, such as a keychain sharing group. [@tech-security pp.1266-1268]

## Since the book

- **Book gap:** Read items with `SecItemCopyMatching(_:_:)`, change them with `SecItemUpdate(_:_:)` and remove them with `SecItemDelete(_:)`. `SecItemAdd` fails with `errSecDuplicateItem` when an item with the same primary attributes exists; Apple says to update the existing item rather than add a new one. ([Apple: Updating and deleting keychain items](https://developer.apple.com/documentation/security/updating-and-deleting-keychain-items), [Apple: SecItemCopyMatching](https://developer.apple.com/documentation/security/secitemcopymatching(_:_:)), [Apple: errSecDuplicateItem](https://developer.apple.com/documentation/security/errsecduplicateitem), checked 2026-12-01)
- **Book gap:** Set `kSecAttrAccessible` to the most restrictive value that meets the app's needs. ([Apple: kSecAttrAccessible](https://developer.apple.com/documentation/security/ksecattraccessible), checked 2026-12-01)
- **Book gap:** No capability is needed for the app's own items: every app belongs to a keychain access group named after its app ID, so its items stay private. To share items between your apps, turn on the Keychain Sharing capability (or use an app group) in each app. ([Apple: Sharing access to keychain items among a collection of apps](https://developer.apple.com/documentation/security/sharing-access-to-keychain-items-among-a-collection-of-apps), checked 2026-12-01)

## Related

- [Privacy principles and permissions](privacy-principles.md): what to collect and store at all
- [Biometric authentication with LAContext](lacontext.md): gating a screen behind Face ID, Touch ID or the passcode
- Checklists that use this page: [Privacy and security checklist](privacy-and-security-checklist.md)
