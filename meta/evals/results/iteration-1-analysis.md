# Eval iteration 1: failure analysis and fix list (Phase 9.3)

Written from `meta/evals/results/iteration-1.md`, the supervisor notes, the 100 with_skill `reads.md` files, the per-run `grading.json` and `trace.json`, `meta/evals/targets.yaml`, the wiki and `raw/chapters/`. It proposes changes; it applies none. Every book citation below was checked against the raw chapter.

## Summary

**Target page within 3 reads (sonnet 52%, opus 70%; target 90%).** The wiki has the pages and links them; the route is one step too long. The Skill call is read 1, so the target must be the first or second thing opened. 24 sonnet runs and 15 opus runs missed. In all 36 misses where the skill was loaded, a playbook, checklist, hub or second search sat between the Skill call and the first topic page. In all 36, the first wiki page the run opened links at least one target page in its body: one direct follow would have hit read 3 in the 30 runs that opened it at read 2. The cause is `skill/SKILL.md`: its task table sends most tasks to a playbook or checklist, its protocol says "read a linked page only for the step you are working on" and "stop when you can answer", and nothing says that a second playbook or a search after a playbook is the wrong next step. Opus does better only because it searches aliases first more often (16 runs reached the target as `Skill > Grep > page`, sonnet 7). The remaining 3 sonnet misses never loaded the skill.

**with_skill beats both baselines (sonnet 0.89 vs 0.86 pass; opus 0.92 vs 0.93 fail).** The opus gap is 0.01 on single runs, inside noise. Of the failed and partial points I checked on the weak tasks, the wiki lacks the book's point in two places (the audit checklist has no item from the SwiftUI accessibility chapter; `accessibilityfocusstate` lacks the low-cost test). Everything else is on a page. The losses come from three patterns: the page with the point was not opened (colors P3, menu review P2 and P4, memory and scope on sonnet); the page was read but the answer treated the book's rule as an optional aside or stated it without doing it in the code (download progress P3, mood journal P1 and P4, photo grid P4); or the model replaced the book's technique with its own preference (privacy overlay, `EnvironmentKey`, a real `Button` over `accessibilityRepresentation`). The raw_grep runs read the whole chapter passage, so they see every point of a single-chapter task; the wiki spreads a chapter over several pages, and a run that stops after one or two pages misses the rest. The routing fix therefore serves correctness too.

**Trigger accuracy (sonnet 19/20 pass, opus 18/20 fail).** Two false positives: unit-testing CloudKit record mapping with XCTest (3/3 on both models) and the App Review 5.1.1 purpose-string reply (opus 3/3, sonnet 1/3). The description names CloudKit and has no exclusion for tests or App Review. Separately, sonnet did not load the skill in three eval tasks (`design-running-app-scope`, `journal-memory-terminal`, `journal-qa-simulator-script`): the description names neither developer tools nor release scoping, and "crashes" in the not-for list sits close to "gets killed for memory".

## Navigation breakdown

Navigation calls are Skill, Read, Grep and Glob, without reads of the task's own files. Y = playbook or checklist, G = search, H = hub, P = topic, api or tool page.

| Category | Pattern after Skill | sonnet | opus | Examples |
|---|---|---|---|---|
| Hit: target opened first | P | 13 | 13 | ux-paywall-timing, design-budget-sheets, ux-packing-list-undo |
| Hit: one search, then target | G P | 7 | 16 | a11y-recipe-rotor, tech-hike-low-power, journal-memory-terminal (opus) |
| Hit: synthesis page, then a target it links | Y P | 6 | 6 | tech-reading-list-sync, ux-onboarding-plan, a11y-onboarding-motion |
| **Hits** | | **26** | **35** | |
| Miss: synthesis page, then a search | Y G … | 7 | 6 | a11y-podcast-row-actions, a11y-inspector-routine, cross-streak-celebration, a11y-menu-screen-review |
| Miss: synthesis page, then a second synthesis page | Y Y … | 8 | 7 | a11y-expense-sheet-review (Y Y Y), tech-habit-widget-plan, design-backup-copy, a11y-dynamic-type-review, ux-run-summary-review |
| Miss: search, then a synthesis page | G Y P | 2 | 2 | design-article-status-bar (both), a11y-icon-scaling (sonnet), a11y-flashcard-paging (opus) |
| Miss: hub in the route | G H P, H G P | 3 | 0 | a11y-banking-switch-control, journal-locale-pro-testing, ux-ipad-shortcuts |
| Miss: two searches | G G P | 1 | 0 | tech-trip-planner-windows |
| Miss: skill not loaded | none | 3 | 0 | design-running-app-scope, journal-memory-terminal, journal-qa-simulator-script |
| **Misses** | | **24** | **15** | |

What the table says:

- A playbook or checklist as the first page is not the problem by itself: 12 runs hit the target at read 3 that way. The miss happens at the next call: a search (13 runs) or another playbook or checklist (15 runs).
- 21 of the 24 sonnet misses and all 15 opus misses happened with the skill loaded; 30 of those 36 opened a playbook, checklist or hub at read 2 that links a target in its body. A rule for the call after it fixes them without any page change.
- Runs that searched after a playbook did so because the playbook did not name the feature the task was about (Magic Tap, Voice Control names, `performAccessibilityAudit`, drag reorder). An alias search as the first call would have reached the page at read 3. The task table routed them to the playbook.
- Three review tasks stopped at synthesis pages (`a11y-dynamic-type-review` on both models, `ux-run-summary-review` on sonnet) and scored 0.92 to 1.00.

**Is the metric fair?** For `a11y-dynamic-type-review` it is not: checklist plus playbook carried the full answer, and the "no target page read" is the definition (synthesis pages are not targets). The definition stays, for comparability. For most other misses the metric points at a real cost: the runs that reached topic pages late made 6 to 8 navigation calls, and the two weakest review answers (`a11y-menu-screen-review`, `design-journal-colors`) are the ones where the page with the fix was opened late or never. Fix A1 below moves the number and makes answers better where a checklist item or playbook step is thinner than its topic page. On tasks like the Dynamic Type review it only moves the number, at the price of one more read.

## Per-task findings (correctness)

Verdict strings are `sonnet / opus` for with_skill. "Has it" names the page and the rule.

| Task | Failed point | Classification | Evidence | Fix |
|---|---|---|---|---|
| design-journal-colors | P2 text roles first, lighter subheading (F / F) | Wiki has it, model ignored it | `color-hierarchy` rules 2 and 5; both runs read the page | A4 |
| design-journal-colors | P3 brand color as the tint, light and dark values close (F / p) | Routing miss | `tint-and-accent-color` has both rules; neither run opened it; `dark-mode` and `color-contrast` do not link it; the task table's color row omits it | A2, B5 |
| design-journal-colors | P5 fewer colors than the web (F / pass) | Wiki has it, buried | `color-hierarchy` rule 9 of 10; sonnet kept all 17 colors | A4 |
| design-journal-colors | P1 high-contrast variants (p / pass) | Wiki has it, with a declared gap | `semantic-colors` lists the High Contrast variants and a Not-in-the-book bullet on how to add them | none |
| journal-memory-terminal | all points (sonnet 0.50) | Skill not loaded | zero wiki reads | A3 |
| journal-memory-terminal | P3 clean, dirty, compressed, 16 KB pages (opus p) | Wiki has it, buried | last paragraph of `vmmap` Reading the result, after two tables | B4 |
| journal-memory-terminal | P1 process id, Attach to Process; P2 coalesced totals (opus p) | Wiki has it, model shortened | `vmmap` Setup 1-3 and Usage | none |
| a11y-menu-screen-review | P2 action read before the name, sort priority (p / p) | Wiki lacks a checklist item; routing miss | `voiceover-reading-order` has `accessibilitySortPriority`; no run opened it; `accessibility-audit-checklist` has no source in a11y-swiftui at all | B1 |
| a11y-menu-screen-review | P4 `accessibilityZoomAction` plus announcement (p / p) | Same | `zoom-support` never opened; not linked from the checklist or the playbook | B1 |
| a11y-menu-screen-review | P1, P3 `accessibilityRepresentation` (pass / p) | Model preference | opus read `accessibilityrepresentation` and still preferred a real `Button` and Swift Charts | A4 |
| cross-streak-celebration | P6 custom `EnvironmentKey` for both settings (F / F) | Model declined the book's sample, with reason | `environmentkey` Gotchas say the sample looks inverted and its `static let` default may not follow live changes; both answers say they would not copy it | none (see Do not change) |
| cross-streak-celebration | P5 one animation, two jobs (p / p) | Wiki has it, buried | `micro-animations` rule 8 of 13; both read it | A4 |
| design-running-app-scope | all points (sonnet 0.67) | Skill not loaded | zero tool calls | A3, A2 |
| design-running-app-scope | P3 one or two differentiators, with the warning (opus F) | Wiki has it; strict grading; fails in every config | `keep-or-cut` line 27 and Pitfalls; opus reached the page at read 5 via two playbooks and `version-one-scope` | A2 |
| journal-locale-pro-testing | P6 dash, overrides UserDefaults for that run only (F / F) | Sonnet: misleading wording on the page it read. Opus: read the right page, omitted it | `environment-variables` Related calls launch arguments "stored in `UserDefaults`"; sonnet wrote that they persist. `launch-arguments` states the one-run override in its lead | B3 |
| journal-locale-pro-testing | P3 `-NSShowNonLocalizedStrings` (sonnet p) | Routing miss | sonnet went hub > search > `environment-variables`, never `launch-arguments` | A1, A2 |
| tech-mood-journal-privacy | P6 keep the material overlay (p in all six answers) | Model knowledge against the book | `lacontext` prints the `.thinMaterial` sample; its When-to-use bullet says only "cover it" | B6 (small) |
| tech-mood-journal-privacy | P1 Face ID from a button (sonnet p); P4 check before each read (opus p) | Rule stated, code does not follow it | both rules are on `lacontext` and `privacy-principles`; the answers name them and the code does the opposite | A4 |
| ux-lesson-download-progress | P3 `Progress` into `ProgressView` (p / p) | Wiki has it, treated as optional | `progress` Symbols and Example (`ProgressView(loader.work)`); both read it | A4 |
| ux-lesson-download-progress | P5 formatters for plurals; P6 background loading (p / p) | Wiki has it, applied weakly | `loading-states` rules at lines 30-31 | A4 |
| a11y-form-error-focus | P4 move focus only for a low-cost step that helps every time (p / p) | Wiki lacks the point on the page reached | the test is on `actions-on-accessibility-focus` and `accessibility-focus`; both runs read `accessibilityfocusstate`, whose sources stop at p.130 and which links the other page only under Related | B2 |
| a11y-form-error-focus | P2 why the state is optional (opus p) | Wiki has it (Gotchas), model omitted the reason | `accessibilityfocusstate` line 97 | none |
| a11y-flashcard-paging | P6 Screen Curtain from a cold launch with a goal (p / F) | Wiki has it, model ignored it | `accessible-gesture-controls` How to test; both read it | A4 |
| a11y-flashcard-paging | P5 `.announcement` while syncing (opus p) | Model choice (`.screenChanged`) | `voiceover-announcements` read | none |
| journal-qa-simulator-script | P5 `simctl diagnose` and the personal-data warning (F / p) | Sonnet: skill not loaded. Opus: read it and left `diagnose` out on purpose | `simctl` When to use, Usage and Reading the result have it | A3 |
| design-article-status-bar | P3 outside the safe area is for media and games (p / p, all configs) | Wiki has it; strict grading | `safe-area` line 24, `status-bar` line 28 | none |
| tech-hike-low-power | P5 thermal state (p / F) | Wiki has it on the api page only | `processinfo`; `low-power-mode` mentions it only in Related | B7 |
| ux-note-menu-review | P6 preview closure or delayed navigation (F / p) | Routing miss | `context-menu-previews` not opened; `context-menus` links it | A1 |

Not wiki faults, no fix: `design-workout-feedback` P5 (rule on `haptics` line 28, both answers kept a haptic on every stepper tap), `ux-photo-grid-review` P5 (hedge on profiling dropped), `tech-episode-dark-mode` P2 (7:1 is on `color-contrast` and the checklist), `a11y-banking-switch-control` P5.

## Fix list

Ordered by expected effect inside each group; A1 to A3 carry most of it.

### A. `skill/SKILL.md`: routing and description

**A1. Rewrite "Find the page in three reads" so the page a run answers from is a topic, api or tool page.** Proposed text:

```markdown
## Find the page in three reads

Rules, code and pitfalls are on topic, api and tool pages. A playbook or checklist only gives the order of work and what to verify; a hub only lists pages. Answer from a topic, api or tool page.

1. **Route.** Take the page in the "Rules and code" column of the [task table](#tasks). No row fits: run one alias search with two to four distinctive terms, `rg -i '^(title|aliases):.*(rotor|heading)' references/wiki/`, and open the topic or api hit. Skip a playbook, checklist or hub among the hits.
2. **Whole feature or whole-screen review.** Open one playbook or checklist. The next thing you open is the page a step or item links (after `→` on a checklist). Never open a second playbook, checklist or hub, and don't search again, before you have read a topic page.
3. **Before you write code for a step or report an item as failed,** read the page it links. The fix and the pitfalls are there.
4. **Open the source text only for a full code listing.** (unchanged)

Stop when you can answer from a topic, api or tool page. (rest unchanged)
```

Also in "Hubs": add "Open a hub only to browse a domain. With a term to search for, search." And in "Search", make the multi-term alternation the first example (opus's successful pattern).
Why: fixes the 15 Y Y and 13 Y G misses, and with the hub line the 3 hub misses. Risk: one extra read on tasks a checklist answers alone (about 3 runs per model); a model may still read two checklists on a broad review. Improves answers as well as the metric wherever the topic page holds more than the checklist item.

**A2. Give the task table a topic column and rows for the features that had none.** New header: `| Task | Rules and code | Steps | Review |`. Existing rows keep their playbook under Steps and gain the topic pages below; new rows have no playbook. All slugs exist.

| Task | Rules and code (new) | Fixes |
|---|---|---|
| Custom control with VoiceOver, Switch Control, Voice Control | `accessibility-labels-hints-values`, `accessibility-traits` | expense-sheet, flashcard |
| Custom SwiftUI view: tap gesture, `Canvas`, custom tab bar, zoom (new) | `accessibilityrepresentation`, `custom-tab-bar-accessibility`, `zoom-support`, `voiceover-reading-order` | a11y-menu-screen-review |
| Row with several actions, Magic Tap (new) | `custom-accessibility-actions`, `magic-tap` | a11y-podcast-row-actions |
| Switch Control, Voice Control (new) | `switch-control`, `voice-control`, `accessibility-input-labels` | banking, voice-control-rows |
| Dismiss, scroll or page with VoiceOver (new) | `accessible-modal-dismissal`, `accessibility-scrolling` | flashcard, expense-sheet |
| Large text on a screen | `dynamic-type`, `dynamic-type-layout`, `image-scaling-for-accessibility-sizes` | dynamic-type-review, icon-scaling |
| Accessibility Inspector, audits (new) | `accessibility-inspector`, `accessibility-inspector-audit` | a11y-inspector-routine |
| Reduce Motion, Reduce Transparency, other settings | `reduce-motion`, `accessibility-environment-values` | cross-streak-celebration |
| What ships in 1.0, what to cut, disagreements (new) | `keep-or-cut`, `version-one-scope` | design-running-app-scope |
| Navigation structure, iPhone and iPad | `navigation-structure`, `navigation-on-ipad` | design-recipe-navigation |
| Tab bar, navigation bar, toolbar | `choosing-a-bar`, `tab-bars`, `navigation-bars`, `toolbars` | design-plant-app-bars |
| Status bar, safe area (new) | `status-bar`, `safe-area` | design-article-status-bar |
| Colors and appearance | `color-hierarchy`, `semantic-colors`, `tint-and-accent-color`, `color-contrast`, `dark-mode` | design-journal-colors P3 |
| Copy on a screen | `interface-copy`, `formatting-dates-numbers-plurals` | design-backup-copy |
| Animation, delight, feedback (new) | `micro-animations`, `playfulness`, `feedback-and-reinforcement` | cross-streak-celebration |
| List screen: loading, empty state, search, menus | `loading-states`, `empty-states`, `search`, `search-refinements` | ux-recipe-search |
| Localize | `internationalization`, `text-direction-and-length`, `testing-localization` | ux-run-summary-review |
| Hardware keyboard shortcuts (new) | `hardware-keyboard-support` | ux-ipad-shortcuts |
| Handoff, Spotlight, quick actions | `handoff`, `spotlight`, `nsuseractivity`, `quick-actions` | cross-journal-continuity |
| Widget | `widgets`, `interactive-widgets` | tech-habit-widget-plan |
| Drag and drop, reorder (new) | `drag-and-drop`, `table-view-drag-and-drop` | tech-board-drag-reorder |
| Multiple windows (new) | `multiple-windows` | tech-trip-planner-windows |
| Launch arguments, environment variables, schemes (new) | `launch-arguments`, `environment-variables`, `xcode-schemes` | journal-locale-pro-testing |
| Memory footprint from Terminal (new) | `vmmap`, `image-downsampling` | journal-memory-terminal |

Why: with a topic page in the first column the target is read 2. Risk: the table grows from 30 to about 40 rows and SKILL.md from 130 to about 150 lines; it mirrors the eval's topics, so keep the rows general (features, not task wording). Rows must stay in step with page renames: add a check to `tools/build_skill.py` that every slug in the table exists, if it has none.

**A3. Replace the description** (1,018 characters; `tools/build_skill.py` enforces `MAX_DESCRIPTION = 1024`; the current one has 902):

> Wiki of iOS app guidance (from the book A Best-in-Class iOS App) on accessibility, design, user experience, frameworks and developer tools. Use it whenever you build, design, review or scope a screen or feature of an iOS or iPadOS app in SwiftUI or UIKit: VoiceOver, Dynamic Type and other accessibility work; navigation, tab and navigation bars, modals, color, typography, Dark Mode; what to ship in 1.0 or cut; onboarding, paywalls, search, empty and loading states, haptics, undo, context menus, localization, launch time, scrolling; CloudKit sync with CKSyncEngine, widgets, App Intents, Spotlight, Handoff, deep links, notifications, App Clips, sharing, drag and drop; iPad sidebars, keyboard, pointer, windows; simctl Simulator commands, vmmap memory use, launch arguments, Xcode schemes. Also for accessibility, design or UX reviews, even when the book is not named. Not for Swift language questions, compiler errors, crash stack traces, concurrency bugs, unit tests, CI, App Review replies, or other platforms.

Changes and what each is for: "developer tools" plus the simctl, vmmap, launch-argument and scheme terms (the three sonnet runs without the skill); "scope" and "what to ship in 1.0 or cut" (`design-running-app-scope`, whose prompt never says iOS); "CloudKit sync with CKSyncEngine" and "unit tests" in the not-for list (the XCTest false positive); "App Review replies" (the 5.1.1 false positive); "crash stack traces" instead of "crashes", so a memory-kill question is not excluded while trigger 11 (EXC_BAD_ACCESS with a stack trace) still is; "CI" keeps trigger 16 (GitHub Actions on a simulator) out now that the Simulator is named.
Risk: "simctl Simulator commands" could pull in trigger 16, and "unit tests" could suppress a request to test accessibility (the description still says "accessibility work" and "reviews"). Rerun all 20 triggers three times per model before accepting; if 16 flips, drop "Simulator" and keep "simctl". The 5.1.1 case is debatable (`privacy-principles` and `info-plist-keys` cover purpose strings), but the label stays.

**A4. Add two lines under "Apply it".** Under Writing code: "If the answer states a rule from a page, the code in the answer follows it. A rule you only mention in a closing note is a rule you did not apply." Under Answering: "Go through the page's Rules one by one against the task. Where you choose another technique than the page's, name the page's technique first and say why you leave it."
Why: the largest class of partial verdicts with the right page read (mood journal P1 and P4, download progress P3, flashcard P6, colors P2 and P5, menu review P1 and P3, photo grid P4). Risk: longer answers; no effect on the navigation metric.

### B. Wiki page fixes backed by the book

**B1. `accessibility-audit-checklist`: add the SwiftUI items.** The checklist cites nine chapters and nothing from a11y-swiftui. Add four items, each linked: a view that acts through `onTapGesture`, or draws in a `Canvas`, is exposed through an accessibility representation [@a11y-swiftui pp.329-335] → `accessibilityrepresentation`; inside a combined element the important content is read first, with a sort priority where needed [@a11y-swiftui pp.336-339] → `voiceover-reading-order`; a pinch-only zoom has a zoom action and announces the new level [@a11y-swiftui pp.339-340] → `zoom-support`; a hand-built tab bar carries the tab bar trait [@a11y-swiftui pp.340-342] → `custom-tab-bar-accessibility`. Write each from the cited raw pages. Needs C1. The page has 108 lines, so they fit. Why: `a11y-menu-screen-review` P2, P4 and its read count of 5 to 7. Risk: low.

**B2. `accessibilityfocusstate`: add the focus-moving test.** One bullet under When to use: before moving focus automatically, check that the step is low cost and would help, not annoy, every time [@a11y-focus pp.130-131], with a link to `actions-on-accessibility-focus`. Widen the first source range to pp.128-131 (C2). Raw p.131 prints the two questions ("low cost", "helpful or obnoxious"). Per the one-rule-one-page convention the rule stays owned by `actions-on-accessibility-focus`; this page gets a line and the link. Why: `a11y-form-error-focus` P4 on both models. Risk: low.

**B3. `environment-variables`: fix the wording about launch arguments.** The Related entry says launch arguments are "stored in `UserDefaults`", and the comparison table says "`UserDefaults`, for the process". Say what the book says: they override or add a `UserDefaults` value for the current process and are removed when it ends [@journal-environment pp.1423-1424]. Sonnet read this page only and wrote that launch arguments persist. Risk: none.

**B4. `vmmap`: move the three kinds of memory up.** Put clean, dirty and compressed memory and the 16 KB page size [@journal-vmmap pp.1442-1443] in a short table at the top of Reading the result, before the footprint rows, since the sentence "dirty and swapped memory is what you probably need to address" depends on it. No new content. Why: `journal-memory-terminal` P3. Risk: none.

**B5. Color pages: link the tint page where the brand color comes up.** In `color-hierarchy` rule 1 ("after your brand color"), add a navigation sentence to `tint-and-accent-color`; add `tint-and-accent-color` to the Related of `dark-mode` and `color-contrast` (C3). Navigation only, no new claims. Why: `design-journal-colors` P3; neither model opened the tint page in five and six reads. Risk: none.

**B6. `lacontext`: name the cover in the rule.** The first When-to-use bullet says "cover it"; the book's cover is a material over the content, put back as "the blur view" on backgrounding [@tech-security p.1272; @tech-security p.1273]. Say "cover it with a blur (the sample fills an overlay with a material)". Why: all six answers swapped the material for an opaque cover; with the rule stated, a with_skill answer can at least report the book's choice. Expected effect small: this is model knowledge. Risk: none.

**B7. `low-power-mode`: one navigation sentence** that the thermal state, the second signal the chapter handles in the same object, is on `processinfo` (already in `links`). Why: `tech-hike-low-power` P5 (opus omitted it). Risk: none.

**B8. Cross-links the tracers found missing (navigation only, verified that the target page exists and holds the content):**

| From | To | Run it serves |
|---|---|---|
| `accessibility-scrolling` | `custom-accessibility-actions` | a11y-flashcard-paging |
| `modality`, `sheets-and-detents`, `multiple-windows` | `navigation-on-ipad` | design-budget-sheets, tech-trip-planner-windows |
| `feedback-and-reinforcement`, `haptics` | `voiceover-announcements` | design-workout-feedback |
| `local-notifications` | `privacy-principles` (ask in context) | tech-plant-notifications |
| `localization-checklist`, `localize-an-app` | `dynamic-type-layout` (text growth) | ux-run-summary-review |
| `tab-bars`, `toolbars`, `navigation-bars` | `accessibility-labels-hints-values`, `tint-and-accent-color` | design-plant-app-bars |
| `ipad-readiness-checklist` | `status-bar`, `safe-area` | design-article-status-bar |

Each is a Related entry or a navigation sentence; none states a rule. The book's bar, loading and localization chapters do not make these connections themselves (`rg` finds no accessibility label in design-bars and no Reduce Motion in ux-loading-states), so no rule may be added with them. Risk: `## Related` lists grow; keep each to one line.

### C. Manifest changes

- **C1.** `accessibility-audit-checklist`: add `a11y-swiftui pp.329-342` to `sources`; add `accessibilityrepresentation`, `zoom-support`, `custom-tab-bar-accessibility` to `links`. Add the alias "SwiftUI accessibility review" (aliases 3 → 4).
- **C2.** `accessibilityfocusstate`: `sources` `a11y-focus pp.128-131, a11y-focus pp.134-136`; add `actions-on-accessibility-focus` to `links` if it is not there.
- **C3.** `links` for every pair in B5 and B8, so lint enforces them.
- **C4.** Aliases. Add where a first search missed (check ownership with `rg -i '^aliases:.*<term>' wiki/` first): `keep-or-cut` gets "what ships in 1.0", "launch scope"; `vmmap` gets "memory footprint", "memory from Terminal"; `status-bar` gets "content under the status bar". (`table-view-drag-and-drop` already owns "reorder rows".)
- **C5. No new pages.** Every key point of the 50 tasks has a page in `targets.yaml`; no failure in this iteration traces to a missing page.
- **Not recommended now:** a line at the top of every playbook and checklist ("rules and code are on the linked pages"). It would be a template change (a `design` operation over 32 pages). Do it only if A1 leaves the Y Y pattern above 10% of runs.

### D. For `backlog.md` (not in the book; no wiki content)

Checked with `rg -i` over `raw/chapters/`: no hit, or a hit only in a screenshot transcription.

- Under "Open questions" (currency pass may answer under `## Since the book`): `Label` with `.labelStyle(.iconOnly)`; `Image(decorative:)`; a 44 pt minimum tap target; `performAccessibilityAudit` limits (the page has it only in Since the book); `NavigationSplitView` collapse on iPhone (the name is not in the book; pages have it in Since the book); StoreKit `displayPrice`; `hasActiveDrag`; `String(format:)` and locale; stale images on cell reuse; a StoreKit configuration file (ux-localization p.783 shows only the scheme option "StoreKit Configuration: None" in a transcript).
- Not in the book, no action: Voice Control name collisions (a11y-voice-control describes the overlays, not duplicate names); a notification permission prompt that appears only once (tech-notifications does not say); Reduce Motion for skeleton shimmer (ux-loading-states does not mention it); custom actions as a paging alternative (a11y-navigation prints no custom action); where to attach Magic Tap (already a declared Not-in-the-book bullet).
- Already in the wiki on a page the run did not open (routing, covered by A1, A2, B8): `accessibilityViewIsModal` (`accessible-modal-dismissal`, `voiceover`), the SwiftUI header trait (`accessibility-traits`, linked from `voiceover-rotor`), `.contain` against `.combine` (`accessibilityelement-children`), `canUndo` (`undo-and-redo`, `undomanager`), `title3` at 20 pt (`dynamic-type` line 48), `simctl erase` (`simctl` Usage), `AppleLocale` (`launch-arguments`, `testing-localization`), Debug and Release configurations (`xcode-schemes`, linked from `environment-variables`), `kCGImageSourceShouldCacheImmediately` (`image-downsampling`).
- Suspected book errors: `-NSDoubleLocalizedString` (ux-localization p.782, journal-environment pp.1423-1426) against Apple's `-NSDoubleLocalizedStrings` is already in `backlog.md`. Check that `launch-arguments` and `testing-localization` flag the printed form under Tips or Pitfalls, as the Code rules require.

## What we should not change

- **The target definition.** Playbooks and checklists stay out of `pages` in `targets.yaml`. Counting them would lift both models over 80% at once and hide the long routes that A1 and A2 shorten.
- **The eval tasks, key points and trigger labels.** Changing them after the runs makes iteration 2 incomparable. That includes the debatable 5.1.1 trigger and the strictly graded points that fail in every config (`design-running-app-scope` P3, `design-article-status-bar` P3, `tech-mood-journal-privacy` P6): they cost with_skill and the baselines the same.
- **The Gotchas on `environmentkey`.** Both models declined the book's `EnvironmentKey` sample because the page reports, with citations, that the sample looks inverted and that its default may not follow a live change. That cost P6 of `cross-streak-celebration` twice. The page is right to say it; softening it to win the point would trade faithfulness for score. A4's "name the page's technique first" is the furthest the skill should go.
- **The book's code and claims.** No fix from the tracers' themes may add an API the cited pages do not print (group D). Material overlay, `-NSDoubleLocalizedString` and the `Progress` sample stay as printed.
- **The stop rule.** "Stop when you can answer" keeps reads and tokens down (4.8 and 5.3 reads on average, no raw chapter opened in any run). A1 only changes where a run may stop: on a topic, api or tool page.
- **Page splits or merges.** No failure traces to a page over its length limit or to a thin page. The buried rules (B4, and rule order on `color-hierarchy` and `micro-animations`) are a matter of order inside a page.

## Expected effect

| Target | Now | After A1-A3 and B1-B8, estimate |
|---|---|---|
| Target within 3 reads | sonnet 52%, opus 70% | sonnet 82-90%, opus 88-94%. If every loaded run followed A1, 47 and 50 of 50 would hit; the estimate assumes the rule is followed in about three of four former misses. Sonnet is the one at risk of staying under 90% |
| with_skill above both baselines | sonnet +0.03, opus -0.01 | sonnet +0.04 to +0.06 (three runs gain the skill), opus +0.00 to +0.03 from B1-B4 and A4. One run per cell cannot separate a 0.01 gap: run the weak tasks twice or report the difference with its spread |
| Trigger accuracy | sonnet 19/20, opus 18/20 | 19-20 of 20 on both, if "simctl Simulator commands" does not pull in trigger 16 |
