# Overview

This wiki turns Jordan Morgan's *A Best-in-Class iOS App* (the May 2025 edition) into 295 pages for an agent that is building, designing or reviewing an iOS app. Every rule, API name and code sample on a page cites the book page it comes from. The book predates iOS 26. Every page was compared with Apple's documentation on 2026-12-01: 86 are `current`, 206 `updated` and 3 `superseded`, and what changed sits in a dated `## Since the book` section on the page.

## Find a page

1. **A task or a review** ("make this cell accessible", "review the paywall") → the [playbooks](#tasks-playbooks) and [checklists](#reviews-checklists) below, or the Start here table of a hub.
2. **An API or a term** → `rg -i '^aliases:.*<term>' wiki/`. Each alias belongs to exactly one page, the one a search for it should land on.
3. **A symbol you already know** → open `wiki/<symbol in lowercase>.md` (`wiki/undomanager.md`, `wiki/uiaccessibilitycustomrotor.md`). A family of symbols gets a descriptive slug instead.
4. **Browsing** → [index.md](index.md) lists every page with its one-line summary, by domain and type.
5. **Something the wiki may not cover** → [What the book covers and what it leaves out](wiki/book-scope.md) lists the frameworks the book leaves out (ARKit, CarPlay, HomeKit, Apple Pay and others).

## Domains

Each domain has a hub that routes common tasks and lists every page of the domain. A page can belong to more than one domain.

| Hub | Book part | Pages | What it covers |
|---|---|---|---|
| [Accessibility](wiki/accessibility.md) | Book One | 76 | VoiceOver, the rotor, custom actions, Switch Control, Voice Control, Dynamic Type, the accessibility settings, Accessibility Inspector |
| [Design](wiki/design.md) | Book Two | 54 | The design process from mission statement to voice, navigation and bars, modality, color, typography, layout across devices |
| [User experience](wiki/user-experience.md) | Book Three | 88 | First run, paywalls, search, loading and empty states, state restoration, haptics, undo, context menus, text, localization, launch and scrolling performance |
| [iOS technologies and frameworks](wiki/technologies.md) | Book Four | 95 | CloudKit and `CKSyncEngine`, widgets, notifications, App Intents, sharing and drag and drop, Dark Mode, scenes and windows, VisionKit and machine learning |
| [Developer tooling](wiki/developer-tooling.md) | The Journal, plus the test tools of the other books | 18 | simctl, plutil, vmmap, launch arguments, environment variables, schemes, Accessibility Inspector |
| [iPad](wiki/ipad.md) | All parts | 17 iPad-only, more shared | Size classes, sidebars, inline editing, keyboard, pointer, multiple windows, Pencil |

[What the book covers and what it leaves out](wiki/book-scope.md) is the one page about the book itself.

## Page types

| Type | Pages | Open it when you ask | Sections |
|---|---|---|---|
| `hub` | 6 | Where do I start? | Start here, Pages, Principles |
| `topic` | 152 | What should I do, and why? | Rules first, then How it works, Implementation (SwiftUI, then UIKit), Pitfalls, How to test |
| `api` | 89 | How do I call it? | When to use, Symbols, Example, Gotchas |
| `playbook` | 18 | In what order? | Before you start (the decision that changes the route), numbered Steps, Done when |
| `checklist` | 14 | Is it right? | How to use, Checks |
| `tool` | 16 | How do I test or debug it? | Usage, Reading the result, Tips |

Most features have a topic page only. An api page exists where the book's API detail would not fit on the topic, or where several topics share the API (`NSUserActivity`, `Transferable`, `NSItemProvider`).

## Tasks: playbooks

Each step holds the rule in a sentence or two, cites the book and links to the page with the detail.

| Task | Playbook |
|---|---|
| Make a custom control accessible | [Make a custom control accessible](wiki/make-a-custom-control-accessible.md) |
| Make a dense list cell accessible | [Make a list cell accessible](wiki/make-a-list-cell-accessible.md) |
| Support large text on a screen | [Support Dynamic Type on a screen](wiki/support-dynamic-type.md) |
| React to Reduce Motion, Reduce Transparency and the other settings | [Adapt a screen to accessibility settings](wiki/adapt-to-accessibility-settings.md) |
| Test a screen with VoiceOver, Voice Control and the Inspector | [Test a screen with assistive technologies](wiki/test-accessibility.md) |
| Design an app from nothing | [Start an app design from nothing](wiki/start-an-app-design.md) |
| Plan navigation and bars | [Choose navigation and bars for an app](wiki/choose-navigation-and-bars.md) |
| Build the first launch: onboarding, login, paywall | [Build the first-run experience](wiki/first-run-experience.md) |
| Add a paywall | [Add a paywall](wiki/add-a-paywall.md) |
| Finish a list screen | [Polish a list screen](wiki/polish-a-list-screen.md) |
| Localize the app | [Localize an app](wiki/localize-an-app.md) |
| Turn an iPhone app into an iPad app | [Polish an app for iPad](wiki/polish-for-ipad.md) |
| Send restored state, Handoff, Spotlight taps, URLs and quick actions to the right screen | [Route every entry point through one function](wiki/route-user-activities.md) |
| Open a screen from a link | [Choose and build a deep-link strategy](wiki/deep-linking.md) |
| Put app content in Spotlight, Siri, widgets and quick actions | [Surface app content across the system](wiki/surface-app-content.md) |
| Share, export, AirDrop, drag or print content | [Let people share and export content](wiki/share-content.md) |
| Sync data across devices | [Sync data with CloudKit](wiki/sync-data-with-cloudkit.md) |
| Build a widget | [Add a widget](wiki/add-a-widget.md) |

## Reviews: checklists

A reviewer who has only the code reports items marked `**Run:**` (needs the running app) and `**Mockup:**` (needs the design file) as "not verified", never as passed.

| Review | Checklist |
|---|---|
| A screen's accessibility | [Accessibility audit checklist](wiki/accessibility-audit-checklist.md) |
| Text and large sizes | [Dynamic Type and text checklist](wiki/dynamic-type-checklist.md) |
| A screen or a flow, as design | [Design review checklist](wiki/design-review-checklist.md) |
| A mockup against real data | [Stress-test a design against real data](wiki/design-robustness-checklist.md) |
| The words on a screen | [Copy review checklist](wiki/copy-review-checklist.md) |
| Light and dark appearance | [Dark Mode checklist](wiki/dark-mode-checklist.md) |
| An iPad build | [iPad readiness checklist](wiki/ipad-readiness-checklist.md) |
| A purchase flow | [Paywall checklist](wiki/paywall-checklist.md) |
| One language before it ships | [Localization checklist](wiki/localization-checklist.md) |
| Launch time and scrolling | [Launch and scrolling performance checklist](wiki/performance-checklist.md) |
| Permissions, secrets and URL handling | [Privacy and security checklist](wiki/privacy-and-security-checklist.md) |
| Notifications | [Notification checklist](wiki/notification-checklist.md) |
| A widget | [Widget checklist](wiki/widget-checklist.md) |
| A CloudKit sync layer | [CloudKit sync checklist](wiki/cloudkit-sync-checklist.md) |

## Threads across the books

The book files a topic that spans areas in one part only. These threads tie pages from different parts together; start at the first page of each.

| Thread | Pages |
|---|---|
| Text | [Dynamic Type](wiki/dynamic-type.md) → [Text that works](wiki/text-principles.md) → [Wrap text instead of truncating it](wiki/text-truncation-and-wrapping.md) → [Text direction and length across languages](wiki/text-direction-and-length.md) |
| Color and appearance | [Color starts with typography](wiki/color-hierarchy.md) → [Semantic colors](wiki/semantic-colors.md) → [Color contrast](wiki/color-contrast.md) → [Dark Mode](wiki/dark-mode.md) → [Materials and vibrancy](wiki/materials-and-vibrancy.md) → [Reduce Transparency](wiki/reduce-transparency.md) |
| Modality | [Modality](wiki/modality.md) → [Modal presentation styles](wiki/modal-presentation-styles.md) → [Half-height sheets and detents](wiki/sheets-and-detents.md) → [System modals](wiki/system-modals.md) → [Dismissing modals with VoiceOver](wiki/accessible-modal-dismissal.md) → [Reducing modality on iPad](wiki/reducing-modality-on-ipad.md) |
| Ways into the app | [Where launches and hand-ins arrive](wiki/scene-entry-points.md) → [NSUserActivity](wiki/nsuseractivity.md) → [Handoff](wiki/handoff.md), [State restoration](wiki/state-restoration.md), [Spotlight search](wiki/spotlight.md), [Home Screen quick actions](wiki/quick-actions.md), [Custom URL schemes](wiki/custom-url-schemes.md), [Universal Links and the site association file](wiki/universal-links.md) |
| Moving data between apps | [Transferable](wiki/transferable.md) → [NSItemProvider](wiki/nsitemprovider.md) → [Content types and custom UTTypes](wiki/uttype.md) → [The share sheet](wiki/share-sheet.md), [AirDrop](wiki/airdrop.md), [Drag and drop](wiki/drag-and-drop.md) |
| Sync | [CloudKit](wiki/cloudkit.md) → [Syncing with CKSyncEngine](wiki/cksyncengine-rules.md) → [CKSyncEngine](wiki/cksyncengine.md) |
| Speed | [Launch time](wiki/launch-time.md) → [Scrolling performance](wiki/scrolling-performance.md) → [Prefetching, cell reuse and lazy stacks](wiki/list-prefetching-and-lazy-stacks.md) → [Image decoding and downsampling](wiki/image-downsampling.md) |
| Feedback | [Feedback and reinforcement](wiki/feedback-and-reinforcement.md) → [Loading states](wiki/loading-states.md) → [Empty states](wiki/empty-states.md) → [Haptics](wiki/haptics.md) |

## Read a page

- **Citations.** `[@a11y-rotor pp.51-53]` is a chapter id and the book's pages; the PDF page index equals the printed page. Each chapter has a source card in `sources/<chapter-id>.md` with a summary, the takeaways and a section map.
- **Frontmatter.** `frameworks` says which UI frameworks the advice applies to (`[]` for design principles and tools), `platforms: [ipad]` marks iPad-only advice, `sources` lists the book pages the page may cite.
- **SwiftUI first.** Where the book shows both frameworks, SwiftUI comes first, then UIKit. Where it shows one, a line above the code says what is missing.
- **Code is the book's.** Snippets show what the cited pages print, shortened and marked `// Adapted from …` where lines were cut. Nobody has compiled them. A sample that looks wrong keeps its logic and is flagged under Pitfalls or Gotchas.
- **`**Not in the book:**`** marks what an implementer needs that the cited pages leave out. The wiki has no answer there. Anything you add from your own knowledge is unverified; keep it apart from the cited advice and say so.
- **Contradictions.** Where the book disagrees with itself, the page gives both versions with their pages under Pitfalls or Gotchas, and picks one only when the book does.
- **Currency.** `currency` says how the advice has aged: `current` still holds, `updated` holds but `## Since the book` adds newer APIs or behavior, each note dated and linked to an Apple source, and `superseded` carries a callout under the title that names what no longer applies.

## Where the book disagrees with itself across chapters

Each row's page holds both versions; follow it before you act on either.

| Question | Versions | Page |
|---|---|---|
| Where users switch Dark Mode | Notification Center [@design-color p.533]; Control Center [@tech-dark-mode p.1106] | [Dark Mode](wiki/dark-mode.md) |
| Which gesture activates an element | A double tap [@a11y-voiceover p.36; @a11y-voiceover p.48]; a two-finger tap [@a11y-actions p.85] | [UIAccessibilityAction](wiki/uiaccessibilityaction.md) |
| What the Magic Tap gesture is | A two-finger double tap [@a11y-actions pp.81-82; @a11y-voiceover p.36]; a two-finger tap [@a11y-actions p.87] | [Magic Tap](wiki/magic-tap.md) |
| What a two-finger swipe down reads | The screen "from the bottom" [@a11y-voiceover p.37]; the view through to its end, then the page turns [@a11y-navigation pp.183-184] | [VoiceOver gestures](wiki/voiceover-gestures.md) |
| How a SwiftUI view joins a rotor | `.combine` [@a11y-rotor p.74]; `.contain` puts a view in the Container rotor [@a11y-swiftui p.327] | [accessibilityElement(children:)](wiki/accessibilityelement-children.md) |
| What value `.pageScrolled` carries | `nil` in the sample [@a11y-navigation p.183]; the new position as a string [@a11y-notifications pp.252-253] | [Accessibility scrolling and page turns](wiki/accessibility-scrolling.md) |
| A segmented control in the title view | Can flatten navigation [@design-bars pp.472-473]; not meant for navigation [@design-navigation p.467] | [Navigation bars](wiki/navigation-bars.md) |
| How many tabs | Fewer than five [@design-bars pp.475-476]; the book's own examples show five [@design-bars p.475; @design-navigation pp.454-455] | [Tab bars](wiki/tab-bars.md) |
| When to ship on iPad | In version one or soon after [@design-your-app p.414]; not until the iPad design is intentional [@design-devices p.578] | [Designing for iPad](wiki/ipad-design.md) |
| System support for an empty search | None [@ux-search p.718]; `ContentUnavailableView.search` [@ux-reloading-data pp.868-869] | [Empty states](wiki/empty-states.md) |
| Whether sync protects against data loss | iCloud counts as protection [@ux-data-io p.986]; sync is no data-loss prevention [@tech-cloudkit p.1076] | [Data import and export](wiki/data-import-and-export.md) |
| The root view controller when Handoff routes | `GlossaryViewController` [@ux-handoff p.920]; a navigation controller that holds it [@ux-state-restoration p.742] | [Handoff](wiki/handoff.md) |
| What the speech language attribute guarantees | Accurate VoiceOver speech [@a11y-reading p.148]; correct Siri speech [@ux-localization p.787] | [Speech attributes for attributed strings](wiki/accessibility-speech-attributes.md) |

Disagreements inside one chapter are on the page that owns the topic, and the source cards' Notes list the book's typos and slips.

## Maintain the wiki

`AGENTS.md` in the repository holds the schema and the operations (ingest, compile, query, lint, currency). `backlog.md` collects open questions, suspected book errors and missing pages; `log.md` records every operation. From another project, the wiki is read-only: report gaps in your answer instead of editing it.
