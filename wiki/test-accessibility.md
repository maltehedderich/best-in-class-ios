---
type: playbook
title: Test a screen with assistive technologies
summary: "A test pass in order: VoiceOver with Screen Curtain, the Voice Control overlays, an Inspector audit, the settings toggles and the extreme text sizes."
aliases: [accessibility testing, test with VoiceOver, accessibility QA pass]
domains: [accessibility]
frameworks: []
platforms: [iphone, ipad]
sources: [a11y-mindset pp.19-20, a11y-voiceover pp.36-42, a11y-voice-control pp.100-103, a11y-voice-control pp.110-111, a11y-navigation p.189, a11y-inspector pp.365-372, a11y-inspector pp.376-377, a11y-shortcuts pp.378-383]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Test a screen with assistive technologies

When this playbook is done, you have used a screen the way people who rely on assistive technologies use it: by VoiceOver with the display off, by voice, and under the settings and text sizes they pick, and you have a list of what to fix. The book asks you to test often, by switching the technologies on in the running app instead of through feature flags or hardcoded paths [@a11y-shortcuts p.378], and counts using your own app with VoiceOver, Voice Control or Screen Curtain among the best ways to learn what to support [@a11y-mindset p.19]. Use it on a screen you consider finished, and again after the fixes.

## Before you start

- If a test device has never run Voice Control → download its one-time setup file first, under Settings › Accessibility › Voice Control; step 4 needs it. [@a11y-voice-control p.100]
- If accessibility work on the screen has barely started → do step 4 first: the overlays show missing labels and odd ordering in seconds. Then go back to step 2; the overlays don't replace walking the flows. [@a11y-voice-control p.111]
- If the screen is SwiftUI → in step 5, distrust surprising audit results: compare them with Xcode's own accessibility inspector pane and run on a device. [@a11y-inspector p.365] The clipping that step 7 looks for does not show in the book's SwiftUI version of the demo. [@a11y-inspector p.370]
- If the screen has blur views, animations, custom typefaces or its own text stack → step 6 runs each of those views with the options on. [@a11y-inspector pp.369-370]
- Connecting Accessibility Inspector to a device or the Simulator is on [Accessibility Inspector](accessibility-inspector.md).

## Steps

1. **Put each technology one gesture away.** Tick the features you test on the Accessibility Shortcut screen in Settings › Accessibility; a triple press of the side button (the home button on older devices) then lists them in a menu. [@a11y-shortcuts pp.379-380] Add the Accessibility Shortcuts and Text Size controls to Control Center under Settings › Control Center, and long press a control to see its options. [@a11y-shortcuts pp.380-381] Siri toggles a setting by name ("toggle increase contrast"), and a Shortcut can switch several at once, like the book's "Test Type": a large text size with bold text. [@a11y-shortcuts p.383] **Not in the book:** the prose says the shortcut menu changes Dynamic Type, but its screenshots list no such entry; text size appears only as the separate Text Size control. [@a11y-shortcuts pp.379-381] See [Accessibility shortcuts for testing](accessibility-shortcuts.md).
2. **Learn the VoiceOver gestures.** Knowing them makes testing faster and shows how people really use VoiceOver. [@a11y-voiceover p.36] Start with these: swipe right or left with one finger to move to the next or previous element, double tap to activate, scrub with two fingers (a Z) to go back or dismiss a modal, rotate two fingers for the rotor, triple tap with three fingers for Screen Curtain. [@a11y-voiceover pp.36-37] Another chapter names a different gesture for activating; both versions are under Pitfalls on [VoiceOver gestures](voiceover-gestures.md#pitfalls), with the full list.
3. **Do a real task with VoiceOver and Screen Curtain.** With VoiceOver on, triple tap with three fingers to black out the display; the same gesture brings it back. [@a11y-voiceover pp.41-42; @a11y-shortcuts p.382] Set a goal before you start, such as the book's weather app: hear the forecast, change its location, set up weather notifications. Begin from a cold launch of the app. [@a11y-navigation p.189] Check that you can edit what you created as well as you could by sight. [@a11y-voiceover p.42] A goal you can't reach is a hole to fill: VoiceOver users may not even know the feature exists. [@a11y-navigation p.189] How far you get measures the work ahead; this is what blind users meet in the app today. [@a11y-voiceover p.42] See [Screen Curtain](screen-curtain.md).
4. **Scan the Voice Control overlays.** Turn VoiceOver off first, since the two never run together, then tell Siri "Turn on Voice Control". [@a11y-voice-control pp.100-101] Say "Show" plus an overlay's name to switch overlays. [@a11y-voice-control p.103] Item names: every element should carry a name, by default its accessibility label. Numbers: the numbering shows whether elements are ordered and grouped sensibly. [@a11y-voice-control p.111] Anything Voice Control can activate, Switch Control can too, and the reverse. [@a11y-voice-control p.111] See [Voice Control](voice-control.md).
5. **Run an Inspector audit.** In Accessibility Inspector, open the Audit tab and click Run Audit. [@a11y-inspector p.365] For each warning, the eyeball icon shows where the problem is and the question mark suggests a fix. [@a11y-inspector pp.366-367] Read every warning; those that begin with "Potentially" can be false positives. [@a11y-inspector p.368] Fix, then run the audit again to confirm. [@a11y-inspector p.369] The Inspection tab shows an element's label, value and hint at a glance. [@a11y-inspector p.365] See [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md) and [Accessibility Inspector](accessibility-inspector.md).
6. **Toggle the settings from the Inspector.** Its Settings tab does not configure the Inspector: it switches accessibility settings of the connected device with a click. [@a11y-inspector p.369] Run every blur view, animation, custom typeface and custom text stack of the screen with the options on. [@a11y-inspector pp.369-370] **Not in the book:** the options appear only in a screenshot, and the text says neither which iOS settings they change nor whether they stay on after you close the Inspector. [@a11y-inspector p.369] See [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md). What each setting should change on the screen is on [Reacting to accessibility settings](accessibility-preferences.md).
7. **Push the text size to the top.** With the screen open, drag the Inspector's Dynamic Type slider to the large end: text that follows Dynamic Type can still clip in a layout that doesn't adapt. [@a11y-inspector p.370] Labels cut off with ellipses fail; labels that wrap and show everything pass. [@a11y-inspector pp.371-372] On the device, the Text Size control in Control Center changes the size as well. [@a11y-shortcuts p.381] See [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md); the full Dynamic Type routine, smallest size and previews included, is on [Testing Dynamic Type](dynamic-type-testing.md).
8. **Walk the critical paths, and make it a habit.** Take the app's critical paths, such as sign-up, through the Inspector: look for icons that work as buttons but are not marked as such, and for text that ignores Dynamic Type. [@a11y-inspector p.372] Developers who do this well use their own apps with the technologies on; the book sees that as the source of the empathy the work needs. [@a11y-mindset pp.19-20] A ritual helps: the book's "AX Testing" Shortcut on the Mac turns on Do Not Disturb, plays music, opens Xcode and launches Accessibility Inspector. [@a11y-inspector pp.376-377] See [Accessibility Inspector](accessibility-inspector.md) and [Accessibility mindset](accessibility-mindset.md).

## Done when

- With VoiceOver and Screen Curtain on, starting from a cold launch, you reached every goal you set for the screen. [@a11y-navigation p.189]
- In Voice Control's item names overlay, every element you can act on shows a name, and the numbers overlay runs in a sensible order. [@a11y-voice-control p.111]
- A second audit run confirms the fixes, and every warning left over has been read and judged. [@a11y-inspector pp.368-369]
- At the large end of the Dynamic Type slider, no text on the screen is cut off. [@a11y-inspector pp.370-372]
- The [Accessibility audit checklist](accessibility-audit-checklist.md) and the [Dynamic Type and text checklist](dynamic-type-checklist.md) pass.

## Since the book

- **iOS 18:** Step 1: add accessibility controls in Control Center itself: open it, tap the Add button, then Add a Control, and pick a control from the gallery, which has categories for accessibility, hearing, mobility and vision. See [Accessibility shortcuts for testing](accessibility-shortcuts.md). ([Apple: Use and customize Control Center](https://support.apple.com/guide/iphone/use-and-customize-control-center-iph59095ec58/ios), [Apple: iPhone User Guide (iOS 18): Quickly turn accessibility features on or off](https://support.apple.com/guide/iphone/quickly-turn-accessibility-features-on-or-off-iph3e2e31a5/18.0/ios/18.0), checked 2026-12-01)
- **Book gap:** Step 2's activate gesture: Apple's VoiceOver testing guide lists a one-finger double tap to activate the selected element and a two-finger tap to stop and resume speaking. See [VoiceOver gestures](voiceover-gestures.md). ([Apple: Supporting VoiceOver in your app](https://developer.apple.com/documentation/uikit/supporting-voiceover-in-your-app), checked 2026-12-01)
- **iOS 27:** Step 3 can be backed by UI tests: `XCUIVoiceOverService`, reached through `XCUIDevice`'s `voiceOverService`, turns VoiceOver on and off in a test, moves its cursor and reads its current speech. It complements the manual pass; the audit's test counterpart is on [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md). ([Apple: XCUIVoiceOverService](https://developer.apple.com/documentation/xcuiautomation/xcuivoiceoverservice), [Apple: voiceOverService](https://developer.apple.com/documentation/xcuiautomation/xcuidevice/voiceoverservice), checked 2026-12-01)
- **Book gap:** Steps 2 to 4 need a device: VoiceOver and Voice Control are not available in Simulator. Apple suggests the Accessibility Shortcut to turn each on and off. See [Voice Control](voice-control.md). ([Apple: Performing accessibility testing for your app](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app), checked 2026-12-01)
- **iOS 27:** Step 4: with Apple Intelligence (system and Voice Control language set to English, on supported iPhones), Flexible Item Names lets people refer to onscreen items in their own words instead of exact labels. It is on by default and can be turned off to use exact labels. See [Voice Control](voice-control.md). ([Apple: Use Voice Control to interact with iPhone](https://support.apple.com/guide/iphone/use-voice-control-iph2c21a3c88/ios), checked 2026-12-01)
- **Book gap:** Step 6: each toggle in the Inspector's Settings pane updates the matching setting in the Accessibility section of the target device's system settings. Apple lists Invert colors, Increase contrast, Reduce transparency, Grayscale, Reduce motion, Full Keyboard Access, Differentiate without color, Button shapes, On/Off labels and Bold fonts. See [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md). ([Apple: Testing system accessibility features in your app](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app), checked 2026-12-01)

## Related

- [Accessibility shortcuts for testing](accessibility-shortcuts.md): the triple press, Control Center and Siri toggles
- [VoiceOver gestures](voiceover-gestures.md): the full gesture list, and where the book disagrees with itself
- [Screen Curtain](screen-curtain.md): goals, cold starts and how to read the result
- [Voice Control](voice-control.md): setup, overlays and commands
- [Accessibility Inspector](accessibility-inspector.md): connecting a device, the Inspection tab and the routine
- [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md): warnings, fix suggestions and false positives
- [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md): the options and the Dynamic Type slider
- [Testing Dynamic Type](dynamic-type-testing.md): the full text-size routine
- [Accessibility mindset](accessibility-mindset.md): why you use your own app with these technologies
- [Accessibility audit checklist](accessibility-audit-checklist.md): what each element must say and do
- [Dynamic Type and text checklist](dynamic-type-checklist.md): reviewing text at every size
- [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md): fixing what the settings toggles reveal
