---
type: tool
title: Accessibility shortcuts for testing
summary: "Map a triple press of the side button to the features you test most, add the accessibility controls to Control Center, and toggle settings by voice."
aliases: [Accessibility Shortcut, triple-click side button, Control Center accessibility controls, Siri Shortcuts for accessibility]
domains: [accessibility, tooling]
frameworks: []
platforms: [iphone, ipad]
sources: [a11y-shortcuts pp.378-384]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility shortcuts for testing

iOS can switch accessibility technologies on and off without a trip to Settings, a feature flip or hard-coded paths. Three routes exist: the triple-press Accessibility Shortcut, Control Center buttons and Siri Shortcuts. [@a11y-shortcuts pp.378-383] The book calls the first its most used testing technique. [@a11y-shortcuts p.380]

## When to use

- If you test accessibility often → make the toggles quick, which makes you test more. [@a11y-shortcuts p.384]
- If you switch between VoiceOver and normal use → put VoiceOver on the triple press. [@a11y-shortcuts pp.379-380]
- If you test a mix of settings regularly → build a Shortcut that sets them together. [@a11y-shortcuts p.383]

## Setup

1. Triple-press shortcut: Settings -> Accessibility -> Accessibility, then the Accessibility Shortcut row. Tick the features you want. [@a11y-shortcuts p.379]
2. Control Center: Settings -> Control Center, then add Accessibility Shortcuts, and Text Size for Dynamic Type. [@a11y-shortcuts pp.380-381]
3. Siri Shortcuts: open the Gallery tab in the Shortcuts app and look at the accessibility section. [@a11y-shortcuts p.383]

## Usage

| Route | How to trigger it | What it offers | Page |
|---|---|---|---|
| Accessibility Shortcut | Triple press of the sleep/wake button; on a device with a home button, triple press that button | A menu of the ticked features, in the book's screenshot Background Sounds, VoiceOver, Switch Control and Voice Control | [@a11y-shortcuts pp.379-380] |
| Control Center | Long press the control's icon in Control Center to view its options; the book's figure shows the Accessibility Shortcuts menu | The same shortcut features, and the Text Size control for Dynamic Type | [@a11y-shortcuts pp.380-382] |
| Siri Shortcuts | Say, for example, "Hey Siri - toggle increase contrast" | The Gallery has toggles such as Toggle VoiceOver, Toggle Voice Control, Toggle AssistiveTouch and Toggle Increase Contrast | [@a11y-shortcuts p.383] |

- Make your own Shortcut for a combination you test often. The book's "Test Type" turns on a large Dynamic Type setting with bold text. [@a11y-shortcuts p.383]
- With VoiceOver running, a three-finger triple tap toggles [Screen Curtain](screen-curtain.md). [@a11y-shortcuts p.382]

## Tips

- Convenient toggles are good for the people who rely on these technologies as well as for developers. [@a11y-shortcuts p.378]
- The book's takeaway: running the app and using the technologies yourself is the best test, and easy toggles leave no excuse to skip it. [@a11y-shortcuts p.384]
- **Not in the book:** the prose says the shortcut menu changes Dynamic Type quickly, but its screenshots list no Dynamic Type entry. Text Size appears only as a separate Control Center control. [@a11y-shortcuts pp.379-381]
- **Not in the book:** the text names the setup path Accessibility -> Accessibility, while the screenshot shows the row named Accessibility Shortcut on the Accessibility screen. [@a11y-shortcuts p.379]
- **Not in the book:** the Control Center menu on p.382 lists Guided Access, which the menu on p.380 does not. The book does not explain the difference. [@a11y-shortcuts pp.380-382]

## Since the book

- **iOS 18:** Control Center is customized in Control Center itself: open it, tap the Add button, then Add a Control, and pick from the controls gallery, which has categories for accessibility, hearing, mobility and vision. ([Apple: Quickly turn accessibility features on or off on iPhone (iOS 18)](https://support.apple.com/guide/iphone/quickly-turn-accessibility-features-on-or-off-iph3e2e31a5/18.0/ios/18.0), [Apple: Use and customize Control Center](https://support.apple.com/guide/iphone/use-and-customize-control-center-iph59095ec58/ios), checked 2026-12-01)
- **Book gap:** Siri turns features on or off without a Shortcut ("Turn off VoiceOver"), and Back Tap, a double or triple tap on the back of iPhone, can open an accessibility feature of your choice. The Accessibility Shortcut setup (Settings > Accessibility > Accessibility Shortcut) and the triple click of the side or Home button are unchanged. ([Apple: Quickly turn accessibility features on or off on iPhone](https://support.apple.com/guide/iphone/quickly-turn-accessibility-features-on-or-off-iph3e2e31a5/ios), [Apple: the same page for iOS 18](https://support.apple.com/guide/iphone/quickly-turn-accessibility-features-on-or-off-iph3e2e31a5/18.0/ios/18.0), checked 2026-12-01)

## Related

- [Screen Curtain](screen-curtain.md): the VoiceOver blackout test, which these shortcuts help start
- [Testing Dynamic Type](dynamic-type-testing.md): which sizes to test once the Text Size control is in reach
- [Test a screen with assistive technologies](test-accessibility.md): the full set of tests these shortcuts serve
- [App Shortcuts](app-shortcuts.md): quick App Intents actions shared by the app, widgets and Siri
