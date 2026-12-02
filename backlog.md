# Backlog

What the wiki is missing, open questions, and claims nobody has verified yet. `uv run tools/wiki.py build` regenerates the **Gaps** block. The sections after it are curated by hand.

## Gaps

<!-- generated:backlog -->
_295 of 295 planned pages written: 295 draft, 0 stub, 0 reviewed._

### Pages not written yet

_Every planned page exists._

### Stub pages

_None._

### Currency

unchecked 0 · current 86 · updated 206 · superseded 3
<!-- /generated:backlog -->

## Open questions

- **Hyperlink targets.** The PDF has 11 external link annotations on 7 pages (for example p. 1058: "here" links to the Spend-Stack sample repository on GitHub). `tools/extract.py` keeps the link text and drops the target. Decide before the 1.5 freeze whether to emit `[text](url)`. Raised in the 1.3 visual QA.
- **Should `raw/image-alt.yaml` be committed?** `tools/extract.py` was written to read it as a committed file, so alt text survives a rebuild. Phase 1.4 produced 362 KB, of which about 196 KB are transcriptions: the text of 472 slides and screenshots, written out. That is the book's content, which AGENTS.md rule 4 keeps out of git. Options: (a) commit it as designed; (b) gitignore it and keep a local copy, like `raw/chapters/`; (c) split it: commit class and alt text (our own words), keep the transcriptions local. Recommended: (c), which needs a small change in `describe_images.py merge` and `extract.py`. Until decided, do not `git add` the file. Raised in 1.4.
- **293 ui-screenshots were not re-checked.** The 1.4 verification pass re-read all 140 diagrams and code screenshots (7 had a defect) and a random 15% of the 345 ui-screenshots (3 of 52 had one). Expect about 15 small slips in the other 293 (a dropped row, a misread word, an arrow pointing at the wrong element). `uv run tools/describe_images.py verify-prep` can be pointed at them if it matters; a wiki page that quotes an image should still cite the page. The 6.2 checkers compared pages with the transcriptions, not the images, so those 293 are still unchecked.

- **`a11y-assistive-access` is empty.** The book's chapter on Assistive Access has no text about it (p. 355 is a bare heading, p. 356 holds the SwiftUI and UIKit takeaways). The manifest's `assistive-access` page rests on `a11y-settings` pp. 351-353. Phase 7 should add what Apple's documentation says in `## Since the book`.
- **Book defects live in the cards.** 86 of 106 source cards have a Notes section listing clashes between the book's text, code and images, and printed typos. They are not copied here. Phase 6.2 should read them before it judges a page unfaithful.
- **Digests are only checked for form.** `ingest.py check` verifies pages, API names, copying and size. It does not check that a rule means what the book says. Phase 6.2 checked the 56 `high`-risk version-sensitive items (43 ok, 6 partial, 7 with the wrong page list; see the last section of `meta/verify/report.md`); the other 344 are unchecked. Fix the 13 before Phase 7 reads them.
- **Digests trimmed to fit.** `design-bars` dropped three minor rules to stay under its limit (drop a redundant title, a segmented control in the toolbar, the search bar placeholder; chapter pp. 469-492). Other agents report only warnings, so treat the digest as a selection and read the raw chapter when a page needs more.

- **`.adjustable` and increment/decrement.** The book lists the `.adjustable` trait (a11y-voiceover p.41) and the increment and decrement overrides (a11y-actions pp.77-78) but never ties them together and prints no sample of an adjustable element. Since the 5.1 review, `uiaccessibilityaction` and `accessibility-traits` each carry a `**Not in the book:**` bullet for the gap instead of staying silent. Phase 7 can add Apple's documented pairing under `## Since the book`. Raised in the 5.1 pilot.
- **Two spellings of the SwiftUI accessibility modifiers.** The book prints `.accessibility(label:)`, `.accessibility(hint:)`, `.accessibility(value:)`, `.accessibility(hidden:)` and `.accessibility(addTraits:)` on a11y-basics pp.31-32, a11y-voiceover p.40 and a11y-navigation p.177, and `.accessibilityLabel(_:)` and `.accessibilityAddTraits(_:)` elsewhere. `.accessibilityHidden(true)` appears on a11y-custom-content p.118. It never prints the modifier `.accessibilityHint` (only the UIKit property `accessibilityHint`). Pages use the spelling of the page they cite and name the other one without calling either deprecated. Phase 7 should say which spellings are deprecated, under `## Since the book`. Raised in the 5.1 review; the hidden pair in 5.2.

Gaps the pages name, in a `**Not in the book:**` bullet or a line saying which framework's code the cited pages lack, and the writers' open questions from 5.1 and 5.2, by domain. A playbook or checklist step that repeats a page's gap is named only where it adds something. Phase 7 answers them under `## Since the book`.

### Accessibility

- **`accessibilityFrameInContainerSpace`.** a11y-basics p.27 sets it to the union of two label frames, but does not say which coordinate space it expects. p.23 gives `accessibilityFrame` in screen coordinates. On `accessibility-elements`.
- **Keeping `accessibilityValue` in sync.** a11y-basics p.33 says the one-time assignment on p.32 is not enough and names Combine, closures and delegates, but prints no sample. On `accessibility-labels-hints-values`.
- **`.combine` with a `Button`.** a11y-swiftui p.326 says SwiftUI turns the button into a custom action, but not what VoiceOver reads or which trait the element reports once the stack holds a `Button`. On `accessibilityelement-children`.
- **The text rotor's helpers.** a11y-rotor p.58 calls `versionTextPosition(in:)` and p.73 calls `rangeOfVersion(in:)`. Neither body is printed, nor the step from the matched `NSRange` to the `UITextRange` the rotor returns. On `uiaccessibilitycustomrotor`.
- **SwiftUI drag or slide controls.** a11y-voiceover pp.48-49 makes a slide control work with `accessibilityActivate()` in UIKit only. a11y-swiftui p.332 says the `accessibilityRepresentation` stand-in is non-interactive. Neither page gives a SwiftUI route for a drag or slide control. On `make-a-custom-control-accessible`, step 6, and `accessible-gesture-controls`.
- **`accessibilityRespondsToUserInteraction` in SwiftUI.** a11y-switch-control pp.94-95 sets the property in UIKit and shows no SwiftUI counterpart. On `make-a-custom-control-accessible`, step 9, and `switch-control`.
- **`.layoutChanged` with `nil`.** The book posts it with `nil` but does not say what VoiceOver focuses then; p.39 covers only `.screenChanged` (a11y-voiceover pp.38-39). On `screen-change-notifications`.
- **`accessibilityViewIsModal` code.** The book says to override the property and return `true`, but prints no code (a11y-voiceover p.47). On `accessible-modal-dismissal`.
- **A VoiceOver-only navigation button.** The book asks for a button that presents or dismisses the view while VoiceOver runs, with no code (a11y-navigation p.189). On `accessible-gesture-controls`.
- **UIKit counterpart of `accessibilitySortPriority`.** UIKit gets only the grouping container (a11y-navigation pp.184-185, a11y-swiftui pp.336-338). On `voiceover-reading-order`.
- **Three-finger swipe directions.** Which `UIAccessibilityScrollDirection` a three-finger swipe up or down sends (a11y-navigation pp.182-183). On `accessibility-scrolling`.
- **An unnamed SwiftUI accessibility action.** The sample adds `.accessibilityAction { … }` without `named:`; what VoiceOver offers is not said (a11y-preferences p.274). On `custom-accessibility-actions`.
- **Favorite state while VoiceOver runs.** The game-list sample hides the star and puts the favorite state in no label or value (a11y-preferences pp.273-274). On `custom-accessibility-actions`; `adapt-to-accessibility-settings` step 8.
- **Where Magic Tap is dispatched.** Which objects VoiceOver asks, and in what order, when the focused element has no override (a11y-actions pp.82-83, p.86). On `magic-tap`.
- **Custom content on a composite SwiftUI view.** Which element carries the content when the `VStack` has no `accessibilityElement(children:)`, and what VoiceOver reads for the title and image (a11y-custom-content p.118). On `axcustomcontent`.
- **Custom content beyond VoiceOver.** Only VoiceOver's "More Content" rotor is described (a11y-custom-content p.113). On `accessibility-custom-content`.
- **Relaxed timeout for Switch Control.** The book says to relax timeouts but gives no duration (a11y-switch-control p.98). On `switch-control`.
- **`subs` in the status-change sample.** The subscription is stored in `subs`, which is never declared (a11y-switch-control p.90). On `switch-control`.
- **Switch Control order in SwiftUI.** No counterpart of `accessibilityNavigationStyle` or of setting the scan order (a11y-switch-control pp.91-94). On `accessibilitynavigationstyle`.
- **Helpers of the navigation style sample.** `randomYPositionIn(container:)`, `xPositionFor(index:)`, `createButtonWithText(_:)` and `buttonsPerContainer` are not printed (a11y-switch-control p.93). On `accessibilitynavigationstyle`.
- **Which class holds the focus overrides.** The overrides come from a view controller file while the image gains focus; the class, the wiring and `dimView` are not printed (a11y-switch-control pp.96-97). On `actions-on-accessibility-focus`.
- **`accessibilityElementIsFocused()`.** When the system calls it, and what the returned `Bool` changes (a11y-focus p.127, p.131). On `accessibility-focus`.
- **Comparing `AssistiveTechnologyIdentifier` values.** The sample only prints `.first.debugDescription`; no comparison with `.notificationSwitchControl` or `.notificationVoiceOver` (a11y-focus p.132). On `accessibility-focus`.
- **The 0.35 s focus delay.** Why the `onAppear` assignment waits 0.35 seconds, and whether less works (a11y-focus p.130). On `accessibilityfocusstate`.
- **`BasicTableViewCell` and `customAccessibilityLabel`.** How the cell applies the long label is not printed (a11y-voice-control pp.107-108). On `accessibility-input-labels`; `make-a-list-cell-accessible` step 4.
- **What each textual context changes.** The only example is VoiceOver speaking all punctuation in source code (a11y-textual-context pp.163-164). On `textual-context`.
- **Textual context outside VoiceOver.** The book says every assistive technology benefits, without an example (a11y-textual-context p.170). On `textual-context`.
- **Zoom's coordinate space.** The book says the rect is in screen coordinates; both samples pass a subview's `frame` with `in: self.view` (a11y-convenience p.298, p.301). On `zoom-support`.
- **Zoom in SwiftUI.** The book recommends a UIKit representable and prints none (a11y-convenience p.301). On `zoom-support`.
- **Drop-point coordinates.** How a location descriptor's `point:` is computed, and in which view's coordinates (a11y-scenarios pp.315-316). On `accessible-drag-and-drop`.
- **The rest of drag and drop with VoiceOver.** How a drop is finished from the Actions rotor, how to override the descriptor properties "on demand", and the default drag names in table and collection views (a11y-scenarios p.311, pp.316-317). On `accessible-drag-and-drop`.
- **Custom tab bar labels and selection.** The sample's buttons have SF Symbol images only, no labels and no selected state; the `accessibilityRepresentation` route is named without code (a11y-swiftui pp.341-342). On `custom-tab-bar-accessibility`.
- **Speech attribute details.** The values of `accessibilitySpeechPunctuation` (one printed), an IPA sample, and the bodies of the attributed content functions (a11y-reading pp.147-149). On `accessibility-speech-attributes`.
- **Reading view helpers.** `lineNumberInTextView(atTouchPoint:)`, `textAndRectForLinesInTextView()` and `textForLineNumber(_:)` are not printed (a11y-reading pp.142-145). On `uiaccessibilityreadingcontent`.
- **`AXNameFromColor`.** The import, localization, and how fine the names are (a11y-convenience pp.290-292). On `axnamefromcolor`.
- **`AXMFiHearingDevice`.** Other `streamingEar()` values, the return type of `pairedDeviceIdentifiers()`, imports and the entitlement (a11y-convenience pp.293-294). On `axmfihearingdevice`.
- **A custom focus shape in SwiftUI.** No SwiftUI route (a11y-scenarios p.303). On `accessibilitypath`.
- **UIKit counterpart of `accessibilityRepresentation`.** None shown (a11y-swiftui pp.329-335). On `accessibilityrepresentation`.
- **Currency flags for Phase 7.** The iOS 26 tab bar may change whether a custom floating bar is still the way to go (a11y-swiftui pp.340-342); drag descriptors are UIKit only "as of iOS 15" (a11y-scenarios p.303); SwiftUI has no Zoom API (a11y-convenience p.298, p.301). On `custom-tab-bar-accessibility`, `accessible-drag-and-drop`, `zoom-support`.
- **Size of each text style at other settings.** Only the Large table is reprinted, plus the body range of 14 to 53 pt (a11y-adaptable p.243, ux-text p.929). On `dynamic-type`.
- **Bundling a custom font.** The samples load `alarmclock` and `Futuro-Bold` by name; how the font file gets into the app is not shown (a11y-dynamic-type p.208, ux-text p.934). On `dynamic-type-custom-fonts`; `support-dynamic-type` step 3.
- **A custom typeface with a custom weight in UIKit.** The weight technique builds a system font only (a11y-dynamic-type pp.211-212). On `dynamic-type-custom-fonts`.
- **Embedding a UIKit screen in a scroll view.** Approaches named, no code (a11y-dynamic-type p.218). On `dynamic-type-layout`.
- **A SwiftUI point cap.** The `.onReceive(_:perform:)` and `@State` route is described without code (a11y-dynamic-type p.219). On `dynamic-type-size-limits`.
- **Weight at a point cap.** `adjustFontSize(withMax:forTextStyle:)` returns `UIFont.systemFont(ofSize: max)` with no weight (a11y-dynamic-type p.219). On `dynamic-type-size-limits`.
- **Turning on image adjusting.** No listing sets `adjustsImageSizeForAccessibilityContentSizeCategory` to `true` (a11y-images pp.157-160). On `image-scaling-for-accessibility-sizes`.
- **What image adjusting covers.** Does `adjustsImageSizeForAccessibilityContentSizeCategory` resize images only at the accessibility sizes, or also between the standard sizes? The sentence on p.154 is hard to parse; the code comment points to the accessibility sizes (a11y-images p.154, p.158). Settle on a device. On `image-scaling-for-accessibility-sizes`. Raised in 6.3.
- **`largeContentSizeImage` in code.** Prose and a screenshot only, for bar button items only (a11y-images p.155). On `image-scaling-for-accessibility-sizes`.
- **Scaling images in SwiftUI.** The Image Adjustments chapter is UIKit only (a11y-images pp.152-162). On `image-scaling-for-accessibility-sizes`.
- **`minimumScaleFactor` at accessibility sizes.** The shrink starts from the current size, so it can undo part of the size the user picked; the book does not weigh this (ux-text pp.933-934). On `text-truncation-and-wrapping`.
- **Code for wrapping.** No code for a control whose height follows its label, and no SwiftUI wrapping code (ux-text pp.932-933). On `text-truncation-and-wrapping`.
- **Order of the two observation routes.** Which runs first, and whether the font is already updated in the handler (a11y-dynamic-type pp.199-201). On `dynamic-type-uikit`.
- **The ScaledControl sample's declarations.** `widthConstraint`, `heightConstraint`, `textLabel`, `subs` and the font setup (a11y-dynamic-type pp.205-207). On `uifontmetrics`.
- **Text style for scaled values.** Every sample uses `UIFontMetrics.default`; which style suits a border width or a corner radius is not said (a11y-dynamic-type pp.204-205). On `uifontmetrics`.
- **`#Preview` and the Preview Helpers.** Previews use `PreviewProvider` only, and the helpers' code is not printed (a11y-dynamic-type p.225, ux-text p.944). On `dynamic-type-testing`.
- **Increase Contrast and Grayscale responses.** The handlers hold comments only (a11y-notifications p.260). On `accessibility-color-settings`.
- **SwiftUI values for Increase Contrast and Grayscale.** Not among the book's nine environment values (a11y-preferences pp.271-272). On `accessibility-environment-values`.
- **Differentiate Without Color in UIKit.** No property or notification named (a11y-preferences pp.278-279, a11y-notifications pp.259-261). On `accessibility-color-settings`; `adapt-to-accessibility-settings` step 6.
- **`accessibilityIgnoresInvertColors`.** Named in a code comment only; no `UIView` sample and no SwiftUI form (a11y-notifications p.261). On `accessibility-color-settings`.
- **An empty `systemImage`.** What `Label` renders when the sample passes `""` (a11y-preferences p.279). On `accessibility-color-settings`.
- **Button Shapes and Bold Text in UIKit.** No Button Shapes property; only SwiftUI text styles are said to get heavier on their own (a11y-preferences pp.282-283, a11y-notifications pp.257-258). On `bold-text-and-button-shapes`.
- **`VisualEffectView(visualFX:)`.** The SwiftUI blur wrapper from the sample project is not printed (a11y-adaptable p.236). On `reduce-transparency`; `adapt-to-accessibility-settings` step 3.
- **Material sample content.** The bar's content is "Ommitted for readability" (a11y-preferences p.276). On `reduce-transparency`.
- **Reduce Motion with Reduce Transparency.** The entrance animation restores a blur without checking Reduce Transparency (a11y-adaptable p.237). On `reduce-motion`.
- **A custom environment key: live changes and setter.** Does the static `defaultValue` follow a change in Settings while the app runs? No sample writes the value (a11y-preferences pp.286-287). On `environmentkey`.
- **When two views are right.** The book says returning two views is sometimes wanted, without a case (a11y-adaptable p.241). On `swiftui-conditional-modifiers`.
- **A helper class named like the system struct.** The adaptable chapter's `AccessibilitySettings` class (a11y-adaptable p.231) shares its name with the system struct (a11y-settings p.344); does a project that targets the struct's iOS still compile? On `accessibility-preferences`.
- **`isVoiceOverRunning` in a SwiftUI body.** Does the view refresh when VoiceOver toggles (a11y-preferences pp.272-273)? On `assistive-technology-status` and `accessibility-environment-values`.
- **Announcement queueing.** Whether an announcement interrupts VoiceOver or waits, and how long it may be (a11y-notifications pp.255-257). On `voiceover-announcements`.
- **SwiftUI announcement completion.** No SwiftUI way to learn that an announcement finished or failed (a11y-swiftui p.340). On `voiceover-announcements`.
- **AssistiveTouch, Guided Access and Switch Control pauses.** No SwiftUI environment value or pause call; nothing on what users notice during a pause, or when the resume never comes; "hide some chrome" appears in comments only (a11y-notifications pp.261-264). On `assistive-technology-status`.
- **AXPublisher's publishers.** Only `switchControlStatusChanged` is printed (a11y-notifications p.249). On `uiaccessibility-notifications`, `accessibilitysettings`.
- **`AccessibilitySettings` change notifications.** Only `animatedImagesEnabledDidChangeNotification` is named; the others, and the type that declares `prefersNonBlinkingTextInsertionIndicatorDidChangeNotification`, are missing (a11y-settings p.353, a11y-notifications p.258). On `accessibilitysettings`, `assistive-access`.
- **Text-preference views refresh.** Does the sample that reads `AccessibilitySettings` in `body` update when the setting changes (a11y-settings pp.350-351)? On `accessibilitysettings`.
- **Animated images at runtime.** No code stops a GIF that is already playing, and nothing says which content besides GIFs the setting covers (a11y-settings pp.345-347, pp.353-354). On `animated-images-preference`.
- **Assistive Access gaps.** Setup, a bare `@Environment(...)` check, no sample that branches on it, what a streamlined UI keeps, the room the navigation controls take, change notifications (a11y-settings pp.352-353). On `assistive-access`.
- **The Assistive Access plist key.** Confirm Apple's spelling; the book prints `UISupportsFullScreenInAssisstiveAccess` (a11y-settings p.352). Currency pass. On `assistive-access`.
- **`AccessibilitySettings` availability.** iOS 17 with a backport (a11y-settings p.344) or iOS 18 (p.345)? Currency pass. On `accessibilitysettings`.
- **The Inspector's settings toggles.** The nine toggles and Restore Defaults appear only in a screenshot; which iOS settings they change, and whether they persist, is not said (a11y-inspector p.369). On `accessibility-inspector-settings`; `test-accessibility` step 6.
- **Audit categories.** Seven categories appear only in a screenshot (a11y-inspector p.375). On `accessibility-inspector-audit`.

### Design

- **HIG content.** The book says to read the Human Interface Guidelines but names no content or starting point (design-learning p.392). On `learning-design`.
- **Audience research.** No way to find out who the users are or to check the guess (design-your-app pp.407-409). On `target-audience`.
- **North Star apps.** None named, and no criteria for choosing them (design-your-app p.415). On `target-audience`.
- **Later or never.** The only test is that the mission statement decides (design-your-app p.410). On `version-one-scope`.
- **A graph accessibility API.** A sketch note says an iOS 15 API makes graphs accessible, without naming it (design-scattering p.425). Currency pass. On `flow-sketching`.
- **Time-box length.** None given for data-provider decisions (design-scattering p.426). On `flow-sketching`.
- **A loose design system.** What it holds beyond colors, and what form it takes (design-fidelity p.436). On `high-or-low-fidelity`.
- **Clashing reasons to keep or cut.** No order between them, for example a differentiator a developer calls out of scope (design-keep-or-cut pp.598-600). On `keep-or-cut`.
- **Voice to concrete values.** No voice is mapped to colors, fonts or radii beyond square corners for urgency (design-voice pp.440-442). On `app-voice`.
- **When each voice fits.** Only the casual voice is tied to an audience (design-voice pp.443-447). On `voice-types`.
- **Tech-savvy copy.** Three audiences are named, copy is shown for two (design-copy pp.542-543). On `interface-copy`.
- **Number style APIs.** The ten styles for 12.21 name no API (design-copy pp.548-549). Currency pass. On `formatting-dates-numbers-plurals`.
- **Formatters for counts and sizes.** Named in general only (ux-loading-states p.733). On `formatting-dates-numbers-plurals`.
- **Time zones and relative dates.** Time zones are "tricky" with no guidance; only Today, Tomorrow and Yesterday are shown (design-copy pp.547-548). On `formatting-dates-numbers-plurals`.
- **Plural forms in other languages.** Only English forms; the book has no plural rules anywhere (design-copy p.550). On `formatting-dates-numbers-plurals`.
- **Playfulness code and values.** No code beyond naming UIKit Dynamics and the accelerometer, and no scale or duration for the pressed-button effect (design-playfulness pp.554-556). On `playfulness`.
- **SwiftUI containers per navigation structure.** None named (design-navigation pp.452-458). On `navigation-structure`.
- **The split view's style.** Whether a plain `UISplitViewController()` needs a style before `setViewController(_:for:)` (design-navigation p.462). On `navigation-on-ipad`.
- **The compact tab bar and the sidebar's items.** How the `.compact` `UITabBarController` gets its tabs and maps them to the sidebar's items (design-navigation pp.462-463). On `navigation-on-ipad`.
- **`SplitView()`.** Never defined; the chapter shows no SwiftUI split view (design-navigation pp.463-464). On `navigation-on-ipad`, `size-classes`.
- **Deselection on pop.** Where to call `animateDeselectionOfSelectedRow(in:)`, and the collection view version (design-navigation pp.464-466). On `row-selection-on-pop`.
- **Sidebar API.** None for the sidebar, its toggle, nesting or customizable shortcuts (design-bars pp.477-480, design-devices pp.583-584). On `sidebars`.
- **Enabling spring loading.** No property or call for bar button items and buttons, and the handler body is a comment (design-bars pp.486-487, tech-drag-and-drop pp.1134-1135). On `spring-loading`.
- **Actions on a compact screen with a tab bar.** Toolbars hold actions at compact size and may not sit next to a tab bar; where the actions go then is not said (design-bars p.481, p.488). On `choosing-a-bar`.
- **A toolbar item limit.** Navigation and tab bars get counts, toolbars only "not too many" (design-bars p.475, p.481, p.485). On `choosing-a-bar`, `toolbars`.
- **Navigation bar APIs.** No code, and no API for the title view, the large title or the prompt (design-bars pp.470-472). On `navigation-bars`.
- **Custom push and pop transitions.** Wallet's and Photos' transitions are named without detail (design-bars pp.486-487). On `navigation-bars`.
- **Tab bar API.** None for items, badges or the More button (design-bars pp.475-477). On `tab-bars`.
- **Toolbar API.** None for bottom or keyboard accessory toolbars (design-bars pp.487-488); `.toolbar { ToolbarItem(…) }` is printed only in other chapters (tech-airprint p.1040, tech-maps p.1194). On `toolbars`.
- **Bar appearance API.** Only `UITabBarAppearance` is named, with no properties, no navigation bar or SwiftUI route, and nothing on the back-button mask (design-bars pp.487-489). High currency risk. On `bar-material-appearance`.
- **Status bar style and blur.** When to use the light or dark style (design-devices p.576); the height and material of the blur under the status bar (p.578). On `status-bar`, `materials-and-vibrancy`.
- **Edge gestures.** Games may take screen edges and defer system gestures, but no API is named (design-gestures p.564, ux-controllers p.989, p.996). On `gesture-design`, `status-bar`, `system-chrome-preferences`.
- **Tap-and-hold duration.** Only "a specified amount of time" (design-gestures p.567). On `gesture-design`.
- **Coaching tips for gestures.** Their look and timing (design-gestures p.570). On `gesture-design`.
- **The SwiftUI safe-area opt-out.** Mentioned with no API and no use case (ux-text p.943). On `safe-area`.
- **Safe area margins.** No values per device, and no API besides `safeAreaLayoutGuide` (design-devices pp.573-575). On `safe-area`.
- **Multitasking window sizes.** No widths or size classes for Slide Over, split view or narrow windows (design-devices pp.581-583). On `ipad-design`, `size-classes`.
- **Reacting to size-class changes.** Where the UIKit check runs, and how a screen updates at run time (design-navigation pp.463-464). On `size-classes`.
- **Clarity values.** No numbers for insets, icon sizes or shadows (design-home pp.587-591). On `ios-design-themes`.
- **Justifying a departure.** The only test is design sense (design-home p.594). On `breaking-conventions`.
- **Covered context inside a modal.** Show the covered events "somehow", with no design (design-modality p.494). On `modality`.
- **"Different enough".** No test beyond the Reminders and Shortcuts examples (design-modality pp.498-500). On `modality`.
- **System modal APIs.** No API for alerts, action sheets or the share sheet; activity views and App Store overlays are only named (design-modality pp.495-498). On `system-modals`.
- **Transition style and popovers.** Cross dissolve and the page curl are described without the property; no code presents or anchors a popover (ux-transitions p.758, design-modality p.502). On `modal-presentation-styles`.
- **SwiftUI presentation styles.** The cited pages show UIKit only (ux-transitions pp.756-761); see Missing pages. On `modal-presentation-styles`.
- **Detents and half sheets.** No detent values, and nothing on how a half sheet is dismissed or whether the content behind stays interactive (design-modality p.503, ux-transitions pp.771-772). On `sheets-and-detents`.
- **Inline editing on iPad.** No API for inline editing, the sidebar, or the switch back to a modal at compact size (design-modality pp.501-502, design-devices p.579). On `reducing-modality-on-ipad`.
- **Elevation in code.** `UIUserInterfaceLevel` is named without a property (design-color p.533, tech-dark-mode p.1113). On `dark-mode`.
- **Dark image variants.** No image set with a dark variant (tech-dark-mode p.1114). On `dark-mode`.
- **Asset catalog colors.** No `UIColor(named:)` or `Color("…")` line, and no way to turn on the High Contrast values (design-color p.531, tech-dark-mode pp.1107-1108). On `semantic-colors`.
- **`colorSchemeContrast` set to `.increased`.** What to change is not shown (tech-dark-mode p.1106). On `semantic-colors`.
- **Snapshot flips and the base class.** How to tell the background snapshot flip from a real change of style; `BaseSampleViewController` is not printed (tech-dark-mode p.1104, p.1113). On `interface-style`.
- **Blur and vibrancy layout.** The blur sample has no frame or constraints; the vibrancy view sits over the image with no blur behind it (tech-dark-mode pp.1110-1111). On `materials-and-vibrancy`.
- **Setting the tint.** No API in either framework; the accent color is named but not explained; no limit on how far the light and dark tints may differ (design-color pp.536-537). On `tint-and-accent-color`.
- **Themes.** Which edge cases make themes hard, and no code for the light, dark or system picker (design-color pp.534-535). On `app-themes`.
- **The Contrast Calculator.** Which threshold it applies, how text size changes it, and how to open it (a11y-inspector p.367, pp.375-376). On `color-contrast`.
- **Color count and shades.** No bounds for "less", and the shades exist only as screenshots (design-color pp.523-527). On `color-hierarchy`.

### User experience

- **Onboarding screen code.** No code for the view, its skip button or the settings entry that reopens it (ux-onboarding pp.619-620). On `onboarding`; `first-run-experience` steps 4 and 5.
- **The viewed flag.** Where `markOnboardingViewed()` is called, how `OnboardingView` sets the flag, and how the synced flag is read back from `NSUbiquitousKeyValueStore` (ux-onboarding pp.621-623). On `onboarding-state`.
- **Onboarding media with your own networking.** Not shown; the chapter points to on-demand resources (ux-onboarding p.623). On `onboarding-state`.
- **Guest mode.** What to keep before an account exists, how to move it into the account, and where to ask for the account later (ux-onboarding p.625, design-scattering p.422). On `deferred-login`.
- **SwiftUI launch work.** p.632 lists only UIKit app and scene delegate callbacks (ux-launch-time p.632). On `launch-time`; `first-run-experience` step 1, `performance-checklist`.
- **State preservation and launch time.** How it makes a launch faster (ux-launch-time p.637). On `launch-time`.
- **Search path directories.** Only `.applicationSupportDirectory` is shown (ux-launch-time p.634). On `launch-time`.
- **Swift and `+load`.** The Swift counterpart of a static `load` initializer, and a tool that finds unused frameworks, `load` methods or dynamic loading (ux-launch-time pp.631-632). On `cold-launch-phases`.
- **Reading an App Launch trace.** The pages show only the template chooser (ux-launch-time pp.637-638). On `measuring-launch-time`.
- **MetricKit and the XCTest launch metric.** Nothing beyond `MXMetricManagerSubscriber`; the figure leaves Test on Debug (ux-launch-time p.635, p.639). On `measuring-launch-time`.
- **What each `DYLD_` variable prints.** The list has no descriptions (ux-launch-time pp.639-640). On `measuring-launch-time`.
- **Hosting ODR, Prefetch Tag Order, purge timing.** Named without how (ux-on-demand-resources pp.642-644). On `on-demand-resources`.
- **ODR failures.** No low-disk API, no name for the no-network error, and no word on keeping the subscription or retrying (ux-on-demand-resources p.646, p.651). On `nsbundleresourcerequest`.
- **Purchase state from StoreKit.** APIs named, no code (ux-purchases pp.704-705). On `paywall-design`; `add-a-paywall` step 8.
- **Pricing and conversion.** Left out on purpose (ux-purchases p.689). On `paywall-design`; `add-a-paywall`.
- **Paywall thresholds and technique code.** No numbers for "X posts", and nothing on storing metered counts or labelling paid features (ux-purchases pp.694-699). On `paywall-timing`.
- **Refunds, `subscriptionInfo`, offer codes, the trial reminder.** Where `aTransaction` comes from, the properties, no API to redeem codes, no reminder scheduling (ux-purchases pp.701-704). On `subscription-management`.
- **App website details.** og:image and icon sizes, where to find the Smart Banner app id, the press contact (ux-website p.1002, p.1007, p.1009). On `app-website`.
- **The Open Graph attribute.** The book writes `<meta name="og:…">`; check what link-preview generators expect (ux-website p.1007). Currency pass. On `app-website`.
- **Rethinking BlogPost and splitting long text.** No fixed sample, no size for the parts (ux-scrolling p.665). On `scrolling-performance`.
- **Swift concurrency.** The chapter offloads with GCD only (ux-scrolling pp.658-659). Currency pass. On `scrolling-performance`.
- **Prefetching.** `data`, `someAPIObject` and the cache are not printed, the cancel function has no body, and the table view protocol is not named (ux-scrolling pp.660-661). On `list-prefetching-and-lazy-stacks`.
- **SwiftUI lists.** Wrapping UIKit lists is recommended, not shown; which view updates to reduce; no horizontal lazy stack (ux-scrolling pp.662-663). On `list-prefetching-and-lazy-stacks`.
- **Cached heights.** The storage, `calculatedHeightsFor(_:)`, invalidation, and layout sizes from the cache (ux-scrolling pp.667-668). On `cell-layout-and-blending`.
- **The Auto Layout solver template.** Which Instruments template shows solver time (ux-scrolling p.666). On `cell-layout-and-blending`.
- **Downsampling.** Points or pixels for `preparingThumbnail(of:)`, the thread and the cache, and code for extensions (ux-scrolling pp.673-674, tech-extensions pp.1322-1323). On `image-downsampling`, `share-and-action-extensions`.
- **Refresh and activity APIs.** Named in words only, and nothing on a refresh that fails or returns nothing (ux-loading-states pp.725-728). On `loading-controls`.
- **Failed loads.** The section breaks off; no design or code for a failed load or an error view (ux-loading-states p.722, pp.728-729, ux-reloading-data pp.866-867). On `loading-states`, `empty-states`.
- **Background updates.** iOS's APIs are pointed at, not named (ux-loading-states p.733). On `loading-states`.
- **`Progress` in real work.** Aggregating, cancelling and pausing, and feeding it from a download instead of a timer (ux-loading-states pp.733-735). On `progress`.
- **The three-tier reload sample.** The spinner and fade-in file is not printed (ux-reloading-data pp.857-859). On `reloading-data`.
- **Data source setup.** `Food`, `Place.places()`, `VideoGameCell` and the `datasource` are not printed (ux-reloading-data pp.862-863, pp.874-875). On `animated-list-updates`.
- **Content-unavailable updates and custom empty views.** The call that reruns `updateContentUnavailableConfiguration(using:)`, `createDrawing` and `emptyView` (ux-reloading-data pp.870-874). On `empty-states`.
- **`UISearchController` setup.** Creating it, placing its bar and reading the text; the VoiceOver branch holds only a comment (ux-search p.708, pp.712-715). On `search`.
- **SwiftUI search data.** How `places` is filtered and where `suggestions` come from (ux-search pp.715-716). On `search`.
- **Tokens, scope bar, filter button.** No code and no API names except `UISegmentedControl`; no SwiftUI route for tokens (ux-search pp.713-721, design-bars pp.489-490). On `search-refinements`.
- **Search chrome currency.** Search in the navigation bar, the search tab and the scope bar's look are high-risk digest items (ux-search pp.706-714). On `search`, `search-refinements`.
- **Migrating off `UIStateRestoration`.** Named only (ux-state-restoration p.737, p.752). On `state-restoration`.
- **Slow restoration.** The order of `restoreInteractionStateWith` against `willConnectTo`, and a completion that never comes (ux-state-restoration pp.749-750). On `state-restoration-uikit`.
- **SwiftUI opt-in and typed payloads.** No counterpart of `stateRestorationActivity(for:)`, and the Codable declaration is not printed (ux-state-restoration p.743, p.750). On `state-restoration-swiftui`.
- **Handoff to a website, and the sample's types.** No setup; `BookChapter`, `InterfaceFramework`, `GlossaryViewController` are not printed (ux-handoff p.914, pp.917-920). On `handoff`.
- **Payload versioning and size.** Only the write of the version is printed; the "other APIs" over 3 KB are not named (ux-handoff p.916, p.923). On `nsuseractivity`.
- **Where a cold-launch URL or Handoff arrives.** The book reads only `stateRestorationActivity`, `userActivities` and `shortcutItem` at connect time; `urlContexts` appears nowhere (tech-quick-actions p.1348). No page has the bullet; `route-user-activities` step 6 links `scene-entry-points`.
- **Entry order and SwiftUI Handoff callbacks.** The order when one launch carries several entries, and SwiftUI routes for "will continue" and "failed" (tech-quick-actions p.1348, ux-handoff p.919). On `scene-entry-points`.
- **Custom transition declarations.** The animator's frames and flags, the presentation controller's members, the pan handler and the interactive progress (ux-transitions pp.762-767). On `uiviewcontrolleranimatedtransitioning`, `uipresentationcontroller`, `custom-view-controller-transitions`.
- **The coordinator's call site.** Which method runs the sample, and what `tv` is (ux-transitions p.770). On `uiviewcontrollertransitioncoordinator`.
- **`matchedGeometryEffect`.** No code, nothing on presentations (ux-transitions pp.772-773). Currency pass. On `custom-view-controller-transitions`.
- **Child forwarding and status bar capture.** The `childFor…` overrides, `preferredStatusBarStyle`, `modalPresentationCapturesStatusBarAppearance` and the pointer lock have no sample (ux-controllers pp.989-994). On `system-chrome-preferences`.
- **Animation API and timing.** No API or curve, no duration beyond "less than a second" (ux-micro-animations pp.796-797). On `micro-animations`.
- **Reduce Motion and micro animations.** Never addressed (ux-micro-animations pp.791-802). On `micro-animations`.
- **The examples subreddit.** The link is printed as `https://www.reddit.com/r/` (ux-micro-animations p.801). On `micro-animations`.
- **Haptics opt-out, Core Haptics, SwiftUI haptics.** `AppPrefs.hapticsEnabled()` and the switch are not printed; no `CHHapticEngine` code; UIKit generators only (ux-haptics pp.807-811). Currency pass for SwiftUI. On `haptics`.
- **`prepare()` and style names.** What `prepare()` does and when to call it; no Swift case names for the styles (ux-haptics p.806, pp.809-810). On `haptic-feedback-generators`.
- **The SwiftUI shake wrapper and the redo symbol.** The representable is described, not printed; only `arrow.uturn.backward` appears (ux-undo p.826, p.828). On `undo-and-redo`.
- **Undo grouping and the store's manager.** `beginGroupingUndoActions()` has no body; how the store gets its `undoManager` is not shown (ux-undo p.819, pp.822-823). On `undomanager`.
- **A menu on blank space.** Recommended without code (ux-context-menus pp.849-850). On `context-menus`.
- **Pull-down button code.** None in either framework (ux-context-menus pp.832-835, p.851, pp.854-856). On `pull-down-buttons`, `uimenu`.
- **Context menu preview details.** Delaying navigation, a targeted preview for plain views, and where `size` and `data.fetch` come from (ux-context-menus pp.841-842, pp.850-853). On `context-menu-previews`, `uimenu`.
- **Font width with Dynamic Type.** The sample uses a fixed 20 pt size (ux-text p.942). On `text-principles`.
- **Content type against keyboard type.** The content type is said to pick the keyboard, yet the URL samples set `keyboardType` too (ux-text p.938, tech-safari pp.1288-1289). On `text-content-types`.
- **What AutoFill features need.** Password AutoFill, Hide My Email and one-time codes beyond the content type (ux-text pp.937-938, tech-security p.1265). On `text-content-types`.
- **Edit menu selection and SwiftUI.** (ux-text pp.935-937). On `edit-menu-custom-actions`.
- **`ViewThatFits` axis and Dynamic Type.** (ux-text pp.940-941). On `viewthatfits`.
- **Command-key shortcuts in UIKit.** Every sample binds the bare space bar, and `changeBackground` is not declared (ux-keyboards pp.879-881). On `uikeycommand`, `hardware-keyboard-support`.
- **SwiftUI shortcut categories and modifiers.** Grouping, dimming and retitling; modifier values; `.defaultAction` on non-US keyboards (ux-keyboards pp.881-885). On `keyboardshortcut`, `hardware-keyboard-support`.
- **Custom focus style and primary actions.** The enclosing view class and the restyling; the collection view counterpart of `performPrimaryActionForRowAt` (ux-keyboards pp.886-887, p.894). On `keyboard-focus-navigation`.
- **Pointer details.** The API behind the narrower pointer, `hoverBackground`, SwiftUI pointer shapes (ux-pointer p.901, pp.907-908). On `pointer-support`.
- **Hover in UIKit.** No hover effect code; the reveal-on-hover setup (ux-pointer p.904, p.910). On `uipointerinteraction`.
- **Custom band selection.** Applying the selection, modifier flags, the two-finger gesture (ux-pointer pp.908-909). On `band-selection`.
- **Localizing strings.** The biggest step, with no strings file or API (ux-localization p.777). On `internationalization`.
- **Icons by territory.** Which icons need another version (ux-localization pp.778-779). On `internationalization`.
- **`arrow.uturn` mirroring.** If `arrow.uturn.backward` mirrors on its own, the sample's manual swap flips it twice (ux-sf-symbols p.947, ux-localization pp.779-780). On `text-direction-and-length`.
- **Layout direction in UIKit and SwiftUI reading width.** No UIKit way to read the direction; about 70% width without code (ux-localization pp.779-780, p.789). On `text-direction-and-length`.
- **Cultural colors.** How a view reads `UIColor.success`, and meanings beyond red and green (ux-localization p.778, p.790). On `cultural-color-meaning`.
- **UIKit previews in both directions.** SwiftUI only (ux-localization pp.779-780). On `testing-localization`.
- **Other units.** Every sample uses `UnitLength` (ux-localization p.785). On `measurement`.
- **SF Symbols weight and variant code.** The files are named, not printed (ux-sf-symbols pp.947-949). On `sf-symbols`.
- **The automatic rendering mode.** No code, and no way to tell which modes a symbol supports (ux-sf-symbols pp.949-950). On `sf-symbols-rendering-modes`.
- **The loading recipe.** The declarations, the caller of `exportVideo()`, and a UIKit version (ux-sf-symbols pp.961-962). On `sf-symbols-variable-value`.
- **Effect state and layers.** Undeclared state, no API for layers, no `.variableColor` code (ux-sf-symbols pp.964-966). On `symboleffect`.
- **Quick Look for custom formats.** Previews and thumbnails for custom files, `createURL()`, `QLPreviewingController`, and the undeclared `tappedIndex` (ux-quick-look pp.676-680, p.688). On `quick-look`, `qlpreviewcontroller`.
- **PDF and CSV export, and imports.** `PDFKit` and `TabularData` named without code; import shown only as a screenshot (ux-data-io pp.979-980, p.986). On `data-import-and-export`.
- **Custom share activities and the popover anchor.** No custom `UIActivity`; why and when `sourceItem` is set (ux-data-io pp.984-985, tech-airdrop p.1044). On `share-sheet`.
- **Manual Codable and other representations.** `encode(to:)`, `DataRepresentation`, `FileRepresentation`, and the undeclared `.blogPost` (ux-data-io pp.971-975). On `transferable`, `uttype`.

### Technologies

- **App Clip launch and setup.** No UIKit code that reads the invocation URL; registering experiences, the card and codes is "administrative" (tech-app-clips p.1025). On `app-clips`.
- **Clip-to-app migration and unavailable frameworks.** Data and sign-in carry over with no code; only Health and Fitness named (tech-app-clips p.1023). On `app-clips`.
- **Local Experiences and the size report.** Only the Settings switch; no numbers or limits (tech-app-clips pp.1026-1028). On `app-clip-testing-and-size`.
- **AirPrint presentation and helpers.** A `.zero` rect against popovers from bar buttons; `generateShoppingList()` and a `UIPrintPageRenderer` subclass are not printed (tech-airprint pp.1038-1041). On `airprint`.
- **Print info and formatters.** The duplex property, formatter class names, the `AirPrintFig3` setup (tech-airprint pp.1035-1038). On `uiprintinteractioncontroller`.
- **Received AirDrop files.** Security-scoped access is never ended, and nothing tells an AirDropped URL from others (tech-airdrop pp.1049-1052). On `airdrop`.
- **`UTType.bestInClassChapter`.** Not declared, placeholder semantics not said (tech-airdrop p.1051). On `uiactivityitemsource`.
- **CloudKit project setup.** No capability, container or complete sync layer (tech-cloudkit p.1058). On `cloudkit`.
- **`NSPersistentCloudKitContainer`.** The author has not used it (tech-cloudkit p.1076). On `cloudkit`.
- **Fetching with a change token.** No fetch call, zone creation or token storage (tech-cloudkit pp.1062-1063). On `cloudkit-data-model`.
- **Creating a subscription.** No sample, and no background-mode setup (tech-cloudkit pp.1064-1066). On `cloudkit-subscriptions`.
- **Sharing code.** Creating the root `CKShare`, running `CKAcceptSharesOperation`, delivering a custom share URL (tech-cloudkit pp.1068-1074). On `cloudkit-sharing`.
- **SwiftUI share acceptance and `CKReference`.** The author is unsure whether `UIApplicationDelegateAdaptor` is the only route; check the `CKReference(record:action:)` spelling (tech-cloudkit pp.1069-1071). Currency pass. On `cloudkit-sharing`.
- **Account handling.** `handleStatus`, `restricted` and `noAccount`, the reset after sign-out (tech-cloudkit pp.1074-1075, tech-cksyncengine p.1099). On `cloudkit-account-status`.
- **CKSyncEngine reset, async calls, unsupported zones.** Clearing caches, whether `fetchChanges()` is async or throws, and what the default zone or public database does (tech-cksyncengine p.1099). On `cksyncengine-rules`.
- **CKSyncEngine helpers and token storage.** `cachedToken()`, `ChangeToken`, `store.park(for:)`; a raw file against JSON in UserDefaults (tech-cksyncengine pp.1080-1085, p.1094, p.1098). On `cksyncengine`.
- **Sync layer wiring.** Who posts the park notifications, and how the app creates the store and actor (tech-cksyncengine pp.1090-1093). On `cksyncengine-sync-layer`.
- **Undo after a drop and flocking.** No undo code; the sample returns an empty-string provider for every touch (tech-drag-and-drop p.1133, p.1139). On `drag-and-drop`.
- **SwiftUI drop handling.** Loading in `onDrop` is a comment; `dropDestination` ignores `items` and `location` (tech-drag-and-drop p.1126, p.1128). On `drag-and-drop-swiftui`.
- **Collection views and outside drops.** No protocol names, and no code consumes a drop from another app (tech-drag-and-drop pp.1129-1131). On `table-view-drag-and-drop`.
- **`NSItemProviderWriting` and `Reading`.** Named, no sample (tech-drag-and-drop p.1118). On `nsitemprovider`.
- **Drag previews.** `UIDragPreviewTarget` and `UITargetedDragPreview` named, no sample (tech-drag-and-drop p.1138). On `uidraginteraction`.
- **A reverse representable.** No UIKit container for a SwiftUI view (a11y-custom-content p.123). On `uiviewcontrollerrepresentable`.
- **Low Power Mode work.** `pauseNetworkCalls()` and the recommended cuts have no code; turning it on in the Simulator (tech-low-power pp.1141-1145). On `low-power-mode`.
- **`ProcessInfo` in UIKit and thermal states.** (tech-low-power pp.1143-1147). On `processinfo`.
- **Live Photos details.** Placing the LIVE badge, starting the playback hint, using the resources, creating a Live Photo (tech-live-photos p.1151, pp.1158-1161). On `live-photos`.
- **The PhotosPicker wiring.** The type of `$livePhoto` and how it reaches the binding (tech-live-photos pp.1152-1157). On `phlivephotoview`.
- **Core ML and Vision requests.** No code adds or calls a model, and the 20 capabilities name no requests (tech-machine-learning pp.1165-1171). On `machine-learning-frameworks`.
- **The face sample.** Nothing set for orientation, nothing for the no-face case (tech-machine-learning p.1173). On `vnimagerequesthandler`.
- **The language samples.** `resOne` to `resThree` and why `reset()` runs between strings (tech-machine-learning pp.1177-1178). On `nllanguagerecognizer`.
- **Speech permission.** No authorization code, microphone key, audio engine setup or `tearDown(with:)` (tech-machine-learning pp.1179-1181). On `sfspeechrecognizer`.
- **`SNAudioStreamAnalyzer`.** No sample; `getVideoURL()` has no body (tech-machine-learning p.1184, p.1187). On `snclassifysoundrequest`.
- **Map constants.** `.applePark` and `.searchSpan` are never defined (tech-maps p.1189, pp.1194-1195). On `maps`, `mklocalsearch`.
- **Location permission on a map.** No request or Info.plist key (tech-maps pp.1200-1201). On `maps`.
- **UIKit map emphasis.** Styles named, no code (tech-maps p.1191). On `maps`.
- **Look Around state.** `look`, the `onChange` and the support check are not printed (tech-maps pp.1198-1199). On `lookaroundpreview`.
- **Multiple windows.** Pinch to open, suggesting a presentation style, and noticing data changed in another window (tech-scenes pp.1209-1210, pp.1217-1218, p.1221). On `multiple-windows`.
- **`supportsMultipleWindows` on visionOS.** The author promised an update (tech-scenes p.1216). Currency pass. On `multiple-windows`.
- **UIKit scene helpers.** `GlossaryViewController`, `CustomNavController`, `openBookChapter(with:)`, and the code that reads the opening activity (tech-scenes pp.1212-1213). On `multiple-windows-uikit`.
- **`openWindow(id:)`.** No sample for a `Window`, and no restoration (tech-scenes pp.1219-1220). On `multiple-windows-swiftui`.
- **Interruption levels.** Swift spellings beyond `.passive`, the server side, and whether time-sensitive or critical needs an entitlement (tech-notifications p.1234). On `notifications`.
- **Notification actions.** Named without code (tech-notifications p.1224). On `notifications`.
- **Authorization options and remote setup.** Swift spellings of badge, critical and provisional; APNS and capability setup (tech-notifications pp.1225-1227). On `unusernotificationcenter`.
- **Calendar and location triggers.** No code (tech-notifications p.1233). On `local-notifications`.
- **When `willPresent` runs.** When does iOS call `userNotificationCenter(_:willPresent:withCompletionHandler:)`, and does a banner show without it while the app is in the background? The book says only that without it nothing shows, and ties it to no app state (tech-notifications pp.1228-1229). Currency pass. On `unusernotificationcenter` and `notification-checklist`. Raised in 6.3.
- **PencilKit drawing details.** Which view gets `overrideUserInterfaceStyle`, the loading state, and Pencil hover (tech-pencilkit p.1242, pp.1249-1250, p.1254, p.1257). On `pencilkit`.
- **Canvas details.** The tool picker override and obscured-frame handling are not printed (tech-pencilkit pp.1247-1248). On `pkcanvasview`.
- **Scribble and double tap.** No `UIIndirectScribbleInteraction` sample, no double-tap helpers or `drawingPolicy` assignment (tech-pencilkit pp.1252-1253, p.1255). On `apple-pencil-interactions`.
- **Privacy samples.** HealthKit helpers, the ATT request, `LocationButton`, usage descriptions and the data export (tech-security pp.1257-1264, p.1275). On `privacy-principles`.
- **Keychain read, update and delete.** Also duplicates, accessibility attributes and sharing (tech-security pp.1266-1268). On `keychain`.
- **`LAContext` gaps.** Re-covering content on backgrounding, the Face ID button flow, failure handling, `localizedReason` (tech-security pp.1269-1273). On `lacontext`.
- **Safari choices.** A sheet or a full-screen cover, a `WKWebView` sample, opening Safari itself (tech-safari p.1275, p.1282, p.1290). On `safari-view-controller`.
- **Safari view controller extras.** The prewarm token and cancel call, activity items, `ASWebAuthenticationSession` (tech-safari p.1278, pp.1285-1286). On `sfsafariviewcontroller`.
- **SiriKit intents.** Domains listed without code (tech-siri-shortcuts p.1293). On `app-shortcuts`.
- **`AppEnum`, `AppEntity` and dependencies.** No samples, and no code that registers dependencies in the widget target (tech-siri-shortcuts p.1295, p.1306). On `appintent`, `app-shortcuts`.
- **Phrases and `SiriTipView`.** Multiple phrases, phrases with parameters, the style argument, UIKit (tech-siri-shortcuts pp.1295-1296, p.1307). On `appshortcutsprovider`.
- **The extension context in SwiftUI.** Named without a sample (tech-extensions p.1320). On `share-and-action-extensions`.
- **Activation rules and JavaScript preprocessing.** No keys besides the image count; no JavaScript file (tech-extensions p.1313, journal-plist-keys p.1434). On `nsextensioncontext`.
- **App group identifier and shared defaults.** The identifier, the file container, and observing changes (tech-extensions p.1321, tech-widgetkit pp.1394-1396). On `app-groups`.
- **What `isEligibleForPrediction` does.** Set, never explained (tech-spotlight pp.1330-1331). On `spotlight`.
- **Public indexing and SwiftUI `becomeCurrent()`.** Described without setup or sample (tech-spotlight pp.1325-1326, pp.1330-1331). On `spotlight`.
- **The Spotlight tap identifier and bulk indexing.** Only `print(userActivity.description)`; nothing on bulk indexing or removal (tech-spotlight pp.1327-1335). On `cssearchableindex`.
- **Quick action subtitles and stale actions.** Static subtitles and `userInfo`; removing outdated dynamic actions (tech-quick-actions pp.1340-1344). On `quick-actions`.
- **`handleShortcutItem` body.** Not printed, nor the SwiftUI state hand-off (tech-quick-actions pp.1351-1352). On `uiapplicationshortcutitem`.
- **Bridging VisionKit to SwiftUI.** Said to bridge, no code; the author hopes for native views (tech-visionkit p.1362). Currency pass. On `visionkit`.
- **Barcodes in the data scanner.** Symbologies listed, never passed in `recognizedDataTypes` (tech-visionkit pp.1360-1366). On `datascannerviewcontroller`.
- **Image interaction types and delegate.** Subject lifting, Visual Lookup and codes have no values; the delegate is passed to the initializer (tech-visionkit pp.1366-1368). On `imageanalysisinteraction`.
- **The document scanner's camera key.** Not stated (tech-visionkit pp.1370-1374). On `vndocumentcameraviewcontroller`.
- **Widget data and families.** `WidgetData.hasPasswordSet`, the placeholder views, and case names for the extra large and accessory families (tech-widgetkit p.1385, pp.1397-1398). On `widgets`.
- **A widget tap that opens a screen.** No code (tech-widgetkit p.1384). On `widgets`.
- **Dynamic configuration, `Context` and `WidgetBundle`.** (tech-widgetkit pp.1388-1391, p.1400). On `widgets`, `timelineprovider`.
- **`Toggle(intent:)` and reloads.** No sample, and nothing on how an intent reloads the widget while the app is not running (tech-widgetkit pp.1384-1385, p.1396). On `interactive-widgets`.
- **Relevance donation.** Where to call it and how the signals are weighed (tech-widgetkit pp.1403-1405). On `smart-stack-relevance`.
- **Live Activities.** Listed among the places widgets appear; no chapter teaches them (tech-widgetkit p.1379). On `surface-app-content`.
- **Opening a URL no app handles.** What `open(_:)` does, and how to check first (tech-url-schemes p.1407). On `custom-url-schemes`.
- **App delegate URL functions.** Named for the app delegate lifecycle, not printed (tech-url-schemes p.1408). On `custom-url-schemes`.
- **SwiftUI `openURL` and Markdown `Text`.** No call site; the Markdown sample is described only (tech-url-schemes pp.1415-1416). On `url-scheme-handling`.
- **Universal Links setup.** The association file's name and location, excluded paths, Associated Domains entries, the `apps` array (ux-website pp.1004-1006). On `universal-links`.
- **Receiving a Universal Link in the full app.** No cited page says which callback runs, so it is open whether one handler serves a scheme and Universal Links (ux-website pp.1004-1006, tech-url-schemes pp.1417-1418). On `universal-links`; `deep-linking` step 5.

### Tooling and the book

- **`extract.py` reverses right-to-left digit runs.** The Arabic output on ux-localization p.786 reads 390.61 in Arabic digits for 16.093 km; `measurement` notes it as a probable extraction artifact. Fix `tools/extract.py` and rebuild.
- **A footnote under the next page's anchor.** In `raw/chapters/a11y-switch-control.md` the p.91 footnote ("And that's UIAccessibilityNavigationStyle") sits under the p.92 anchor; `switch-control` cites p.91, where the marker is.
- **An image transcription slip.** `raw/image-alt.yaml` reads the sketch note on design-scattering p.425 as "Ally questions around the graph", probably "A11y"; `flow-sketching` paraphrases it as the graph's accessibility.
- **The edition's iOS version.** The intro names none (intro-scope p.15). Since 6.3 the query procedure grounds "iOS 18" in the newest release the book names, iOS 18.2 (a11y-settings p.348). On `book-scope`. Currency pass.
- **The `simctl` version.** p.1436 prints `xcode-select --print-path`, which gives only the Xcode path (journal-simctl p.1436). On `simctl`.
- **`simctl` outputs.** Where `diagnose` writes, and the output of `addmedia`, `getenv`, `icloudsync`, `erase`, `install`, `launch` (journal-simctl pp.1438-1440). On `simctl`.
- **`plutil` options.** What `-r` does with `-convert json`; the arguments of `-insert`, `-replace`, `-remove` (journal-plutil pp.1447-1448). On `plutil`.
- **`vmmap` details.** Exporting a `.memgraph`, and the summary columns (journal-vmmap p.1441, p.1444). On `vmmap`.
- **Valueless launch arguments.** Which Apple arguments take no value, and whether `-NSForceRightToLeftWritingDirection` takes one (journal-environment p.1424, ux-localization p.782). On `launch-arguments`.
- **Test plans.** No setup (journal-schemes p.1451). On `xcode-schemes`.
- **Development assets in shipping code.** What happens if shipping code loads one (journal-assets p.1456). On `development-assets`.
- **Plist key versions.** iOS versions and samples for the keys (journal-plist-keys pp.1431-1434). On `info-plist-keys`.

### From the skill smoke test (8.1)

Three tasks run twice through `skill/SKILL.md` (a VoiceOver fix for a star rating, paywall placement in onboarding, CKSyncEngine with SwiftData). The routing worked; these are content gaps the runs hit.

- **SwiftData.** The book never mentions it (`rg -il swiftdata raw/chapters/`: no hits). The only wiki text is Apple's note in `cloudkit` `## Since the book` that SwiftData syncs through `NSPersistentCloudKitContainer`. Both runs on CKSyncEngine with SwiftData filled the gap from their own knowledge, labelled as such. `book-scope` lists the frameworks the book leaves out but not SwiftData; add it there (with the absence as the finding, cited to the chapters that would hold it: tech-cloudkit, tech-cksyncengine), so an agent says so at once.
- **The SwiftUI route for an adjustable control.** `make-a-custom-control-accessible` step 7 is UIKit-only; the SwiftUI route (`accessibilityAdjustableAction`) is only in its `## Since the book`, and in `accessibility-traits`. One run missed it in the Steps and chose `accessibilityRepresentation` with a `Stepper`, the other found it. See the `.adjustable` question above. Consider a line in step 7 that points at the Since bullet, since `## Since the book` may not change the step itself.
- **Rating, stepper, slider.** No alias names a rating control, a stepper or a slider, so a search for them finds nothing; the right page is the custom-control playbook. Consider `rating control` and `star rating` as aliases of `make-a-custom-control-accessible` (an alias change goes through the manifest).

### From the eval runs (9.3)

Things the iteration-1 answers needed that the book does not print (`rg -i` over `raw/chapters/`: no hit, or only a screenshot transcription). Source: `meta/evals/results/iteration-1-analysis.md`, section D. The currency pass may answer them under `## Since the book`.

- **Icon-only `Label`.** What VoiceOver reads for a `Label` with `.labelStyle(.iconOnly)`. On `accessibility-labels-hints-values`. (9.3 eval)
- **`Image(decorative:)`.** The SwiftUI initializer for a decorative image; the book hides decorative images with a modifier only. On `voiceover-reading-order`. (9.3 eval)
- **Minimum tap target.** No page gives a minimum size (44 pt) for a tappable area. On `accessibility-audit-checklist`. (9.3 eval)
- **`performAccessibilityAudit` limits.** What the automated audit in UI tests checks and misses; the page has it only in `## Since the book`. On `accessibility-inspector-audit`. (9.3 eval)
- **`NavigationSplitView` on iPhone.** How it collapses at compact width; the name is not in the book, and pages have it only in `## Since the book`. On `navigation-on-ipad`, `sidebars`. (9.3 eval)
- **StoreKit `displayPrice`.** The localized price string for a paywall. On `paywall-design`. (9.3 eval)
- **`hasActiveDrag`.** Telling a drag in progress apart in a table or collection view. On `table-view-drag-and-drop`. (9.3 eval)
- **`String(format:)` and the locale.** Whether a formatted string follows the user's locale. On `formatting-dates-numbers-plurals`. (9.3 eval)
- **Stale images on cell reuse.** Clearing or cancelling an image load when a cell is reused. On `list-prefetching-and-lazy-stacks`. (9.3 eval)
- **StoreKit configuration file.** ux-localization p.783 shows only the scheme option "StoreKit Configuration: None" in a screenshot transcript; no page says how to set one up. On `xcode-schemes`. (9.3 eval)
- **Gap honesty after the 9.4 routing fix.** In iteration 2, with_skill answers labelled fewer book gaps as their own knowledge than in iteration 1 (Sonnet 100% → 82% honest, Opus 82% → 64%). Opus also mentioned fewer since-book changes (100% → 91%). The counts are small. `skill/SKILL.src.md` already asks for the label (line "When you fill a gap…"); the new stop rule (fewer pages read) may make the agent miss the bullet that marks the gap, or the rule may need to say that anything not on a page read counts as a gap. Check it in the next eval iteration (`meta/evals/results/iteration-2.md`). (9.4 eval)

### Suspected book errors

Places where the book's code or text looks wrong and a page has to flag it. The source cards' Notes list more; a case comes here when a writer or reviewer meets it on a page. Pages keep the book's version and flag it under Pitfalls or Gotchas (AGENTS.md, "Code"); a correction goes on a page only under `## Since the book`, after someone has verified it. Nobody has compiled the book's code: Swift is not installed on this host, so every entry is a reading of the text. Rows are in book order.

| Page | What the book prints | Why it looks wrong | Status |
|---|---|---|---|
| a11y-voiceover p.35 | The footnote says the focus outline can be changed with `UIAccessibilityPath` | The API a11y-scenarios pp.303-306 teaches is the property `accessibilityPath`, and the book prints no declaration of a `UIAccessibilityPath` type. a11y-scenarios uses the name only as a label: in its list on p.302 and its headings on p.311 and p.313 | Open. Pages keep the printed form (AGENTS.md, "Writing a page"); `voiceover` links `accessibilitypath` |
| a11y-voiceover p.37; a11y-navigation pp.183-184 | A two-finger swipe down speaks the whole screen "from the bottom" | a11y-navigation has the same swipe read a view through to its end, which then turns the page | Open. Both on `voiceover-gestures`. Not checked on a device |
| a11y-voiceover p.44 | The SwiftUI flattening sample sets `.accessibilityLabel` on the row view without `.accessibilityElement(children:)`. The UIKit sample sets `accessibilityLabel` in `setData(from:)` without setting `isAccessibilityElement` on the row, and does not name the class `setData(from:)` belongs to | Neither sample makes the row one element. In SwiftUI the children may stay separate elements; in UIKit the sample turns the subviews off and nothing turns the row on | Unverified reviewer observation; needs a check on a device. `flattening-accessibility-hierarchy` states it as a `**Not in the book:**` bullet |
| a11y-voiceover p.46 | `func accessibilityPerformEscape() -> Bool` without `override`, after a garbled sentence | The same override on a11y-navigation p.179 has `override` (card Notes) | Kept as printed on `accessible-modal-dismissal`, not compiled |
| a11y-rotor pp.55-56, p.70 | The UIKit rotor samples map `.next` to the lower stack index (index − 1) and `.previous` to the higher one | The prose on pp.53-54 says swiping down is `.next`. The text rotor on p.58 moves forward on `.next` (first release to second to third), so it agrees with the prose and not with the stack samples | Decided in the 5.1 review: an adapted snippet may not fix the book's logic. `uiaccessibilitycustomrotor` shows the book's mapping and flags it under Gotchas. Not checked on a device |
| a11y-rotor p.68 | The aggregation one-liner calls `flatMap { $0 }` on an array of optional rotor arrays | That drops the nils without flattening, so it probably does not type-check against `[UIAccessibilityCustomRotor]?` (a11y-rotor card, Notes) | Not compiled |
| a11y-rotor p.74; a11y-swiftui p.327 | To get a SwiftUI view into a rotor, p.74 applies `.accessibilityElement(children: .combine)` | p.74 itself says rotors look for the container trait, and a11y-swiftui p.327 says `.contain` puts a view in the Container rotor | Open. Both versions on `accessibilityelement-children`; `accessibilityrotor` and `voiceover-rotor` link there. Not checked on a device |
| a11y-actions pp.81-82, p.85, p.87; a11y-voiceover p.36, p.48 | Magic Tap is a two-finger double tap in the sample text (pp.81-82), as in the gesture list on a11y-voiceover p.36. p.87 calls it a "two-finger tap", and p.85 says a two-finger tap triggers `accessibilityActivate` | The chapter describes two gestures with two fingers and does not separate them (a11y-actions card, Notes). The activate gesture differs between chapters too: a11y-voiceover p.36 says a double tap activates an element and p.48 that `accessibilityActivate()` runs on a double tap, while a11y-actions p.85 says a two-finger tap | Open. Each contradiction has one home since 6.1: the Magic Tap gesture on `magic-tap`, the activate gesture on `uiaccessibilityaction`; `voiceover-gestures`, `accessible-gesture-controls` and `make-a-custom-control-accessible` link there |
| a11y-switch-control p.90 | `let switchToggleNote = UIAccessibility.switchControlStatusDidChangeNotification NotificationCenter.default` on one line | Two statements run together (card Notes) | `switch-control` splits the line as layout and flags it. Not compiled |
| a11y-switch-control pp.90-91 | "Only one API was specifically created for Switch Control" | p.90 already uses `isSwitchControlRunning` and `switchControlStatusDidChangeNotification` | Open. Both on `switch-control` |
| a11y-switch-control p.94 | The ordering comment says "1,2,3 and then 4,5,6" | Each container titles its buttons from 0 (p.93) | Open. Flagged on `accessibilitynavigationstyle` |
| a11y-voice-control p.106 | The flattening tip sends the reader to the "Voice-Control" chapter | That is the chapter being read | Open. `accessibility-input-labels` links `flattening-accessibility-hierarchy` |
| a11y-voice-control p.110 | `.accessibilityInputLabels([inputLabels])` where `inputLabels` is already `[Text]`, in `struct HeaderView: some View` | The array is wrapped twice, and `some View` is no conformance (card Notes) | Cut before those lines on `accessibility-input-labels`, flagged. Not compiled |
| a11y-custom-content p.118 | The pizza sample puts the custom content modifiers on a plain `VStack` and hides only the `HStack` | Without `accessibilityElement(children:)` the `VStack` may not be one element, so the content may have no element (same pattern as the a11y-voiceover p.44 row) | Unverified reading; needs a device. `axcustomcontent` states it as a `**Not in the book:**` bullet |
| a11y-focus p.127, p.131 | `accessibilityElementIsFocused() -> Bool` as a focus-change hook that sets label text and returns `true` | A `Bool` query used as a callback (card Notes) | Open. Flagged on `accessibility-focus` |
| a11y-focus p.129 | Moving focus from code is "much like we did in UIKit in the Switch Control chapter" | That chapter prints no code that moves focus; p.97 only reacts to focus changes | Open. `accessibilityfocusstate` has a `**Not in the book:**` bullet |
| a11y-focus p.135 | `init(for:) where Value == Bool`, then `@AccessibilityFocusState(for: .voiceOver)` on an optional enum | The constraint allows only `Bool` (card Notes) | Open. Flagged on `accessibilityfocusstate`. Not compiled |
| a11y-reading p.144 | The `translateLineNumberToTextViewLineNumber` listing | Ends without its closing brace | Flagged on `uiaccessibilityreadingcontent`; the function is not shown |
| a11y-reading pp.148-149 | `accessibilitySpeechQueueAnnouncement`: queued by default, `true` interrupts | The key's name suggests `true` queues | Written as unclear on `accessibility-speech-attributes` |
| a11y-images p.153 | A footnote calls `NSTextAttachment` "a macOS control" | p.154 lists it among the classes that adopt this UIKit protocol | Open. Both on `image-scaling-for-accessibility-sizes` |
| a11y-images p.159 | `UIImage(imageNamed:"btnBackground")` | The line above (p.158) uses `UIImage(systemName:)`; the label looks like a slip | Kept as printed on `image-scaling-for-accessibility-sizes`, not compiled |
| a11y-textual-context pp.167-169 | The textual context dictionaries and the `addAttributes(` call | Brackets and parentheses do not balance (card Notes) | Kept as printed on `textual-context`, not compiled |
| a11y-navigation p.183; a11y-notifications pp.252-253 | The `accessibilityScroll` sample posts `.pageScrolled` with `nil` | The notification catalog says to pass the new position as a string | Open, minor. Both on `accessibility-scrolling` |
| a11y-navigation p.186 | The SwiftUI `VStack` already gives the reading order, then `.contain` "if you do need the same effect" | The book does not say when the stack is not enough (card Notes) | Open. Flagged on `voiceover-reading-order` |
| a11y-dynamic-type p.203 | "return a scaled font from any CGFloat value" | `scaledValue(for:)` on p.204 returns a `CGFloat` | Open. Both on `uifontmetrics` |
| a11y-dynamic-type pp.212-213 | The delta between font sizes stays consistent across settings | The printed log's gaps grow: 5, 8, then 10 pt | Open. Both on `dynamic-type-custom-fonts` |
| a11y-dynamic-type p.213 | "Down to the smallest size" logs 12, 17 and 15 pt, the default sizes | The smallest setting should log smaller sizes (ux-text p.929); perhaps the log was taken at the default | Open. `dynamic-type-custom-fonts` leaves the row out |
| a11y-dynamic-type p.216 | `AdaptableStackView`'s `init` subscribes to size changes but never calls `adjustAxisIfNeeded()` | A stack created at an accessibility size probably keeps its first axis until the size changes again | Open. Flagged on `dynamic-type-layout`. Not compiled |
| a11y-dynamic-type pp.225-226 | The AdaptableStack "turns to using a horizontal axis" at an accessibility size | The printed code and the preview use a `VStack` (see the images table, 226) | Open. Both on `dynamic-type-testing` |
| a11y-adaptable pp.238-240 | State `hidden` (p.238) and `isHidden` (p.239); `WhatsNewView2()` against `WhatsNewView()` | Inconsistent names across one example | Noted on `swiftui-conditional-modifiers` |
| a11y-adaptable p.239 | `.onAppear {` … `asyncAfter(…) {` … `}` | One closing brace short | Kept as printed on `swiftui-conditional-modifiers` |
| a11y-notifications p.256 | Focus an element after an announcement by posting `elementFocusedNotification` | p.254 lists it as one UIKit posts, not one you post | Open. Both on `voiceover-announcements`, `uiaccessibility-notifications` |
| a11y-notifications p.257 | `guard … as? Bool else` then `return` and `}` | The `{` after `else` is missing | Kept as printed on `voiceover-announcements` |
| a11y-notifications pp.259-260 | `closedCaptioningChanged` in the cursor sample, `darkerSystemColorsChanged` in the grayscale sample | Names copied from the previous sample | Cosmetic; noted |
| a11y-notifications p.263 | The AssistiveTouch notification is not posted without Guided Access | AssistiveTouch runs without Guided Access | Open. Both on `assistive-technology-status` |
| a11y-notifications p.266 | "Screen Selection" and "Screen Speak" | The features are Speak Selection and Speak Screen | Noted |
| a11y-notifications p.267 | The sample reads `axPublisher.hearingDeviceConnectionStatusChanged` | Never declared in the book | Flagged on `axmfihearingdevice` |
| a11y-notifications pp.268-269 | Offer other undo means when `isShakeToUndoEnabled` is true, rely on shaking when false | The branches read inverted | Open. On `uiaccessibility-notifications` |
| a11y-preferences p.274 | `.accessibilityAction { // Toggle favorites }` with no name | p.273 treats it like the other custom actions, and a11y-actions p.81 passes `named:` | Open. Flagged on `custom-accessibility-actions` |
| a11y-preferences p.285 | The splash view "also fades out a blur view" | The splash samples (pp.277-278, p.287) only scale | Noted on `environmentkey` |
| a11y-preferences p.286 | `let shouldAnimate: Bool = !axReduceMotionOn && !axReduceTransparencyOn` as a stored property | An initializer that reads other instance properties probably does not compile | Flagged on `environmentkey`, not compiled |
| a11y-preferences pp.286-287 | `defaultValue` is true when neither setting is on, and the view passes `nil` to `animation` when it is true | Turns the animation off exactly when motion is allowed | Kept as printed on `environmentkey`, flagged |
| a11y-convenience p.295 | Zoom's reserved gesture is a `UITapGesture` | The class is `UITapGestureRecognizer` (p.297) | Probably loose naming; on `zoom-support` |
| a11y-convenience pp.296-297 | Prose and figure call the gesture a two-finger triple tap | The code sets two taps and three touches, Zoom's own gesture (card Notes) | Both on `zoom-support` |
| a11y-scenarios p.313 | `set { // do.nothing() }` on one line | The closing brace sits inside the comment | `accessibilitypath` shows p.305's `set { }` instead, flagged. Not compiled |
| a11y-scenarios p.316 | `UIAccessibilityLocationDescriptor(name: …, point: rightCoefficientPoint view: self)` | No comma, and `view:` where the line above uses `in:` (card Notes) | Cut from the snippet on `accessible-drag-and-drop`, flagged |
| a11y-swiftui pp.339-340 | `zoomQuantity` is built before `zoomValue` changes | The announcement probably states the old level; `zoomValue` has no floor | Not run. On `voiceover-announcements`, `zoom-support` |
| a11y-settings p.352 | `UISupportsFullScreenInAssisstiveAccess` | "Assisstive" | Phase 7: Apple spells it `UISupportsFullScreenInAssistiveAccess` (`## Since the book` on `assistive-access`). Printed form kept on `assistive-access`, as the manifest note asks |
| a11y-settings pp.353-354 | `.onChange(of: AccessibilitySettings.animatedImagesEnabledDidChangeNotification)`, with `prefersGifs` starting `false` and set only there | Watches a constant, so the closure probably never runs, and the view never shows the current value on appear | Open. On `animated-images-preference` |
| a11y-inspector p.368 | The SwiftUI Fix 3 listing is headed `AXInspectorFig4ViewController.swift`; `textColor` is declared but unused | The name breaks the `…View.swift` pattern | Open. On `accessibility-inspector-audit` |
| design-your-app p.408 | "established traders or novice investors" get denser information, since users "might already understand stocks" | The reason fits traders, not novices; design-scattering p.424 and p.426 pick novices and preselect stocks. Low confidence | Open. Not on a page |
| design-voice p.441 | "the right uses the one:" | The font name is missing; the figure shows the system font (card Notes) | Known. `app-voice` says "the system font" |
| design-navigation p.461 | "navigation bars push the opposite way, too" | Unclear what "opposite" refers to; read against p.459 it contradicts it (card Notes) | Open. `navigation-structure` quotes it and points to p.459 |
| design-navigation p.467 | Heading "Don't use Right Chevrons for Modal Presentations"; text "don't use the leading arrow chevron icon" | Heading and text name different sides for one glyph | Open. Both on `navigation-structure` |
| design-color p.533; tech-dark-mode p.1106 | Dark Mode is toggled from Notification Center (p.533) or Control Center (p.1106) | The chapters contradict each other | Open. Both on `dark-mode` |
| design-playfulness p.560 | "takes him and experience" | Probably "takes time and experience" | Open. Paraphrased on `playfulness` |
| ux-onboarding pp.621-623 | Key `hasViewedOnboarding` in UserDefaults and `@AppStorage`, `HasViewedOnboarding` in `NSUbiquitousKeyValueStore` | Two spellings for one flag | Noted on `onboarding-state` |
| ux-onboarding p.622 | `@main` above `struct Store`, used with `@StateObject` | `@main` belongs on the app struct, and `Store` is not an `ObservableObject` | Kept as printed on `onboarding-state`, not compiled |
| ux-launch-time p.634 | Prewarming runs "up to, but not including, the `main()` function of `UIApplicationMain(_:_:_:_:)`" | `main()` is not a function of `UIApplicationMain` | Kept as printed on `launch-time` |
| ux-launch-time p.639 | "Consider MetrickKit" | Typo for MetricKit (card Notes) | Named once on `measuring-launch-time` |
| ux-on-demand-resources pp.647-648 | Type `ORDAssetFetch`, file `ODRAssetFetch.swift` | Letters swapped (card Notes) | Corrected to `ODRAssetFetch` on `nsbundleresourcerequest` |
| ux-on-demand-resources pp.647-648 | `endAccessingResources()` right after `beginAccessingResources()` | The prose ends the request "finally", after a network fetch | Both on `nsbundleresourcerequest` |
| ux-on-demand-resources p.651 | `setPreservationPriority(1.0, forTags: "MyTag")` | A string where p.647 passes tags as an array | Noted on `nsbundleresourcerequest`, not compiled |
| ux-scrolling p.658 | `DispatchQueue.global.main.async` | No such chain (card Notes); fixing it needs an API the page does not print | Kept as printed on `scrolling-performance`, flagged |
| ux-scrolling p.661 | `indexPaths.forEach { let imageURL = data[indexPath.item] …` | The closure declares no `indexPath` | Flagged on `list-prefetching-and-lazy-stacks` |
| ux-scrolling p.666 | `let lable = UILabel(frame. zero)`, then `label.frame = …` | Two names for one label, and `frame. zero` | Named on `cell-layout-and-blending`; sample not shown |
| ux-scrolling p.668 | `guard let cachedHeight = cachedHeight[indexPath.row] { return cachedHeight } else { … }` | A `guard` with a body before `else` | Flagged on `cell-layout-and-blending` |
| ux-scrolling p.673 | `preparingThumbnail(of: CGSize(width: 200, height: 200)`; `kCGImageSourceThumbnailMaxPixelSize:maxSize` | A missing closing parenthesis, and a missing comma before the next key | Flagged on `image-downsampling` |
| ux-quick-look p.678 | `navigationController?.push(quickLookController, animated: true)` | No other `push(_:animated:)` in the book; probably another method | Flagged on `qlpreviewcontroller`, not compiled |
| ux-quick-look p.681 | `// MARK: Cooridnator` | Typo | Noted on `qlpreviewcontroller` |
| ux-quick-look p.687 | The starting index was "set earlier … at the start of the chapter" | The p.678 samples set none; `initialPreviewIndex` first appears on p.685 (card Notes) | Flagged on `qlpreviewcontroller` |
| ux-search p.712 | `.searchable(text)` | p.716 prints `.searchable(text: $searchTerm)`; probably shorthand | Both named on `search` |
| ux-search p.718; ux-reloading-data pp.868-869 | "there is no system level support" for empty search results | Reloading Data presents `ContentUnavailableView.search` for that case | Both on `empty-states` |
| ux-loading-states pp.732-733 | `loader.begin()` and `guard loader.isLoading` | The `Loader` on p.733 has `start()` and no `isLoading` (card Notes) | Flagged on `loading-states`, not compiled |
| ux-state-restoration p.748 | Both one-line `addUserInfoEntries` samples end in a stray backtick | Print artifact | `state-restoration` quotes the line without it |
| ux-state-restoration p.750 | `typedPayload(Book.self)` and `setTypedPayload(book)` as bare expressions | `Book` against the samples' `BookChapter` | Kept as printed on `state-restoration-swiftui`, not compiled |
| ux-transitions p.756 | `myViewController.modalPresentationStyle == .fullScreen` | The text says to assign; `==` compares (card Notes) | `modal-presentation-styles` reports it and shows no snippet |
| ux-transitions p.757 | `pageSheet` "covers *most* of the presented view controller" | Probably "presenting". Low confidence | Paraphrased on `modal-presentation-styles` |
| ux-transitions p.761, p.768 | p.761 sets `.overFullScreen` with a custom `transitioningDelegate`; p.768 starts a custom transition with `.custom` | The book does not reconcile them (card Notes) | Both on `modal-presentation-styles`, `custom-view-controller-transitions` |
| ux-transitions p.762 | Starting origin `CGPoint(x: containerFrame.size.width, y: containerFrame.size.width)` | The view comes from the bottom right (pp.759-760), so y is probably the height | Cut from the page, flagged |
| ux-transitions p.763 | The animation block uses `toViewEndingFrame` and `containerFrame` | Never declared | Flagged on `uiviewcontrolleranimatedtransitioning` |
| ux-transitions p.765 | `presentedViewController.transitionCoordinator.animate(` | The property is optional (p.767 writes `?.`) | Flagged on `uipresentationcontroller`, not compiled |
| ux-transitions p.772 | `UIModalPresentationOverFullScreen` | Objective-C name; p.757 prints `overFullScreen` (card Notes) | Pages use `overFullScreen` and name the printed form |
| ux-localization p.782 | The launch argument `-NSDoubleLocalizedString` (also journal-environment pp.1423-1426, as `-NSDoubleLocalizedString YES`) | Apple's Foundation argument is spelled `-NSDoubleLocalizedStrings`, with a final s. Several Phase 9 eval answers printed that form. Not checked against Apple's documentation, which lists the scheme's pseudolanguages and not the raw argument (see the currency notes on `testing-localization` and `launch-arguments`) | Open. Pages keep the printed form; a correction needs a verified source for `## Since the book`. Raised in 9.3 grading |
| ux-localization p.786 | ``let kilos = miles.converted(to: .kilometers)` `` | A stray backtick inside the code block | Named on `measurement` |
| ux-localization pp.786-787 | `0.321868 km` after `0,322 km`, once a `NumberFormatter` is set | The separator switches from comma to period, unexplained; possibly correct | Not run. On `measurement` |
| ux-undo p.816 | Redo is `⌘+R` | Probably `⌘+Shift+Z` | Recorded as printed on `undo-and-redo`. Phase 7: the HIG lists Shift-Command-Z for Redo (`## Since the book`) |
| ux-undo p.818 | `#selector(remove())` | A selector written as a call without the `food` argument. Low confidence | Flagged on `undomanager`, not compiled |
| ux-undo p.821 | The will-close user info key `NSUndoManagerWillCloseUndoGroupNotification` | That is the notification's name; the key is probably another. Low confidence | Recorded as printed on `undomanager` |
| ux-undo p.826 | `label: { /* View code }` | The block comment is never closed | Flagged on `undo-and-redo` |
| ux-undo pp.828-829 | `.disabled(!store.foods.isEmpty)` | Disables the button while the list has foods, against its prose | Flagged on `undomanager` |
| ux-context-menus p.838 | A UIKit configuration listing | The function's closing brace is missing. Low confidence | Open |
| ux-context-menus p.850 | `params = clippedPath` | Assigns to a `let` constant (card Notes) | Open. On `context-menu-previews` |
| ux-context-menus p.853 | `UIAction(title: info.title)` inside `info.map` | Probably meant the element's title. Low confidence | Open. On `uimenu` |
| ux-reloading-data p.863 | `var snap = datasource.snapshot()`, then `appendSections([0])` "every single time you want to update data" | Run twice, it probably appends to a snapshot that already holds them; the prose says to create a new one | Not run. Flagged on `animated-list-updates` |
| ux-reloading-data p.871 | "you simply invoke `updateContentUnavailableConfiguration(using state:)`" | The sample overrides it | Flagged on `empty-states` |
| ux-reloading-data p.874 | `emptyView.widthAnchor.constraint(equalTo: emptyView.widthAnchor)`, and the same for height | Each ties the view to itself | Lines cut on `empty-states`, flagged |
| ux-keyboards p.883 | `.keyboardModifier` in prose | Means `.keyboardShortcut` | Named on `keyboardshortcut` |
| ux-keyboards p.891 | `UIMenu(title:"Favorite Samples,` | Unclosed string literal | Kept as printed on `uikeycommand` |
| ux-keyboards p.892 | Code "Toggle background", prose "Toggle Background" | Capitalization differs | Minor; not on a page |
| ux-keyboards p.893 | `validate` reads `isShowingWhiteBackground` | Never defined; earlier samples use `showGreenBackground` | Named on `uikeycommand` |
| ux-keyboards p.894 | `init(frame:)` and `didUpdateFocus(in:withAnimationCoordinator:)` without `override`; prose label `with coordinator:` | Both probably need `override` in a `UIView` subclass; the label mismatch is in the card Notes | Named on `keyboard-focus-navigation`, not compiled |
| ux-pointer p.905 | Prose `allowsPointerInteraction`, code `isPointerInteractionEnabled` | Mismatch | Named on `uipointerinteraction` |
| ux-pointer p.908 | Text names `CursorFig4ViewController.swift`, the listing is headed `CursorFig5ViewController.swift` | Mismatch | Named on `pointer-support` |
| ux-pointer p.909 | The `UIBandSelectionInteraction` closure has comment-only `case` bodies | A `case` needs a statement | Named on `band-selection`, not compiled |
| ux-handoff p.920; tech-url-schemes p.1414 | `openBookChapter(with:)` and the AirDrop branch cast the root view controller to `GlossaryViewController` | The connect code makes the root a navigation controller (ux-state-restoration p.742, tech-quick-actions p.1348), and the other handlers cast to `CustomNavController` | Open. On `handoff` under Pitfalls (against ux-state-restoration p.742) since 6.1; named in `route-user-activities` step 3. Not compiled (6.1). Not run |
| ux-text p.927 | SwiftUI `TextEntry` as the counterpart of `UITextView` | No such type; ux-undo p.817 names `TextEditor` (card Notes) | Kept as printed on `text-principles` |
| ux-text p.936 | `textView.text.substring(with: range)` and `UIFont` on `AttributedString` | Doubtful without a compiler. Low confidence | Body cut on `edit-menu-custom-actions` |
| ux-text p.939 | `label.textContentType = …` and `Text(…).textContentType(…)` | The type belongs on inputs, as p.938 and tech-security p.1265 show | Flagged on `text-content-types` |
| ux-sf-symbols p.958 | UIKit scale `.small`, SwiftUI `.imageScale(.large)` in one recipe | The paired recipes render different scales | On `sf-symbols-rendering-modes` |
| ux-sf-symbols p.959 | `Image(systemName: "heart.circle").symbolVariant(.circle)` | The prose offers the name and the modifier as alternatives | On `sf-symbols` |
| ux-sf-symbols p.962 | `[0.01..<0.10].randomElement().lowerBound` | An optional without unwrapping; every step would be 0.01 | On `sf-symbols-variable-value`, not compiled |
| ux-sf-symbols p.964, p.966 | p.966 introduces the `isActive` form for discrete animations with `.disappear` | p.964 lists `.disappear` as a transition effect | On `symboleffect` |
| ux-data-io p.971 | An enum "conforming to `CodingKeys`" | The code declares `enum CodingKeys: String, CodingKey` (card Notes) | On `transferable` |
| ux-data-io p.973 | `CodeableRepresentation` in prose | Code prints `CodableRepresentation` (card Notes) | On `transferable` |
| ux-data-io p.983 | `UIPasteBoard` | Capital B; not in the card Notes | Printed form kept on `share-sheet`, `data-import-and-export` and in the alias |
| ux-data-io pp.984-985 | `ShareSheetView` declares `excludedActivityTypes = nil` with no initializer parameter | It can never exclude anything | On `share-sheet` |
| ux-controllers p.996 | `self?.setNeedsStatusBarAppearanceUpdate()` in an animation closure | No weak capture shown (card Notes) | On `system-chrome-preferences` |
| ux-website p.1005 | The key list prints `details[appid]` | Both JSON samples spell it `appID` (card Notes) | `universal-links` uses `appID` and names the printed form |
| tech-app-clips p.1025 | `scene(_:willContinueUserActivityWithType:)` as the UIKit scene callback for an App Clip launch | ux-handoff p.919 prints it as the optional notice before an activity arrives, and handles the activity in `scene(_:continue:)` | Open. `scene-entry-points` and `app-clips` follow p.1025 as printed |
| tech-app-clips p.1030 | `#if !APPCLIP … #end` | Swift closes with `#endif` (card Notes) | Kept as printed on `app-clip-testing-and-size` |
| tech-airprint p.1037, p.1041 | `.photo` output for the text list, `.general` in SwiftUI | Same list, different output type (card Notes) | On `uiprintinteractioncontroller` |
| tech-airdrop pp.1051-1052 | The item source returns `bookChapter`; the scene delegate decodes `BookChapterContainer` | Payload and decoded type differ (card Notes) | On `airdrop`, `uiactivityitemsource` |
| tech-cloudkit p.1062 | `person.id` after `struct Game` | `person` is never declared | On `cloudkit-data-model` |
| tech-cloudkit p.1064 | `modifyRecordZones(saving: [someRecord], deleting: [])` | The name says zones; the prose says records | Kept as printed on `cloudkit-data-model` |
| tech-cloudkit p.1064 | Subscriptions "inherit from `CKDatabaseOperation`" | Subscriptions are not operations | On `cloudkit-subscriptions` |
| tech-cloudkit p.1069 | `CKShare(recordZoneID: shoppingListZone)` with a `CKRecordZone` | The prose creates the share from the zone's identifier | Kept as printed on `cloudkit-sharing` |
| tech-cloudkit p.1069 | `let (saves, _) = try? await database.modifyRecords(…)` | `try?` makes the result optional before the tuple is split | Doubt on `cloudkit-sharing`, not compiled |
| tech-cloudkit p.1074 | `func add(…) throws` with `try await` inside | `confirmShare` on the same page is `async throws` | On `cloudkit-sharing`, not compiled |
| tech-cloudkit p.1075 | `\(userID.recordName)` after `let userRecord = …` | `userID` is never declared (card Notes) | Snippet uses `userRecord`; printed form named |
| tech-cksyncengine p.1080, p.1093 | The token is `ChangeToken?` (p.1080), then `CKSyncEngine.State.Serialization` (p.1093) | Inconsistent | On `cksyncengine` |
| tech-cksyncengine p.1087 | The example's parts are `LocalStore` and `SyncEngine` | The code declares `ParkLocalStore` (p.1090) and `ParkSyncEngine` (p.1093); the card Notes do not list it | `cksyncengine-sync-layer` names the declared types |
| tech-cksyncengine pp.1087-1088 | Key `name` against `textName` | Inconsistent | On `cksyncengine-sync-layer` |
| tech-cksyncengine p.1096 | `print("Account change: \(change.changeType))` | Missing closing quote | Kept as printed on `cksyncengine-sync-layer` |
| tech-cksyncengine p.1099 | `engine.fetchChanges()` and `engine.sendChanges()` without `try` or `await` | Only a compiler can settle it | Doubt on `cksyncengine-rules` |
| tech-cksyncengine pp.1100-1101 | The model "is always holding the source of truth" (p.1100); "the server is now the source of truth" (p.1101) | Contradicts itself, and p.1078 | Both on `cksyncengine-rules` |
| tech-dark-mode p.1109 | `Text("Hey there!)` | Unterminated string literal (card Notes) | Kept as printed on `semantic-colors` |
| tech-dark-mode p.1110 | `VStack { content }.backgroundStyle(.thinMaterial)` to put a material behind a sheet | `backgroundStyle(_:)` probably only sets the style other views use, so the stack may draw no material | Open. Kept as a doubt on `materials-and-vibrancy`, not compiled. The doubt comes from memory, not from the book |
| tech-drag-and-drop p.1118 | `NSSting` | Typo for `NSString` | On `uidraginteraction`, `nsitemprovider` |
| tech-drag-and-drop pp.1119-1120 | `private static let textNumber` used unqualified in an instance initializer | Probably needs `Self.` | On `uidraginteraction`, not compiled |
| tech-drag-and-drop pp.1120-1122 | `sessionDidUpdate` and `performDrop` are the minimum; the sample adds `canHandle` and the text counts three | Prose and code disagree (card Notes) | On `uidraginteraction` |
| tech-low-power p.1142 | "Non-critical ocation services" | Typo in prose | Paraphrased on `low-power-mode` |
| tech-low-power p.1147 | An LLDB command in a `swift` fence, as finding the termination cause | Objective-C; reads the disabling count | On `processinfo` |
| tech-live-photos p.1153 | `{ result error in` | Missing comma; p.1156 has it (card Notes) | On `phlivephotoview`, `nsitemprovider` |
| tech-live-photos p.1157 | `canBeginPlaybackWith … -> {` | No return type, yet returns `true` | On `phlivephotoview` |
| tech-live-photos p.1161 | `https://cdn.apple-livephotoskit.com/lpk/ 1/livephotoskit.js` | Stray space in the path | On `live-photos` |
| tech-live-photos p.1163 | Takeaway: Live Photos are a format only on Apple platforms | The bonus tip offers LivePhotosKit JS for the web (p.1161) | On `live-photos` |
| tech-machine-learning p.1165 | Speech covers "saliency features" | Saliency is listed under Vision (p.1169) | On `machine-learning-frameworks` |
| tech-machine-learning p.1173 | `print(error!.localizedDescription)` in a guard on `error == nil, let result` | With no error and no face, `error!` unwraps nil | On `vnimagerequesthandler` |
| tech-machine-learning p.1176 | Natural Language "only has what you'd need to identify a language" | Its overview lists seven capabilities (pp.1171-1172) | On `machine-learning-frameworks` |
| tech-machine-learning p.1178 | Prose constrains `processString()`; code sets `recognizer.languageConstraints` | Prose and code differ | On `nllanguagerecognizer` |
| tech-machine-learning pp.1185-1186 | `applause.confidence` on `classification(forIdentifier:)`; `SNClassifySoundReques (`, `timeRange.star` | The guard on p.1185 treats the result as optional; the typos are in the card Notes | Typos corrected on `snclassifysoundrequest`; the optional flagged |
| tech-maps p.1197 | `.tag(0)` on Apple Park and `firstIndex(of:) ?? 0` for results | The first result shares tag 0 with Apple Park | On `mklocalsearch` |
| tech-maps p.1204 | "While it's now shown if the MapView is 200×100 or smaller" | Probably "not shown" | On `maps` |
| tech-scenes p.1213 | `UISceneConnectionOptions` in prose | The code prints `UIScene.ConnectionOptions` | On `multiple-windows-uikit` |
| tech-scenes p.1220 | `@Environment(\.openDocument) private var newDocument` | Same property name as the line above | On `multiple-windows-swiftui` |
| tech-notifications p.1230 | `UNNMutableNotificationContent` in prose | Typo (card Notes) | Correct name used on the pages |
| tech-notifications p.1235 | `. providesAppNotificationSettings` | A space after the dot | Written without it on `notifications` |
| tech-notifications p.1238 | The "Simulator Target Bundle" pair in a `swift` fence | It is JSON | On `unusernotificationcenter` |
| tech-pencilkit p.1247 | `set(_ visible: Bool for responder: UIResponder)` | Garbled; the call is `setVisible(_:forFirstResponder:)` | On `pkcanvasview` |
| tech-pencilkit p.1248 | `optional func` with a body, `frameObscured(in view: myView)` | Not valid Swift as printed | On `pkcanvasview` |
| tech-pencilkit p.1249 | `PKCanvas` in the delegate tip | The type is `PKCanvasView` | On `pencilkit` |
| tech-pencilkit p.1254 | `viewwillAppear()`, a class without a superclass, an unnamed parameter, `view.window.windowScene` | Typos; would not compile | On `apple-pencil-interactions` |
| tech-pencilkit p.1255 | The screenshot sample's comment puts the PDF origin at the "bottom left, not top right like view" | A UIKit view's origin is probably the top left | Kept as printed and flagged on `apple-pencil-interactions`. Not verified |
| tech-security p.1265 | `TextField("Email", text: $email))` | One closing parenthesis too many (card Notes) | On `text-content-types` |
| tech-security pp.1266-1268 | `KeychainAdditionError.invalidData` declared, never thrown | The guard returns silently | On `keychain` |
| tech-security p.1269 | `canPerformAuth` checks a biometrics-only policy; `performAuth` evaluates `.deviceOwnerAuthentication` | The policies differ | On `lacontext` |
| tech-safari p.1277 | `urlTF.heightAnchor.constraint(equalTo: urlTF.heightAnchor)` | Ties the view to itself | On `sfsafariviewcontroller` |
| tech-safari p.1283 | `safariVC.delegate = context.coordinator` with no coordinator in the listing | Elided as "Rest of implementation" | On `sfsafariviewcontroller` |
| tech-siri-shortcuts p.1294, p.1300 | `SayPhraseIntent.perform()` returns `some ProvidesDialog` | The tips say to include `IntentResult` in combined returns | Both on `appintent` |
| tech-siri-shortcuts p.1297, p.1305 | `appShortcuts` is "a result builder, not an array" | p.1305 returns an array literal | On `appshortcutsprovider` |
| tech-extensions p.1313 | The `SUBQUERY` listing in a `swift` fence | It is predicate text | Noted on `nsextensioncontext` |
| tech-extensions pp.1314-1315 | Prose: an `items` array, then an `item` array | The code reads `attachments` (card Notes) | On `nsextensioncontext` |
| tech-extensions pp.1316-1317 | The action extension demo calls `completeRequest(returningItems: [])` | p.1317 says only a share extension returns an empty array (card Notes) | On `share-and-action-extensions` |
| tech-extensions p.1320 | `hostingController = .currentContext` | Assigns to the constant instead of a property (card Notes) | On `share-and-action-extensions`; not printed |
| tech-spotlight p.1328 | `attributeSet.displayName = title` | No `title` in the sample | Kept as printed on `cssearchableindex` |
| tech-spotlight p.1330 | `activity.keywords = NSSet(array: …) as! Set` | No type argument on `Set` (card Notes) | On `nsuseractivity` |
| tech-spotlight p.1330, p.1333 | `activity.attributeSet`, then `activity.contentAttributeSet` | Two names for one assignment (card Notes) | `spotlight` shows `contentAttributeSet` and names both, not compiled |
| tech-spotlight p.1335 | `indexSearchableItems([docID])` | Earlier samples pass `CSSearchableItem` values | Kept as printed on `cssearchableindex` |
| tech-spotlight pp.1336-1337 | Query continuation in `application(_:willContinueUserActivityWithType:)` | The sample implements `scene(_:continue:)` (card Notes) | Both on `spotlight` |
| tech-quick-actions p.1338 | Quick actions were "Introduced in iOS 12", with 3D Touch | Outside knowledge only: they shipped with 3D Touch, before iOS 12 | Unverified. `quick-actions` leaves the version out; Phase 7 |
| tech-quick-actions p.1341 | The built-in icons come "from `UIApplicationShortcutItemType`" | The sample uses `UIApplicationShortcutItemIconType` (card Notes) | Flagged on `quick-actions` |
| tech-quick-actions p.1347 | `handleQuickAction` returns `false` for the home action | The prose says it returns whether it performed the action | On `uiapplicationshortcutitem` |
| tech-quick-actions p.1350 | "`UIAppDelegateDelegate`" | The sample uses `UIApplicationDelegate` (card Notes) | Named on `scene-entry-points` |
| tech-quick-actions p.1351 | `options` and `connectionOptions:` on separate lines | Not a valid label as printed; p.1348 has `options connectionOptions:` | Kept as printed on `uiapplicationshortcutitem` |
| tech-quick-actions p.1351 | The SwiftUI scene delegate calls `completionHandler(true)` whatever happened | p.1350 asks for `true` or `false`, and the UIKit sample (p.1349) passes the result | On `uiapplicationshortcutitem`; named in `route-user-activities` step 10 |
| tech-visionkit p.1372 | `allResults += foundText + "\n"` with a recognized-text object | Probably does not type-check | On `vndocumentcameraviewcontroller` |
| tech-visionkit p.1376 | Sets `.balanced`, `.fast`, `.accurate` on the "document scanner" | `qualityLevel` belongs to the data scanner (p.1363) | On `visionkit` |
| tech-widgetkit p.1390 | Loop `0 ..< 23` with "twenty-four entries" | 23 entries (card Notes) | Both on `timelineprovider` |
| tech-widgetkit pp.1398-1399 | `[SwiftShims reloadAllWidgets];` in a `swift` fence | Objective-C | Named on `timelineprovider` |
| tech-widgetkit p.1405 | The `TimelineEntryRelevance` sample | The struct's closing brace is missing | Kept as printed on `smart-stack-relevance` |
| tech-url-schemes pp.1407-1411 | The prose calls `UIApplication`'s `openURL` | Every sample calls `UIApplication.shared.open(_:)` (card Notes) | `custom-url-schemes` uses `open(_:)` and names both |
| tech-url-schemes p.1410 | `mailto:[email address?&subject=[subject]&body=[body]` | An unbalanced bracket and a stray `?&` (card Notes) | Kept as printed on `custom-url-schemes`, flagged |
| tech-url-schemes p.1416 | The App-level URL handler is called "from the `openURL` modifier"; no call is printed | tech-airdrop pp.1049-1050 receives URLs with `.onOpenURL`; probably the same modifier, misnamed | Both printed forms on `scene-entry-points` and `url-scheme-handling`. Not compiled |
| journal-environment p.1428 | The Pro flag is `ForcePro`/`true` in prose and `SHOULD_FORCE_PLUS`/`1` in the struct; `SHOLD_CREATE_DEMO_DATA` | A name mismatch and a typo | Named on `environment-variables` |
| journal-plist-keys pp.1431-1435 | `UIViewControllerBasedStatusBarAppearance` twice; `[propety list key]-[Apple platform]~[Apple Device]` with an example that has no platform | Duplicate, typo, and syntax against example | Open. On `info-plist-keys` |
| journal-vmmap pp.1441-1444 | `-summary` and `--summary`; `-submap` and `-submaps` | Two spellings each | Both named on `vmmap` |
| journal-plutil p.1448 | `plutil -convert xm1 info.plist` | The digit one for the letter l; the prose says XML | Printed form kept on `plutil` |
| ux-data-io p.983 | `UIPasteButton` is the "more nascent" alternative to querying the pasteboard | Apple documents no UIKit `UIPasteButton`: the control is `UIPasteControl` (iOS 16), SwiftUI's is `PasteButton` | Phase 7: `outdated`, Apple's names in `## Since the book` on `data-import-and-export` and `share-sheet` |
| design-color p.533 | Dark Mode is switched from Notification Center | Apple documents the switch in Control Center | Phase 7: `outdated` on `dark-mode` |
| tech-dark-mode p.1113 | An app cannot set the elevation level, only read it | Since iOS 17 `traitOverrides` (`UIMutableTraits.userInterfaceLevel`) sets it, before the book | Phase 7: `outdated` on `dark-mode` |
| ux-search p.716 | Search tokens are a UIKit feature | SwiftUI has had `searchable(text:tokens:placement:prompt:token:)` since iOS 16 | Phase 7: `outdated` on `search-refinements` |
| ux-search p.718 | No system support exists for empty search results | `ContentUnavailableView.search(text:)` and `UIContentUnavailableConfiguration.search()` exist since iOS 17 | Phase 7: `outdated` on `empty-states` |
| tech-cloudkit p.1073 | An operation's default quality of service is utility, and it can last up to seven days | Apple documents `.default` as the default; seven days is the resource timeout | Phase 7: both on `cloudkit` (`**Apple docs:**`) |
| tech-scenes (SwiftUI windows) | SwiftUI `Window` is recommended for iPad apps | Apple documents `Window` for macOS and visionOS only; on iPad it is `WindowGroup` with an `id` | Phase 7: both on `multiple-windows-swiftui` (`**Apple docs:**`) |
| tech-print | `UIPrintInfo.printerID` is read-only, and `present(animated:)` does not work on iPad | Apple documents `printerID` as settable, and `present(animated:)` as animating from the window | Phase 7: both on `airprint` and `uiprintinteractioncontroller` |
| tech-pencilkit | The ruler property is `rulerActive` | In Swift it is `isRulerActive` | Phase 7: on `pkcanvasview` |
| tech-spotlight | `NSUserActivity` has an `attributeSet`; `indexSearchableItems` is passed `[docID]` | Apple documents `contentAttributeSet`, and `indexSearchableItems` takes `[CSSearchableItem]` | Phase 7: on `spotlight` and `cssearchableindex` (`**Apple docs:**`) |
| tech-app-intents | The `init()` requirement and the combined `IntentResult` return type | Apple's own examples differ; only a compiler can settle it | Phase 7: both on `appintent`. Not compiled |
| tech-quick-actions | iOS shows the most recent dynamic quick actions | Apple says static actions come first, then dynamic ones in array order, up to a system limit | Phase 7: both on `quick-actions` |
| tech-notifications | Without `willPresent` no notification shows | Apple: `willPresent` runs only while the app is in the foreground | Phase 7: on `unusernotificationcenter` |
| design-gestures | A three-finger swipe in Mail for bulk actions | The HIG reserves three-finger swipes for undo and redo | Phase 7: on `gesture-design` (`**HIG:**`) |

### Split and merge candidates

Pages that end under 40 lines although they hold everything their sources have, or that cannot fit in 150 (AGENTS.md, "Compile a cluster", step 6). One line each: slug, line count, and the proposed split or merge.

- Phase 7 left the 150-line limit as it was for book content: `## Since the book` and `currency_checked` don't count toward it (AGENTS.md, "Writing a page"), so no page was split for currency bullets. The pages at the limit stay candidates if they gain book content.
- `uidraginteraction` (150): split into a drag side and a drop side; it is at the limit with its currency bullets outside the count.
- `cloudkit-sharing` (150): if it grows, move the custom sharing interface (tech-cloudkit pp.1073-1074) to its own api page.
- `qlpreviewcontroller` (149): at the limit with every sample its sources hold; no split proposed yet.
- `cksyncengine` (149): 6.3 moved the p.1085 apply loop here from `cksyncengine-sync-layer` (140). If either page needs another rule, split the event handling into its own page.
- `system-chrome-preferences` (149): near the limit; no proposal.
- `sfsafariviewcontroller` (147): already prints some samples as prose plus a raw link; split into a configuration page and a delegate page.
- `maps` (146), `phlivephotoview` (147), `context-menu-previews` (146): near the limit; no proposal.
- `empty-states` (146): if it grows, move the UIKit configuration samples to an api page such as `uicontentunavailableconfiguration`.
- `dynamic-type-layout` (146), `axcustomcontent` (144), `unusernotificationcenter` (143), `drag-and-drop-swiftui` (142), `timelineprovider` (142), `sf-symbols-rendering-modes` (140), `cssearchableindex` (140): near the limit; no proposal. Line counts as of 6.3.
- 6.1 note: the back-links added up to six Related lines per page. On `uidraginteraction` and `cloudkit-sharing`, at 150, the back-link shares a line with an existing entry; the next addition to either needs the split above.
- `user-experience` (136): the hub lists 86 pages. Past about ten more, drop the descriptors or list cross-domain pages only on their own hubs, which needs a change to the hub rule in lint.
- `undomanager` (133): if the notification detail grows, fold the notification rows into one row with a list.
- `technologies` (130): the hub lists 94 pages with shortened summaries; same pressure as `user-experience`.
- `bar-material-appearance` (53): could merge into `navigation-bars`; kept as a page for its high currency risk.
- `app-themes` (48) → `dark-mode`, `tint-and-accent-color` (44) → `color-hierarchy`: only if fewer pages are wanted; the aliases move with them.
- `pull-down-buttons` (48) → `context-menus` (together about 120 lines): kept, so that "more button" and "pull-down menu" have a landing page.
- 6.1 merged no pages. Where two pages stated the same rule, the page that owns the alias or prints the code kept it and the other got a cited line and a link (26 pages).

### Left open by the Phase 3 manifest

The human approved the manifest and templates on 2026-11-30 without changes (see `log.md`). These points go to later phases.

- **Granularity, for the pilot (5.1).** 295 pages for 1,457 book pages, about five book pages per wiki page. Candidates to split if the pilot shows 150 lines are not enough: `playfulness` (16 rules), `micro-animations` (14), `textual-context`, `gesture-design`, `feedback-and-reinforcement`. Candidates to merge if they turn out thin: `band-selection`, `custom-tab-bar-accessibility`, `axnamefromcolor`, `viewthatfits`, `app-themes`, `tint-and-accent-color`, `row-selection-on-pop`. **Pilot result:** the 14 pilot pages run 57 to 125 lines, and none needed a split or a merge. The writer of each candidate's cluster decides under the rule in AGENTS.md ("Compile a cluster", step 6) and lists the page under "Split and merge candidates" if it qualifies. **5.2 result:** no split candidate needed a split (`playfulness` 85, `micro-animations` 69, `textual-context` 134, `gesture-design` 75, `feedback-and-reinforcement` 82), and every merge candidate stayed a page of 42 to 74 lines. The pressure is now at the top: 20 pages run 137 lines or more (see above).
- **Page ranges are from the digests.** Nobody compared them with the raw chapters. Writers may widen a range inside their chapters. Lint (Phase 4) now warns about a `sources` range that no citation touches; narrow the manifest entry when it does.
- **Alias lookup, for Phase 8.** 1,718 aliases live in page frontmatter and are found with `rg -i '^aliases:.*<term>' wiki/`. Phase 4 did not add a lookup table to `build`: nothing reads one before the skill exists. `build_skill.py` can write one (alias → page) into the bundle, so that a search costs one read; decide there. **8.1 result:** no table. `skill/SKILL.md` searches the frontmatter directly (`rg -i '^(title|aliases):.*<word>' references/wiki/`), which costs one call and prints each hit's alias list, so the agent can pick the owner from the output. A two-word phrase can miss (`voiceover rotor` matches no alias), so SKILL.md tells the agent to search one word. Revisit if Phase 9 shows searches that miss.
- **Playbooks and checklists.** The 18 and 14 planned ones are the agent's choice of tasks and reviews, not the book's. Later ones arrive through the query operation.

## Where the book's images contradict its text

Found while describing the images in 1.4 and writing the pages in 5.1 and 5.2. Descriptions follow the image; wiki pages should follow the book's text, where code counts as text, and mention the clash only when it changes the advice.

| Page | Text says | Image shows |
|---|---|---|
| a11y-basics pp.26-27 | The code on p.27 builds the quarter label as "Third quarter, " plus the time label's text (`quarterActualLbl`, which the figure shows as "3rd - 4:25") plus " minutes left." | The figure on p.26 has VoiceOver say "3rd quarter, 4:25 minutes left." |
| 54 | Navigating top to bottom takes 16 swipes | 12 squares in 3 rows of 4 |
| a11y-actions pp.76-77 | Custom actions show up in the rotor, Voice Control, VoiceOver and Switch Control (p.76) | The diagram (p.77) shows VoiceOver, Switch Control and Rotor Control, no Voice Control |
| a11y-switch-control pp.92-93 | VoiceOver would choose "button 2" first | The figure says Switch Control visits 2-1-0 in the red view |
| 141 | The text view has six lines | The labels run 2–8, seven numbers |
| 226 | The stack turns horizontal at accessibility sizes | The preview and code show a vertical stack |
| 311 | The arrow runs left to right through time | Status bar times read 10:52 on the left, 10:51 on the right |
| a11y-inspector p.367; design-color p.537 | The gold standard is 7:1 (design-color p.537); the Inspector chapter speaks of the "recommended" threshold (p.375) | The audit's fix suggestion aims for "a contrast ratio above 3.0" (p.367). On `color-contrast` |
| a11y-shortcuts pp.379-382 | The shortcut menu changes Dynamic Type quickly (pp.380-381); Guided Access is listed (p.382) | The menu (p.380) lists Background Sounds, VoiceOver, Switch Control and Voice Control, with neither; text size is a separate Control Center button. Raised by three writers |
| design-voice p.442 | Only the font changes | The button corners differ too (card Notes) |
| design-bars p.475 | Aim for fewer than five tab bar items | The Apple News tab bar has five |
| design-color p.535 | The Fantastical screen is "not" a theme | Each mode offers three looks, one of them a branded "Fantastical" look |
| 569 | Three fingers | Title, caption and circles say two |
| design-home p.593 | A sheet "like in the Maps photos above" | The image above is a photo context menu; the Maps sheet is the p.587 figure |
| design-home p.595 | Apple Health's "details of sleep patterns" | Activity, Caffeine, Cardio Fitness and Dietary Energy, no sleep data |
| ux-search pp.709-710 | The App Store is the example of a search tab | The tab bar shows Today, News+, Audio, Following and Search (card Notes) |
| ux-localization p.781 | `-AppleLocale (en-AU)` as the launch argument | `-AppleLanguages (es)` under Arguments Passed On Launch |
| ux-localization p.783 | Set "Application Region" | The setting is labelled "App Region" |
| 824 | "Undo Add Pizza" | "Undo Add Fries" |
| ux-undo p.828 | Search SF Symbols for "Undo" and "Redo" | Only the six `arrow.uturn.backward` results for "undo" (card Notes) |
| 859, 865 | A sequence meant to show the best experience; the selected segment matches the numbers | Bad is selected in phones 2 and 3; the selected segment and numbers do not match |
| 895 | `-UIFocusLookDebuggerEnabled` | `-UIFocusLoopDebuggerEnabled` (the page also has a leftover "NEXT: make images, do the rest.") |
| 914 | A Messages example | A Safari handoff prompt |
| tech-url-schemes pp.1408-1410 | `com.bestinclassiosapp.codesamples` as the identifier | The URL Types screenshot registers `com.bestinclass.demoapp`; `custom-url-schemes` names both |
| 1241 | Force, Orientation | The picture labels them Pressure, Azimuth |

Printed typos inside images stay as printed: "assisstive" (p. 20), "Frame Buffeers" (p. 654), "Cupterino" (p. 713), "anove" (p. 837), "Gauthier" against "Gauithier" in the text (p. 447).

## Cross-page changes for 6.1

Changes that 5.2 writers proposed for pages outside their assignment. 6.1 made all 31 except the ones below, which it settled without a change (see `log.md`, `integrate | Phase 6.1`).

- `make-a-list-cell-accessible`, `adapt-to-accessibility-settings`: the links to `voiceover-reading-order` and `accessibility-inspector-settings` stay as uncited navigation, which AGENTS.md allows. No range added.
- `design-review-checklist`: no design-voice range. The one-voice items live on `copy-review-checklist` (design-voice p.448), which the checklist links. The contrast item (design-color p.537) was added.
- `app-themes`: no tech-dark-mode p.1103; `dark-mode` cites it, and `app-themes` links there.
- `ipad` (manifest): `links` keeps `spring-loading`; the hub lists it either way.
- `xcode-schemes`: no ux-localization range; the page links `testing-localization`, which owns the region scheme.
- `cloudkit-subscriptions`: `frameworks` stays `[uikit]`; its handler is a `UIApplicationDelegate` method, unlike the StoreKit code on `subscription-management`.
- `band-selection`: no link to `polish-for-ipad`, which has no band-selection step.

## Rule friction from 5.2

What the 5.2 writers found hard to apply, by theme, with the number of writers who raised it. Points that AGENTS.md now settles are left out: the `**Mockup:**` item kind, framework-neutral code without `###` headings, the cross-chapter exception for contradictions about an owned alias, syntax slips kept or cut, commands, plists and JSON under the Code rules, navigation lines as paragraphs, searching the whole book before a `**Not in the book:**` bullet, a run-together line split as layout, the book's strength of claim, worked-example decisions, product names in prose, rules on images alone, one home for a rule from a shared page, and lint on How to test and Examples.

6.1 triaged each item: settled, accepted as written, or open with an owner. Template items wait for one revision after 6.2, a `design` operation that brings every page of the type in line.

### Manifest and sources

- **Required links with no shared sources.** A manifest link to a page that shares no chapter with the page's `sources` can only be uncited navigation; the manifest should add the range or drop the link. (2) **Settled in 6.1:** keep them as uncited navigation, which AGENTS.md allows; the two cases are under Cross-page changes.
- **Planned ranges too narrow.** Most api pages, playbooks and checklists widened their ranges for an adjacent recap, tip or the other framework's API. Proposal: derive a playbook's `sources` from the pages in its `links`, and plan topic ranges to cover the walkthroughs their tables need. (4) **Open, for whoever plans new pages** (query step 7, a new edition): apply the proposal to new manifest entries.
- **No way to add a chapter.** A writer may widen inside a cited chapter but not add one, so a claim that belongs on the page moves to a sibling page or is dropped (`color-contrast`, `cloudkit`, `xcode-schemes`, `book-scope`, two design checklists). (5) **Settled in 6.1:** the writer lists the claim; integration or 6.3 adds the chapter in the manifest first. 6.1 did so for nine pages.
- **Gaps and fix pages outside a playbook's sources.** A step must name the linked page's gap, but the gap may cite pages outside the playbook's `sources`, and a checklist's fix page may share no pages with it. (2) **Settled in 6.3:** the step names the gap and links the page whose `**Not in the book:**` bullet holds the citation, even outside the playbook's `sources` (AGENTS.md, "What the book leaves out").
- **Summaries that promise what another page owns.** A planned summary can promise a rule whose home is another page (`tab-bars`) or pointers its sources cannot support (`info-plist-keys`). (2) **Settled in 6.3:** the checkers flagged 29 such summaries, and each was rewritten in the manifest and on the page together.
- **`frameworks` for framework-neutral pages.** No value fits StoreKit or CloudKit pages used from both frameworks, or a design page that recommends SwiftUI but shows no code (`high-or-low-fidelity`). (3) **Settled in 6.1, no rule change:** `[]` where the code belongs to neither UI framework (StoreKit, CloudKit calls); a framework only where the page shows or recommends its API (`cloudkit-subscriptions` has an app delegate method). **6.3:** `high-or-low-fidelity` keeps `[]`; it names SwiftUI as a design tool and shows no code, which the `frameworks` row of AGENTS.md covers.

### Contradictions and gaps

- **Contradictions with no home.** Playbooks have no Pitfalls, so a contradiction met on the route lengthens the step. One contradiction can need three pages widened. A design contradiction across two chapters, about no alias, fits no page. Proposal: the step links the page whose Gotcha carries it. (3) **Settled in 6.1:** every cross-chapter contradiction has one owning page, linked from the other pages and listed in `overview.md`; a playbook step links that page. The segmented-control case is on `navigation-bars`.
- **A gap that no page carries.** AGENTS.md covers a gap with no planned page, not one that no page has a bullet for (cold-launch URLs). (1) **Settled in 6.1:** `scene-entry-points` carries the cold-launch gap.
- **Prose that adopts a figure.** Do a figure's steps count as text when the prose presents the figure as the procedure (tech-cloudkit pp.1066-1067)? (1) **Settled in 6.3:** yes; AGENTS.md ("Writing a page") counts the steps of a figure the text adopts as its procedure as text, and the page says they come from the diagram.

### Code and corrections

- **Typos in string literals.** The name rule reads as written for identifiers. "Pizza Receipe", "Healty Food" and "Make as Favorite" are strings, and correcting them changes what the UI shows; one writer corrected, one kept. (2) **Settled in 6.1, no rule change:** the Code rule decides. A typo the card's Notes list is corrected, in a string too (`axcustomcontent`, "Pizza Recipe"); an unlisted slip stays and is flagged (`context-menus`, "Make as Favorite").
- **Notes entries and the correction rule.** It is unclear what to do when a Notes entry does not say whether it marks a typo (`⌘+R`), or when the fix for a Notes slip needs an API the pages do not print (`DispatchQueue.global.main.async`). A corrected type name (`ODRAssetFetch`) also sits uneasily with "keep the sample's names". (3) **Settled in 6.3:** AGENTS.md ("Writing a page") corrects a Notes slip where the book prints the intended form (`ORDAssetFetch` → `ODRAssetFetch`); an entry that records a form as printed (`⌘+R`), or whose fix needs an API the book does not print (`DispatchQueue.global.main.async`), keeps the printed form and is flagged.
- **Shared and near-identical samples.** When parallel writers both print a sample, both get the duplicate warning; if both cut, the sample leaves the wiki. Near-copies pass only because one identifier differs. Proposal: the manifest names each shared sample's owner. (2) **Settled for the current pages:** 6.1 left one owner per sample (lint reports no shared code). The proposal stays open for new pages.
- **Snippet ownership edge cases.** A two-line smallest sample serves both the topic and the api page. A pattern page whose samples all belong elsewhere has no code (`uiviewcontrollerrepresentable`). A lookup-table page owns an alias whose snippet stays on the linked page (`scene-entry-points`). (3) **Accepted as written** on the pages named; revisit only if 6.2 flags one.
- **A sample that crashes on purpose.** No template place for a "don't do this" snippet; `screen-change-notifications` put it under Pitfalls. (1) **Accepted:** Pitfalls is the place.
- **Shorthand against a second spelling.** Prose shorthand (`.searchable(text)`) against the printed call was treated as two spellings. (1) **Settled in 6.3:** shorthand for a call the same pages print in full is not a second spelling; the page uses the printed call (AGENTS.md, "Code").
- **Code that hosts one framework in the other.** A UIKit controller that hosts a SwiftUI view fits neither heading (`share-and-action-extensions`). (1) **Accepted:** the heading of the hosting framework.
- **One block for both frameworks.** A book block that prints both frameworks splits under two headings, each needing its own citation sentence. (1) **Accepted as written.**
- **The 20-line warning counts the Adapted line.** Short two-declaration samples lose blank lines to fit. (1) **Open, tooling:** a one-line lint change with its test. 6.3 restored printed lines in three snippets that now sit at exactly 20 (`vnimagerequesthandler`, `imageanalysisinteraction`, the `vndocumentcameraviewcontroller` delegate).

### Templates

- **Examples dropped on pages with code.** UX pages with one small snippet, or only HTML, lose their app examples, and an accessibility page without code has screenshots that fit Examples. Proposal: allow Examples wherever the book points to apps or figures. (4) **Open, template revision after 6.2.**
- **Examples for the book's own figures.** On design pages Examples hold a hypothetical app, sketches and marketing collages; one figure can appear on two pages. (2) **Open, template revision after 6.2.**
- **How to test on design pages.** The template assumes a tool; design chapters' checks are questions or rules, so the section empties out. (2) **Open, template revision after 6.2.**
- **How to test that only points elsewhere.** When the book states a result without a procedure, or the check sits on another page, a navigation line would help, but the template says to delete the section. (4) **Open, template revision after 6.2.**
- **No How to test on api pages.** Testing steps for an api page's feature go on the topic, which may need a wider range; state it as a convention. (1) **Open, template revision after 6.2:** state the convention.
- **The "why" and the order on design topics.** Rules are imperatives, so the book's reasoning and a workflow's order get lost. (1) **Open, template revision after 6.2.**
- **Symbols table columns.** Catalog pages need a Group column, lookup pages five columns, key tables a Value column, and one row has no symbol the book names. Lint accepted all of them. (4) **Accepted:** lint allows extra columns; document them in the revision.
- **The Option | Use when | Cost table.** The row-citation check does not cover it, and on survey chapters many Cost cells read "not shown". (2) **Open, tooling.**
- **"Not shown" where another page has it.** A "not shown" cell reads as "the book has nothing" when the answer is on an api page outside the topic's sources; writers linked instead. (2) **Open, template revision after 6.2:** allow "not shown here" plus a link.
- **The tool template.** It has no Gotchas, so errata sit among Tips. Long flag lists go in tables, Reading the result is thin for commands without printed output, and some tool pages have Swift code or a framework. (2) **Open, template revision after 6.2.**
- **Setup on a key list.** The api template's Setup (plist keys) is circular on `info-plist-keys`. (1) **Accepted:** drop Setup there.
- **The checklist's How to use.** The fixed text needs other nouns (the CloudKit dashboard, a hardware keyboard, a launch argument, a mockup) and sometimes one extra sentence. (4) **Open, template revision after 6.2.**
- **"Consider" advice in checklists.** Advice the book phrases as "consider" becomes "has been considered", which a reviewer cannot verify from code or the running app. Proposal: a third item marker, "Optional:" or `**Ask:**`. (2) **Settled in 6.3:** the `**Consider:**` marker (AGENTS.md, "Checklists"; `meta/templates/checklist.md`); a reviewer reports a miss as a suggestion, and How to use says so.
- **Playbook route markers.** The template shows only "(UIKit)". Routes chosen by approach use "(CKSyncEngine)", "(by hand)" and "(custom scheme)"; let the marker name any route from Before you start. (1) **Settled in 6.1, no rule change:** the bold marker names the route from Before you start, whatever it is.
- **Hub size.** One line per topic with summaries does not fit 86 to 94 pages in 150 lines; cross-domain pages could be listed only on their own hubs. The iPad hub's sources, two design chapters, cannot frame its other books. (3) **Settled in 6.1:** the hubs fit (136 and 130 lines, the largest). Revisit when a hub passes 145; see Split and merge candidates.
- **The api page's Related order.** The topic comes first, though a sibling api page is often the closer neighbour. Minor. (1) **Accepted:** minor.

### Lint and checks

- **Copy check on lists of names.** Lists of proper nouns (17 frameworks, 29 icon names, the SiriKit domains) trip the 25-word error. Exempt or quote them. (2) **Open, tooling.**
- **The item-link check is looser than AGENTS.md.** It passes when any cited page overlaps the linked page's sources, so it misses a step that should link two pages and links one. (1) **Open, tooling.**
- **Before you start and Done when.** Lint does not check their citations. (1) **Open, tooling.**
- **Alias near-duplicates.** The alias check does not match "Rule of 3" against "rule of three". (1) **Open, tooling.**
- **Aliases that promise more than the page holds.** `learning-design` owns "HIG" with one line on it. (1) **Settled in 6.1:** `learning-design` now lists the pages that pass on what the HIG says.
- **Orphan warnings while writing in stages.** New topics whose inbound links come from a later stage are flagged as orphans. (1) **Accepted:** lint reports no orphans now.
- **Edition and iOS version.** The query procedure says "as of May 2025 (iOS 18)", but the book prints neither; `book-scope` states the edition without a citation. (1) **Open, 6.3:** `overview.md` names only the edition label from the download page; AGENTS.md's "(iOS 18)" has no page behind it. **Settled in 6.3:** the query step now names iOS 18.2 on a11y-settings p.348 as the newest release the book names.

### Briefs

- **Briefs that expected code.** Two briefs asked for code on pages whose chapters print none (the Bars and Copy chapters). (2) **Accepted:** no briefs are planned; the query step writes its own.

## Rule friction from 6.3

What the 6.3 adjudicators found hard to apply. Points that AGENTS.md now settles: a raw page anchor where no wiki page cites the chapter that fills a gap ("What the book leaves out"), a Related entry as a description that needs no citation but never states the target's rule more firmly ("Writing a page"), and the hedge kept in a Done when bullet.

- **What counts as a hedge.** Checklist items that say "can" or "great for" offer an option; adjudicators marked them `**Consider:**`. Text the book calls "doubly true" stayed a check, and an item that was half hedged was split. (2) **Open, template revision:** give examples in the checklist template.
- **Figures in checklist items and Done when.** The figure rule names Rules only. `add-a-widget` and `widget-checklist` keep the "add a widget" steps from Buffer's screenshot (tech-widgetkit p.1402) in a Done when bullet and a `**Run:**` item, credited to the guide. (1) **Open, template revision:** say whether items and Done when count as Rules.
- **Framework names in prose.** `playfulness` writes "UIKit Dynamics" for the printed `UIKitDynamics` under the product-name clause (`playfulness-2` rejected); the line between a technology name and an API name is blurry for frameworks. (1) **Open.**
- **Prose plurals of a type.** p.1243 prints `PKTools` as the plural of `PKTool` (p.1246); `pencilkit-1` was rejected as not a second spelling. (1) **Open:** AGENTS.md could say so beside the shorthand rule.
- **Writer comments inside code.** `uifontmetrics` had comments the writer added; the adjudicator put back the book's comments and `// …` markers. AGENTS.md lets a writer drop the book's comments but does not forbid adding new ones. (1) **Open.**
- **API names in gap bullets.** Gap bullets that name an API from another chapter (`UIAppFonts`, `#Preview`) without a citation were read as navigation lines. (1) **Accepted.**
- **Uncited lines nobody flagged.** The Inspector line in the Usage section of `dynamic-type-testing` stated what the Inspector does with no citation; 6.3 turned it into a navigation line. A semantic lint pass (Lint step 2) should look for more. (1) **Open.**

## Faithfulness findings (6.2 and 6.3)

`meta/verify/report.md` (generated from `meta/verify/reports/` and `meta/verify/decisions/`) lists the 512 findings on 295 pages (0 high, 29 medium, 483 low) and the 13 digest claims that did not hold. Phase 6.3 decided every one with the rubric `meta/templates/adjudication.md`: 518 fixed, 7 rejected, none open. All 29 medium findings were fixed.

- **Rejected (7).** `accessibility-audit-checklist-3` (the caption under the p.190 figure is printed text), `app-website-1` (the p.1007 comment's "Just in case" is an aside, not a condition), `playfulness-2` and `pencilkit-1` (see Rule friction from 6.3), and the digest claims `design-bars#1`, `design-bars#3` and `ux-search#1`. The reasons are in `meta/verify/decisions/`.
- **Digest claims.** The other 10 are fixed in `meta/digests/*.json`. Four of the seven wrong-page verdicts came from a `digest-prep` bug that printed a `[first, last]` range as two pages; the tool now expands the range, with a test.
- **New questions** went to Open questions and Suspected book errors above; each names its page.
- **Template revision.** The items marked "Open, template revision" under both Rule friction sections come due now that 6.3 has changed the pages: one `design` operation that brings every page of a type in line.

## Coverage check (6.4)

`meta/verify/coverage.md` (generated from `meta/verify/coverage/`) judges all 910 units: covered 889, partial 5, missing 2, no-rule 14. Every takeaway and every Tips section of the book reaches a page, except for 7 pieces of `detail` guidance, and all 7 are now on a page (a11y-basics p.21, a11y-dynamic-type p.210, ux-sf-symbols p.968, tech-low-power p.1147, tech-machine-learning p.1183, ux-keyboards pp.887-888, ux-context-menus pp.846-847). No `rule`-level gap was found. 5 gaps came from the 22 batch checkers (Sonnet) and the 6 supplements for the units the TOC lacks; 2 came from a blind audit by three Opus agents of 24 long `covered` units (about 200 pieces of guidance), which the first checkers had marked `covered`.

- **Details left out on purpose.** Each is `detail` that no rule depends on, or its page is full (a page holds at most 150 lines). The `no-rule` units are listed in the report with their reasons.
  - `sf-symbols`: symbols adapt to the light or dark interface style (design-color p.538; the page's sources do not include design-color).
  - `ipad-design` or the `design` hub: "design for each device on its own" is stated only in the intro of `polish-for-ipad` (design-devices, takeaway 1).
  - `uikeycommand`: `UICommand` is named on no page (ux-keyboards, Tips on menus).
  - `qlpreviewcontroller` (149 lines): the context-menu sample for `QLPreviewSceneActivationConfiguration` is linked, not shown (ux-quick-look p.685); the book says `URL` and `NSURL` bridge both ways, the page says one way (ux-quick-look).
  - `search`: no Rule says to add search; the page's intro carries it (ux-search takeaway 1).
  - `live-photos`: the advantages of `PHPickerViewController` over `UIImagePickerController` (more selectable assets, steadier with large assets, more input validation), and that `UIImagePickerController` is not officially deprecated (tech-live-photos, How it Works).
  - `maps` (146 lines): names about 10 of the book's 39 point-of-interest categories and gives the total (tech-maps).
  - `uttype`: the book says to be sure to implement a custom type for AirDrop; the page says you can create one (tech-airdrop takeaway 3). AirPrint custom rendering: a regular graphics renderer also works outside PDF, and `UIPrintPageRenderer` runs with or without formatters.
  - `share-and-action-extensions`: in Objective-C the bare principal class name is enough; `cssearchableindex`: a custom content type's thumbnail can be reused for Spotlight.
  - `privacy-principles`: "advocate for less tracking in your organization" (tech-security). `pencilkit`: the screenshot gesture is a Pencil swipe from the bottom-left corner, and a left-handed toggle suits more than drawing apps.
  - `accessibility-inspector`: any ritual works for a testing habit, such as a pomodoro timer (a11y-inspector); `accessibility`: SwiftUI's declarative state tracking posts accessibility notifications for you (a11y-swiftui p.323).
  - `accessibility`: the hub names none of the four protocols that a11y-behaviors takeaways 3 to 5 point at; their own pages carry them. `UIAccessibilityContainer` appears only in the a11y-basics takeaway and on no page.
  - `xcode-schemes`: what Product > Analyze does (journal-schemes p.1452).
  - `undo-and-redo`: the SF Symbol name `arrow.uturn.backward` stays in a `**Not in the book:**` bullet because only a figure prints it (ux-undo).
  - Book slip: ux-keyboards ends with a stray author note ("NEXT: make images, do the rest."). It is on no page.
- **For the next faithfulness pass.** `keychain` line 22 pairs the keychain with `LAContext` and cites pp.1266-1268, but only p.1268 touches Local Authentication; the "stores versus asks" pairing may be the writer's framing. `playfulness` carries the softer "don't be patronizing" wording, while takeaway 5 of design-playfulness says never to use playful copy in error messages. `environment-variables` line 89 says the book prints these names and lists 8 of the 19 dyld variables, while `measuring-launch-time` prints all 19.
- **Tool changes made on the way.** `coverage.py` first built its Tips units from the TOC's level-2 entries, and `raw/toc.yaml` lacks 30 `###` headings of Tips sections (27 after the TL;DR ones). The tool now makes a unit of every such heading, numbered after the listed ones so earlier reports stay valid, and adds them to no batch's size. Six batches got a supplement check for them: all 27 covered, none a gap. Whether `raw/toc.yaml` should list these headings is a `restructure` question and stays open (the extraction and every card use the TOC as it is).
- **Rubric friction.** The checkers' notes led to six changes in `meta/templates/coverage.md`: the minimum quote length (4 words, no maximum enforced), quotes that join two table cells, list items under a cited lead-in that inherit no citation, takeaways that the script checks against the chapter only, takeaways that point at another chapter's page, and hint names that are file names or screenshot text. **Open:** the cap of three evidence quotes is tight for units with five or more pieces; the script could allow more for a `covered` unit.

## Unverified currency checks

<!-- Version-sensitive claims that couldn't be checked against current Apple documentation. -->

Phase 2 collected 400 version-sensitive claims (56 high, 212 medium, 132 low) in the `version_sensitive` field of `meta/digests/*.json`. Phase 7 reads them from there; they are not copied into this file.

<!-- generated:currency-unverified -->
- `a11y-navigation:V3` on [screen-change-notifications](wiki/screen-change-notifications.md): Passing a SwiftUI element to the .screenChanged notification crashes with a SwiftValue serialization warning. screenChanged and AccessibilityNotification.ScreenChanged take an untyped optional element; Apple's documentation says nothing about passing a SwiftUI view or the SwiftValue warning.
- `a11y-rotor:V3` on [accessibilityelement-children](wiki/accessibilityelement-children.md): List and LazyVStack carry the container trait; other SwiftUI views need accessibilityElement(children: .combine). Apple's documentation does not say which SwiftUI views carry the container trait on their own; its accessibilityRotor example applies .contain to a ScrollView around a LazyVStack (added as a Book gap bullet).
- `a11y-swiftui:V2` on [voiceover-reading-order](wiki/voiceover-reading-order.md): Xcode Previews inspector offers an Accessibility Inspector tab with live element data. Apple's canvas article (Interacting with previews in the canvas) mentions no accessibility inspector in previews; the standalone Accessibility Inspector navigates elements in accessibility order, but nothing confirms the preview tab the book describes.
- `a11y-rotor:V2` on [voiceover-rotor](wiki/voiceover-rotor.md): No Images rotor is provided by default; a custom rotor with the .image system type adds one. SystemRotorType.image and init(systemType:itemSearch:) still exist, not deprecated, but Apple's documentation does not list which rotors VoiceOver offers by default.
- `a11y-rotor:V2` on [uiaccessibilitycustomrotor](wiki/uiaccessibilitycustomrotor.md): No Images rotor is provided by default; a custom rotor with the .image system type adds one. init(systemType:itemSearch:) and SystemRotorType.image are current (iOS 11, not deprecated); Apple does not document the default rotor set, so whether Images is absent by default is not settled.
- `a11y-rotor:V1` on [accessibilityrotor](wiki/accessibilityrotor.md): The entryLabel key path of accessibilityRotor only has an effect on macOS. Apple's pages for accessibilityRotor(_:entries:entryLabel:) and AccessibilityRotorEntry call the label user-visible but say nothing about which platforms use it.
- `a11y-rotor:V3` on [accessibilityrotor](wiki/accessibilityrotor.md): List and LazyVStack carry the container trait; other SwiftUI views need accessibilityElement(children: .combine). Apple documents no container trait on List or LazyVStack. Its rotor pages require a ScrollView (or an element directly in one) and use .accessibilityElement(children: .contain), not .combine; written as a Book gap bullet.
- `a11y-custom-content:V3` on [accessibility-custom-content](wiki/accessibility-custom-content.md): The Photos app announces photo metadata through More Content as the reference example. Apple's developer documentation does not describe how Photos presents its metadata to VoiceOver.
- `ux-localization:V5` on [accessibility-speech-attributes](wiki/accessibility-speech-attributes.md): accessibilitySpeechLanguage guarantees that Siri speaks a phrase in the right language. Apple documents accessibilitySpeechLanguage as a BCP 47 code that governs pronunciation for assistive technologies; its pages say nothing about Siri.
- `a11y-images:V1` on [image-scaling-for-accessibility-sizes](wiki/image-scaling-for-accessibility-sizes.md): Asset catalog uses a Preserve Vector Data checkbox and a Single Scale setting for the vector image. Apple's Xcode articles on asset catalogs and image sets do not describe the Preserve Vector Data or Single Scale options; the HIG still recommends PDF or SVG for interface icons.
- `a11y-preferences:V3` on [reduce-motion](wiki/reduce-motion.md): With Reduce Motion on, navigation controllers replace push and pop animations with fades. Apple documents prefersCrossFadeTransitions (Reduce Motion plus Prefer Cross-Fade Transitions) and the HIG advises fades in place of slides, but no Apple page says what UINavigationController's push and pop do with Reduce Motion on.
- `a11y-adaptable:V2` on [reduce-transparency](wiki/reduce-transparency.md): A UIVisualEffectView does not respond to Reduce Transparency out of the box, so a wrapper must remove the blur. UIVisualEffectView's and UIBlurEffect's reference pages say nothing about Reduce Transparency; Adopting Liquid Glass only says standard components adapt automatically and custom elements need testing.
- `a11y-notifications:V3` on [uiaccessibility-notifications](wiki/uiaccessibility-notifications.md): Pause and resume notifications currently apply only to Switch Control; the AssistiveTouch notification needs Guided Access enabled. The Guided Access condition for AssistiveTouch still holds in Apple's reference. Apple no longer says pausing works for Switch Control only: AssistiveTechnologyIdentifier lists notificationVoiceOver next to notificationSwitchControl for pausing and resuming, but no page says whether pausing VoiceOver works.
- `a11y-notifications:V3` on [assistive-technology-status](wiki/assistive-technology-status.md): Pause and resume notifications currently apply only to Switch Control; the AssistiveTouch notification needs Guided Access enabled. AssistiveTouch still needs Guided Access per Apple's reference (written as a Book gap bullet). Whether pause and resume still affect only Switch Control is not stated: the identifier type lists VoiceOver too, without saying that pausing it works.
- `a11y-inspector:V5` on [accessibility-inspector](wiki/accessibility-inspector.md): A Siri Shortcut with Do Not Disturb, Play Coding, Open Xcode and Run Shell Script can launch the routine; requires Monterey or later. The Shortcuts User Guide for Mac still exists (macOS 27), but the pages read do not document the Do Not Disturb, Play, Open App or Run Shell Script actions the book's shortcut uses.
- `a11y-inspector:V2` on [accessibility-inspector](wiki/accessibility-inspector.md): The Xcode inspector panel accessibility inspector is SwiftUI-only; the standalone app has more capabilities. Xcode's canvas documentation describes variants and device settings but not an accessibility pane in the inspector; nothing says whether it is still SwiftUI-only.
- `a11y-swiftui:V2` on [accessibility-inspector](wiki/accessibility-inspector.md): Xcode Previews inspector offers an Accessibility Inspector tab with live element data. Interacting with previews in the canvas documents variant mode (Dynamic Type, Contrast, Control Borders) and device settings, but no Accessibility Inspector tab for previews.
- `a11y-shortcuts:V1` on [accessibility-shortcuts](wiki/accessibility-shortcuts.md): Siri Shortcuts Gallery offers Toggle shortcuts for accessibility features, runnable by Hey Siri. The Shortcuts app still has a Gallery tab and runs shortcuts by name through Siri, but Apple's guide does not say whether the Gallery still offers the accessibility Toggle shortcuts.
- `design-feedback:V2` on [feedback-and-reinforcement](wiki/feedback-and-reinforcement.md): The system Silent Mode banner appears at the top of the screen right after flipping the mute switch, and a similar banner appears when AirPods connect. No developer documentation describes the Silent Mode or AirPods banners; the iPhone User Guide fetched for silent mode does not describe an on-screen banner.
- `design-feedback:V3` on [feedback-and-reinforcement](wiki/feedback-and-reinforcement.md): The system Apple Pencil tool picker is a floating bar with always-visible undo and redo buttons. PKToolPicker is documented as a draggable palette of tools, colors and additional options; its documentation does not mention undo and redo buttons.
- `tech-drag-and-drop:V5` on [spring-loading](wiki/spring-loading.md): Holding a drag over the navigation back button for about a second spring-loads it and pops the view. Apple's documentation does not say that the back button is spring-loaded by default, nor give the activation delay.
- `ux-transitions:V5` on [custom-view-controller-transitions](wiki/custom-view-controller-transitions.md): Photos and App Store Today screens use Apple-built custom transitions; Photos is interactive and cancelable. Apple does not document how Photos or the App Store implement their transitions; the systemwide zoom transition (iOS 18) is noted on the page.
- `tech-dark-mode:V4` on [dark-mode](wiki/dark-mode.md): On a device, Dark Mode toggles via Control Center or by asking Siri. Apple's support article confirms the Control Center switch; no Apple page read documents switching Dark Mode by asking Siri (the iPhone User Guide was rate-limited).
- `tech-dark-mode:V9` on [dark-mode](wiki/dark-mode.md): iOS toggles the color scheme in the background to snapshot apps for multitasking. No Apple page read documents iOS flipping the style to take multitasking snapshots.
- `tech-dark-mode:V9` on [interface-style](wiki/interface-style.md): iOS toggles the color scheme in the background to snapshot apps for multitasking. No Apple page read documents iOS flipping the style to take multitasking snapshots; the Dark Mode articles do not mention snapshots.
- `design-gestures:V1` on [gesture-design](wiki/gesture-design.md): Mail's multi-finger swipe selects every message passed over; bulk select was added in iOS 13. Neither the HIG nor the iOS 27 Mail support pages document Mail's multi-finger bulk-select swipe; the HIG lists a three-finger swipe as systemwide undo and redo.
- `ux-onboarding:V1` on [onboarding](wiki/onboarding.md): Apple's stock apps, shown with the iOS Translate What's New screen, almost always use the rule-of-three layout with a bottom Continue button. Apple's documentation does not describe its own apps' onboarding screens; the HIG Onboarding page names no layout such as the rule of three.
- `ux-onboarding:V2` on [onboarding](wiki/onboarding.md): Things 3 offers Settings, then Help, then Create Tutorial Project to rebuild its demo project. A third-party app's menu path (Things 3); Apple's documentation cannot settle it.
- `ux-launch-time:V1` on [launch-time](wiki/launch-time.md): Apple's launch standard is 400 ms. Apple's launch-time article and the HIG Launching page give no millisecond target; Organizer now shows a recommended value per app, not a fixed number.
- `ux-launch-time:V9` on [measuring-launch-time](wiki/measuring-launch-time.md): List of DYLD_ environment variables as of the book's writing. The dyld variables are documented in the dyld man page, not on developer.apple.com.
- `ux-on-demand-resources:V1` on [on-demand-resources](wiki/on-demand-resources.md): Each tag is limited to 512 MB after app slicing and total ODR storage to 20 GB. The ODR size limits live in App Store Connect Help, which the lookup tool cannot open; the system is deprecated anyway (see V2).
- `ux-on-demand-resources:V3` on [on-demand-resources](wiki/on-demand-resources.md): Xcode's Disk Report in the debug navigator lists ODR tags with size and status. No Apple documentation page for Xcode's Disk Report could be opened.
- `ux-scrolling:V2` on [list-prefetching-and-lazy-stacks](wiki/list-prefetching-and-lazy-stacks.md): Collection and table views now prepare cells well before display, unlike earlier iOS versions. The prefetching protocol pages describe advance warning of data needs but say nothing about how far ahead cells are prepared compared with earlier iOS versions.
- `ux-scrolling:V4` on [cell-layout-and-blending](wiki/cell-layout-and-blending.md): iOS 12 made several common Auto Layout cases O(n) instead of O(n squared), with yearly gains since. No Apple documentation page found on the Auto Layout engine's complexity or the iOS 12 gains.
- `ux-scrolling:V5` on [cell-layout-and-blending](wiki/cell-layout-and-blending.md): Simulator Debug menu offers Color Blended Layers (red blended, green opaque). Apple's Simulator and Xcode articles do not name Color Blended Layers; the rendering article names only Xcode's Debug > View Debugging > Rendering > Flash Updated Regions.
- `ux-reloading-data:V2` on [animated-list-updates](wiki/animated-list-updates.md): Some view types, such as List, override a transition modifier's effect, while a bare ForEach honors it. Apple's transition(_:) and List pages do not say whether List overrides a view's transition.
- `design-feedback:V3` on [undo-and-redo](wiki/undo-and-redo.md): The system Apple Pencil tool picker is a floating bar with always-visible undo and redo buttons. PKToolPicker is still a draggable palette, but its reference does not mention undo and redo buttons, so their presence could not be confirmed.
- `ux-context-menus:V4` on [context-menu-previews](wiki/context-menu-previews.md): The system takes about 0.33 seconds to dismiss a context menu. Apple documents no dismissal duration for context menus; UIContextMenuInteractionAnimating offers addCompletion(_:) instead of a fixed delay.
- `ux-keyboards:V8` on [keyboard-focus-navigation](wiki/keyboard-focus-navigation.md): Launch argument -UIFocusLookDebuggerEnabled YES, then Option or Option and Control, shows focus overlays. Apple's focus debugging article documents only -UIFocusLoggingEnabled and UIFocusDebugger; no Apple page names the focus overlay launch argument or its Option and Control keys.
- `ux-state-restoration:V4` on [state-restoration](wiki/state-restoration.md): Restoration that exceeds about a second or two should request an extension, keeping the launch image up and the run loop active. extendStateRestoration() and completeStateRestoration() on UIScene exist and are not deprecated, but Apple's pages carry no discussion and no time threshold.
- `ux-state-restoration:V4` on [state-restoration-uikit](wiki/state-restoration-uikit.md): Restoration that exceeds about a second or two should request an extension, keeping the launch image up and the run loop active. scene(_:restoreInteractionStateWith:), extendStateRestoration() and completeStateRestoration() exist undeprecated; Apple documents no time threshold.
- `tech-spotlight:V3` on [nsuseractivity](wiki/nsuseractivity.md): Combining both APIs boosts search weight. Apple documents relatedUniqueIdentifier for linking an activity to a Core Spotlight item to avoid duplicates, but says nothing about a ranking boost.
- `ux-localization:V3` on [testing-localization](wiki/testing-localization.md): Launch arguments -AppleLocale, -AppleLanguages, -NSForceRightToLeftWritingDirection, -NSShowNonLocalizedStrings, -NSDoubleLocalizedString work as testing aids. Apple's current Xcode and Foundation docs document the scheme's pseudolanguages and Show non-localized strings, but not the raw launch arguments -AppleLocale, -AppleLanguages, -NSForceRightToLeftWritingDirection, -NSShowNonLocalizedStrings, -NSDoubleLocalizedStrings.
- `ux-localization:V4` on [testing-localization](wiki/testing-localization.md): Changing region in the simulator's Settings app requires a reboot. The Testing localizations article says a device-wide language change affects the whole OS, but says nothing about a reboot in the Simulator.
- `ux-sf-symbols:V5` on [sf-symbols](wiki/sf-symbols.md): SF Symbols app comes from Apple's design site, not the App Store; Cmd+Shift+V copies a name; Prefer Magic Replace previews magic replace. The app is still downloaded from Apple's site (SF Symbols page, Apple Design Resources); the Cmd+Shift+V copy shortcut and the Prefer Magic Replace item are not in any Apple page I could read (no SF Symbols user guide on support.apple.com).
- `ux-sf-symbols:V6` on [sf-symbols](wiki/sf-symbols.md): Xcode's symbol browser opens with Cmd+Shift+L, and most Xcode versions log a console message for a missing symbol. UIImage(systemName:) still returns nil for an unknown name, but the Xcode Library shortcut and the console message are not documented on any Apple page I could reach.
- `ux-sf-symbols:V5` on [symboleffect](wiki/symboleffect.md): SF Symbols app comes from Apple's design site, not the App Store; Cmd+Shift+V copies a name; Prefer Magic Replace previews magic replace. No Apple page I could read documents the SF Symbols app's Prefer Magic Replace item.
- `ux-quick-look:V2` on [quick-look](wiki/quick-look.md): Pictured: the iPhone viewer's top bar has Done, file name, markup (share at the bottom); the iPad sheet's has Done, file name, share. The page lists the image viewer's Done, title, markup and share buttons. Apple's Quick Look and QLPreviewController pages do not describe the viewer's current bar layout after the iOS 26 redesign.
- `tech-airdrop:V1` on [uttype](wiki/uttype.md): Custom types are declared in the Xcode target Info tab under Exported Type Identifiers and Document Types, with fields Description, Identifier, Conforms To, Extensions, Types and Handler Rank. Apple documents the Info.plist keys the Info tab writes (UTExportedTypeDeclarations, CFBundleDocumentTypes, LSHandlerRank), not the Xcode editor's current field labels; Book gap bullet gives the keys.
- `tech-airdrop:V2` on [uttype](wiki/uttype.md): A persistent warning about Supports opening documents in place is fixed by closing and reopening Xcode. LSSupportsOpeningDocumentsInPlace is current; Apple's documentation says nothing about the Xcode warning or restarting Xcode.
- `tech-airdrop:V1` on [airdrop](wiki/airdrop.md): Custom types are declared in the Xcode target Info tab under Exported Type Identifiers and Document Types, with fields Description, Identifier, Conforms To, Extensions, Types and Handler Rank. Apple documents editing Info.plist values in the target's Info pane and the UTExportedTypeDeclarations and CFBundleDocumentTypes keys, but not the labels or fields Xcode shows for them.
- `tech-extensions:V3` on [share-and-action-extensions](wiki/share-and-action-extensions.md): Users enable extensions via the share sheet Edit button or Edit Actions at the list end. The HIG says people can edit the list of actions and add new ones, but the Edit and Edit Actions labels are not documented on the pages I could read; the iPhone User Guide was rate-limited.
- `tech-extensions:V4` on [share-and-action-extensions](wiki/share-and-action-extensions.md): Xcode share template imports Social, defaults to SLComposeServiceViewController (called dated) and a storyboard. SLComposeServiceViewController is current and not deprecated, but Apple does not document the Xcode share extension template's contents.
- `tech-extensions:V6` on [share-and-action-extensions](wiki/share-and-action-extensions.md): Unavailable in extensions: UIApplication.sharedApplication, microphone, HealthKit and EventKit UI. Only the retired App Extension Programming Guide (updated 2017) lists sharedApplication, NS_EXTENSION_UNAVAILABLE, the microphone and HealthKit/EventKit UI; current reference pages do not state extension availability.
- `tech-extensions:V7` on [share-and-action-extensions](wiki/share-and-action-extensions.md): Only one share extension per app target; action extensions unlimited. No current Apple page states the one-share-extension-per-target limit.
- `tech-extensions:V5` on [nsextensioncontext](wiki/nsextensioncontext.md): TRUEPREDICATE activation rule gets the app rejected; Xcode warns about it. NSExtensionActivationRule's reference does not mention TRUEPREDICATE, App Review rejection or an Xcode warning.
- `tech-drag-and-drop:V6` on [uidraginteraction](wiki/uidraginteraction.md): Default drag previews in lists are sharp-edged boxes; the copy operation shows a green plus badge. UIDropOperation.copy and UIDragPreviewParameters do not describe the copy badge or the default preview shape.
- `tech-drag-and-drop:V6` on [table-view-drag-and-drop](wiki/table-view-drag-and-drop.md): Default drag previews in lists are sharp-edged boxes; the copy operation shows a green plus badge. The page implies square default row previews; UIDragPreviewParameters does not document the default shape.
- `tech-cksyncengine:V5` on [cloudkit-account-status](wiki/cloudkit-account-status.md): accountChange also fires at first engine start; no persisted token means a full zone refetch. Apple documents the account-change event for sign-in, sign-out and account switches (one event for changes while quit), but not that it fires when the engine first starts.
- `tech-cksyncengine:V5` on [cksyncengine-rules](wiki/cksyncengine-rules.md): accountChange also fires at first engine start; no persisted token means a full zone refetch. Saving the state serialization and passing it back at launch holds; that the account-change event fires at first start is not documented.
- `tech-cksyncengine:V5` on [cksyncengine](wiki/cksyncengine.md): accountChange also fires at first engine start; no persisted token means a full zone refetch. That the account-change event fires at engine start is not documented; the state-update event and passing the saved serialization back hold.
- `tech-url-schemes:V1` on [custom-url-schemes](wiki/custom-url-schemes.md): Twitter has a public documented scheme, shown as twitter://status?id=[Tweet ID], used to open a tweet. Twitter's (X's) scheme is a third party's; Apple's documentation cannot settle whether twitter://status?id= still works.
- `tech-spotlight:V3` on [spotlight](wiki/spotlight.md): Combining both APIs boosts search weight. Apple documents that relatedUniqueIdentifier avoids duplicate results, but says nothing about a boosted search weight when both APIs index the same item.
- `tech-scenes:V6` on [multiple-windows-swiftui](wiki/multiple-windows-swiftui.md): A new SwiftUI app in Xcode supports multiple windows out of the box. Apple's documentation does not describe what Xcode's current SwiftUI app template puts in the Info.plist (UIApplicationSupportsMultipleScenes).
- `tech-security:V8` on [lacontext](wiki/lacontext.md): The Simulator shows a passcode prompt for local authentication. Xcode 27's Device Hub articles do not describe how a simulated device answers a Local Authentication prompt.
- `tech-safari:V3` on [safari-view-controller](wiki/safari-view-controller.md): Safari view bars show Done, address, AA and reload (plus back, forward, share on iPad) and can collapse on scroll. Apple lists the controls (address field, Reader, Action, Done, back and forward, open in Safari) but not their iOS 26 arrangement on iPhone and iPad.
- `tech-safari:V3` on [sfsafariviewcontroller](wiki/sfsafariviewcontroller.md): Safari view bars show Done, address, AA and reload (plus back, forward, share on iPad) and can collapse on scroll. Apple lists the controls but not their iOS 26 arrangement; barCollapsingEnabled is still current.
- `tech-maps:V3` on [maps](wiki/maps.md): Searched places get automatic P pins; the author inferred this and could not confirm it in documentation. Marker(item:) says MapKit composes the label from the map item; no Apple page says a parking search gets P glyphs.
- `tech-maps:V3` on [mklocalsearch](wiki/mklocalsearch.md): Searched places get automatic P pins; the author inferred this and could not confirm it in documentation. The page states the P pins as a Gotcha; Marker(item:) only says MapKit composes the label from the item, and no page confirms the glyph.
- `tech-pencilkit:V1` on [pencilkit](wiki/pencilkit.md): Toggling navigation bar blur or effect views to avoid latency is unnecessary from iOS 16. No Apple page addresses bar blur and PencilKit latency.
- `tech-pencilkit:V4` on [pkcanvasview](wiki/pkcanvasview.md): The compact picker docks at the bottom without undo/redo; the regular one can dock to any edge. The reference describes a palette people can drag anywhere in the window; nothing on compact size classes or undo and redo.
- `tech-pencilkit:V1` on [apple-pencil-interactions](wiki/apple-pencil-interactions.md): Toggling navigation bar blur or effect views to avoid latency is unnecessary from iOS 16. No Apple page addresses bar blur and PencilKit latency.
- `tech-machine-learning:V6` on [machine-learning-frameworks](wiki/machine-learning-frameworks.md): Create ML macOS app shows 14 templates and takes Continuity input from an iPhone. Apple's Create ML framework documentation describes neither the app's template count nor Continuity input.
- `tech-machine-learning:V8` on [snclassifysoundrequest](wiki/snclassifysoundrequest.md): A SoundNames bundle table localizes sound labels; the book is unsure it is officially supported. Apple's Sound Analysis documentation does not mention a SoundNames table or any display-name API for classification labels.
- `ux-keyboards:V8` on [launch-arguments](wiki/launch-arguments.md): Launch argument -UIFocusLookDebuggerEnabled YES, then Option or Option and Control, shows focus overlays. Neither -UIFocusLookDebuggerEnabled nor -UIFocusLoopDebuggerEnabled appears in Apple's documentation; the bullet adds what Apple documents (-UIFocusLoggingEnabled, UIFocusDebugger).
- `ux-localization:V3` on [launch-arguments](wiki/launch-arguments.md): Launch arguments -AppleLocale, -AppleLanguages, -NSForceRightToLeftWritingDirection, -NSShowNonLocalizedStrings, -NSDoubleLocalizedString work as testing aids. Apple's localization articles do not document -AppleLocale, -AppleLanguages, -NSForceRightToLeftWritingDirection, -NSShowNonLocalizedStrings or -NSDoubleLocalizedString; they document scheme options and pseudolanguages for the same tests.
- `ux-localization:V4` on [launch-arguments](wiki/launch-arguments.md): Changing region in the simulator's Settings app requires a reboot. Apple says a device's Language & Region change applies system-wide but says nothing about a reboot.
- `journal-environment:V3` on [environment-variables](wiki/environment-variables.md): NSZombieEnabled, LIBDISPATCH_COOPERATIVE_POOL_STRICT, _XCAppClipURL and CI_PRINT_TREE work with the values listed. Apple documents _XCAppClipURL (App Clip testing article) and a Zombie Objects scheme option, but no page names NSZombieEnabled, LIBDISPATCH_COOPERATIVE_POOL_STRICT or CI_PRINT_TREE.
- `ux-launch-time:V9` on [environment-variables](wiki/environment-variables.md): List of DYLD_ environment variables as of the book's writing. The DYLD_ variables live in the dyld man page; Apple's launch-time article covers dyld and the dyld Activity instrument but lists no variables.
- `journal-vmmap:V1` on [vmmap](wiki/vmmap.md): Compressed memory was added back in iOS 7. No Apple page dates compressed memory to iOS 7.
- `journal-vmmap:V3` on [vmmap](wiki/vmmap.md): Process names come from Debug -> Attach to Process in Xcode. No Apple documentation page describes Debug > Attach to Process.
- `journal-vmmap:V4` on [vmmap](wiki/vmmap.md): vmmap flags and summary columns as listed. vmmap's flags and columns are in its man page, not on developer.apple.com.
- `journal-plutil:V1` on [plutil](wiki/plutil.md): plutil is found within Xcode Tools; its swift and objc output shapes are shown as in the demo project. plutil is documented only in its man page; no developer.apple.com page covers its location or its swift and objc output.
- `journal-assets:V1` on [development-assets](wiki/development-assets.md): Modern Xcode creates a development asset catalog (Preview Assets in Preview Content) by default in new projects. Apple's preview article documents Development Assets but not whether a new project gets a Preview Assets catalog by default.
- `intro-how-to-use:V1` on [book-scope](wiki/book-scope.md): SwiftUI is described as young and lacking in areas, with UIKit needed for things SwiftUI cannot do. Whether SwiftUI still 'lacks in areas' is a judgment no Apple page settles; the page already reads it as the state of SwiftUI at the time.
<!-- /generated:currency-unverified -->

## Missing pages

<!-- Pages that writers noticed are missing from the manifest. Don't create them; list them here with the citing chapter. -->

- **SwiftUI presentation modifiers.** The book uses `.sheet(isPresented:)` (ux-quick-look p.682), `.fullScreenCover(item:)` (tech-safari p.1280, p.1284; tech-url-schemes p.1417) and `.alert(` (a11y-inspector p.362) only in passing; no chapter teaches them. `.sheet` has no alias owner; `fullScreenCover` is an alias of `safari-view-controller`, `alert` of `system-modals`, `Popover` of `modal-presentation-styles`. Probably not a page: perhaps aliases or a line on `book-scope`. Raised in 5.2.
- **Apple Pencil checks for iPad readiness.** tech-pencilkit pp.1241-1257 has checkable rules: the Pencil-only drawing policy, the user's double-tap preference, a left-handed tool picker, Scribble in text fields. `ipad-readiness-checklist` has no tech-pencilkit range, so it covers none of them and says so. Add a Pencil group there, or a separate checklist. Raised in 5.2.
