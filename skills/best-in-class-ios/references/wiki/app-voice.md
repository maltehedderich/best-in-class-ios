---
type: topic
title: App voice
summary: "Pick one tone from the app's audience and purpose and carry it everywhere: copy, color, type, corner radius. Try to avoid two tones competing for attention."
aliases: [tone, tone of voice, app personality, consistent tone, voice as differentiator]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-voice pp.438-443, design-voice pp.447-450]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# App voice

An app's voice is the way it chooses to present itself to people; the book treats voice and tone as one thing [@design-voice p.438]. It tells people how the app will work and feel, and perhaps who it is for. A wrong voice puts them off or confuses them; the right one makes them feel connected to the app [@design-voice p.438]. Settle it before detailed design work, and hold copy, color and type against it in a review.

## Rules

- Settle the voice early and keep it consistent. Design leaves room to break with convention, but for the voice the book says consistency pays. [@design-voice p.438]
- Settle it once you know what the app does, who it is for and what version one looks like. The voice comes out of the goals, the audience and the mission statement. [@design-voice p.442]
- Decide the voice before colors, typography, copy and navigation. The author sees those as functions of the voice first and of design second. [@design-voice p.440]
- If the choice is yours → derive the voice from who the app is for and what it does. Then ask how it should make those people feel, and how you want them to talk about it to others. [@design-voice p.448]
- If the voice was decided for you (in a team) → stick to it as well as you can. [@design-voice p.448]
- Try to avoid two different tones competing for attention: a silly error alert over a formal settings screen does not fit. [@design-voice p.448]
- Look for tone in every part of the app, not only in the copy: error messages and other text, colors, fonts, navigation and the corner radius of buttons all carry it. The chances to show tone come up more often than you think. [@design-voice pp.438-442]
- Decide what your voice is, whether or not it is one of the five on [Voice types](voice-types.md), and lean into it. [@design-voice p.447]
- Consider a voice that sets the app apart: a less serious take on a field of "all business" apps, or the reverse. Used well, a voice can become a competitive advantage. [@design-voice p.449]
- Choose a voice you are excited about and carry it into every other design decision. [@design-voice p.449]

## How it works

The voice decides how copy is written, how vibrant or muted the colors are and how interactive the app feels [@design-voice p.438]. The book shows this with pairs of otherwise identical screens that differ in copy, colors, corners or font (see Examples). Both alerts on p.439 report the same network error, yet they feel miles apart because of their copy: one is silly, one is serious [@design-voice p.439]. Neither Settings screen on p.440 is wrong; the difference matters because the voice is what chooses between them [@design-voice p.440].

Tone is commonly bound to interface elements, so a new corner radius or a new typeface changes it too [@design-voice pp.441-442]. Square corners on a button suggest urgency or seriousness; rounded corners feel less dramatic [@design-voice p.441].

Like different covers of one song, the same function can feel quite different depending on the voice [@design-voice p.447]. Finding the voice early makes later decisions easier and keeps the app consistent [@design-voice p.450].

## Examples

- **Two Feed error alerts:** a custom alert, "Yikes!!!", with an emoji and Try Again, next to a plain "Unable to Fetch Feed" with OK. Same function, different voice. [@design-voice p.439]
- **One Settings screen in two voices,** one all business, the other playful and less serious. The prose credits colors, font and some text; the figure differs in labels ("Upload an avatar" against "Choose a Profile Pic", "PERSONAL INFORMATION" against "ABOUT YOU"), switch color and small icons beside the rows. [@design-voice p.440]
- **A Join Newsletter screen with two Sign Up buttons:** square corners on one, rounded corners on the other, everything else the same. [@design-voice p.441]
- **The same screen in a serif font and in the system font.** The prose says only the font changes; the figure also shows different button corners. [@design-voice pp.441-442]
- **Two tones competing:** an "Oh Snap!!!" alert with a monkey emoji and a Look Again! button over the formal Settings screen. [@design-voice p.448]

## Pitfalls

- Skipping ahead to the voice before the audience and the scope are clear leads, in the author's experience, to an unfocused design process. [@design-voice p.442]
- **Not in the book:** a recipe for turning a voice into concrete values. The chapter shows contrasts (square or rounded corners, a serif or the system font, another tint with row icons) and says which version feels more serious or more playful (square corners suggest urgency or seriousness, rounded ones feel less dramatic), but gives no rule for which values fit which voice. [@design-voice pp.440-442] How the book describes the lively voice in colors, fonts, corners and copy is on [Voice types](voice-types.md).

## How to test

- Show each alert and message over the screen it appears on, and read them together. A silly message over a formal screen means two tones are competing. [@design-voice p.448]

## Since the book

- **HIG:** Apple's Writing guidelines separate the two words the book treats as one: determine the app's voice from who you are talking to and how you want them to feel, keep it consistent, and then match the tone to the context, straightforward and direct in a serious situation such as an error, light and congratulatory when someone reaches a goal. ([Apple: Writing](https://developer.apple.com/design/human-interface-guidelines/writing), checked 2026-12-01)
- **HIG, 2025-12:** Capitalization is part of the voice: title case reads as formal, sentence case as casual. Choose one style per kind of element (all alerts, all headlines) and apply it consistently. ([Apple: Writing](https://developer.apple.com/design/human-interface-guidelines/writing), checked 2026-12-01)
- **HIG, 2026-09:** The Branding guidelines carry the brand's voice and tone into all written text (plain words, occasional exclamation marks and emoji for an encouraging voice), but limit how far the look goes: apply the accent color judiciously and minimize it on controls, consider moving brand color into the content layer beneath the Liquid Glass controls, a custom font can work well for headlines with system fonts for body text, and has to stay legible and support Dynamic Type and bold text, and keep the sizing, placement and behavior of customized components familiar. ([Apple: Branding](https://developer.apple.com/design/human-interface-guidelines/branding), checked 2026-12-01)

## Related

- [Voice types](voice-types.md): five example voices and the shipping apps that use them
- [Interface copy](interface-copy.md): writing for the audience, the most visible carrier of the voice
- [Playfulness](playfulness.md): small, optional delights, and when playful copy works
- [Micro animations](micro-animations.md): how the voice shapes the way an app uses animation
- [The app's website](app-website.md): carrying the voice onto the marketing site
- [Target audience and positioning](target-audience.md): who the app is for, which the voice is derived from
- [App mission statement](app-mission-statement.md): what the app does, the other input to the voice
- [Copy review checklist](copy-review-checklist.md): checking interface text against the voice
- [Start an app design from nothing](start-an-app-design.md): where the voice comes in the book's order of work
- [High or low fidelity](high-or-low-fidelity.md): choosing between a detailed design file and designing in code
- [Paywall design](paywall-design.md): what a paywall says and how it compares free and paid
- [Reloading data](reloading-data.md): loading indicators and animated reloads
