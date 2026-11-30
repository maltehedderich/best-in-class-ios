# Backlog

What the wiki is missing, open questions, and claims nobody has verified yet. `uv run tools/wiki.py build` regenerates the **Gaps** block. The sections after it are curated by hand.

## Gaps

<!-- generated:backlog -->
_14 of 295 planned pages written: 14 draft, 0 stub, 0 reviewed._

### Pages not written yet

| Cluster | Written | Planned |
|---|---|---|
| `a11y-foundations` | 6 | 8 |
| `a11y-voiceover-navigation` | 2 | 8 |
| `a11y-rotor-actions` | 4 | 8 |
| `a11y-assistive-tech` | 0 | 7 |
| `a11y-content` | 0 | 10 |
| `a11y-dynamic-type` | 0 | 9 |
| `a11y-settings-core` | 0 | 8 |
| `a11y-settings-apis` | 0 | 6 |
| `a11y-tools` | 0 | 4 |
| `a11y-playbooks` | 2 | 7 |
| `design-process` | 0 | 9 |
| `design-voice` | 0 | 7 |
| `design-navigation` | 0 | 12 |
| `presentation` | 0 | 10 |
| `design-color` | 0 | 9 |
| `design-platform` | 0 | 11 |
| `ux-first-run` | 0 | 10 |
| `ux-business` | 0 | 6 |
| `ux-performance` | 0 | 5 |
| `ux-content-states` | 0 | 9 |
| `ux-feedback` | 0 | 5 |
| `ux-menus-text` | 0 | 8 |
| `ux-ipad-input` | 0 | 7 |
| `ux-continuity` | 0 | 7 |
| `ux-i18n` | 0 | 7 |
| `ux-symbols` | 0 | 4 |
| `ux-data` | 0 | 6 |
| `tech-sharing` | 0 | 9 |
| `tech-drag-drop` | 0 | 6 |
| `tech-cloudkit` | 0 | 10 |
| `tech-entry-points` | 0 | 8 |
| `tech-system-surfaces` | 0 | 6 |
| `tech-widgets-notifications` | 0 | 10 |
| `tech-device` | 0 | 11 |
| `tech-media` | 0 | 8 |
| `tech-ml` | 0 | 9 |
| `tooling-journal` | 0 | 11 |

### Stub pages

_None._

### Currency

unchecked 14 · current 0 · updated 0 · superseded 0
<!-- /generated:backlog -->

## Open questions

- **Hyperlink targets.** The PDF has 11 external link annotations on 7 pages (for example p. 1058: "here" links to the Spend-Stack sample repository on GitHub). `tools/extract.py` keeps the link text and drops the target. Decide before the 1.5 freeze whether to emit `[text](url)`. Raised in the 1.3 visual QA.
- **Should `raw/image-alt.yaml` be committed?** `tools/extract.py` was written to read it as a committed file, so alt text survives a rebuild. Phase 1.4 produced 362 KB, of which about 196 KB are transcriptions: the text of 472 slides and screenshots, written out. That is the book's content, which AGENTS.md rule 4 keeps out of git. Options: (a) commit it as designed; (b) gitignore it and keep a local copy, like `raw/chapters/`; (c) split it: commit class and alt text (our own words), keep the transcriptions local. Recommended: (c), which needs a small change in `describe_images.py merge` and `extract.py`. Until decided, do not `git add` the file. Raised in 1.4.
- **293 ui-screenshots were not re-checked.** The 1.4 verification pass re-read all 140 diagrams and code screenshots (7 had a defect) and a random 15% of the 345 ui-screenshots (3 of 52 had one). Expect about 15 small slips in the other 293 (a dropped row, a misread word, an arrow pointing at the wrong element). `uv run tools/describe_images.py verify-prep` can be pointed at them if it matters; a wiki page that quotes an image should still cite the page, so the 6.2 faithfulness check will catch the rest.

- **`a11y-assistive-access` is empty.** The book's chapter on Assistive Access has no text about it (p. 355 is a bare heading, p. 356 holds the SwiftUI and UIKit takeaways). The manifest's `assistive-access` page rests on `a11y-settings` pp. 351-353. Phase 7 should add what Apple's documentation says in `## Since the book`.
- **Book defects live in the cards.** 86 of 106 source cards have a Notes section listing clashes between the book's text, code and images, and printed typos. They are not copied here. Phase 6.2 should read them before it judges a page unfaithful.
- **Digests are only checked for form.** `ingest.py check` verifies pages, API names, copying and size. It does not check that a rule means what the book says. Phase 6.2 covers that; sample the 56 `high`-risk version-sensitive items first.
- **Digests trimmed to fit.** `design-bars` dropped three minor rules to stay under its limit (drop a redundant title, a segmented control in the toolbar, the search bar placeholder; chapter pp. 469-492). Other agents report only warnings, so treat the digest as a selection and read the raw chapter when a page needs more.

- **`.adjustable` and increment/decrement.** The book lists the `.adjustable` trait (a11y-voiceover p.41) and the increment and decrement overrides (a11y-actions pp.77-78) but never ties them together and prints no sample of an adjustable element. Since the 5.1 review, `uiaccessibilityaction` and `accessibility-traits` each carry a `**Not in the book:**` bullet for the gap instead of staying silent. Phase 7 can add Apple's documented pairing under `## Since the book`. Raised in the 5.1 pilot.
- **Two spellings of the SwiftUI accessibility modifiers.** The book prints `.accessibility(label:)`, `.accessibility(hint:)`, `.accessibility(value:)`, `.accessibility(hidden:)` and `.accessibility(addTraits:)` on a11y-basics pp.31-32, a11y-voiceover p.40 and a11y-navigation p.177, and `.accessibilityLabel(_:)` and `.accessibilityAddTraits(_:)` elsewhere. It never prints the modifier `.accessibilityHint` (only the UIKit property `accessibilityHint`). Pages use the spelling of the page they cite and name the other one without calling either deprecated. Phase 7 should say which spellings are deprecated, under `## Since the book`. Raised in the 5.1 review.

Gaps the 5.1 pages name, in a `**Not in the book:**` bullet or a line saying which framework's code the cited pages lack. Phase 7 answers them under `## Since the book`.

- **`accessibilityFrameInContainerSpace`.** a11y-basics p.27 sets it to the union of two label frames, but does not say which coordinate space it expects. p.23 gives `accessibilityFrame` in screen coordinates. On `accessibility-elements`.
- **Keeping `accessibilityValue` in sync.** a11y-basics p.33 says the one-time assignment on p.32 is not enough and names Combine, closures and delegates, but prints no sample. On `accessibility-labels-hints-values`.
- **`.combine` with a `Button`.** a11y-swiftui p.326 says SwiftUI turns the button into a custom action, but not what VoiceOver reads or which trait the element reports once the stack holds a `Button`. On `accessibilityelement-children`.
- **The text rotor's helpers.** a11y-rotor p.58 calls `versionTextPosition(in:)` and p.73 calls `rangeOfVersion(in:)`. Neither body is printed, nor the step from the matched `NSRange` to the `UITextRange` the rotor returns. On `uiaccessibilitycustomrotor`.
- **SwiftUI drag or slide controls.** a11y-voiceover pp.48-49 makes a slide control work with `accessibilityActivate()` in UIKit only. a11y-swiftui p.332 says the `accessibilityRepresentation` stand-in is non-interactive. Neither page gives a SwiftUI route for a drag or slide control. On `make-a-custom-control-accessible`, step 6.
- **`accessibilityRespondsToUserInteraction` in SwiftUI.** a11y-switch-control pp.94-95 sets the property in UIKit and shows no SwiftUI counterpart. On `make-a-custom-control-accessible`, step 9.

### Suspected book errors

Places where the book's code or text looks wrong and a page has to flag it. The source cards' Notes list more; a case comes here when a writer or reviewer meets it on a page. Pages keep the book's version and flag it under Pitfalls or Gotchas (AGENTS.md, "Code"); a correction goes on a page only under `## Since the book`, after someone has verified it. Nobody has compiled the book's code: Swift is not installed on this host, so every entry is a reading of the text.

| Page | What the book prints | Why it looks wrong | Status |
|---|---|---|---|
| a11y-rotor pp.55-56, p.70 | The UIKit rotor samples map `.next` to the lower stack index (index − 1) and `.previous` to the higher one | The prose on pp.53-54 says swiping down is `.next`. The text rotor on p.58 moves forward on `.next` (first release to second to third), so it agrees with the prose and not with the stack samples | Decided in the 5.1 review: an adapted snippet may not fix the book's logic. `uiaccessibilitycustomrotor` shows the book's mapping and flags it under Gotchas. Not checked on a device |
| a11y-rotor p.68 | The aggregation one-liner calls `flatMap { $0 }` on an array of optional rotor arrays | That drops the nils without flattening, so it probably does not type-check against `[UIAccessibilityCustomRotor]?` (a11y-rotor card, Notes) | Not compiled |
| a11y-voiceover p.44 | The SwiftUI flattening sample sets `.accessibilityLabel` on the row view without `.accessibilityElement(children:)`. The UIKit sample sets `accessibilityLabel` in `setData(from:)` without setting `isAccessibilityElement` on the row, and does not name the class `setData(from:)` belongs to | Neither sample makes the row one element. In SwiftUI the children may stay separate elements; in UIKit the sample turns the subviews off and nothing turns the row on | Unverified reviewer observation; needs a check on a device. `flattening-accessibility-hierarchy` states it as a `**Not in the book:**` bullet |
| a11y-actions pp.81-82, p.85, p.87; a11y-voiceover p.36, p.48 | Magic Tap is a two-finger double tap in the sample text (pp.81-82), as in the gesture list on a11y-voiceover p.36. p.87 calls it a "two-finger tap", and p.85 says a two-finger tap triggers `accessibilityActivate` | The chapter describes two gestures with two fingers and does not separate them (a11y-actions card, Notes). The activate gesture differs between chapters too: a11y-voiceover p.36 says a double tap activates an element and p.48 that `accessibilityActivate()` runs on a double tap, while a11y-actions p.85 says a two-finger tap | Open. Pages that name the gesture cite both versions |
| a11y-rotor p.74; a11y-swiftui p.327 | To get a SwiftUI view into a rotor, p.74 applies `.accessibilityElement(children: .combine)` | p.74 itself says rotors look for the container trait, and a11y-swiftui p.327 says `.contain` puts a view in the Container rotor | Open. Not checked on a device |
| a11y-voiceover p.35 | The footnote says the focus outline can be changed with `UIAccessibilityPath` | The API a11y-scenarios pp.303-306 teaches is the property `accessibilityPath`, and the book prints no declaration of a `UIAccessibilityPath` type. a11y-scenarios uses the name only as a label: in its list on p.302 and its headings on p.311 and p.313 | Open. Pages keep the printed form (AGENTS.md, "Writing a page"); `voiceover` links `accessibilitypath` |

### Split and merge candidates

Pages that end under 40 lines although they hold everything their sources have, or that cannot fit in 150 (AGENTS.md, "Compile a cluster", step 6). One line each: slug, line count, and the proposed split or merge.

### Left open by the Phase 3 manifest

The human approved the manifest and templates on 2026-11-30 without changes (see `log.md`). These points go to later phases.

- **Granularity, for the pilot (5.1).** 295 pages for 1,457 book pages, about five book pages per wiki page. Candidates to split if the pilot shows 150 lines are not enough: `playfulness` (16 rules), `micro-animations` (14), `textual-context`, `gesture-design`, `feedback-and-reinforcement`. Candidates to merge if they turn out thin: `band-selection`, `custom-tab-bar-accessibility`, `axnamefromcolor`, `viewthatfits`, `app-themes`, `tint-and-accent-color`, `row-selection-on-pop`. **Pilot result:** the 14 pilot pages run 57 to 125 lines, and none needed a split or a merge. The writer of each candidate's cluster decides under the rule in AGENTS.md ("Compile a cluster", step 6) and lists the page under "Split and merge candidates" if it qualifies.
- **Page ranges are from the digests.** Nobody compared them with the raw chapters. Writers may widen a range inside their chapters. Lint (Phase 4) now warns about a `sources` range that no citation touches; narrow the manifest entry when it does.
- **Alias lookup, for Phase 8.** 1,718 aliases live in page frontmatter and are found with `rg -i '^aliases:.*<term>' wiki/`. Phase 4 did not add a lookup table to `build`: nothing reads one before the skill exists. `build_skill.py` can write one (alias → page) into the bundle, so that a search costs one read; decide there.
- **Playbooks and checklists.** The 18 and 14 planned ones are the agent's choice of tasks and reviews, not the book's. Later ones arrive through the query operation.

## Where the book's images contradict its text

Found while describing the images in 1.4 and writing the pilot pages in 5.1. Descriptions follow the image; wiki pages should follow the book's text, where code counts as text, and mention the clash only when it changes the advice.

| Page | Text says | Image shows |
|---|---|---|
| a11y-basics pp.26-27 | The code on p.27 builds the quarter label as "Third quarter, " plus the time label's text (`quarterActualLbl`, which the figure shows as "3rd - 4:25") plus " minutes left." | The figure on p.26 has VoiceOver say "3rd quarter, 4:25 minutes left." |
| 54 | Navigating top to bottom takes 16 swipes | 12 squares in 3 rows of 4 |
| 141 | The text view has six lines | The labels run 2–8, seven numbers |
| 226 | The stack turns horizontal at accessibility sizes | The preview and code show a vertical stack |
| 311 | The arrow runs left to right through time | Status bar times read 10:52 on the left, 10:51 on the right |
| 569 | Three fingers | Title, caption and circles say two |
| 824 | "Undo Add Pizza" | "Undo Add Fries" |
| 859, 865 | A sequence meant to show the best experience; the selected segment matches the numbers | Bad is selected in phones 2 and 3; the selected segment and numbers do not match |
| 895 | `-UIFocusLookDebuggerEnabled` | `-UIFocusLoopDebuggerEnabled` (the page also has a leftover "NEXT: make images, do the rest.") |
| 914 | A Messages example | A Safari handoff prompt |
| 1241 | Force, Orientation | The picture labels them Pressure, Azimuth |

Printed typos inside images stay as printed: "assisstive" (p. 20), "Frame Buffeers" (p. 654), "Cupterino" (p. 713), "anove" (p. 837), "Gauthier" against "Gauithier" in the text (p. 447).

## Unverified currency checks

<!-- Version-sensitive claims that couldn't be checked against current Apple documentation. -->

Phase 2 collected 400 version-sensitive claims (56 high, 212 medium, 132 low) in the `version_sensitive` field of `meta/digests/*.json`. Phase 7 reads them from there; they are not copied into this file.

## Missing pages

<!-- Pages that writers noticed are missing from the manifest. Don't create them; list them here with the citing chapter. -->

- **SwiftUI Dynamic Type fix of the Inspector chapter.** a11y-inspector p.365 sizes the SwiftUI text with `.font(.system(size: 28))`, and Fix 3 on p.368 switches to text styles such as `.title`. The only Dynamic Type page that cites p.368 is `dynamic-type-uikit` (pp.368-369), a UIKit api page. Otherwise the fix sits in the `sources` of the tool page `accessibility-inspector-audit` (pp.365-369), of `color-contrast` (pp.367-369), and of a playbook and a checklist. The topic `dynamic-type` could add the range; its cluster's writer decides. Raised in the 5.1 fixes.
