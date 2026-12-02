---
type: checklist
title: Accessibility audit checklist
summary: "Checks to run against a screen or its code: elements, labels, traits, order, modals, gestures, actions, settings and text size."
aliases: [accessibility review, accessibility code review, a11y audit, SwiftUI accessibility review]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-basics pp.28-34, a11y-voiceover pp.39-50, a11y-rotor pp.52-53, a11y-navigation pp.172-191, a11y-actions pp.83-87, a11y-switch-control pp.89-90, a11y-voice-control pp.106-111, a11y-adaptable pp.228-230, a11y-inspector pp.365-369, a11y-swiftui pp.329-342]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Accessibility audit checklist

Run this against one screen, in code review or in the running app, before it ships. Text size gets its own review in the [Dynamic Type and text checklist](dynamic-type-checklist.md).

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Elements and labels

- [ ] Every icon-only or image-only control has an accessibility label that names it. [@a11y-basics pp.30-31] → [Labels, hints and values](accessibility-labels-hints-values.md)
- [ ] Image views and custom views that should be read are accessibility elements; image views are not elements by default. [@a11y-basics pp.29-30] → [Accessibility elements](accessibility-elements.md)
- [ ] Purely decorative images and icons are hidden: `isAccessibilityElement = false` in UIKit, `.accessibility(hidden: true)` in SwiftUI. [@a11y-navigation pp.176-177] → [VoiceOver reading order and grouping](voiceover-reading-order.md)
- [ ] Every control whose current state matters (a field's text, a slider's level) reports it as its value, and the value updates with the UI. [@a11y-basics pp.32-33] → [Labels, hints and values](accessibility-labels-hints-values.md)
- [ ] Labels hold no value or hint text. [@a11y-basics p.33] → [Labels, hints and values](accessibility-labels-hints-values.md)
- [ ] **Consider:** A control whose result isn't obvious from its label has a hint; the book calls the hint less used than the label and says it can help there. [@a11y-basics pp.30-31] → [Labels, hints and values](accessibility-labels-hints-values.md)
- [ ] Rows and cards that show several labels about one item are read as one element. [@a11y-voiceover pp.43-45] → [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md)
- [ ] A SwiftUI view that acts like a button but is built from an image and text with `onTapGesture`, or a graph drawn in a `Canvas`, reports what it is to the accessibility engine: through `accessibilityRepresentation`, with a `Button` or with a `ForEach` that makes each data point its own element. A `Canvas` has no accessibility of its own. [@a11y-swiftui pp.330-335] → [accessibilityRepresentation](accessibilityrepresentation.md)

### Traits

- [ ] Everything that acts like a button but isn't a stock button has the button trait. [@a11y-voiceover p.40] → [Accessibility traits](accessibility-traits.md)
- [ ] Every custom header-like element has the header trait, so the system rotors behave as VoiceOver users expect. [@a11y-rotor pp.52-53; @a11y-inspector p.365] → [Accessibility traits](accessibility-traits.md)
- [ ] Traits are added, not assigned over, wherever the existing ones must stay: `insert` or `formUnion` in UIKit, `.accessibility(addTraits:)` in SwiftUI. [@a11y-voiceover pp.40-41] → [Accessibility traits](accessibility-traits.md)
- [ ] A SwiftUI tab bar built without SwiftUI's tab bar APIs is marked as a tab bar with `.accessibilityAddTraits(.isTabBar)`, or represented through `accessibilityRepresentation`. [@a11y-swiftui pp.340-342] → [Accessible custom tab bars](custom-tab-bar-accessibility.md)

### Reading order and focus

- [ ] Controls that belong together but sit apart in left-to-right, top-to-bottom order are grouped: in a container view with `shouldGroupAccessibilityChildren` in UIKit, in a stack or with `.accessibilityElement(children: .contain)` in SwiftUI. [@a11y-navigation pp.184-186] → [VoiceOver reading order and grouping](voiceover-reading-order.md)
- [ ] **Run:** With VoiceOver, elements are read in an order that matches how they relate. [@a11y-navigation pp.184-185] → [VoiceOver reading order and grouping](voiceover-reading-order.md)
- [ ] In SwiftUI containers, the elements have a sensible order: what an action is about comes before the action (the item's name before "Add to Order"). SwiftUI gives every element a sort priority of 0 and reads higher values first; fix the order with `.accessibilitySortPriority`. [@a11y-swiftui pp.336-339] → [VoiceOver reading order and grouping](voiceover-reading-order.md)
- [ ] If the first element in reading order (such as the back button) does not orient the user, the screen posts `.screenChanged` with a better element when it appears. [@a11y-navigation pp.186-187] → [Screen and layout change notifications](screen-change-notifications.md)
- [ ] No SwiftUI view is passed as the argument of a `.screenChanged` notification; it can crash the app. [@a11y-navigation pp.187-188] → [Screen and layout change notifications](screen-change-notifications.md)
- [ ] **Run:** Voice Control's numbers overlay shows elements in a sensible order and grouping. [@a11y-voice-control p.111] → [Voice Control](voice-control.md)

### Modals and navigation

- [ ] Every custom popup, alert, bottom sheet or dimmed overlay implements `accessibilityPerformEscape`, so the VoiceOver escape gesture closes it. [@a11y-navigation pp.177-179] → [Dismissing modals with VoiceOver](accessible-modal-dismissal.md)
- [ ] `accessibilityPerformEscape` returns `false` when the dismissal fails. [@a11y-navigation p.179] → [Dismissing modals with VoiceOver](accessible-modal-dismissal.md)
- [ ] A custom view presented like a modal sets `accessibilityViewIsModal`. [@a11y-voiceover p.47] → [Dismissing modals with VoiceOver](accessible-modal-dismissal.md)
- [ ] Custom paging views implement `accessibilityScroll`, carry `.causesPageTurn` and post `.pageScrolled` after a successful page. [@a11y-navigation pp.181-183] → [Accessibility scrolling and page turns](accessibility-scrolling.md)
- [ ] **Run:** With Screen Curtain on, a set goal can be completed from a cold start. [@a11y-navigation p.189; @a11y-voiceover pp.41-42] → [Screen Curtain](screen-curtain.md)

### Gestures and actions

- [ ] Every task done by a gesture alone also works through an accessibility action, such as `accessibilityActivate` or Magic Tap. [@a11y-actions pp.84-85; @a11y-voiceover pp.48-49] → [Gesture-driven controls and navigation](accessible-gesture-controls.md)
- [ ] A SwiftUI image that can be zoomed with a pinch also has `.accessibilityZoomAction`, and the action posts an `AccessibilityNotification` announcement with the new zoom level. [@a11y-swiftui pp.339-340] → [Supporting Zoom](zoom-support.md)
- [ ] If a gesture is the only way to navigate, a button for the same move appears while VoiceOver runs. [@a11y-navigation p.189] → [Gesture-driven controls and navigation](accessible-gesture-controls.md)
- [ ] Gesture-based layouts such as a cover flow explain how to move around in their labels or hints. [@a11y-navigation p.190] → [Gesture-driven controls and navigation](accessible-gesture-controls.md)
- [ ] Everything the children of a flattened row could do is available as a custom action or through another accessibility API that applies. [@a11y-actions pp.83-84] → [Custom accessibility actions](custom-accessibility-actions.md)
- [ ] Accessibility overrides call the same method the UI calls; the logic is not duplicated. [@a11y-actions pp.85-87] → [UIAccessibilityAction](uiaccessibilityaction.md)
- [ ] Magic Tap, if implemented, runs the screen's single most important action. [@a11y-actions p.87] → [Magic Tap](magic-tap.md)

### Switch Control and Voice Control

- [ ] Destructive actions ask for confirmation, at least while Switch Control is running. [@a11y-switch-control p.90] → [Switch Control](switch-control.md)
- [ ] Flattened rows with long labels have short accessibility input labels for Voice Control. [@a11y-voice-control pp.106-109] → [Accessibility input labels](accessibility-input-labels.md)
- [ ] Input labels that don't come from user content are localized. [@a11y-voice-control p.110] → [Accessibility input labels](accessibility-input-labels.md)
- [ ] **Run:** Voice Control's item names overlay shows a name for every interactive element. [@a11y-voice-control pp.110-111] → [Voice Control](voice-control.md)

### Settings and text

- [ ] Blurs become opaque or disappear when Reduce Transparency (`isReduceTransparencyEnabled`) is on. [@a11y-adaptable pp.229-230] → [Reacting to accessibility settings](accessibility-preferences.md) · [Reduce Transparency](reduce-transparency.md)
- [ ] Animations are reduced when Reduce Motion (`isReduceMotionEnabled`) is on. [@a11y-adaptable p.230] → [Reacting to accessibility settings](accessibility-preferences.md) · [Reduce Motion](reduce-motion.md)
- [ ] The screen observes these settings, so a change made while it is open takes effect without a relaunch. [@a11y-adaptable p.230] → [Reacting to accessibility settings](accessibility-preferences.md)
- [ ] All text follows Dynamic Type: UIKit labels set `adjustsFontForContentSizeCategory`, and SwiftUI text uses a text style such as `.title` instead of a fixed `.system(size:)`. [@a11y-inspector pp.365-369] → [Dynamic Type in UIKit text controls](dynamic-type-uikit.md) · [Dynamic Type](dynamic-type.md)
- [ ] **Run:** Accessibility Inspector's audit reports no contrast or Dynamic Type issue. Warnings that begin with "Potentially" may be false positives; read each one. [@a11y-inspector pp.365-368] → [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md)

## Since the book

- **iOS 27.3 (beta):** The decorative-images item and the traits item name `accessibility(hidden:)` and `accessibility(addTraits:)`, which Apple's documentation marks deprecated (iOS 27.3, in beta on the check date); check for `accessibilityHidden(_:)` and `accessibilityAddTraits(_:)` instead. See [VoiceOver reading order and grouping](voiceover-reading-order.md) and [Accessibility traits](accessibility-traits.md). ([Apple: accessibility(hidden:)](https://developer.apple.com/documentation/swiftui/view/accessibility(hidden:)), [Apple: accessibility(addTraits:)](https://developer.apple.com/documentation/swiftui/view/accessibility(addtraits:)), checked 2026-12-01)
- **iOS 13:** The escape items name only `accessibilityPerformEscape`; a SwiftUI popup or sheet answers the escape gesture with `accessibilityAction(_:_:)` and the `escape` kind, the action that dismisses a modal view or cancels an operation. See [Dismissing modals with VoiceOver](accessible-modal-dismissal.md). ([Apple: escape](https://developer.apple.com/documentation/swiftui/accessibilityactionkind/escape), [Apple: accessibilityAction(_:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityaction(_:_:)), checked 2026-12-01)
- **Book gap:** The `accessibilityViewIsModal` item in SwiftUI: the `isModal` trait; while a modal element is visible, sibling elements that are not modal are ignored. See [Dismissing modals with VoiceOver](accessible-modal-dismissal.md). ([Apple: isModal](https://developer.apple.com/documentation/swiftui/accessibilitytraits/ismodal), checked 2026-12-01)
- **iOS 26:** The Reduce Transparency and Reduce Motion items: these settings can remove or modify Liquid Glass effects. Standard components adapt automatically; check the screen's custom elements, colors and animations with each setting on. See [Reduce Transparency](reduce-transparency.md) and [Reduce Motion](reduce-motion.md). ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)

## Related

- [Test a screen with assistive technologies](test-accessibility.md): how to run VoiceOver, Voice Control and the Inspector for the **Run:** items
- [Dynamic Type and text checklist](dynamic-type-checklist.md): the text size review that goes with this one
- [Make a custom control accessible](make-a-custom-control-accessible.md): fixing a failing custom control step by step
- [accessibilityRepresentation](accessibilityrepresentation.md): a stock control or one element per data point standing in for a custom SwiftUI view
- [Labels, hints and values](accessibility-labels-hints-values.md): the most common failures
- [Accessibility traits](accessibility-traits.md): roles and headings
- [VoiceOver reading order and grouping](voiceover-reading-order.md): order, grouping and decorative elements
- [Screen and layout change notifications](screen-change-notifications.md): where VoiceOver focus lands when a screen appears
- [Dismissing modals with VoiceOver](accessible-modal-dismissal.md): the escape gesture
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): gesture-only features
- [Custom accessibility actions](custom-accessibility-actions.md): functions lost to flattening
- [Voice Control](voice-control.md): the overlays used as a quick check
- [Reacting to accessibility settings](accessibility-preferences.md): Reduce Transparency, Reduce Motion and the other settings
- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): opting UIKit text into Dynamic Type
- [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md): running an Accessibility Inspector audit and reading what it lists
- [Accessibility mindset](accessibility-mindset.md): why accessibility is checked for every feature and never finished
- [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md): the screen audit against each accessibility setting, step by step
- [iPad readiness checklist](ipad-readiness-checklist.md): the checks before an iPad release
- [Make a list cell accessible](make-a-list-cell-accessible.md): the steps for an accessible list cell
