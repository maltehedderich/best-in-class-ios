---
type: hub
title: Accessibility
summary: "Map of the accessibility pages: VoiceOver, Switch Control, Voice Control, Dynamic Type, accessibility settings and the tools that test them."
aliases: [a11y, Book One, assistive technologies, accessibility behaviors]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-behaviors pp.124-125, a11y-swiftui pp.318-323, a11y-assistive-access p.356]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility

The pages below cover Book One: the assistive technologies of iOS (VoiceOver, Switch Control, Voice Control), Dynamic Type, the accessibility settings an app should react to, and the tools that test them. UIKit and SwiftUI share most accessibility APIs, and both make much of an app accessible by default, though there is nearly always more work to do [@a11y-swiftui p.319; @a11y-swiftui p.323; @a11y-assistive-access p.356].

## Start here

| If you need to… | Read |
|---|---|
| make a custom control accessible | [Make a custom control accessible](make-a-custom-control-accessible.md) |
| make a list or table cell accessible | [Make a list cell accessible](make-a-list-cell-accessible.md) |
| review a screen before it ships | [Accessibility audit checklist](accessibility-audit-checklist.md) |
| test a screen with VoiceOver, Voice Control and the Inspector | [Test a screen with assistive technologies](test-accessibility.md) |
| support large text on a screen, or review it | [Support Dynamic Type on a screen](support-dynamic-type.md) · [Dynamic Type and text checklist](dynamic-type-checklist.md) |
| react to Reduce Motion, Reduce Transparency and other settings | [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md) |
| label an icon-only button | [Labels, hints and values](accessibility-labels-hints-values.md) |
| cut the swipes per row in a list | [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md) |
| close a custom popup or sheet with VoiceOver | [Dismissing modals with VoiceOver](accessible-modal-dismissal.md) |
| make a gesture-only feature reachable | [Gesture-driven controls and navigation](accessible-gesture-controls.md) |
| move VoiceOver focus after the screen changes | [Screen and layout change notifications](screen-change-notifications.md) |

## Pages

### Mindset and testing

- [Accessibility mindset](accessibility-mindset.md): why the work matters and where to start
- [Test a screen with assistive technologies](test-accessibility.md): the testing routine · [Accessibility audit checklist](accessibility-audit-checklist.md)
- [Screen Curtain](screen-curtain.md): VoiceOver with the display off · [Accessibility shortcuts for testing](accessibility-shortcuts.md)
- [Accessibility Inspector](accessibility-inspector.md): inspect elements on the Mac · [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md) · [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md)

### Elements, labels and traits

- [Accessibility elements](accessibility-elements.md): what VoiceOver can stop on · [accessibilityElement(children:)](accessibilityelement-children.md)
- [Labels, hints and values](accessibility-labels-hints-values.md): what each element says
- [Accessibility traits](accessibility-traits.md): what kind of element it is
- [Customized accessibility content](accessibility-custom-content.md): extra detail on demand · [AXCustomContent and accessibilityCustomContent](axcustomcontent.md)

### Custom controls

- [Make a custom control accessible](make-a-custom-control-accessible.md): the full procedure · [accessibilityRepresentation](accessibilityrepresentation.md) · [accessibilityPath](accessibilitypath.md)
- [Accessible custom tab bars](custom-tab-bar-accessibility.md): hand-built tab bars
- [Accessible drag and drop](accessible-drag-and-drop.md): drag and drop for assistive technologies

### VoiceOver and navigation

- [VoiceOver](voiceover.md): how the screen reader works · [VoiceOver gestures](voiceover-gestures.md)
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): one element per row · [Make a list cell accessible](make-a-list-cell-accessible.md)
- [VoiceOver reading order and grouping](voiceover-reading-order.md): the order elements are read in
- [Accessible navigation](accessible-navigation.md): predictable navigation for assistive technologies
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the escape gesture and modal views
- [Accessibility scrolling and page turns](accessibility-scrolling.md): custom paging views
- [Screen and layout change notifications](screen-change-notifications.md): telling VoiceOver the screen changed
- [VoiceOver announcements](voiceover-announcements.md): speaking a message
- [Accessibility focus](accessibility-focus.md): where VoiceOver focus is · [AccessibilityFocusState](accessibilityfocusstate.md) · [Running actions when an element gains focus](actions-on-accessibility-focus.md)

### Rotor

- [The VoiceOver rotor](voiceover-rotor.md): system and custom rotors · [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md) · [accessibilityRotor](accessibilityrotor.md)

### Actions and gestures

- [Custom accessibility actions](custom-accessibility-actions.md): functions without gestures · [UIAccessibilityAction](uiaccessibilityaction.md)
- [Magic Tap](magic-tap.md): the screen's main action
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): features that only work by gesture
- [Supporting Zoom](zoom-support.md): the screen magnifier

### Text and speech

- [Textual context](textual-context.md): how VoiceOver reads code, messages and other text · [Speech attributes for attributed strings](accessibility-speech-attributes.md) · [UIAccessibilityReadingContent](uiaccessibilityreadingcontent.md) · [AXNameFromColor](axnamefromcolor.md)

### Switch Control, Voice Control and other technologies

- [Switch Control](switch-control.md): scanning with switches · [accessibilityNavigationStyle](accessibilitynavigationstyle.md)
- [Voice Control](voice-control.md): using the app by voice · [Accessibility input labels](accessibility-input-labels.md)
- [Detecting assistive technologies](assistive-technology-status.md): which technologies are running
- [Assistive Access](assistive-access.md): the simplified iOS experience
- [AXMFiHearingDevice](axmfihearingdevice.md): hearing devices

### Dynamic Type

- [Dynamic Type](dynamic-type.md): text that follows the user's size · [Dynamic Type in UIKit text controls](dynamic-type-uikit.md) · [UIFontMetrics](uifontmetrics.md) · [Testing Dynamic Type](dynamic-type-testing.md)
- [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md): scaling your own fonts
- [Layouts that survive large text](dynamic-type-layout.md): stacks that change axis
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): line limits
- [Limiting Dynamic Type sizes](dynamic-type-size-limits.md): when and how to cap sizes
- [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md): images that grow with text
- [Support Dynamic Type on a screen](support-dynamic-type.md): the procedure · [Dynamic Type and text checklist](dynamic-type-checklist.md)

### Settings and preferences

- [Reacting to accessibility settings](accessibility-preferences.md): reading and observing the settings · [Accessibility environment values in SwiftUI](accessibility-environment-values.md) · [Custom environment keys](environmentkey.md) · [UIAccessibility notifications](uiaccessibility-notifications.md) · [AccessibilitySettings](accessibilitysettings.md)
- [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md): the procedure
- [Reduce Motion](reduce-motion.md): fewer animations · [Conditional modifiers and view identity in SwiftUI](swiftui-conditional-modifiers.md)
- [Reduce Transparency](reduce-transparency.md): opaque instead of blurred
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): the color settings · [Color contrast](color-contrast.md)
- [Bold Text and Button Shapes](bold-text-and-button-shapes.md): two display settings
- [Animated images preference](animated-images-preference.md): pausing animated images

## Principles

- Improve accessibility little by little and keep it in mind all the time; nobody gets perfect marks on the first try. [@a11y-behaviors p.124]
- Make the interface understandable first, then navigable, then interactable. [@a11y-swiftui pp.321-322]
- Both frameworks make much of an app accessible by default, but there is nearly always more work to get the rest of the way. [@a11y-swiftui p.323; @a11y-assistive-access p.356]
- SwiftUI exposes nearly all of UIKit's accessibility APIs, often in a simpler form; learn the techniques that are specific to it. [@a11y-swiftui p.319; @a11y-assistive-access p.356]
- People reach an app in many ways (swipes, keyboard shortcuts, the iPad pointer); the accessibility behaviors tell the system how elements should be focused, read and sized for each. [@a11y-behaviors pp.124-125]

## Related

- [What the book covers and what it leaves out](book-scope.md): the frameworks the book leaves out, and which part holds a topic
- [Design](design.md): color, typography and layout, which accessibility builds on
- [User experience](user-experience.md): navigation and interaction design
- [iOS technologies and frameworks](technologies.md): the frameworks book, from widgets to CloudKit
- [iPad](ipad.md): keyboard, pointer and focus on iPad, and every other iPad page
- [Developer tooling](developer-tooling.md): Xcode and Simulator workflows
