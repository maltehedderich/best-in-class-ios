---
type: topic
title: What the book covers and what it leaves out
summary: "The five parts, the standard chapter layout, and the frameworks the book does not cover at all (ARKit, CarPlay, HomeKit, Apple Pay and others). Say so when a question falls outside."
aliases: [out of scope frameworks, not covered, ARKit, CarPlay, HomeKit, Apple Pay, Wallet, MusicKit, Catalyst, AirPlay, chapter layout, how to use these books]
domains: [general]
frameworks: []
platforms: [iphone, ipad]
sources: [intro-welcome pp.5-8, intro-how-to-use pp.8-14, intro-scope pp.14-15, a11y-voiceover p.50, design-color p.541]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# What the book covers and what it leaves out

*A Best-in-Class iOS App* comes in five parts (accessibility, design, user experience, iOS technologies and frameworks, and general tips) and is organized to be dipped into for the task at hand, though it can also be read in order [@intro-how-to-use p.8]. Its introduction also names the major frameworks it leaves out [@intro-scope p.14]. Open this page when a question may fall outside the book, or to find the part that holds a topic. The wiki is built from the May 2025 edition, which predates iOS 26.

## Rules

- If the question is about a framework on the out-of-scope list below → say that the book does not cover it, and keep anything you add apart from the wiki's cited advice. [@intro-scope pp.14-15]
- If a framework is not on the list and no wiki page covers it → do not assume the book has it. The list names major frameworks only, and a single API may be missing even from a framework the book teaches. [@intro-scope p.14]
- If a topic is missing from the part where you expected it → look in a related part. A topic that spans areas is filed in one of them: Dynamic Type concerns text controls as much as accessibility. [@intro-how-to-use pp.11-12]
- Expect SwiftUI and UIKit side by side. The book covers both because some things cannot be done in SwiftUI, and UIKit fills the gap. [@intro-how-to-use p.11]
- Treat design, user experience and accessibility as part of the answer, not as extras: the book holds that knowing the APIs is never enough for a great app. [@intro-how-to-use pp.9-10]
- Read the book's "design" broadly: how the app looks and feels, the emotions it evokes, the technology it uses, and the way it uses an API. [@intro-welcome p.7]
- Treat the book as versioned software: the author revises it every year as frameworks and tooling ship, and the out-of-scope list may change between editions. [@intro-scope p.15]

## How it works

The five parts, as p.8 lists them, with the goal the author gives each on p.10, where a diagram also gives them other names [@intro-how-to-use p.8; @intro-how-to-use p.10]:

| Part | Name in the p.10 diagram | What it is for | Hub |
|---|---|---|---|
| Accessibility | Accessibility | Bringing the app to everyone | [Accessibility](accessibility.md) |
| Design | Design | Press coverage and users' love, together with UX | [Design](design.md) |
| User Experience | U.X. | Press coverage and users' love, together with Design | [User experience](user-experience.md) |
| iOS Technologies and Frameworks | APIs & Tech | Getting Apple's attention; holds the core iOS topics the author expects most readers to start with | [Technologies](technologies.md) |
| General Tips | Toolbelt Know-How | Being ready for roadblocks; the book also calls it the tips journal | [Developer tooling](developer-tooling.md) |

- Nearly 40% of the series is about design and user experience. [@intro-how-to-use p.13]
- The author calls design likely the most important thing, though not the only one, and the book is primarily about design, in a broad sense. He learned it from his own early apps: they solved real problems but fell flat after launch, with hidden gestures as the only navigation, colors that felt off and features users expect from an iOS app missing. [@intro-welcome p.7]
- The book treats an app as more than an iPhone app: the same binary may run on iOS, iPadOS, tvOS, macOS, visionOS and watchOS. [@intro-welcome p.6]

Almost every chapter has the same three parts; some topics, design topics among them, are long-form chapters instead [@intro-how-to-use pp.8-9; @intro-how-to-use p.12]:

| Part of a chapter | What it holds |
|---|---|
| Introduction | One or two paragraphs on the topic |
| How it Works | A refresher on the API or topic for readers who need one; in some chapters this is most of the content |
| Tips | A bullet-list breakdown of APIs, properties and techniques, where the book shows how far an API can go |

Many chapters then close with a recap: "Three Key Takeaways" in VoiceOver, three numbered lessons [@a11y-voiceover p.50], and "The TL;DR" in Color, a Design chapter [@design-color p.541]. Each chapter's source card restates its recap.

- The series is not a tutorial, though it has plenty of code samples. [@intro-how-to-use p.9]
- It expects programming knowledge and teaches how to use Apple's APIs well, not how to program. [@intro-how-to-use p.13]

The out-of-scope list, sorted here by name; the book prints it as one list of 17 entries:

| Left out | Page |
|---|---|
| AirPlay, Apple News Format, Apple Pay, ARKit, Bonjour, Business Chat, CarPlay, Catalyst, Exposure Notifications, MusicKit | [@intro-scope p.14] |
| Game frameworks, one entry: Apple Arcade, Game Center, Games, SceneKit, SpriteKit | [@intro-scope p.14] |
| One entry: CareKit, ClassKit, HealthKit, ResearchKit | [@intro-scope p.14] |
| HomeKit, iBeacon, Keyboard Extensions, Wallet and PassKit | [@intro-scope p.15] |
| Game Center, a second time as its own entry | [@intro-scope p.15] |

## Pitfalls

- The list leaves frameworks out as subjects of their own; it does not promise the names never appear. [@intro-scope p.14] HealthKit authorization, for one, is on [Privacy principles and permissions](privacy-principles.md).
- Keyboard Extensions (custom keyboards) are out of scope. [@intro-scope p.15] Hardware keyboards are not: see [Hardware keyboard support](hardware-keyboard-support.md).
- The introduction contradicts itself on the reader: p.12 assumes iOS experience for technical topics, while p.13 assumes nothing beyond knowing how to program. [@intro-how-to-use pp.12-13]
- The book calls SwiftUI young and missing pieces that UIKit fills; read that as the state of SwiftUI when the edition was written. [@intro-how-to-use p.11]
- **Not in the book:** the introduction names no iOS version and no date for the text; it says only that this is the shortest version of the series and that it grows every year. [@intro-scope p.15]

## Since the book

- **iOS 26, iOS 27:** Two major releases followed the book: iOS 26 redesigned bars, materials and icons around Liquid Glass, and iOS 27 followed; on the check date Apple's release notes list iOS & iPadOS 27.2 as the newest release, with 27.3 in beta. Pages with `currency: updated` or `superseded` say what changed for their subject. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: iOS & iPadOS Release Notes](https://developer.apple.com/documentation/ios-ipados-release-notes), [Apple: iOS & iPadOS 27.2 Release Notes](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_2-release-notes), checked 2026-12-01)

## Related

- [Accessibility](accessibility.md): Book One, from VoiceOver to Dynamic Type
- [Design](design.md): Book Two, the design process and visual design
- [User experience](user-experience.md): Book Three, flows, input and interaction
- [iOS technologies and frameworks](technologies.md): Book Four, the iOS frameworks the book does cover
- [Developer tooling](developer-tooling.md): the Journal's tips and the testing tools from the other books
- [iPad](ipad.md): the iPad advice from every part in one place
- [Privacy principles and permissions](privacy-principles.md): where a HealthKit authorization question lands
- [Hardware keyboard support](hardware-keyboard-support.md): keyboards the book covers, unlike keyboard extensions
