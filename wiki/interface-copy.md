---
type: topic
title: Interface copy
summary: "Write for the audience, not for developers: no jargon or raw errors, verbs on controls, and explanations of one or two sentences."
aliases: [copy, microcopy, UX writing, button labels, actionable text, error message copy, developer-speak]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-copy pp.541-547, design-voice p.439]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Interface copy

Copy, the text an app shows, is part of its design, and the book wants it treated as a design discipline next to typography and color [@design-copy p.541]. Few meetings are held over the wording of a network error alert, yet wrong copy is one of the design mistakes people notice [@design-copy p.541]. Use this page when you write or review labels, buttons, alerts, error messages and explanations.

## Rules

- Give copy the attention that typography and color get; it is a design component. [@design-copy p.541]
- Write for the people you build for. This goes hand in hand with the app's voice: once you know who you build for, you know how to talk to them. [@design-copy pp.541-542]
- If you are not sure who the audience is → assume a general one, and be very direct, polite and simple. [@design-copy p.542]
- Word the same situation for the audience at hand: a grocery list app and an app that mimics API calls for developers should not report a failure the same way. [@design-copy pp.542-543]
- Don't talk like a programmer. "Initiate Avatar Upload Request" on an avatar placeholder is verbose, confusing and plain weird to most people. [@design-copy pp.543-544]
- Worse than programmer wording is letting the errors themselves do the talking, such as raw exception text in an alert; avoid it. [@design-copy p.544]
- Avoid jargon unless your target market is other developers, and even then go easy on it. [@design-copy p.544]
- Keep in mind who you are talking to, so that people never notice who is talking to them: a programmer or a designer. [@design-copy p.544]
- Choose error wording on purpose, because it carries the voice: two alerts that report the same network error feel miles apart when one is silly and the other serious ([App voice](app-voice.md)). [@design-voice p.439]
- Pair interactive elements with verbs. If the context is not crystal clear → use a verb and a noun: "Delete Message", not "Delete". [@design-copy p.545]
- Aim for short and informative: enough text to say what something does, short enough to skim. [@design-copy p.545]
- Assume your first draft of an explanation is too long, doubly so when it spells out the consequences of something technical. [@design-copy p.545]
- If an option needs explaining → a sentence, two at most, on why someone would use it. [@design-copy p.546]

## How it works

The book's slide sets one situation, a feed that cannot load, against three audiences: tech savvy, generalized and niche. The copy for each likely differs a little [@design-copy p.542]. The next slide gives two of the versions (see Examples); the tech-savvy one is not shown [@design-copy p.543].

The author, a developer himself, names talking like a programmer as the main thing developers have to fight; designers and everyone else have their own habits of speech too [@design-copy p.543; @design-copy p.544].

Short labels let people get a feel for an interface by scanning it [@design-copy p.545]. Explanations are where length hurts most. Few people know what a cache is or why clearing it would help, so even copy written with the audience in mind easily grows into a paragraph for a Clear Cache button, and nobody reads it. Yet a tap on such a button may have important consequences that people need to understand. A sentence on why to use the option bridges the gap [@design-copy pp.545-546].

## Examples

- **Audience slide:** Situation, Audience and Copy columns, with one failed feed and three audiences. [@design-copy p.542]
- **Two error messages for the same failure.** General: "An error occurred. Please check that your device is online or has data." Niche, for developers: "Request failed with a 404. Please ensure the supplied URL isn't malformed." [@design-copy p.543]
- **"Initiate Avatar Upload Request"** as the label of an avatar placeholder in Settings: copy that sounds like a developer. [@design-copy p.543]
- **A raw exception in an alert:** an NSIndexOutOfRangeException message with a thread id and an OK button. [@design-copy p.544]
- **Clear Cache, first draft:** a paragraph on the local cache, what it holds and how clearing it frees system resources. [@design-copy p.546]
- **Clear Cache, cut:** "Clearing the cache can help clear up space on your device.", with the cache size (2320 mb) next to the title. [@design-copy p.547]
- **One network error in two voices:** "Yikes!!!" with Try Again against "Unable to Fetch Feed" with OK. [@design-voice p.439]

## Pitfalls

- Writing for yourself: developers write comments and notes to fix things later, and then ship copy that reads the same way. [@design-copy p.544]
- A first draft that runs long: the first Clear Cache draft is a technical paragraph on the local cache and what it holds, and people won't read it. The fix is a sentence or two on why to use the option. [@design-copy pp.546-547]
- **Not in the book:** what the tech-savvy version of the failed-feed copy looks like; the slide names three audiences but shows copy for two. [@design-copy pp.542-543]

## How to test

- Read each label and alert as a user would. If it gives away that a programmer or a designer wrote it, rewrite it. [@design-copy p.544]
- Skim the screen: the labels alone should give a feel for what the interface does. [@design-copy p.545]

The full review is [Copy review checklist](copy-review-checklist.md).

## Since the book

- **HIG:** Apple's Writing guidelines ask error messages to appear as close to the problem as possible, avoid blame and say what people can do to fix it ("Choose a password with at least 8 characters"), and call interjections such as "oops!" or "uh-oh" typically unnecessary and possibly insincere, which runs against a "Yikes!!!" alert. They also warn against labels that are too cute or clever ("Send" over "Let's do it!") and against robotic errors such as "Invalid name". ([Apple: Writing](https://developer.apple.com/design/human-interface-guidelines/writing), checked 2026-12-01)
- **HIG, 2025-12:** Use possessive pronouns sparingly ("Favorites" rather than "Your Favorites") and avoid "we" altogether, because it is unclear who "we" is: "Unable to load content" rather than "We're having trouble loading this content." ([Apple: Writing](https://developer.apple.com/design/human-interface-guidelines/writing), checked 2026-12-01)

## Related

- [App voice](app-voice.md): the tone the copy has to keep
- [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md): formatting the data inside the copy
- [Copy review checklist](copy-review-checklist.md): checks for interface text
- [Internationalization](internationalization.md): writing for people in other languages and regions
- [Playfulness](playfulness.md): when playful copy works and when it upsets people
- [System modals](system-modals.md): alerts, action sheets and the share sheet
- [Voice types](voice-types.md): five example voices and the apps that use them
