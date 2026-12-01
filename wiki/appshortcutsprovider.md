---
type: api
title: AppShortcutsProvider
summary: One provider lists the app's shortcuts with their phrases, short titles and symbols. Set a tile color and advertise shortcuts with a Siri tip.
aliases: [AppShortcutsProvider, AppShortcut, shortcutTileColor, SiriTipView, ShortcutsLink, shortcut phrases]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-siri-shortcuts pp.1295-1298, tech-siri-shortcuts pp.1301-1303, tech-siri-shortcuts pp.1305-1307]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# AppShortcutsProvider

`AppShortcutsProvider` is the protocol of the one struct that hands your [intents](appintent.md) to the system. You never create an instance: the framework finds the conforming type and uses the shortcuts it lists everywhere, from Spotlight to the Action Button [@tech-siri-shortcuts pp.1295-1297].

## When to use

- If an intent should be reachable by phrase, in Spotlight and in the Shortcuts app → list it in the provider's `appShortcuts` as an `AppShortcut`. [@tech-siri-shortcuts pp.1295-1296]
- If the app has several shortcuts → return them in the order you want them shown; the system mirrors it. [@tech-siri-shortcuts p.1305]
- If the Shortcuts tile should match your branding → set `shortcutTileColor`. [@tech-siri-shortcuts p.1301]
- If users should learn the shortcuts exist → show a `SiriTipView`; to link to all the app's actions in the Shortcuts app, use `ShortcutsLink()`. [@tech-siri-shortcuts pp.1306-1307]

## Setup

- Have one struct adopt `AppShortcutsProvider`; the system sees it automatically. [@tech-siri-shortcuts p.1298]
- Keep to 10 App Shortcuts. [@tech-siri-shortcuts p.1305]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `AppShortcutsProvider` | protocol | Marks the struct that vends the shortcuts | [@tech-siri-shortcuts p.1295] |
| `appShortcuts` | static property | Supplies the `AppShortcut` values; the book says a result builder and also prints an array | [@tech-siri-shortcuts p.1297; @tech-siri-shortcuts p.1305] |
| `AppShortcut(intent:phrases:shortTitle:systemImageName:)` | initializer | One shortcut: the intent, spoken phrases, a short title and an SF Symbol | [@tech-siri-shortcuts pp.1295-1296] |
| `.applicationName` | interpolation in a phrase | Puts the app's name in the phrase | [@tech-siri-shortcuts p.1296] |
| `shortcutTileColor` | static property, `ShortcutTileColor` | The tile color in the Shortcuts app | [@tech-siri-shortcuts p.1302] |
| `ShortcutTileColor` | enum | Only Apple's cases: `red`, `orange`, `tangerine`, `yellow`, `lime`, `teal`, `lightBlue`, `blue`, `navy`, `grape`, `purple`, `pink`, `grayBlue`, `grayGreen`, `grayBrown` | [@tech-siri-shortcuts pp.1302-1303] |
| `SiriTipView(intent:isVisible:)` | SwiftUI view | A tip that displays and dismisses itself; the binding controls it from code | [@tech-siri-shortcuts pp.1306-1307] |
| `SiriTipUIView` | UIKit view | The UIKit counterpart; no sample | [@tech-siri-shortcuts p.1307] |
| `ShortcutsLink()` | SwiftUI view | A link to the app's actions in the Shortcuts app | [@tech-siri-shortcuts p.1307] |
| `ShortcutsUIButton` | UIKit view | The UIKit counterpart; no sample | [@tech-siri-shortcuts p.1307] |

## Example

The provider next to the intent it vends: a phrase with the app's name, a short title and a speaker symbol [@tech-siri-shortcuts pp.1295-1296]; [full listing](../raw/chapters/tech-siri-shortcuts.md#p1295).

```swift
// Adapted from [@tech-siri-shortcuts pp.1295-1296]
struct IntentProvider: AppShortcutsProvider {
    static var appShortcuts: [AppShortcut] {
        AppShortcut(intent: SayPhraseIntent(),
                    phrases: ["Say a Phrase in \(.applicationName)."],
                    shortTitle: "Speak Phrase",
                    systemImageName: "speaker.wave.2.fill")
    }
}
```

The tile color goes in the same provider, and the tip sits in a view [@tech-siri-shortcuts p.1302; @tech-siri-shortcuts pp.1306-1307]:

```swift
static var shortcutTileColor: ShortcutTileColor {
    return .lightBlue
}

SiriTipView(intent: SayPhraseIntent(),
            isVisible: $hasSeenTip)
```

The ordering recap on p.1305 returns an array literal from the same property [@tech-siri-shortcuts p.1305]:

```swift
static var appShortcuts: [AppShortcut] {
        return [AppShortcut(intent: SayPhraseIntent(),
                            phrases: ["Say a Phrase in \(.applicationName)."],
                            shortTitle: "Speak Phrase",
                            systemImageName: "speaker.wave.2.fill")]
}
```

## Gotchas

- The book says `appShortcuts` is not an array but a result builder that supplies `AppShortcut` instances, while its p.1305 recap returns an array literal from it with `return`. Both are printed; the book does not choose. [@tech-siri-shortcuts p.1297; @tech-siri-shortcuts p.1305]
- The first sample on p.1295 lists the `AppShortcut` with no `return` and no brackets, the form that fits a result builder. [@tech-siri-shortcuts pp.1295-1296]
- The tile color has to be a `ShortcutTileColor` case. A color from your asset catalog does not work. [@tech-siri-shortcuts p.1302]
- The book thinks it is probably a good idea to return a new shortcut first, unless the existing ones stay more relevant. [@tech-siri-shortcuts p.1305]
- A shortcut shows up in Spotlight by its phrase or by the app's name. [@tech-siri-shortcuts p.1297]
- The tip's automatic style adapts to light and dark mode; you can also fix one. [@tech-siri-shortcuts p.1307]
- Users can open the app and ask Siri "what can I do here?"; it lists the provided App Shortcuts. [@tech-siri-shortcuts p.1307]
- The book lists many places a shortcut can run, among them Spotlight, the Action Button on supported devices, the Shortcuts app, Apple Watch and HomePod. [@tech-siri-shortcuts pp.1296-1297]
- **Not in the book:** how to write more than one phrase, or phrases with parameters; the sample has one phrase without parameters. [@tech-siri-shortcuts pp.1295-1296]
- **Not in the book:** the argument that picks a light or dark style for `SiriTipView`, and any sample of `SiriTipUIView` or `ShortcutsUIButton`. [@tech-siri-shortcuts p.1307]

## Since the book

- **HIG:** Put the most generally useful shortcuts first; once people use them, the system reorders them to favor the ones they use most. ([Apple: App Shortcuts (HIG)](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts), checked 2026-12-01)
- **Book gap:** Apple declares `appShortcuts` as `[AppShortcut]` marked with the `AppShortcutsBuilder` result builder, the declaration both printed forms meet. ([Apple: appShortcuts](https://developer.apple.com/documentation/appintents/appshortcutsprovider/appshortcuts), [Apple: AppShortcutsBuilder](https://developer.apple.com/documentation/appintents/appshortcutsbuilder), checked 2026-12-01)
- **Book gap:** `phrases` takes an array of `AppShortcutPhrase`, so a shortcut can have several phrases, each including the app's name. For a shortcut with a preconfigured parameter, use `init(intent:phrases:shortTitle:systemImageName:parameterPresentation:)`; Apple's `AppShortcutsProvider` reference lists `updateAppShortcutParameters()` under updating stored parameters, without describing it. ([Apple: AppShortcut](https://developer.apple.com/documentation/appintents/appshortcut), [Apple: AppShortcutsProvider](https://developer.apple.com/documentation/appintents/appshortcutsprovider), [Apple: init(intent:phrases:shortTitle:systemImageName:parameterPresentation:)](https://developer.apple.com/documentation/appintents/appshortcut/init%28intent:phrases:shorttitle:systemimagename:parameterpresentation:%29), [Apple: App Shortcuts (HIG)](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts), checked 2026-12-01)
- **Book gap:** Fix the tip's style with `siriTipViewStyle(_:)` (`automatic`, `light`, `dark`). A `SiriTipView` shows an empty view unless its intent is used in an `AppShortcut`. In UIKit, create `SiriTipUIView(style:)` and call `setIntent(intent:)` before showing it; `ShortcutsUIButton(style:)` is the link button. ([Apple: SiriTipView](https://developer.apple.com/documentation/appintents/siritipview), [Apple: siriTipViewStyle(_:)](https://developer.apple.com/documentation/swiftui/view/siritipviewstyle%28_:%29), [Apple: SiriTipViewStyle](https://developer.apple.com/documentation/appintents/siritipviewstyle), [Apple: SiriTipUIView](https://developer.apple.com/documentation/appintents/siritipuiview), [Apple: ShortcutsUIButton](https://developer.apple.com/documentation/appintents/shortcutsuibutton), checked 2026-12-01)

## Related

- [App Shortcuts](app-shortcuts.md): when an action should be a shortcut, ordering and the limit of ten
- [AppIntent](appintent.md): the intent each shortcut runs
- Playbooks that use this page: [Surface app content across the system](surface-app-content.md)
