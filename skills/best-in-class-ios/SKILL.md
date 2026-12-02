---
name: best-in-class-ios
description: "Wiki of iOS app guidance (from the book A Best-in-Class iOS App) on accessibility, design, user experience, frameworks and developer tools. Use it when you build, design, review or scope a screen or feature of an iOS or iPadOS app in SwiftUI or UIKit: VoiceOver, Dynamic Type and other accessibility work; navigation, tab and navigation bars, modals, color, typography, Dark Mode; what to ship in 1.0 or cut; onboarding, paywalls, search, empty and loading states, haptics, undo, context menus, localization, launch time, scrolling; CloudKit sync with CKSyncEngine, widgets, App Intents, Spotlight, Handoff, deep links, notifications, App Clips, sharing, drag and drop; iPad sidebars, keyboard, pointer, windows; iPhone Duo; simctl Simulator commands, vmmap memory use, launch arguments, Xcode schemes. Also for accessibility, design or UX reviews, even if the book is not named. Not for Swift language questions, compiler errors, crash stack traces, concurrency bugs, unit tests, CI, App Review replies, or other platforms."
license: "Not open source: see LICENSE.txt"
---

# Best-in-Class iOS

Paths are relative to this skill's directory. The files are read-only: never edit them.

## Find the page in three reads

Rules, code and pitfalls are on topic, api and tool pages. A playbook or checklist only gives the order of work and what to verify; a hub only lists pages. Answer from a topic, api or tool page.

1. **Route.** Take the page in the "Rules and code" column of the [task table](#tasks). No row fits: run one alias search with two to four distinctive terms, `rg -i '^(title|aliases):.*(rotor|heading)' references/wiki/`, and open the topic, api or tool hit. Skip a playbook, checklist or hub among the hits.
2. **Whole feature or whole-screen review.** Open one playbook or checklist. The next thing you open is the page a step or item links (after `→` on a checklist). Never open a second playbook, checklist or hub, and don't search again, before you have read a topic page.
3. **Before you write code for a step or report an item as failed,** read the page it links. The fix and the pitfalls are there.
4. **Open the source text only for a full code listing.** Follow the page's `full listing` link into `references/raw/chapters/`. Some builds leave `raw/` out.

Stop when you can answer from a topic, api or tool page. Don't open the source text to double-check a page; the pages have been verified against it.

## Search

Run from the skill directory, or put its path in front. The Grep tool takes the same patterns.

- **API names, terms or synonyms:** `rg -i '^(title|aliases):.*(rotor|heading)' references/wiki/` prints each hit's title and aliases. Put two to four distinctive terms in one search.
- **Known symbol:** open `references/wiki/<symbol in lowercase>.md` (`undomanager.md`, `cksyncengine.md`, `transferable.md`).
- **Topic in your own words:** `rg -i 'paywall' references/index.md` (every page's title and one-line summary; don't read the whole 560-line file).
- **Nothing found yet:** `rg -il '<term>' references/wiki/`, then `rg -n '<term>' references/raw/chapters/`.
- **Framework that may not be covered:** `references/wiki/book-scope.md` lists what the wiki leaves out.

Tips:

- Search distinctive words (`rotor`, `haptic`), not phrases: `voiceover rotor` matches no alias.
- On a miss, try another spelling: with and without spaces (`CoreData`, `Core Data`), the UIKit or SwiftUI name, an older name, part of a long name (`customrotor`).
- Each alias belongs to one page. Among several hits, open the page whose alias names your term exactly.
- A hit only in `raw/chapters/` means no page covers it. Read the passage around the hit and answer from it.

## Hubs

Each hub starts with a "Start here" task table, then lists every page of its domain. Paths: `references/wiki/<hub>.md`. Open a hub only to browse a domain. With a term to search for, search.

| Hub | Covers |
|---|---|
| `accessibility` | VoiceOver, rotor, custom actions, Switch Control, Voice Control, Dynamic Type, accessibility settings, Accessibility Inspector |
| `design` | Design process, navigation and bars, modality, color, typography, voice, iPhone and iPad layout |
| `user-experience` | First run, paywalls, search, loading and empty states, state restoration, haptics, undo, context menus, text, localization, performance |
| `technologies` | CloudKit and `CKSyncEngine`, widgets, notifications, App Intents, sharing and drag and drop, Dark Mode, scenes and windows, VisionKit, machine learning |
| `developer-tooling` | simctl, plutil, vmmap, launch arguments, environment variables, schemes |
| `ipad` | Size classes, sidebars, inline editing, keyboard, pointer, multiple windows, Pencil |

## Tasks

Paths: `references/wiki/<page>.md`. "Rules and code" is where you answer from; "Steps" and "Review" give the order of work and what to verify.

| Task | Rules and code | Steps | Review |
|---|---|---|---|
| Custom control usable with VoiceOver, Switch Control, Voice Control | `accessibility-labels-hints-values`, `accessibility-traits` | `make-a-custom-control-accessible` | `accessibility-audit-checklist` |
| Custom SwiftUI view: tap gestures, drawn content, hand-built tab bar, pinch zoom | `accessibilityrepresentation`, `custom-tab-bar-accessibility`, `zoom-support`, `voiceover-reading-order` | | `accessibility-audit-checklist` |
| Dense list or table cell with VoiceOver | `voiceover-reading-order`, `accessibilityelement-children`, `custom-accessibility-actions` | `make-a-list-cell-accessible` | `accessibility-audit-checklist` |
| Several actions on one element, Magic Tap | `custom-accessibility-actions`, `magic-tap` | | |
| Icon-only button, label, hint, value | `accessibility-labels-hints-values` | | |
| Switch Control, Voice Control | `switch-control`, `voice-control`, `accessibility-input-labels` | | |
| Dismiss, scroll or page with VoiceOver | `accessible-modal-dismissal`, `accessibility-scrolling` | | |
| Move VoiceOver focus after the screen changes | `screen-change-notifications`, `accessibility-focus` | | |
| Large text on a screen | `dynamic-type`, `dynamic-type-layout`, `image-scaling-for-accessibility-sizes` | `support-dynamic-type` | `dynamic-type-checklist` |
| Reduce Motion, Reduce Transparency, other settings | `reduce-motion`, `reduce-transparency`, `accessibility-environment-values` | `adapt-to-accessibility-settings` | |
| Test accessibility: VoiceOver, Voice Control, Inspector audits | `accessibility-inspector`, `accessibility-inspector-audit`, `screen-curtain` | `test-accessibility` | |
| Design an app from nothing | `app-mission-statement`, `target-audience`, `flow-sketching` | `start-an-app-design` | `design-review-checklist` |
| What ships in 1.0, what to cut | `keep-or-cut`, `version-one-scope` | | |
| Navigation structure, iPhone and iPad | `navigation-structure`, `navigation-on-ipad` | `choose-navigation-and-bars` | `design-review-checklist` |
| Tab bar, navigation bar, toolbar | `choosing-a-bar`, `tab-bars`, `navigation-bars`, `toolbars` | `choose-navigation-and-bars` | `design-review-checklist` |
| Status bar, safe area | `status-bar`, `safe-area` | | |
| Present modally or not | `modality`, `sheets-and-detents` | | |
| Colors and appearance | `color-hierarchy`, `semantic-colors`, `tint-and-accent-color`, `color-contrast`, `dark-mode` | | `dark-mode-checklist` |
| A mockup against real data | `text-truncation-and-wrapping`, `empty-states`, `dynamic-type-layout` | | `design-robustness-checklist` |
| Copy on a screen | `interface-copy`, `formatting-dates-numbers-plurals` | | `copy-review-checklist` |
| Animation, delight, feedback | `micro-animations`, `playfulness`, `feedback-and-reinforcement` | | |
| First launch: onboarding, login, paywall | `onboarding`, `deferred-login`, `paywall-timing` | `first-run-experience` | |
| Where the paywall goes: launch, onboarding, after an action | `paywall-timing` | | `paywall-checklist` |
| Paywall screen and purchase flow | `paywall-design`, `subscription-management` | `add-a-paywall` | `paywall-checklist` |
| List screen: loading, empty state, search, menus | `loading-states`, `empty-states`, `search`, `search-refinements` | `polish-a-list-screen` | |
| Launch time, stuttering lists | `launch-time`, `scrolling-performance` | | `performance-checklist` |
| Memory footprint, large images | `vmmap`, `image-downsampling` | | |
| Localize | `internationalization`, `text-direction-and-length`, `testing-localization` | `localize-an-app` | `localization-checklist` |
| Undo and redo, context menus, haptics | `undo-and-redo`, `context-menus`, `haptics` | | |
| Reopen where the user left off | `state-restoration` | | |
| Open a screen from a link | `universal-links`, `custom-url-schemes` | `deep-linking` | |
| Handoff, Spotlight, quick actions, routed to one place | `handoff`, `spotlight`, `nsuseractivity`, `quick-actions` | `route-user-activities` | |
| App content in Spotlight, Siri, widgets, quick actions | `app-shortcuts`, `spotlight` | `surface-app-content` | |
| Widget | `widgets`, `interactive-widgets` | `add-a-widget` | `widget-checklist` |
| Sync with CloudKit | `cloudkit`, `cksyncengine-rules`, `cksyncengine` | `sync-data-with-cloudkit` | `cloudkit-sync-checklist` |
| Share, export, AirDrop, print | `share-sheet`, `transferable`, `airdrop`, `airprint` | `share-content` | |
| Drag and drop, reorder | `drag-and-drop`, `drag-and-drop-swiftui`, `table-view-drag-and-drop` | | |
| Notifications and when to ask for permission | `notifications`, `local-notifications` | | `notification-checklist` |
| Permissions, secrets, URL handling | `privacy-principles`, `keychain` | | `privacy-and-security-checklist` |
| iPhone app to iPad app | `ipad-design`, `size-classes`, `sidebars` | `polish-for-ipad` | `ipad-readiness-checklist` |
| Multiple windows | `multiple-windows` | | |
| iPhone Duo: resizing across displays and poses, bars at the side, the fold (in `## Since the book`) | `size-classes`, `toolbars`, `safe-area`, `sheets-and-detents` | | |
| Hardware keyboard shortcuts | `hardware-keyboard-support` | | |
| Simulator pushes, links, recordings | `simctl` | | |
| Launch arguments, environment variables, schemes | `launch-arguments`, `environment-variables`, `xcode-schemes` | | |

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
- If the answer states a rule from a page, the code in the answer follows it. A rule you only mention in a closing note is a rule you did not apply.
- Snippets are shortened (`// …`) and were never compiled. Fit them to the project's names, drop the `// Adapted from …` line, then build.

**Reviewing.**

- Report each checklist item as passed, failed or not verified.
- From code alone, `**Run:**` and `**Mockup:**` items are not verified, never passed.
- A missed `**Consider:**` item is a suggestion, not a failure.

**Answering.**

- Lead with the rule or decision, then steps or code, then pitfalls.
- Go through the page's Rules one by one against the task. Where you choose another technique than the page's, name the page's technique first and say why you leave it.
- Keep the page's hedges: "consider" stays "consider".
- Pass on the currency notes that touch the answer.
- When you fill a gap (`**Not in the book:**`, an uncovered framework) from your own knowledge, say that this part is unverified.
- Say when the wiki doesn't cover part of the question or a page looks wrong.
