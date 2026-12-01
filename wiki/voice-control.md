---
type: topic
title: Voice Control
summary: "Voice Control shows each element's label as a spoken name. Its name and number overlays also give a fast check for missing labels and poor grouping."
aliases: [voice commands, hands-free control, item names overlay, numbers overlay, grid overlay, Command mode, Dictation mode]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-voice-control pp.99-104, a11y-voice-control pp.110-112]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Voice Control

Voice Control, added in iOS 13, lets people operate the iPhone by speaking alone. It helps most those with motor disabilities who find it hard to touch the device [@a11y-voice-control p.99]. VoiceOver serves users who can't see the interface, Voice Control users who can't touch it, and the two never run at the same time [@a11y-voice-control p.100]. The names Voice Control shows come from each element's accessibility label, so an app with good labels works without extra code [@a11y-voice-control p.104].

## Rules

- Set sensible values for the book's "Big Three" properties first; Voice Control builds on them with no extra work. The three are on [Labels, hints and values](accessibility-labels-hints-values.md). [@a11y-voice-control p.104]
- Expect the item names overlay to show the accessibility label. If that label is too long to say, or the element has several natural names → add input labels; see [Accessibility input labels](accessibility-input-labels.md). [@a11y-voice-control p.104]
- Keep consequential actions error tolerant here too. Users can make Voice Control confirm every action with an alert, and the book ties that option to the error tolerance of the Switch Control chapter; see [Switch Control](switch-control.md). [@a11y-voice-control p.101]
- Check the item names overlay to see at a glance which elements lack a label. [@a11y-voice-control p.111]
- Check the numbers overlay to see whether elements are grouped and ordered sensibly. [@a11y-voice-control p.111]
- Use the overlays as an early scan only; still walk through every flow yourself. [@a11y-voice-control p.111]
- If something can be activated with Voice Control → it can be activated with Switch Control as well, and the reverse. [@a11y-voice-control p.111]

## How it works

Voice Control decorates the screen with one of three overlays; users switch by saying "Show" plus the overlay's name [@a11y-voice-control pp.102-103].

| Overlay | What it shows | Example command | Page |
|---|---|---|---|
| Item names | A tooltip on each element with its name, taken from the accessibility label | "Tap Settings" | [@a11y-voice-control pp.101-104] |
| Numbers | A number on each element | not shown | [@a11y-voice-control p.103] |
| Grid | Numbered squares over the whole screen, for screens with dozens of targets, such as a map | "Tap square 24", "Double tap 25" | [@a11y-voice-control p.101; @a11y-voice-control pp.103-104] |

- Commands follow a verb-noun pattern: "Tap Settings". [@a11y-voice-control p.101]
- Command mode navigates and is the default. Dictation mode, the default once a text control is active, types whatever the user says unless it is a Voice Control command. Users switch by saying the mode's name. [@a11y-voice-control p.102]
- Users can change the language, customize commands, teach new words, show hints, use the grid, and require an alert to confirm each action. [@a11y-voice-control pp.100-101]
- Attention Aware starts Voice Control on a Face ID device when the user looks at it, and stops it when the device sleeps. [@a11y-voice-control p.101]
- Siri turns it on and off: "Turn on Voice Control", "Turn off Voice Control". [@a11y-voice-control p.101]

## Pitfalls

- Saying only an element's name ("Notes") does not act on it; Voice Control shows suggested commands instead. Test with a verb and a noun. [@a11y-voice-control pp.101-102]
- On a screen with many elements, item names and numbers fill it with tooltips and get too cluttered to use, so users turn to the grid. [@a11y-voice-control pp.103-104]

## How to test

1. Download Voice Control's one-time setup file on every test device before you need it: Settings › Accessibility › Voice Control. [@a11y-voice-control p.100]
2. Turn VoiceOver off, since the two can't run together, then tell Siri "Turn on Voice Control". [@a11y-voice-control pp.100-101]
3. Show item names: every element you can act on should carry a name, its accessibility label. [@a11y-voice-control p.103; @a11y-voice-control p.111]
4. Show numbers: the numbering should follow a sensible order and grouping. [@a11y-voice-control p.103; @a11y-voice-control p.111]
5. Then walk through the main flows yourself; the overlays don't replace that. [@a11y-voice-control p.111]

Where this check fits in a full pass: [Test a screen with assistive technologies](test-accessibility.md).

## Since the book

- **iOS 27:** With Apple Intelligence (system and Voice Control language set to English, on supported iPhones), Flexible Item Names lets people refer to an item by its name, what it does, its color or where it sits on screen instead of its exact label. It is on by default and can be turned off; the names, numbers and grid overlays remain. ([Apple: Use Voice Control to interact with iPhone](https://support.apple.com/guide/iphone/use-voice-control-iph2c21a3c88/ios), checked 2026-12-01)
- **Book gap:** Voice Control is not available in Simulator, so test on a device. Besides Siri, Apple suggests the Accessibility Shortcut to turn Voice Control on and off, and Control Center works once Voice Control is added there. ([Apple: Performing accessibility testing for your app](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app), [Apple: Use Voice Control to interact with iPhone](https://support.apple.com/guide/iphone/use-voice-control-iph2c21a3c88/ios), checked 2026-12-01)

## Related

- [Accessibility input labels](accessibility-input-labels.md): shorter or extra names for the item names overlay
- [Labels, hints and values](accessibility-labels-hints-values.md): the label Voice Control shows by default
- [Switch Control](switch-control.md): the other technology for limited mobility, and error tolerance
- [Test a screen with assistive technologies](test-accessibility.md): the test pass the Voice Control check belongs to
- [Accessibility mindset](accessibility-mindset.md): why accessibility is checked for every feature and never finished
- Checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md)
