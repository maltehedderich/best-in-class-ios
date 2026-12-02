---
type: tool
title: Screen Curtain
summary: "Turn the display off while VoiceOver runs and complete a task from a cold start. It shows which paths a blind user cannot finish."
aliases: [VoiceOver blackout, blank screen VoiceOver, test without sight]
domains: [accessibility]
frameworks: []
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.41-42, a11y-navigation p.189, a11y-shortcuts p.382, a11y-mindset pp.19-20]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Screen Curtain

Screen Curtain is a VoiceOver feature that blacks out the display while VoiceOver keeps working, so you have to use the app by gesture and speech alone [@a11y-voiceover p.41; @a11y-shortcuts p.382]. The book calls it the best way to test VoiceOver support and the standard measure of how much work an app still needs [@a11y-voiceover pp.41-42; @a11y-shortcuts p.382].

## When to use

- If you need to know how far a VoiceOver user gets in your app → run a real task with Screen Curtain on. [@a11y-voiceover pp.41-42]
- If you are checking navigation → look for the gaps a user without sight falls into. [@a11y-navigation p.189]
- If you need to argue for accessibility work on your team → show a teammate the feature and see how much they get done without sight. [@a11y-shortcuts p.382]
- If you are new to accessibility → using your own app with assistive technologies on, Screen Curtain among them, is one of the best ways to learn what to support. [@a11y-mindset p.19]

## Setup

VoiceOver must be running; Screen Curtain only works on top of it [@a11y-voiceover p.41]. VoiceOver is one of the features in the Accessibility Shortcuts menu [@a11y-shortcuts p.382]; see [Accessibility shortcuts for testing](accessibility-shortcuts.md).

## Usage

1. Decide on a goal before you start, for example: in a shopping list app, add an item and then edit it; in a weather app, hear the forecast, change its location, then set up weather notifications. [@a11y-voiceover p.42; @a11y-navigation p.189]
2. Launch the app from a cold start. [@a11y-navigation p.189]
3. Triple-tap the screen with three fingers to turn the display off. The same gesture turns it back on. [@a11y-voiceover pp.41-42; @a11y-shortcuts p.382]
4. Complete the goal with VoiceOver alone, using the [VoiceOver gestures](voiceover-gestures.md). [@a11y-voiceover p.41]
5. Note every place where you could not go on: those are the holes in the experience to fill. [@a11y-navigation p.189]

## Reading the result

| What happened | What it means | What to do | Page |
|---|---|---|---|
| You could not finish a step | A VoiceOver user probably can't either, and may not know the feature exists | Fill that hole; the [Accessibility audit checklist](accessibility-audit-checklist.md) links the fix for each kind of failure | [@a11y-navigation p.189] |
| You got stuck in a custom alert, sheet or popup | The book's tip for screens with no obvious way out applies | Support the escape gesture; see [Dismissing modals with VoiceOver](accessible-modal-dismissal.md) | [@a11y-navigation p.189] |
| You barely got started | Expect a lot of work: this is what blind users meet in the app today | Don't be discouraged; fix the issues you found | [@a11y-voiceover p.42] |

## Tips

- Pick a real task and check that you can also edit what you created, as well as you would by sight. [@a11y-voiceover p.42]
- Expect problems to show up quickly once visual cues are gone. [@a11y-shortcuts p.382]
- Developers who do accessibility well use their own apps with these technologies on; the book treats that habit as the source of the empathy the work needs. [@a11y-mindset p.20]

## Related

- [VoiceOver gestures](voiceover-gestures.md): the gestures you need with the display off
- [Test a screen with assistive technologies](test-accessibility.md): where Screen Curtain fits among the other tests
- [Accessibility shortcuts for testing](accessibility-shortcuts.md): turning VoiceOver on and off quickly
- [VoiceOver](voiceover.md): what the app must provide for the curtain test to pass
- [Accessibility mindset](accessibility-mindset.md): why to use your own app this way
- [Accessibility elements](accessibility-elements.md): which views are elements, and grouping views with `UIAccessibilityElement`
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): a close button or an escape handler for every modal
- [Accessible navigation](accessible-navigation.md): reaching every part of the app with VoiceOver and getting back out
