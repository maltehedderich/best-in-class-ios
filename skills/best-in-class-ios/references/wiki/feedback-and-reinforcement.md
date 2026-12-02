---
type: topic
title: Feedback and reinforcement
summary: "Confirm what happened, show status, offer a way back and add physical cues, so users trust the app. Most interactions need none of this."
aliases: [confirmational feedback, informational feedback, reversible feedback, tactile feedback, user confidence, too much feedback]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-feedback pp.505-520]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Feedback and reinforcement

Feedback and reinforcement are the cues that give people confidence in an app: that what they expected did happen, that what they started has finished, and that a mistake can be undone [@design-feedback pp.506-510]. Confident users engage more, and the book ties a user's confidence to whether they champion the app or abandon it [@design-feedback pp.506-507]. Use this page to decide which cue an interaction needs, and whether it needs one at all.

## Rules

- Lean into what builds confidence and avoid what erodes it. Show that what people expected did happen, that what they started finished, and that a mistake can be undone. [@design-feedback pp.507-510]
- Protect what people enter themselves. When they try to delete something, ask whether they meant it, and offer a way out in case the tap was an accident or they change their mind. [@design-feedback p.505]
- Decide which of the four types an interaction needs: confirmational, informational, reversible or tactile. [@design-feedback pp.510-511]
- Make every tap visibly do something: buttons show a highlighted state while touched, which reverts when the finger lifts. A tap with no response is unpredictable and stressful. [@design-feedback pp.511-512]
- If people may doubt whether an action with a high-impact consequence happened (or did not) → confirm it, as the author's banner after a drag between lists did. [@design-feedback pp.512-513]
- After a high-impact action such as deleting or unfollowing, consider a short message with an immediate undo. The book says it may or may not suit your app. [@design-feedback pp.505-506]
- Put status information where it costs nothing to reach and blocks nothing, as Mail's toolbar text says when mail was last fetched. [@design-feedback pp.513-514]
- Keep informational feedback out of the way: no extra steps to reach it, and no blocking of any interface operation. [@design-feedback p.514]
- Let people undo mistakes and reverse critical actions. How you do it matters less than offering it at all. [@design-feedback p.517]
- Support the system undo and redo, which work by shaking the device or by gestures; the book calls both important ([Undo and redo](undo-and-redo.md)). [@design-feedback p.515]
- If people did something they may want to reverse → tell them they can: a coaching overlay for the undo gestures, an alert that mentions shake to undo, or undo and redo buttons that stay on screen. [@design-feedback pp.515-517]
- Give deletions a way back, such as an archive of recently deleted or completed items, or a grace period before permanent deletion as in Photos. [@design-feedback p.517]
- Look for places where a little bump, nudge or tap of haptics would make an interaction feel livelier or reinforce it ([Haptics](haptics.md)). [@design-feedback pp.517-518]
- Don't add feedback to everything: most interactions need none. Entering a name needs no "Name Entered Successfully!" banner. [@design-feedback p.518]
- Don't spam alerts that carry no value, don't block interaction to reinforce something, and don't put haptics on every control. [@design-feedback p.518]

## How it works

The author sorts the feedback he designs into four types. One cue can fit more than one, but thinking of them apart helps him decide when to use each [@design-feedback pp.510-511]:

| Type | What it does | Book's examples | Page |
|---|---|---|---|
| Confirmational | Reinforces that an action the user intended was carried out | A button's highlighted state; a "Moved 1 item to…" banner after a drag | [@design-feedback pp.510-513] |
| Informational | Conveys context and status, whether or not the user caused it | The same drag banner; the system banner when AirPods connect, like the one for the mute switch; Mail's toolbar status | [@design-feedback pp.511-514] |
| Reversible | Lets the user know a recent action can be undone | Gesture coaching in Procreate; a shake-to-undo alert; the Apple Pencil tool picker's undo and redo buttons | [@design-feedback pp.511-517] |
| Tactile | Gives physical or digital feedback while the user does something | Apple Pay's sound and haptic pattern on success; pickers that play haptics as their value changes | [@design-feedback p.511; @design-feedback pp.517-518] |

Confirmation makes an app predictable, which the book treats as a virtue in app design, not a criticism [@design-feedback p.511]. Informational feedback works when it gives people important information while staying out of their way. The AirPods banner answers a question that pairing has long made painful: did they connect? [@design-feedback pp.513-514]. Apple Pay's success sound and haptics do two jobs at once: they reinforce the action and give useful feedback [@design-feedback p.518].

The author describes confidence as a line, not a spectrum: people love an app or hate it, use it because they want to or tolerate it because they must. Moving them to the right side after a fresh install is not hard [@design-feedback p.507].

## Examples

- **"You've unfollowed Jordan"**, a toast at the bottom of a Feed, as feedback on a high-impact action. [@design-feedback p.506]
- **The Silent Mode banner** at the top of the screen right after the mute switch is flipped. [@design-feedback p.508]
- **Mail's toolbar** going from "Checking for Mail..." to "Updated Just Now". [@design-feedback p.509]
- **An "Undo Trash" alert** with Cancel and Undo after shaking the device in Mail. [@design-feedback p.510]
- **Shortcuts' Add Action button**, a shade paler while highlighted. [@design-feedback p.512]
- **The author's Lists screen:** dropping an item on another list shows "Moved 1 item to Healthy Power Ups" and updates both counts. [@design-feedback p.513]
- **Procreate** (printed "Pro Create") coaching its undo and redo gestures; the figure shows a two-finger tap. [@design-feedback p.515]
- **An alert that says "You can shake to undo actions."** with an OK button. [@design-feedback p.516]
- **The Apple Pencil tool picker**, with undo and redo buttons that are always shown. [@design-feedback p.517]

## Pitfalls

- The author no longer necessarily recommends his custom drag banner, because that style of banner has since become common across iOS. The question it raises still stands: what high-impact result could you confirm? [@design-feedback p.513]
- Supporting system undo is not enough on its own: hardly anyone outside the technology industry seems to know that shake and the gestures exist. [@design-feedback p.515]
- Like animations, feedback works in small doses; a little goes a long way. [@design-feedback p.518]
- **Not in the book:** the undo and redo APIs and the gestures. The chapter says iOS has both, but names no API and describes no gesture. [@design-feedback p.515] They are on [Undo and redo](undo-and-redo.md).
- **Not in the book:** which haptic to play for which action; the chapter names no haptic type or API. [@design-feedback pp.517-518] They are on [Haptics](haptics.md).

## How to test

- Put yourself in the user's place and ask three questions: which things in the app would make sense to reinforce, which actions would people want to undo, and what state information would be useful while staying out of the way? [@design-feedback p.518]

## Since the book

- **HIG (undated):** Apple's Feedback guidelines say to warn when a task can cause data loss that is unexpected and irreversible, and not to warn when data loss is the expected result of the action: the Finder does not ask each time a file goes to the Trash. That narrows the advice above to ask whether people meant every delete. ([Apple: Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback), checked 2026-12-01)

## Related

- [Haptics](haptics.md): the tactile type in detail, with the haptic kinds and when to use them
- [Undo and redo](undo-and-redo.md): the system undo entry points and how to build reversible actions
- [Micro animations](micro-animations.md): animation that informs and reinforces, held to the same restraint
- [Loading states](loading-states.md): status while content loads, a form of informational feedback
- [Playfulness](playfulness.md): physical responses such as a button that scales down when pressed
- [VoiceOver announcements](voiceover-announcements.md): posting a spoken announcement when a change updates the interface
- Checklists that use this page: [Design review checklist](design-review-checklist.md)
