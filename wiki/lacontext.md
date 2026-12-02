---
type: api
title: Biometric authentication with LAContext
summary: "Gate a sensitive screen behind Face ID, Touch ID or the passcode with LAContext's evaluatePolicy. Cover the content until it succeeds and again in the background."
aliases: [LAContext, evaluatePolicy, canEvaluatePolicy, NSFaceIDUsageDescription, Local Authentication, Face ID, Touch ID, Optic ID, biometric authentication, blur until authenticated]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-security pp.1268-1273]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Biometric authentication with LAContext

The Local Authentication framework asks the user for Touch ID, Face ID, Optic ID or the device password before your app shows something sensitive. You do not choose the method: the device uses whichever it has [@tech-security p.1268]. The book's use cases are a financial app or a "locked" note [@tech-security p.1268].

## When to use

- If a screen shows data the user would not want in plain view, such as bank transactions → cover it with a blur view (the sample's overlay fills a `Rectangle` with `.thinMaterial`), run the authentication when the screen appears, and remove the blur on success. [@tech-security p.1270; @tech-security p.1272]
- If the app uses Face ID exclusively → it helps to start the authentication from a button. A scan that starts by itself takes the decision away from the user, while with Touch ID the user decides by scanning a finger. [@tech-security p.1273]
- If the app goes to the background → put the blur view back up so the app switcher does not reveal the content. [@tech-security p.1273]
- If the app needs to store a secret rather than gate a screen → use [Keychain storage](keychain.md); Local Authentication only gates access. [@tech-security p.1268]

## Setup

- Add `NSFaceIDUsageDescription` to `Info.plist` with the reason, for example "We'll use Face ID to view your transactions." The app needs a privacy reason to use biometric authentication at all. [@tech-security p.1269] The other keys are on [Info.plist keys](info-plist-keys.md).
- `import LocalAuthentication`. [@tech-security p.1268]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `LAContext` | class | The authentication context | [@tech-security p.1269] |
| `localizedReason` | property of `LAContext` | A reason string; the sample sets "View secure transactions." | [@tech-security p.1269] |
| `canEvaluatePolicy(_:error:)` | method | Tells whether a policy can be evaluated; fills an `NSError` when not | [@tech-security p.1269] |
| `evaluatePolicy(_:localizedReason:)` | async throwing method | Prompts the user; throws when authentication fails | [@tech-security p.1269] |
| `.deviceOwnerAuthenticationWithBiometrics` | policy | The policy `canPerformAuth` checks | [@tech-security p.1269] |
| `.deviceOwnerAuthentication` | policy | The policy `performAuth` evaluates | [@tech-security p.1269] |
| `NSFaceIDUsageDescription` | Info.plist key | The reason shown for Face ID | [@tech-security p.1269] |

## Example

A small class owns the context and exposes two checks [@tech-security pp.1268-1269]; [full listing](../raw/chapters/tech-security.md#p1268).

```swift
// Adapted from [@tech-security pp.1268-1269]
import LocalAuthentication
class BiometricAuth {
    lazy var context: LAContext = {
        var ctx = LAContext()
        ctx.localizedReason = "View secure transactions."
        return ctx
    }()
    func canPerformAuth() -> Bool {
        var error: NSError?
        guard context.canEvaluatePolicy(.deviceOwnerAuthenticationWithBiometrics,
                                        error: &error) else {
            print(error?.localizedDescription ?? "Unable to perform local auth.")
            return false
        }
        return true
    }
    // …
}
```

`performAuth()` is the call that prompts the user. It returns `true` on success [@tech-security p.1269].

```swift
func performAuth() async -> Bool {
    do {
        try await context.evaluatePolicy(.deviceOwnerAuthentication,
                                         localizedReason: "View your recent transactions.")
        return true
    } catch let error {
        print(error.localizedDescription)
        return false
    }
}
```

The view covers its content with a material until `isAuthenticated` is true, and authenticates when it appears [@tech-security p.1272]; [full listing](../raw/chapters/tech-security.md#p1270).

```swift
// Adapted from [@tech-security p.1272]
Form {
    // …
}
// …
.overlay {
    if !isAuthenticated {
        Rectangle()
            .fill(.thinMaterial)
            .ignoresSafeArea()
    }
}
.animation(.easeOut, value: isAuthenticated)
.onAppear {
    Task {
        self.isAuthenticated = await auth.performAuth()
    }
}
```

## Gotchas

- `canPerformAuth` checks the biometrics-only policy, but `performAuth` evaluates `.deviceOwnerAuthentication`, which the prose says uses whichever method the device has. The two checks can disagree, for example on a device without biometrics. The view in the book calls only `performAuth`. [@tech-security p.1268; @tech-security p.1269; @tech-security p.1272]
- In the Simulator the sample shows a passcode prompt. [@tech-security pp.1272-1273]
- The printed `SPFig1View` repeats the "Recent Transactions" and "Last Purchase" sections twice, which looks like a duplicate in the print. The Example above leaves those sections out. [@tech-security pp.1270-1272]
- **Not in the book:** code that covers the content again when the app moves to the background; p.1273 only says to detect the scene change and put the blur back. [@tech-security p.1273]
- **Not in the book:** a Face ID button flow, and what to show when authentication fails. In the sample, a failed attempt leaves the cover in place with no retry. [@tech-security pp.1272-1273]
- **Not in the book:** what `localizedReason` on the context does apart from the reason passed to `evaluatePolicy`; the sample sets both. [@tech-security p.1269]

## Since the book

- **Book gap:** With `.deviceOwnerAuthentication` the system tries biometry first and falls back to the passcode itself; evaluation fails with `passcodeNotSet` when no passcode is set and with `userCancel` when the user cancels. With `.deviceOwnerAuthenticationWithBiometrics`, the fallback button fails the evaluation with `userFallback`, and the app must offer its own alternative, such as a password. Don't store the result of `canEvaluatePolicy(_:error:)`: it can change. ([Apple: LAPolicy.deviceOwnerAuthentication](https://developer.apple.com/documentation/localauthentication/lapolicy/deviceownerauthentication), [Apple: LAPolicy.deviceOwnerAuthenticationWithBiometrics](https://developer.apple.com/documentation/localauthentication/lapolicy/deviceownerauthenticationwithbiometrics), [Apple: canEvaluatePolicy(_:error:)](https://developer.apple.com/documentation/localauthentication/lacontext/canevaluatepolicy(_:error:)), checked 2026-12-01)
- **Book gap:** `localizedReason` on the context is overwritten by the reason passed to `evaluatePolicy(_:localizedReason:reply:)`. In iOS it appears as the dialog's subtitle; keep it short and leave out the app name, which the dialog already shows. ([Apple: localizedReason](https://developer.apple.com/documentation/localauthentication/lacontext/localizedreason), checked 2026-12-01)
- **Book gap:** In SwiftUI, read `scenePhase` from the environment to notice the scene leaving the foreground. A scene in `inactive` may already be visible in the app switcher, so cover the content again when the phase leaves `active`. ([Apple: ScenePhase](https://developer.apple.com/documentation/swiftui/scenephase), [Apple: ScenePhase.inactive](https://developer.apple.com/documentation/swiftui/scenephase/inactive), checked 2026-12-01)

## Related

- [Privacy principles and permissions](privacy-principles.md): permissions and tracking around sensitive data
- [Keychain storage](keychain.md): storing secrets, the other half of protecting credentials
- [Materials and vibrancy](materials-and-vibrancy.md): the material the sample uses for the cover
- [Info.plist keys](info-plist-keys.md): the Face ID usage description among the other keys
- Checklists that use this page: [Privacy and security checklist](privacy-and-security-checklist.md)
