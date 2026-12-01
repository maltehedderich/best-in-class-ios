---
type: tool
title: Accessibility Inspector
summary: "The macOS tool that inspects a running app on the Simulator or a device: read an element's accessibility values, hear what VoiceOver would say, perform its actions."
aliases: [AX Inspector, Inspection mode, accessibility debugger, GUI Inspector, inspect other apps]
domains: [accessibility, tooling]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-inspector pp.356-365, a11y-inspector pp.372-374, a11y-inspector pp.376-378, a11y-swiftui pp.335-336]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility Inspector

Accessibility Inspector is a stand-alone macOS app that finds and debugs accessibility problems in UIKit and SwiftUI apps. It can preview what VoiceOver would read aloud and check visual details such as color contrast. [@a11y-inspector p.356] It has three modes: Inspection (this page), [Audit](accessibility-inspector-audit.md) and [Settings](accessibility-inspector-settings.md). [@a11y-inspector pp.359-360]

## When to use

- If you need the label, value, traits, hint or identifier of an element → point the Inspection view at it. [@a11y-inspector pp.364-365]
- If you need to hear what VoiceOver would say without turning VoiceOver on → run auto navigation. [@a11y-inspector pp.359-362]
- If an element is silently missing from VoiceOver → auto navigation skips it; the book's example is an icon with only a tap gesture. [@a11y-inspector p.362]
- If you are stuck on a hard accessibility case → inspect other apps to see how they solve it. [@a11y-inspector p.373; @a11y-inspector p.378]
- If you build SwiftUI → the Inspector panel in Xcode shows the same values live in a preview; use both tools. [@a11y-swiftui pp.335-336; @a11y-inspector p.357]

## Setup

Open it in one of three ways. [@a11y-inspector pp.356-357]

```bash
$ open -a 'Accessibility Inspector'
```

- From Xcode: Xcode -> Open Developer Tool -> Accessibility Inspector. [@a11y-inspector p.356]
- From Finder: search for "Accessibility Inspector". [@a11y-inspector p.356]
- From Terminal: the command above. [@a11y-inspector p.357]

Then choose a process in the field at the top: the Simulator, or your device. Nothing is inspected until you pick one. [@a11y-inspector pp.357-359] The window always stays on top of other macOS windows, so place it beside the Simulator. [@a11y-inspector pp.357-358]

## Usage

1. Choose the process: the Simulator, or your device. Use a device if you can: the tool covers the whole process, so the Simulator app's own elements show up too. [@a11y-inspector pp.359-361]
2. Switch to Inspection with the first of the three mode buttons at the top right. [@a11y-inspector p.360]
3. Pick an element with the target button at the top right, or press Option-Space to toggle the inspection pointer. [@a11y-inspector pp.358-362]
4. Or press play to auto navigate. The Inspector reads what VoiceOver would pick up, in the order the accessibility engine reports it. Pause it on any element to read its values. [@a11y-inspector pp.362-364]
5. Read the Basic section: label, value, traits, identifier, hint and user input labels. [@a11y-inspector pp.364-365]
6. Expand the other sections when you need them. [@a11y-inspector pp.373-374]

| Section | What it shows | Page |
|---|---|---|
| Basic | The common accessibility values, including the "Big Three" | [@a11y-inspector p.365] |
| Actions | What the element can do; each action has a Perform button, so you can activate the element from the Inspector | [@a11y-inspector pp.373-374] |
| Element | Its address in memory, class name and more | [@a11y-inspector pp.373-374] |
| Hierarchy | The entire view tree for the element | [@a11y-inspector pp.373-374] |

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| Auto navigation skips an element | The accessibility engine does not see it, as with an image view that only has a tap gesture | Give it the button trait and a label, and in UIKit also mark it as an element; the Inspector then reads the label. See [Labels, hints and values](accessibility-labels-hints-values.md) | [@a11y-inspector pp.362-364] |
| Traits shows Static Text on a section title | The element has no header trait | Add the header trait; this also puts it on the header rotor. See [Accessibility traits](accessibility-traits.md) | [@a11y-inspector pp.364-365] |
| Traits shows Header after the fix | The trait is set | Nothing more to do | [@a11y-inspector pp.364-365] |

## Tips

- With the Inspector running against a device, you can inspect any installed app, not only your own. [@a11y-inspector p.373]
- Use Settings mode to see how another app handles the lowest and highest Dynamic Type sizes; see [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md). [@a11y-inspector p.373]
- Run your critical paths through the Inspector, such as the sign-up flow. Ask whether icons that act as buttons are marked as such, and how Dynamic Type fares. [@a11y-inspector p.372]
- The book's takeaway: the Inspector exposes nearly every issue on the spot, but you have to run audits and make it part of your routine. [@a11y-inspector p.378]
- A Shortcut can make the routine concrete: the book's "AX Testing" shortcut turns on Do Not Disturb, plays music, opens Xcode and runs a shell script that opens the Inspector. [@a11y-inspector pp.376-377]
- The Xcode inspector for SwiftUI previews shows label, value, identifier, traits, children count and sort order, updated live as you change code. Its panel shows different fields for different controls. [@a11y-swiftui pp.335-336]
- **Not in the book:** the screenshots on p.358 show the fields Label, Title, Value and Type, while pp.364 and 374 show Label, Value, Traits, Identifier, Hint and User Input Labels. The text does not say which fields appear when. [@a11y-inspector p.358; @a11y-inspector p.364; @a11y-inspector p.374]

## Since the book

- **Xcode 27:** Xcode runs simulated devices in Device Hub, which also manages paired physical devices. Apple's article on inspecting screens has you pick the device in the Inspector's target menu and then your app from its processes menu (by default the Inspector targets the foreground app). The Xcode 27.2 release notes list a known issue: VoiceOver, the Inspector and other accessibility tools cannot convey screen content on an iPhone Duo in Device Hub. ([Apple: Device Hub](https://developer.apple.com/documentation/xcode/device-hub), [Apple: Inspecting the accessibility of the screens in your app](https://developer.apple.com/documentation/accessibility/inspecting-the-accessibility-of-screens), [Apple: Xcode 27.2 Release Notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes), checked 2026-12-01)

## Related

- [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md): the Audit mode, which scans a screen for issues
- [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md): the Settings mode
- [Test a screen with assistive technologies](test-accessibility.md): where the Inspector fits among the other tests
- [Labels, hints and values](accessibility-labels-hints-values.md): the "Big Three" values the Inspection view shows
- [Accessibility traits](accessibility-traits.md): giving look-alike controls the trait of the stock control
- [VoiceOver reading order and grouping](voiceover-reading-order.md): hiding, grouping and ordering elements for VoiceOver
