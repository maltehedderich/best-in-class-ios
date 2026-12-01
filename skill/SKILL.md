---
name: best-in-class-ios
description: "Wiki of iOS app guidance (from the book A Best-in-Class iOS App) on accessibility, design, user experience and iOS frameworks. Use it whenever you build, design or review a screen or feature of an iOS or iPadOS app in SwiftUI or UIKit: VoiceOver, Dynamic Type and the other accessibility work; navigation, tab and navigation bars, modals, color, typography and Dark Mode; onboarding, paywalls, search, empty and loading states, haptics, undo, context menus, localization, launch time and scrolling; CloudKit and CKSyncEngine, widgets, App Intents, Spotlight, Handoff, deep links, notifications, App Clips, sharing and drag and drop; iPad sidebars, keyboard, pointer and multiple windows. Also use it for an accessibility, design or UX review of an app, even when the user does not name the book. Not for Swift language questions, build or compiler errors, crashes, concurrency bugs, or other platforms."
---

# Best-in-Class iOS

Paths are relative to this skill's directory. The files are read-only: never edit them.

## Find the page in three reads

1. **Route.** Pick the page from the [task table](#tasks) or a [hub](#hubs). No match: [search](#search).
2. **Read the page.** It holds the rules, the code and the pitfalls. Read a linked page only for the step you are working on, not every page it links.
3. **Open the source text only for a full code listing.** Follow the page's `full listing` link into `references/raw/chapters/`. Some builds leave `raw/` out.

Stop when you can answer. Don't open the source text to double-check a page; the pages have been verified against it.

## Search

Run from the skill directory, or put its path in front. The Grep tool takes the same patterns.

- **API name, term or synonym:** `rg -i '^(title|aliases):.*rotor' references/wiki/` prints each hit's title and aliases.
- **Known symbol:** open `references/wiki/<symbol in lowercase>.md` (`undomanager.md`, `cksyncengine.md`, `transferable.md`).
- **Topic in your own words:** `rg -i 'paywall' references/index.md` (every page's title and one-line summary; don't read the whole 560-line file).
- **Nothing found yet:** `rg -il '<term>' references/wiki/`, then `rg -n '<term>' references/raw/chapters/`.
- **Framework that may not be covered:** `references/wiki/book-scope.md` lists what the wiki leaves out.

Tips:

- Search one distinctive word (`rotor`, `haptic`), not a phrase: `voiceover rotor` matches no alias.
- On a miss, try another spelling: with and without spaces (`CoreData`, `Core Data`), the UIKit or SwiftUI name, an older name, part of a long name (`customrotor`).
- Each alias belongs to one page. Among several hits, open the page whose alias names your term exactly.
- A hit only in `raw/chapters/` means no page covers it. Read the passage around the hit and answer from it.

## Hubs

Each hub starts with a "Start here" task table, then lists every page of its domain. Paths: `references/wiki/<hub>.md`.

| Hub | Covers |
|---|---|
| `accessibility` | VoiceOver, rotor, custom actions, Switch Control, Voice Control, Dynamic Type, accessibility settings, Accessibility Inspector |
| `design` | Design process, navigation and bars, modality, color, typography, voice, iPhone and iPad layout |
| `user-experience` | First run, paywalls, search, loading and empty states, state restoration, haptics, undo, context menus, text, localization, performance |
| `technologies` | CloudKit and `CKSyncEngine`, widgets, notifications, App Intents, sharing and drag and drop, Dark Mode, scenes and windows, VisionKit, machine learning |
| `developer-tooling` | simctl, plutil, vmmap, launch arguments, environment variables, schemes |
| `ipad` | Size classes, sidebars, inline editing, keyboard, pointer, multiple windows, Pencil |

## Tasks

Paths: `references/wiki/<page>.md`.

| Task | Build it | Review it |
|---|---|---|
| Custom control usable with VoiceOver, Switch Control, Voice Control | `make-a-custom-control-accessible` | `accessibility-audit-checklist` |
| Dense list or table cell with VoiceOver | `make-a-list-cell-accessible` | `accessibility-audit-checklist` |
| Icon-only button, label, hint, value | `accessibility-labels-hints-values` | |
| Large text on a screen | `support-dynamic-type` | `dynamic-type-checklist` |
| Reduce Motion, Reduce Transparency, other settings | `adapt-to-accessibility-settings` | |
| Move VoiceOver focus after the screen changes | `screen-change-notifications` | |
| Test with VoiceOver, Voice Control, the Inspector | `test-accessibility` | |
| Design an app from nothing | `start-an-app-design` | `design-review-checklist` |
| Navigation, tab bar, toolbar | `choose-navigation-and-bars` | `design-review-checklist` |
| Present modally or not | `modality` | |
| Colors and appearance | `color-hierarchy`, `dark-mode` | `dark-mode-checklist` |
| A mockup against real data, or the copy on a screen | | `design-robustness-checklist`, `copy-review-checklist` |
| First launch: onboarding, login, paywall | `first-run-experience` | |
| Where the paywall goes: launch, onboarding, after an action | `paywall-timing` | `paywall-checklist` |
| Paywall screen and purchase flow | `add-a-paywall` | `paywall-checklist` |
| List screen: loading, empty state, search, menus | `polish-a-list-screen` | |
| Launch time, stuttering lists | `launch-time`, `scrolling-performance` | `performance-checklist` |
| Localize | `localize-an-app` | `localization-checklist` |
| Undo and redo, context menus, haptics | `undo-and-redo`, `context-menus`, `haptics` | |
| Reopen where the user left off | `state-restoration` | |
| Open a screen from a link | `deep-linking` | |
| Route Handoff, Spotlight, URLs, quick actions to one place | `route-user-activities` | |
| App content in Spotlight, Siri, widgets, quick actions | `surface-app-content` | |
| Widget | `add-a-widget` | `widget-checklist` |
| Sync with CloudKit | `sync-data-with-cloudkit` | `cloudkit-sync-checklist` |
| Share, export, AirDrop, drag, print | `share-content` | |
| Notifications and when to ask for permission | `notifications` | `notification-checklist` |
| Permissions, secrets, URL handling | `privacy-principles` | `privacy-and-security-checklist` |
| iPhone app to iPad app | `polish-for-ipad` | `ipad-readiness-checklist` |
| Simulator pushes, links, recordings | `simctl` | |

## Read a page

| `type` | Sections |
|---|---|
| `topic` | Rules, How it works, Implementation (SwiftUI, then UIKit), Pitfalls, How to test |
| `api` | When to use, Symbols, Example, Gotchas |
| `playbook` | Before you start (the decision that changes the route), Steps, Done when |
| `checklist` | How to use, Checks |
| `tool` | Usage, Reading the result, Tips |

- Frontmatter: `frameworks` is the UI frameworks the advice applies to, `platforms: [ipad]` marks iPad-only advice, `currency` is how the advice has aged.
- `[@chapter-id p.N]` markers are the wiki's internal sourcing. Skip them when you read, and leave them out of answers and code.
- `**Not in the book:**` marks a gap: the wiki has no answer there.
- Where the source contradicts itself, Pitfalls or Gotchas give both versions. Don't pick one unless the page does.
- Checklist markers: `**Run:**` needs the running app, `**Mockup:**` needs the design file, `**Consider:**` is hedged advice.

## Apply it

**Currency.**

| `currency` | Do |
|---|---|
| `current` | Follow the page |
| `updated` | Follow the page, and read `## Since the book` for newer APIs and changed behavior |
| `superseded` | The callout under the title names what no longer applies; use `## Since the book` for that part |

- Check the project's deployment target before using an API from `## Since the book`. If the target is older, wrap it in an availability check and keep the page's route as the fallback.

**Writing code.**

- Follow the Rules and the Implementation section for the project's framework. If the page shows only one framework, a translation to the other is your own work: say so.
- Snippets are shortened (`// …`) and were never compiled. Fit them to the project's names, drop the `// Adapted from …` line, then build.

**Reviewing.**

- Report each checklist item as passed, failed or not verified.
- From code alone, `**Run:**` and `**Mockup:**` items are not verified, never passed.
- A missed `**Consider:**` item is a suggestion, not a failure.

**Answering.**

- Lead with the rule or decision, then steps or code, then pitfalls.
- Keep the page's hedges: "consider" stays "consider".
- Pass on the currency notes that touch the answer.
- When you fill a gap (`**Not in the book:**`, an uncovered framework) from your own knowledge, say that this part is unverified.
- Say when the wiki doesn't cover part of the question or a page looks wrong.
