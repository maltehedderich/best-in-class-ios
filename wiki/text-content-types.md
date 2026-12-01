---
type: topic
title: Text content types
summary: "Set a content type on every input that has one. It turns on autofill, one-time codes, the right keyboard and features such as Hide My Email."
aliases: [textContentType, autofill, one-time code, Password AutoFill, Hide My Email, URL keyboard, keyboard type]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-text pp.937-940, tech-security pp.1265-1266, tech-safari pp.1287-1289]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Text content types

A text content type tells iOS what an input field holds, such as a one-time code or a street address. With that meaning, iOS can suggest completions from what it knows, fill the field in, and pick the most fitting keyboard [@ux-text pp.937-938]. The right types also open the privacy features built into iOS to your users, such as Hide My Email, Mail Privacy Protection and Password AutoFill [@tech-security p.1265].

## Rules

- Set a content type on every text input that has one. For almost anything iOS knows about the user, such as a card number or an address, a type probably exists. [@tech-security p.1265; @ux-text pp.938-939]
- In UIKit, set the `textContentType` property; in SwiftUI, apply the `.textContentType(_:)` modifier of the same name. [@ux-text p.939; @tech-security p.1265]
- For a two-factor code field → `oneTimeCode`, so that iOS can fill in the code that just arrived. [@ux-text pp.937-939]
- For sign-in → `username` and `password`; where someone creates a password → `newPassword`. [@ux-text p.939]
- For email, phone and card fields → `emailAddress`, `telephoneNumber`, `creditCardNumber`. [@ux-text p.939]
- If people type a URL, for example to open it in Safari view controller → set the content type and the keyboard type to URL, show a placeholder such as "Enter in URL", turn off autocapitalization, and load the page from the keyboard's default key. [@tech-safari pp.1287-1289]
- In a UIKit URL field, the default key's action is a `UIAction` passed in the text field's `primaryAction` initializer; that listing is on [SFSafariViewController](sfsafariviewcontroller.md). [@tech-safari p.1288]

## How it works

- The system draws on what it knows (names, relationships, locations and more) to make forms, password resets and similar entry faster. [@ux-text p.938]
- The book lists the values in one table; the grouping below is this page's [@ux-text pp.938-939].

| Group | Values | Page |
|---|---|---|
| Web | `URL` | [@ux-text p.938] |
| Names | `namePrefix` (such as Dr.), `name`, `nameSuffix` (such as Jr.), `givenName`, `middleName`, `familyName`, `nickname` | [@ux-text p.938] |
| Work | `organizationName`, `jobTitle` | [@ux-text p.938] |
| Places | `location` (a point of interest, an address or another place identifier), `fullStreetAddress`, `streetAddressLine1`, `streetAddressLine2`, `addressCity`, `addressCityAndState`, `addressState`, `postalCode`, `sublocality`, `countryName` | [@ux-text pp.938-939] |
| Accounts | `username`, `password`, `newPassword`, `oneTimeCode` | [@ux-text p.939] |
| Contact | `emailAddress`, `telephoneNumber` | [@ux-text p.939] |
| Payment | `creditCardNumber` | [@ux-text p.939] |
| Other | `dateTime` (a date, a time or a duration), `flightNumber`, `shipmentTrackingNumber` (parcel or postal tracking) | [@ux-text p.939] |

## Implementation

### SwiftUI

A URL field with the content type, the URL keyboard, no autocorrection or capitalization, and loading on submit [@tech-safari p.1289] ([full listing](../raw/chapters/tech-safari.md#p1289)):

```swift
TextField("", text: $link, prompt: Text("Enter in URL"))
    .textContentType(.URL)
    .keyboardType(.URL)
    .autocorrectionDisabled()
    .textInputAutocapitalization(.never)
    .onSubmit {
        guard let enteredURL = URL(string: link) else {
            print("Invalid URL.")
            return
        }

        self.destination = enteredURL
    }
```

### UIKit

An email field [@tech-security p.1265]:

```swift
let tf = UITextField(frame: .zero)
tf.textContentType = .emailAddress
```

For a URL field, the book lists `.textContentType` and `.keyboardType` set to `URL`, a placeholder (`urlTF.placeholder = "Enter in URL"`), and `.autocapitalizationType` set to `.none` [@tech-safari p.1288].

## Pitfalls

- The "Text that Works" sample sets the type on `label` and on a `Text`, which only display text. Its table describes text input areas, and the security chapter sets the type on a `TextField` and a `UITextField`. Put it on the input. [@ux-text pp.938-939; @tech-security p.1265]
- The security chapter's SwiftUI line has an extra closing parenthesis as printed: `TextField("Email", text: $email))`. [@tech-security p.1265]
- With autocapitalization on, a typed URL can come out as `Http` or `Bestinclassiosapp.com`. That probably won't break loading, but it feels wrong. [@tech-safari p.1288]
- **Not in the book:** p.938 says a content type also makes iOS choose the best keyboard, yet the URL samples set `keyboardType` as well. The pages do not say whether the content type alone is enough. [@ux-text p.938; @tech-safari pp.1288-1289]
- **Not in the book:** what Hide My Email or one-time code filling need beyond the content type; the pages only name the features. [@ux-text pp.937-938; @tech-security p.1265] For Password AutoFill, the website chapter adds a `webcredentials` key to the site association file; see [Universal Links and the site association file](universal-links.md).

## Since the book

- **iOS 17:** `UITextContentType` gained birthdate types (`birthdate`, `birthdateDay`, `birthdateMonth`, `birthdateYear`) and card details (`creditCardExpiration`, `creditCardExpirationMonth`, `creditCardExpirationYear`, `creditCardSecurityCode`, `creditCardName`, `creditCardGivenName`, `creditCardMiddleName`, `creditCardFamilyName`, `creditCardType`); iOS 17.4 added `cellularEID` and `cellularIMEI`, and iOS 27 `cellularIMEI1`, `cellularIMEI2` and `cellularNAL`. ([Apple: UITextContentType](https://developer.apple.com/documentation/uikit/uitextcontenttype), [Apple: birthdate](https://developer.apple.com/documentation/uikit/uitextcontenttype/birthdate), [Apple: creditCardExpiration](https://developer.apple.com/documentation/uikit/uitextcontenttype/creditcardexpiration), [Apple: cellularEID](https://developer.apple.com/documentation/uikit/uitextcontenttype/cellulareid), [Apple: cellularIMEI1](https://developer.apple.com/documentation/uikit/uitextcontenttype/cellularimei1), checked 2026-12-01)
- **Book gap:** By default the system selects the keyboard from the content type, but only in some cases; set `keyboardType` as well to define the keyboard explicitly, for example `username` with the email address keyboard where user names are email addresses. ([Apple: textContentType](https://developer.apple.com/documentation/uikit/uitextinputtraits/textcontenttype), [Apple: Enabling Password AutoFill on a text input view](https://developer.apple.com/documentation/security/enabling-password-autofill-on-a-text-input-view), checked 2026-12-01)
- **Book gap:** Password AutoFill offers an app the credentials of the domains in its Associated Domains entitlement whose site association file it can download, and suggests strong passwords for `newPassword` only in apps with an associated domain; `passwordRules` describes the site's password format. A `oneTimeCode` field shows a code parsed from an SMS in the QuickType bar for up to three minutes, but not if the field uses a custom input view. ([Apple: About the Password AutoFill workflow](https://developer.apple.com/documentation/security/about-the-password-autofill-workflow), [Apple: Enabling Password AutoFill on a text input view](https://developer.apple.com/documentation/security/enabling-password-autofill-on-a-text-input-view), checked 2026-12-01)

## Related

- [Text that works](text-principles.md): the principles behind using the platform's text features
- [Privacy principles and permissions](privacy-principles.md): the privacy pillars that content types help with
- [SFSafariViewController](sfsafariviewcontroller.md): the Safari view a URL field typically feeds, and the UIKit `primaryAction` listing
- Checklists that use this page: [Privacy and security checklist](privacy-and-security-checklist.md)
