# Index

Catalog of every wiki page and source card.

<!-- generated:index -->
295 of 295 planned pages are written.

## Pages by domain

### Accessibility

#### Hubs

- [Accessibility](wiki/accessibility.md): Map of the accessibility pages: VoiceOver, Switch Control, Voice Control, Dynamic Type, accessibility settings and the tools that test them.

#### Topics

- [Accessibility elements](wiki/accessibility-elements.md): Standard controls are accessible by default. Mark custom views as elements, and use UIAccessibilityElement to group views or to expose drawn content.
- [Accessibility focus](wiki/accessibility-focus.md): Focus is the element an assistive technology rests on, which is not the same as selected. Observe it, move it from code, and check which technology holds it.
- [Accessibility input labels](wiki/accessibility-input-labels.md) (updated): Give elements with long or icon-only labels a short list of spoken names. The first entry shows in the overlay and any entry activates the element.
- [Accessibility mindset](wiki/accessibility-mindset.md) (updated): Check the accessibility impact of every feature before you design or code it, use your own app with assistive technologies, and never treat the work as finished.
- [Accessibility scrolling and page turns](wiki/accessibility-scrolling.md): Custom paging views override accessibilityScroll, post pageScrolled after a scroll, and set causesPageTurn so read-all continues onto the next page.
- [Accessibility traits](wiki/accessibility-traits.md) (updated): Traits tell assistive technologies what kind of element something is. Give custom buttons, headers and other look-alikes the trait the stock control would have.
- [Accessible custom tab bars](wiki/custom-tab-bar-accessibility.md) (updated): A hand-built tab bar needs the isTabBar trait, or an accessibility representation, before VoiceOver treats it as a tab bar.
- [Accessible drag and drop](wiki/accessible-drag-and-drop.md) (updated): Name drag sources and drop points with location descriptors so VoiceOver offers them in the Actions rotor. Table and collection views supply them with their built-in drag and drop.
- [Accessible navigation](wiki/accessible-navigation.md): Every part of the app must be reachable with VoiceOver; keep navigation clear and concise, without needless steps, obscure gestures or controls where the platform doesn't put them.
- [Animated images preference](wiki/animated-images-preference.md): Play animated images such as GIFs only when animatedImagesEnabled is true. Otherwise show the first frame, and update when the setting changes.
- [Assistive Access](wiki/assistive-access.md) (updated): Detect the simplified Assistive Access mode, test your layouts under it and consider a streamlined interface. The book gives it one section and an empty chapter.
- [Bold Text and Button Shapes](wiki/bold-text-and-button-shapes.md) (updated): With Bold Text on, SwiftUI text styles likely get bolder on their own, so thicken your custom borders too. Give custom text buttons an outline when Button Shapes is on.
- [Color contrast](wiki/color-contrast.md): Check the contrast of every text and background pair, in both appearances, with the Color Contrast Calculator, and fix failures with system label colors.
- [Conditional modifiers and view identity in SwiftUI](wiki/swiftui-conditional-modifiers.md) (updated): In most cases, don't branch with if to apply a modifier: an .if extension changes the view's identity and breaks animations. Keep one modifier chain and feed it an inert value.
- [Custom accessibility actions](wiki/custom-accessibility-actions.md) (updated): Expose swipe actions, hidden buttons and other shortcuts as named custom actions so VoiceOver and Switch Control users get the same functions as touch users.
- [Custom fonts and weights with Dynamic Type](wiki/dynamic-type-custom-fonts.md) (updated): Prefer system fonts. If you need a custom font or a different weight, keep the text style's scaled size and apply your font or weight to it.
- [Customized accessibility content](wiki/accessibility-custom-content.md): Move secondary details out of the label into custom content, which VoiceOver reads only on request. Use high importance sparingly: it is read with the label every time.
- [Detecting assistive technologies](wiki/assistive-technology-status.md) (updated): Read whether VoiceOver, Switch Control, AssistiveTouch or Guided Access is running, observe the change, and pause Switch Control during an animation where its scanning makes no sense.
- [Differentiate Without Color, Invert Colors and Increase Contrast](wiki/accessibility-color-settings.md) (updated): Add a non-color cue such as an icon, replace custom colors that invert badly with adaptive ones, and observe the contrast and grayscale settings in custom UI.
- [Dismissing modals with VoiceOver](wiki/accessible-modal-dismissal.md) (updated): Every modal needs a visible close button or an accessibilityPerformEscape handler, and a view that only imitates a modal should set accessibilityViewIsModal to true.
- [Dynamic Type](wiki/dynamic-type.md): Choose fonts by text style, never by fixed point size, so all text follows the user's size setting. SwiftUI does this by default and UIKit needs an opt-in.
- [Flattening the accessibility hierarchy](wiki/flattening-accessibility-hierarchy.md): Merge a cell's child elements into one element with a combined label so users swipe less, then give back what flattening removed through custom actions.
- [Gesture-driven controls and navigation](wiki/accessible-gesture-controls.md): A view or flow that relies only on a drag, slide or custom gesture almost always needs an accessible route: accessibilityActivate, Magic Tap or a visible control that does the same.
- [Labels, hints and values](wiki/accessibility-labels-hints-values.md) (updated): The label names an element, the value gives its current state, the hint says what using it does. Image-only buttons need a label; add a hint or value only where it helps.
- [Layouts that survive large text](wiki/dynamic-type-layout.md) (updated): At accessibility sizes, flip horizontal stacks to vertical, let labels wrap, and put the content in a scroll view so nothing is cut off.
- [Limiting Dynamic Type sizes](wiki/dynamic-type-size-limits.md): If a view cannot grow without breaking, cap it. Prefer a content size range that still allows large sizes over a maximum point size.
- [Magic Tap](wiki/magic-tap.md): A two-finger VoiceOver gesture that works anywhere and runs the current screen's single most important action. Implement it only where one action clearly is that.
- [Reacting to accessibility settings](wiki/accessibility-preferences.md) (updated): Read each setting when the view is set up and subscribe to its change notification, so the interface updates live. SwiftUI environment values do both for you.
- [Reduce Motion](wiki/reduce-motion.md) (updated): When Reduce Motion is on, skip or tone down the animation and show the interface in the animation's end state.
- [Reduce Transparency](wiki/reduce-transparency.md) (updated): When Reduce Transparency is on, replace blur and translucent materials with an opaque background and re-check the contrast of text that sat on the blur.
- [Running actions when an element gains focus](wiki/actions-on-accessibility-focus.md): Run a low-cost action, such as showing a detail overlay, when an element gains accessibility focus, so switch users need fewer steps.
- [Scaling images at accessibility sizes](wiki/image-scaling-for-accessibility-sizes.md): Let glyphs that guide navigation or explain an action grow with accessibility text sizes: turn on image adjusting, ship vector artwork and avoid fixed size constraints.
- [Screen and layout change notifications](wiki/screen-change-notifications.md) (updated): Post screenChanged when a new view takes over and layoutChanged when part of the screen changes, and pass the element VoiceOver should focus next.
- [Supporting Zoom](wiki/zoom-support.md): Tell the system when one of your gestures clashes with Zoom, move the Zoom window to content users would miss, and offer a zoom action for people who cannot pinch.
- [Switch Control](wiki/switch-control.md) (updated): Good VoiceOver support carries most of Switch Control. Add confirmation for consequential actions, mark custom views as interactive and relax timeouts.
- [Textual context](wiki/textual-context.md): Tell VoiceOver what kind of text an element shows (source code, file path, console, messaging) so it reads the text the way a person would.
- [The VoiceOver rotor](wiki/voiceover-rotor.md): System rotors only list elements with the matching trait. Add a custom rotor when users would jump between a category that no system rotor covers.
- [Voice Control](wiki/voice-control.md) (updated): Voice Control shows each element's label as a spoken name. Its name and number overlays also give a fast check for missing labels and poor grouping.
- [VoiceOver](wiki/voiceover.md): VoiceOver moves a cursor over accessibility elements and speaks them. The app has to supply accurate elements, keep every screen navigable and avoid flooding the user.
- [VoiceOver announcements](wiki/voiceover-announcements.md) (updated): Post an announcement for a change that updates the interface or the experience, and observe the finished notification when you must act once it is over.
- [VoiceOver gestures](wiki/voiceover-gestures.md): The gestures you need to test with VoiceOver: select, activate, move between elements, scroll, escape, Magic Tap and the rotor twist.
- [VoiceOver reading order and grouping](wiki/voiceover-reading-order.md) (updated): Hide decorative elements, group related controls with shouldGroupAccessibilityChildren, and fix a wrong order in SwiftUI with accessibilitySortPriority.
- [Wrap text instead of truncating it](wiki/text-truncation-and-wrapping.md): Give labels flexible height so text wraps instead of being cut off. If the height must stay fixed, a minimum scale factor shrinks the text to fit, though it can still clip.

#### API pages

- [Accessibility environment values in SwiftUI](wiki/accessibility-environment-values.md) (updated): The nine accessibility settings the book reads through SwiftUI's @Environment, what each one reports and the page that says how to respond.
- [accessibilityElement(children:)](wiki/accessibilityelement-children.md): SwiftUI's grouping modifier: combine merges children into one element, contain keeps them as a group, ignore replaces them with what you supply.
- [AccessibilityFocusState](wiki/accessibilityfocusstate.md) (updated): SwiftUI's property wrapper for accessibility focus. Bind it with accessibilityFocused to read focus, set it to move focus, and scope it to one technology.
- [accessibilityNavigationStyle](wiki/accessibilitynavigationstyle.md): Controls whether Switch Control scans a container's children as one group or one by one. Pair it with accessibilityElements to fix the scan order.
- [accessibilityPath](wiki/accessibilitypath.md) (updated): Override accessibilityPath to give the VoiceOver focus frame the element's real shape. Build the path in screen coordinates and leave the setter empty.
- [accessibilityRepresentation](wiki/accessibilityrepresentation.md) (updated): Stand a stock control in for a custom-built or Canvas-drawn view. Accessibility sees the stock control and the visual stays as it is.
- [accessibilityRotor](wiki/accessibilityrotor.md): SwiftUI custom rotors: build entries from identifiable data, pair them with views through an id and a namespace, or pass text ranges.
- [AccessibilitySettings](wiki/accessibilitysettings.md) (updated): A struct of read-only system preferences plus openSettings, which deep links to one of two accessibility screens in Settings.
- [AXCustomContent and accessibilityCustomContent](wiki/axcustomcontent.md): UIKit adopts AXCustomContentProvider and returns label and value pairs. SwiftUI stacks accessibilityCustomContent modifiers; consider typed keys for a key you reuse.
- [AXMFiHearingDevice](wiki/axmfihearingdevice.md): Reports which ears receive streamed audio, which paired hearing devices belong to the app, and whether two-way streaming is supported.
- [AXNameFromColor](wiki/axnamefromcolor.md) (updated): Turns a CGColor into a readable color name, for accessibility labels on swatches and for any interface that lists colors.
- [Custom environment keys](wiki/environmentkey.md) (updated): Wrap a check you repeat, such as Reduce Motion or Reduce Transparency, in an EnvironmentKey and an EnvironmentValues property.
- [Dynamic Type in UIKit text controls](wiki/dynamic-type-uikit.md) (updated): Set a preferred font for a text style and adjustsFontForContentSizeCategory on labels, text fields and text views. Observe size changes for anything else.
- [Speech attributes for attributed strings](wiki/accessibility-speech-attributes.md) (updated): Attributed-string keys that set how VoiceOver speaks a range: language, punctuation, pitch, queueing, IPA pronunciation and spelling out.
- [UIAccessibility notifications](wiki/uiaccessibility-notifications.md) (updated): The notifications UIKit posts or accepts for accessibility, grouped by purpose: whether you post or observe each one, and the status property an observed one pairs with.
- [UIAccessibilityAction](wiki/uiaccessibilityaction.md): UIKit overrides that tell assistive technologies how an element activates, steps its value, scrolls and dismisses. Call your existing logic from them; most return a Bool.
- [UIAccessibilityCustomRotor](wiki/uiaccessibilitycustomrotor.md): UIKit custom rotors: assign rotor objects to the view that owns the content and return the next item, or nil at the ends, for the search direction.
- [UIAccessibilityReadingContent](wiki/uiaccessibilityreadingcontent.md): Makes a custom long-form reading view readable line by line: map a point to a line number, return that line's text and frame, and return the whole page.
- [UIFontMetrics](wiki/uifontmetrics.md): Scales custom fonts and plain numbers, such as a border width or a control height, in step with a text style.

#### Playbooks

- [Adapt a screen to accessibility settings](wiki/adapt-to-accessibility-settings.md) (updated): Walk a screen element by element: every blur, animation, fixed font and color-only cue maps to a setting it has to respect.
- [Make a custom control accessible](wiki/make-a-custom-control-accessible.md) (updated): Steps for a hand-built control: make it an element, give it a label, value, hint and traits, make it activate and adjust, then check Voice Control and Switch Control.
- [Make a list cell accessible](wiki/make-a-list-cell-accessible.md) (updated): Steps for a dense cell: flatten it into one element, expose its small controls' functions such as a favorite star as custom actions, add short input labels, move details into custom content.
- [Support Dynamic Type on a screen](wiki/support-dynamic-type.md) (updated): Steps from fixed fonts to a screen that works at every size: text styles, scaled custom fonts and values, wrapping, axis flips, scrolling, then test the extremes.
- [Test a screen with assistive technologies](wiki/test-accessibility.md) (updated): A test pass in order: VoiceOver with Screen Curtain, the Voice Control overlays, an Inspector audit, the settings toggles and the extreme text sizes.

#### Checklists

- [Accessibility audit checklist](wiki/accessibility-audit-checklist.md) (updated): Checks to run against a screen or its code: elements, labels, traits, order, modals, gestures, actions, settings and text size.
- [Dynamic Type and text checklist](wiki/dynamic-type-checklist.md) (updated): Checks for text: styles instead of point sizes, no truncation, layouts that flip and scroll at accessibility sizes, scaled images, both extremes tested.

#### Tools

- [Accessibility Inspector](wiki/accessibility-inspector.md) (updated): The macOS tool that inspects a running app on the Simulator or a device: read an element's accessibility values, hear what VoiceOver would say, perform its actions.
- [Accessibility shortcuts for testing](wiki/accessibility-shortcuts.md) (updated): Map a triple press of the side button to the features you test most, add the accessibility controls to Control Center, and toggle settings by voice.
- [Auditing a screen with Accessibility Inspector](wiki/accessibility-inspector-audit.md): Run Audit on each screen and fix what it lists, such as missing Big Three values, low contrast and text that does not scale. Narrow the categories when you test one concern.
- [Screen Curtain](wiki/screen-curtain.md): Turn the display off while VoiceOver runs and complete a task from a cold start. It shows which paths a blind user cannot finish.
- [Testing Dynamic Type](wiki/dynamic-type-testing.md) (updated): Check the smallest and largest sizes with Xcode's Environment Overrides, the Control Center text size control and previews of every size category.
- [Toggling accessibility settings from the Mac](wiki/accessibility-inspector-settings.md) (updated): The Inspector's Settings mode switches device accessibility settings and the Dynamic Type size while the app runs, so you can test each condition quickly.

### Design

#### Hubs

- [Design](wiki/design.md) (updated): Map of the design pages: defining the app, sketching and fidelity, voice and copy, navigation, bars, modality, color, gestures and device fit.
- [iPad](wiki/ipad.md) (updated): Everything the book says about iPad in one place: layout and navigation, less modality, keyboard and pointer, multiple windows, drag and drop, Apple Pencil.

#### Topics

- [Adapt with size classes, not device checks](wiki/size-classes.md) (updated): Branch layout and navigation on the horizontal size class. An iPad window can be small, so an idiom check can pick the layout meant for a large screen.
- [App mission statement](wiki/app-mission-statement.md): Before any design work, write one sentence that says the single thing the app does. If it holds two ideas, keep the one the other depends on.
- [App themes](wiki/app-themes.md) (updated): A light, dark or system picker is not a theme. Real app-wide themes are costly to build; if one is critical to the app, tell the developers early.
- [App voice](wiki/app-voice.md) (updated): Pick one tone from the app's audience and purpose and carry it everywhere: copy, color, type, corner radius. Try to avoid two tones competing for attention.
- [Bar materials and appearance](wiki/bar-material-appearance.md) (updated): By default a bar shows its background material only when content scrolls under it. The bar appearance APIs restyle that behavior.
- [Breaking conventions tactfully](wiki/breaking-conventions.md) (updated): An app can break iOS conventions and still feel at home, but not by being different only to feel different. Design sense, built on the three themes, tells them apart.
- [Choosing the right bar](wiki/choosing-a-bar.md) (updated): Navigation goes in a navigation bar, tab bar or sidebar, actions on the current screen in a toolbar, filtering in a search bar. Keep each bar sparse and consistent.
- [Clarity, deference and depth](wiki/ios-design-themes.md) (updated): An app feels at home on iOS when it follows Apple's three themes: clear text and icons, content ahead of chrome, and layers that show hierarchy. Clarity comes first.
- [Color contrast](wiki/color-contrast.md): Check the contrast of every text and background pair, in both appearances, with the Color Contrast Calculator, and fix failures with system label colors.
- [Color starts with typography](wiki/color-hierarchy.md): Choose the text colors first, rank content with shades of them, and use fewer colors than you would on the web.
- [Dark Mode](wiki/dark-mode.md) (updated): Design the dark appearance from the start. Semantic colors and system controls give most of it for free; check contrast, elevated surfaces and images.
- [Dates, numbers and plurals in copy](wiki/formatting-dates-numbers-plurals.md): Choose relative or full dates by context, start from the system's number and currency styles, and make the wording agree with the count.
- [Designing for iPad](wiki/ipad-design.md) (updated): iPad needs its own design, not an enlarged iPhone layout. Multitasking gives it limited space, so the iPhone design shows up on iPad too. Ship iPad support early.
- [Feedback and reinforcement](wiki/feedback-and-reinforcement.md) (updated): Confirm what happened, show status, offer a way back and add physical cues, so users trust the app. Most interactions need none of this.
- [Gesture design](wiki/gesture-design.md) (updated): Never put a core action behind a gesture alone, leave the system's edge gestures untouched, and use gestures as shortcuts to actions that have a visible control.
- [Half-height sheets and detents](wiki/sheets-and-detents.md) (updated): A sheet that stops halfway keeps the content behind it visible. Build it with sheet detents, not with a custom transition.
- [High or low fidelity](wiki/high-or-low-fidelity.md) (updated): A pixel-accurate design file costs time up front and speeds up coding; designing in code does the reverse. Choose by when you can afford the cost.
- [Interface copy](wiki/interface-copy.md) (updated): Write for the audience, not for developers: no jargon or raw errors, verbs on controls, and explanations of one or two sentences.
- [Keep or cut](wiki/keep-or-cut.md): Keep what serves the mission statement, closes a security problem or is a rare differentiator. Cut what is out of scope, adds little or is not working yet.
- [Keeping the selected row highlighted](wiki/row-selection-on-pop.md): Keep the tapped row selected while its detail is on screen and deselect it as the user pops back; the book's sample also reselects it if the pop is cancelled.
- [Learning design](wiki/learning-design.md) (updated): Design can be learned like programming. The author learned it from the HIG and a journal of why apps he liked felt right; expect many small revisions.
- [Materials and vibrancy](wiki/materials-and-vibrancy.md) (updated): Blur materials add depth and suit Dark Mode. Put text on them with vibrancy so it stays legible.
- [Modal presentation styles](wiki/modal-presentation-styles.md) (updated): Sheet styles, full screen and popover differ in how much they cover and how they are dismissed. A full-screen presentation has no built-in way out.
- [Modality](wiki/modality.md) (updated): Present modally only for a short, self-contained task that differs from the current context. You gain focus and lose context, and every modal needs an exit.
- [Navigation bars](wiki/navigation-bars.md) (updated): A navigation bar says where the user is and holds leading items, a title and trailing items. Put few items in it and move them per size class if needed.
- [Navigation on iPad](wiki/navigation-on-ipad.md) (updated): Consider rethinking the iPhone structure for iPad: a split view with a sidebar at regular width, falling back to a tab bar at compact width.
- [Navigation structure](wiki/navigation-structure.md) (updated): Pick hierarchical, flat or experience-driven navigation from the shape of the content, combine them where needed, and use the stock controls.
- [Playfulness](wiki/playfulness.md): Add small, optional delights only where they are not critical and stay out of the way, and offer a conventional route to what they reveal.
- [Reducing modality on iPad](wiki/reducing-modality-on-ipad.md) (updated): On iPad, prefer inline editing and information that stays on screen to modals and popovers; designs that start on iPhone bring modals the iPad does not need.
- [Safe areas](wiki/safe-area.md) (updated): Keep content and text inside the safe area so the notch, Dynamic Island and home indicator never cover it. The margins differ per device.
- [Scoping version one](wiki/version-one-scope.md): Sort features into now, later and never against the mission statement. Version one leaves out features, never design, accessibility or UX quality.
- [Semantic colors](wiki/semantic-colors.md) (updated): Name colors by role, not by value. Use the system's semantic colors and define your own in an asset catalog with light, dark and high-contrast values.
- [SF Symbols](wiki/sf-symbols.md) (updated): Treat symbols like text: size them with fonts, not frames, pick weights and variants to match, and check the SF Symbols app for availability and restrictions.
- [SF Symbols rendering modes](wiki/sf-symbols-rendering-modes.md) (updated): Monochrome, hierarchical, palette and multicolor map color and opacity onto a symbol's layers. Recipes for each mode in SwiftUI and UIKit.
- [Sidebars](wiki/sidebars.md) (updated): A sidebar is the navigation list of a split view on large screens. It can be toggled, nest levels and hold any view, and it cuts the taps to high-impact flows.
- [Sketching flows at low fidelity](wiki/flow-sketching.md) (updated): Sketch every screen of version one on paper, quickly, to find the app's flow. Compare navigation options, start at the first screen and add no features.
- [Spring loading](wiki/spring-loading.md): Let a drag held over a bar item, button or custom view activate it, so people can navigate while they carry something.
- [System modals](wiki/system-modals.md) (updated): Alerts, action sheets and the share sheet are iOS's built-in modals for what must be handled now: urgent news, confirming an action of the task in progress, sharing.
- [Tab bars](wiki/tab-bars.md) (updated): Each tab is one mode of the app, with an image and a title. Use tabs for peer categories, and do not add a toolbar unless it is an input accessory.
- [Target audience and positioning](wiki/target-audience.md) (updated): Decide who the app is for before choosing features. A narrow audience shows which pain points matter, how to stand out and which apps to learn from.
- [The status bar and home indicator in design](wiki/status-bar.md) (updated): Leave the status bar alone. Hide it or the home indicator only for full-screen media and games, and put a blur under it where content scrolls behind.
- [Tint and accent color](wiki/tint-and-accent-color.md) (updated): iOS applies the app's tint in several places, such as the back button. The brand's primary color is likely a good fit; consider reusing it for primary buttons.
- [Toolbars](wiki/toolbars.md) (updated): A toolbar holds the high-impact actions for what is on screen, not navigation. Above the keyboard it can carry Done or next-step buttons.
- [Voice types](wiki/voice-types.md): Five example voices with the shipping apps that use them: casual, playful, friendly, sarcastic and lively.

#### Playbooks

- [Choose navigation and bars for an app](wiki/choose-navigation-and-bars.md) (updated): From the shape of the content to a structure: navigation type, the bar for each job, the item limits, then the iPad layout.
- [Polish an app for iPad](wiki/polish-for-ipad.md) (updated): From a scaled-up iPhone app to a real iPad app: adaptive layout, sidebar navigation, inline editing, keyboard shortcuts, pointer effects, windows, drag and drop.
- [Start an app design from nothing](wiki/start-an-app-design.md) (updated): The order the book works in: mission statement, audience, version-one scope, flow sketches, a fidelity decision, then a voice.

#### Checklists

- [Copy review checklist](wiki/copy-review-checklist.md) (updated): Checks for interface text: audience fit, one voice, no developer-speak, verbs on controls, short explanations, correct dates, numbers and plurals.
- [Dark Mode checklist](wiki/dark-mode-checklist.md) (updated): Checks for both appearances: semantic colors, asset variants for custom colors and images, contrast, elevation, materials and live switching.
- [Design review checklist](wiki/design-review-checklist.md) (updated): Checks for a screen or a flow: the three iOS themes, tactful departures, the right bar for each job, justified modals, no gesture-only actions, restrained color and feedback.
- [iPad readiness checklist](wiki/ipad-readiness-checklist.md) (updated): Checks for iPad: no idiom checks, layouts that survive narrow windows, discoverable shortcuts, focus and pointer behavior, multi-window state, drops accepted.
- [Stress-test a design against real data](wiki/design-robustness-checklist.md) (updated): Mockups assume ideal data. Check each screen with long and short text, no data, the largest text size, right-to-left layout, Dark Mode and rotation.

### User experience

#### Hubs

- [iPad](wiki/ipad.md) (updated): Everything the book says about iPad in one place: layout and navigation, less modality, keyboard and pointer, multiple windows, drag and drop, Apple Pencil.
- [User experience](wiki/user-experience.md): Map of the UX pages: launch and onboarding, performance, loading and empty states, search, motion, undo, menus, text, iPad input, continuity, localization.

#### Topics

- [Breaking conventions tactfully](wiki/breaking-conventions.md) (updated): An app can break iOS conventions and still feel at home, but not by being different only to feel different. Design sense, built on the three themes, tells them apart.
- [Cell layout cost and blended layers](wiki/cell-layout-and-blending.md) (updated): Start with Auto Layout and move to manual frames with cached heights only when profiling says so. Give views opaque backgrounds to avoid blending.
- [Color meaning across cultures](wiki/cultural-color-meaning.md): A color does not mean the same thing everywhere. Check each meaningful color per territory, pair color with an icon, and pick a color such as success by locale where meanings differ.
- [Context menus](wiki/context-menus.md) (updated): Put a few high-value actions in a context menu, as shortcuts to actions people can also reach elsewhere. Offer it wherever the item appears, with one submenu level and about three groups.
- [Custom view controller transitions](wiki/custom-view-controller-transitions.md) (updated): Write a custom transition only when a stock style or sheet detents cannot do the job, build only the objects the effect needs, and keep it from getting in the way.
- [Data import and export](wiki/data-import-and-export.md) (updated): People own what they put into the app. Put import and export where they look for it, show progress on long jobs and say which formats you support.
- [Deferring sign-up and login](wiki/deferred-login.md): Let people use the app, or part of it, before you ask them to create an account or sign in.
- [Empty states](wiki/empty-states.md) (updated): When there is no data, use the space to hint at what will appear and offer an action. ContentUnavailableView and its UIKit configuration are built for this.
- [Half-height sheets and detents](wiki/sheets-and-detents.md) (updated): A sheet that stops halfway keeps the content behind it visible. Build it with sheet detents, not with a custom transition.
- [Handoff](wiki/handoff.md): Publish a user activity for the main flow and rebuild that flow on the receiving device; you may be able to reuse your state restoration routing code.
- [Haptics](wiki/haptics.md): Use impact for physical metaphors, notification for outcomes and selection for changing values. Use them sparingly, on iPad too, and let people turn them off.
- [Hardware keyboard support](wiki/hardware-keyboard-support.md) (updated): Two goals: shortcuts people can discover in the Command-key overlay, grouped and titled, and navigation that follows the focus system and the usual key conventions.
- [Image decoding and downsampling](wiki/image-downsampling.md): A decoded image costs memory by pixel dimensions, not by file or view size. Downsample to the displayed size and cache the result.
- [Internationalization](wiki/internationalization.md) (updated): Design for a global audience from the start: text direction and length, the meaning of colors, tone and spelling, icons. In a mature app, localize one area at a time.
- [Keyboard focus and selection](wiki/keyboard-focus-navigation.md): Let selection follow focus in lists and move the open action to the primary-action callback. Tune or replace the focus halo where a control needs it.
- [Launch time](wiki/launch-time.md) (updated): Aim for about 400 ms from icon tap to the first interactive view. Do the minimum in the app and scene delegates and defer everything else.
- [Loading controls](wiki/loading-controls.md) (updated): Use the system controls first: a progress bar for measurable work, a refresh control to reload what is on screen, an activity indicator for the rest.
- [Loading states](wiki/loading-states.md) (updated): Loading feedback must be informational, sensible and truthful: a spinner for a few seconds, measurable progress beyond that, and text once a load drags on.
- [Micro animations](wiki/micro-animations.md) (updated): Consider a micro animation when it informs, reinforces an action, directs attention or delights. Try to keep it under a second, and typically tie it to an event.
- [Modal presentation styles](wiki/modal-presentation-styles.md) (updated): Sheet styles, full screen and popover differ in how much they cover and how they are dismissed. A full-screen presentation has no built-in way out.
- [On-demand resources](wiki/on-demand-resources.md) (superseded): Tag assets that are not needed at first launch so they download later and the app stays small. Choose the tag type by when the asset is needed.
- [Onboarding](wiki/onboarding.md): Show just enough, keep it quick and let people skip it and find it again. Pick the style that fits: three features, demo content or a guided walkthrough.
- [Paywall design](wiki/paywall-design.md): Explain why the paid tier is worth it, with a free versus paid comparison, in the app's own voice, and with honest copy that matches the user's purchase state.
- [Pointer support](wiki/pointer-support.md) (updated): Stock controls already behave with the pointer. Audit padding and custom controls, and give each the effect that fits it: highlight, lift or hover.
- [Prefetching, cell reuse and lazy stacks](wiki/list-prefetching-and-lazy-stacks.md) (updated): In UIKit, start loading in the prefetch callbacks and cancel when asked. In SwiftUI, swap VStack for LazyVStack before you try anything else.
- [Pull-down buttons](wiki/pull-down-buttons.md) (updated): A pull-down button lists actions for itself or for the screen. Consider one instead of a new view for lightweight choices that relate to the view already showing.
- [Quick Look](wiki/quick-look.md): Open files your app cannot show natively in a Quick Look preview, not an error. It also gives you an image viewer with zoom for free.
- [Refunds, subscription status and trial timelines](wiki/subscription-management.md) (updated): Keep purchase information inside the app if you can: the system refund sheet, renewal date and tier, offer codes, and a three-step timeline of what a free trial will do.
- [Reloading data](wiki/reloading-data.md): Show a loading indicator and animate the change from old to new content with a short, quiet effect. Skip the animation for data that was ready before display.
- [Scrolling performance](wiki/scrolling-performance.md) (updated): Each frame must be ready before the render loop's deadline, 8.33 ms at 120 Hz. When I/O is a proven bottleneck, consider a background queue. Avoid heavy computed properties.
- [Search](wiki/search.md) (updated): Put search in the navigation bar unless a tab or a bottom sheet fits the app better, and build it from the standard parts: field, trailing buttons, scope bar.
- [Search tokens, scopes, suggestions and filters](wiki/search-refinements.md) (updated): Offer common searches on focus, combine criteria with tokens, narrow with a scope bar, filter through a menu or sheet, and show progress for slow searches.
- [SF Symbols](wiki/sf-symbols.md) (updated): Treat symbols like text: size them with fonts, not frames, pick weights and variants to match, and check the SF Symbols app for availability and restrictions.
- [SF Symbols rendering modes](wiki/sf-symbols-rendering-modes.md) (updated): Monochrome, hierarchical, palette and multicolor map color and opacity onto a symbol's layers. Recipes for each mode in SwiftUI and UIKit.
- [Showing onboarding once](wiki/onboarding-state.md) (updated): Store a viewed flag, pick the root interface from it at launch, in CloudKit apps sync it with NSUbiquitousKeyValueStore so reinstalls can skip onboarding, and don't block on downloads.
- [State restoration](wiki/state-restoration.md) (updated): Record a small user activity that says where the user is, and reopen there on the next launch. One activity type per scene is usually enough.
- [Text content types](wiki/text-content-types.md) (updated): Set a content type on every input that has one. It turns on autofill, one-time codes, the right keyboard and features such as Hide My Email.
- [Text direction and length across languages](wiki/text-direction-and-length.md) (updated): Use natural alignment so text follows the language direction, let labels grow because translations run longer, and cap line width with the readable content guide.
- [Text that works](wiki/text-principles.md) (updated): Text should put accessibility before design preference, typically wrap rather than clip, show hierarchy by size, weight and color, and use platform features so people use it their way.
- [The app's website](wiki/app-website.md) (updated): Match the site to the app's voice, add a press kit with unedited assets, set Open Graph tags for link previews and add a Smart Banner.
- [The phases of a cold launch](wiki/cold-launch-phases.md) (updated): A cold launch runs six phases, from dyld to an optional extended phase. Know what your app controls in each: linked libraries, static initializers, first-frame work.
- [The share sheet](wiki/share-sheet.md) (updated): Export through the system share sheet (ShareLink or UIActivityViewController) behind the standard share glyph. The author sees no reason to rebuild it.
- [Undo and redo](wiki/undo-and-redo.md) (updated): Support the system entry points (shake, three-finger swipe, keyboard, edit menu), name each action, show what an undo changed, and consider undo and redo buttons.
- [Universal Links and the site association file](wiki/universal-links.md) (updated): Host an apple-app-site-association file and add the Associated Domains capability so links to your site open in the app. Know when they beat a custom scheme.
- [Variable-value symbols](wiki/sf-symbols-variable-value.md) (updated): A value from 0 to 1 fills part of a symbol and dims the rest. Use it for a level such as volume or signal strength, or for progress such as a loading indicator.
- [When to show the paywall](wiki/paywall-timing.md): Try to avoid a pitch at launch. Consider paid features shown in place that open the paywall on tap, an onboarding that proves value before the offer, or a paywall after metered actions.

#### API pages

- [Animating list updates](wiki/animated-list-updates.md): SwiftUI animates a state change through the animation modifier or withAnimation. UIKit applies a diffable snapshot and lets the data source diff and animate.
- [Band selection](wiki/band-selection.md): Dragging a rectangle to select many items is free in collection views that are not lists and support the bulk selection gesture. For a custom view, add UIBandSelectionInteraction.
- [Content types and custom UTTypes](wiki/uttype.md) (updated): A uniform type identifier tells other apps what kind of data you send. To share a custom model wholesale, you can give it its own type, exported and claimed in the target's Info settings.
- [Context menu previews](wiki/context-menu-previews.md) (updated): Return a preview provider to show the destination above the menu. Without one, the book recommends considering a delay of about 0.33 s, so the menu dismisses before you push or present.
- [Custom actions in the text edit menu](wiki/edit-menu-custom-actions.md) (updated): Return the suggested actions plus your own from the edit menu callback, add selection-only actions only for a selection, and keep the menu open for repeatable actions.
- [Feedback generators](wiki/haptic-feedback-generators.md) (updated): The three UIKit generators (impact with five styles, notification with three outcomes, selection) and a small wrapper that prepares and fires them.
- [keyboardShortcut](wiki/keyboardshortcut.md): Attach keyboardShortcut to a SwiftUI Button with a key and modifiers, or with a semantic key such as defaultAction.
- [Measurement and MeasurementFormatter](wiki/measurement.md) (updated): Store values as Measurement and format them with MeasurementFormatter so units, conversion and unit names follow the user's locale.
- [NSBundleResourceRequest](wiki/nsbundleresourcerequest.md) (superseded): Check whether tagged assets are already local, request the missing ones with a priority, load them as if bundled, then end access.
- [NSUserActivity](wiki/nsuseractivity.md) (updated): One object behind state restoration, Handoff, Spotlight and new windows. Declare its types in Info.plist, keep the payload to identifiers, and consider a version number.
- [Progress, ProgressView and UIProgressView](wiki/progress.md) (updated): Model work with a Progress object and bind it to ProgressView in SwiftUI or to UIProgressView through observedProgress.
- [QLPreviewController and quickLookPreview](wiki/qlpreviewcontroller.md): UIKit: a data source returns the item count and a preview item per index. SwiftUI: bind a URL to quickLookPreview, or wrap the controller for delegate access.
- [State restoration in SwiftUI](wiki/state-restoration-swiftui.md): Vend the activity with userActivity and consume it with onContinueUserActivity. For small per-scene values, SceneStorage works like State and restores itself.
- [State restoration in UIKit](wiki/state-restoration-uikit.md) (updated): Register the activity type, set the scene's activity as the user navigates, return it from stateRestorationActivity(for:) and rebuild the screen in willConnectTo.
- [Status bar and home indicator preferences](wiki/system-chrome-preferences.md) (updated): Override a prefers property and call the matching setNeeds update. A container must forward the decision to its child through a childFor override.
- [symbolEffect and magic replace](wiki/symboleffect.md) (updated): symbolEffect animates a symbol, with an on/off form for one-off effects and a value-and-options form for others. Magic replace animates only the parts that differ between two related symbols.
- [Transferable](wiki/transferable.md) (updated): Declare once how a model moves by copy and paste, drag and drop, the share sheet and files. List representations in order of preference: receivers take the first type they support.
- [Transition coordinator](wiki/uiviewcontrollertransitioncoordinator.md): A system-made object that runs your animations alongside a transition, in the same timing, and tells you if an interactive transition was cancelled.
- [Transitioning delegate and animators](wiki/uiviewcontrolleranimatedtransitioning.md): The transitioning delegate vends an animator, which sets the duration and moves the views, and optionally a percent-driven controller for interactive dismissal.
- [UIKeyCommand and the menu builder](wiki/uikeycommand.md) (updated): Put UIKeyCommand items into UIMenu objects in buildMenu so they show up, grouped, in the shortcut overlay. Override the standard edit actions for cut, copy and paste.
- [UIMenu and UIAction](wiki/uimenu.md) (updated): The menu building blocks behind context menus and pull-down buttons: inline groups, element sizes and deferred items.
- [UIPointerInteraction](wiki/uipointerinteraction.md): Add a pointer interaction to a custom view and return a style from its delegate: an effect built from a targeted preview, or a shape such as a beam.
- [UIPresentationController](wiki/uipresentationcontroller.md): Decides the presented view's final frame and owns chrome such as a dimming view, which it fades alongside the transition.
- [UndoManager](wiki/undomanager.md) (updated): Register the inverse of each action as its undo. Group actions for an undo-all, set action names, and drive button state from canUndo and canRedo.
- [ViewThatFits](wiki/viewthatfits.md) (updated): Give ViewThatFits several alternatives, such as a long and a short string, and it shows the first one that fits the available space.
- [Where launches and hand-ins arrive](wiki/scene-entry-points.md) (updated): Each way into the app and the callback that receives it: restored state, Handoff, URLs, AirDrop files, quick actions, Spotlight taps and CloudKit shares.

#### Playbooks

- [Add a paywall](wiki/add-a-paywall.md) (updated): Decide where the paywall appears, build the screen that sells the value, state the trial timeline, then add refunds and subscription status.
- [Build the first-run experience](wiki/first-run-experience.md) (superseded): From icon tap to first value: a fast launch, onboarding that can be skipped, no forced login, no blocking downloads, and a paywall only after the app has shown its worth.
- [Choose and build a deep-link strategy](wiki/deep-linking.md) (updated): Use a custom scheme for deep links only and Universal Links when the link must also work on the web. Validate every URL before you navigate, and test with simctl.
- [Let people share and export content](wiki/share-content.md) (updated): Pick the route for each case: share sheet, AirDrop of a custom model, drag and drop, printing, a share extension. Make a custom model Codable and tie it to its type first.
- [Localize an app](wiki/localize-an-app.md) (updated): In a mature app, start with one area. Set up territory testing, then localize strings, fix text direction and length, format units, dates and numbers, check colors and copy, ship deliberately.
- [Polish a list screen](wiki/polish-a-list-screen.md) (updated): Take a list from working to finished: loading feedback, an empty state, animated reloads, search, context menus and smooth scrolling.
- [Polish an app for iPad](wiki/polish-for-ipad.md) (updated): From a scaled-up iPhone app to a real iPad app: adaptive layout, sidebar navigation, inline editing, keyboard shortcuts, pointer effects, windows, drag and drop.
- [Route every entry point through one function](wiki/route-user-activities.md) (updated): State restoration, Handoff, Spotlight, URLs and quick actions all end at the same screens. Validate each input, then navigate through shared routing code at scene connect and continue time.

#### Checklists

- [iPad readiness checklist](wiki/ipad-readiness-checklist.md) (updated): Checks for iPad: no idiom checks, layouts that survive narrow windows, discoverable shortcuts, focus and pointer behavior, multi-window state, drops accepted.
- [Launch and scrolling performance checklist](wiki/performance-checklist.md) (updated): Checks for launch and lists: minimal delegate work, no load-time initializers, fair measurement, nothing heavy on the main thread, prefetching, downsampled images.
- [Localization checklist](wiki/localization-checklist.md) (updated): Checks before shipping a language: strings localized, natural alignment, text that grows, readable width, locale-aware units, colors and copy checked per territory, launch-argument tests run.
- [Paywall checklist](wiki/paywall-checklist.md) (updated): Checks for a purchase flow: value before price, a visible close button, an honest trial timeline, copy that matches the purchase state, refunds inside the app.

#### Tools

- [Measuring launch time](wiki/measuring-launch-time.md) (updated): Measure Release builds, if you can on an old, a common and a Pro device and in Airplane Mode, with the XCTest launch metric, Organizer, the App Launch template and MetricKit.
- [Testing other languages and regions](wiki/testing-localization.md) (updated): Preview both layout directions, pass language and locale launch arguments, and keep a scheme per region so testing another territory is one click.

### Technologies and frameworks

#### Hubs

- [iOS technologies and frameworks](wiki/technologies.md): Map of the framework pages: sharing and extensions, CloudKit, deep links and system surfaces, widgets, notifications, windows, privacy, media and machine learning.
- [iPad](wiki/ipad.md) (updated): Everything the book says about iPad in one place: layout and navigation, less modality, keyboard and pointer, multiple windows, drag and drop, Apple Pencil.

#### Topics

- [Adapt with size classes, not device checks](wiki/size-classes.md) (updated): Branch layout and navigation on the horizontal size class. An iPad window can be small, so an idiom check can pick the layout meant for a large screen.
- [AirDrop](wiki/airdrop.md): AirDrop has no framework: text, images and URLs get it through the share sheet. A custom model needs a custom UTType, a transfer representation and code that opens the file.
- [AirPrint](wiki/airprint.md) (updated): Hand a ready-to-print item or a formatter to the print controller and describe the job. Present it differently on iPhone and iPad, and add the print command.
- [App Clips](wiki/app-clips.md) (updated): An App Clip does one task from a URL and then points to the full app. Read the invocation URL from the user activity so one clip serves many contexts.
- [App Shortcuts](wiki/app-shortcuts.md) (updated): Vend a few quick, self-contained actions as App Intents. Share the intent code between app, widget and Siri, order the shortcuts on purpose, and keep to ten at most.
- [Apple's machine learning frameworks](wiki/machine-learning-frameworks.md) (updated): There is no single ML import. Core ML runs models, Create ML trains them, and Vision, Natural Language, Speech and Sound Analysis cover common tasks, mostly on the device.
- [CloudKit](wiki/cloudkit.md) (updated): The book calls CloudKit likely the best choice for sync across a user's Apple devices. A sync layer caches locally, checks the account, sets up zones and subscriptions, then pushes and fetches.
- [Custom URL schemes](wiki/custom-url-schemes.md) (updated): Register a scheme to deep link into your app, open other apps through their documented schemes, and treat every incoming URL as untrusted.
- [Dark Mode](wiki/dark-mode.md) (updated): Design the dark appearance from the start. Semantic colors and system controls give most of it for free; check contrast, elevated surfaces and images.
- [Data import and export](wiki/data-import-and-export.md) (updated): People own what they put into the app. Put import and export where they look for it, show progress on long jobs and say which formats you support.
- [Drag and drop](wiki/drag-and-drop.md) (updated): Support move, copy and reorder. Show clearly where a drop will land, allow several items in one drag, and offer undo after a drop.
- [Handoff](wiki/handoff.md): Publish a user activity for the main flow and rebuild that flow on the receiving device; you may be able to reuse your state restoration routing code.
- [Home Screen quick actions](wiki/quick-actions.md) (updated): Offer up to four shortcuts on the app icon: static ones in Info.plist, dynamic ones built from what the user did. Keep titles short and the list current.
- [In-app browsing with Safari](wiki/safari-view-controller.md) (updated): Show web pages in the Safari view controller, presented modally and never pushed. Do not build a look-alike browser and do not cover the Safari view.
- [Live Photos](wiki/live-photos.md) (updated): Show a Live Photo in a Live Photo view so it plays. Consider the LIVE badge and a playback hint when it scrolls into view. Read its resources for uploads.
- [Low Power Mode](wiki/low-power-mode.md) (updated): When Low Power Mode is on, cut what the user will not miss: animations, blur, background networking, location and syncing. React when the state changes.
- [Maps in SwiftUI](wiki/maps.md) (updated): Build a map from Map and Marker content, switch styles at runtime, show the user's location and the built-in controls, and never hide the Apple Maps logo or legal link.
- [Materials and vibrancy](wiki/materials-and-vibrancy.md) (updated): Blur materials add depth and suit Dark Mode. Put text on them with vibrancy so it stays legible.
- [Multiple windows](wiki/multiple-windows.md) (updated): Each window is an independent scene. Lay out adaptively, keep per-window state off singletons, update a window when its data changes elsewhere, and offer ways to open one.
- [Notifications](wiki/notifications.md) (updated): Notifications have to earn trust, because one tap mutes them. Explain the benefit before the system prompt and choose the interruption level honestly.
- [PencilKit](wiki/pencilkit.md) (updated): PencilKit gives you the canvas and the tool picker, and adapts inks to Dark Mode. You still handle obscured content and what to do with the strokes; consider a left-handed layout.
- [Privacy principles and permissions](wiki/privacy-principles.md): Collect less, process on the device, tell users what you track and let them switch it off. Check a permission before every use, because it can be revoked at any time.
- [Semantic colors](wiki/semantic-colors.md) (updated): Name colors by role, not by value. Use the system's semantic colors and define your own in an asset catalog with light, dark and high-contrast values.
- [Share and action extensions](wiki/share-and-action-extensions.md) (updated): A share extension sends data to your app or service, an action extension transforms it and can hand it back. Both run in a tight, separate process, and an app gets one share extension.
- [Sharing CloudKit data](wiki/cloudkit-sharing.md) (updated): Share a record with its children or a whole zone through a CKShare. Use UICloudSharingController for the interface unless you need your own.
- [Spotlight search](wiki/spotlight.md) (updated): Index content with Core Spotlight when it exists whether or not the user has seen it, and with a searchable user activity when they view it. Link the two by identifier.
- [Syncing with CKSyncEngine](wiki/cksyncengine-rules.md): CKSyncEngine schedules sync for you. You still create the zone, save every state token, delete explicitly, match record IDs to model ids and encrypt personal fields.
- [Text content types](wiki/text-content-types.md) (updated): Set a content type on every input that has one. It turns on autofill, one-time codes, the right keyboard and features such as Hide My Email.
- [The share sheet](wiki/share-sheet.md) (updated): Export through the system share sheet (ShareLink or UIActivityViewController) behind the standard share glyph. The author sees no reason to rebuild it.
- [Universal Links and the site association file](wiki/universal-links.md) (updated): Host an apple-app-site-association file and add the Associated Domains capability so links to your site open in the app. Know when they beat a custom scheme.
- [VisionKit](wiki/visionkit.md): VisionKit wraps ready-made camera and image interfaces around common Vision tasks. Reach for it before Vision when you need scanning, Live Text or document capture.
- [Widgets](wiki/widgets.md) (updated): A widget shows glanceable, timely content from a timeline the system refreshes on a budget. Start with one small widget and handle the signed-out and empty states.

#### API pages

- [A CKSyncEngine sync layer, end to end](wiki/cksyncengine-sync-layer.md): The book's National Parks example: a model that carries its CKRecord, a local store and a sync actor that queues changes and applies what the engine fetches.
- [App Groups](wiki/app-groups.md): Enable the same app group on the app and its extensions or widgets so they can share user defaults and other stores.
- [AppIntent](wiki/appintent.md) (updated): An intent is a struct with a title, parameters and perform(). The return type decides whether it yields a value, speaks a dialog or does both.
- [Apple Pencil interactions](wiki/apple-pencil-interactions.md) (updated): Limit drawing to the Pencil with the drawing policy, honor the user's double-tap preference, return custom data for the screenshot gesture, and accept Scribble.
- [AppShortcutsProvider](wiki/appshortcutsprovider.md) (updated): One provider lists the app's shortcuts with their phrases, short titles and symbols. Set a tile color and advertise shortcuts with a Siri tip.
- [Biometric authentication with LAContext](wiki/lacontext.md): Gate a sensitive screen behind Face ID, Touch ID or the passcode with LAContext's evaluatePolicy. Cover the content until it succeeds and again in the background.
- [CKSyncEngine](wiki/cksyncengine.md): Build the engine early from a configuration, queue local changes as pending record zone changes, supply record batches on request and handle its events.
- [CloudKit databases, zones, records and change tokens](wiki/cloudkit-data-model.md) (updated): Records live in zones inside the public, private or shared database. A change token marks how far a device has synced, and operations batch the changes.
- [CloudKit subscriptions and silent pushes](wiki/cloudkit-subscriptions.md): A database subscription sends a silent push when data changes, with no permission prompt. Handle the push in the background and fetch the changes.
- [Content types and custom UTTypes](wiki/uttype.md) (updated): A uniform type identifier tells other apps what kind of data you send. To share a custom model wholesale, you can give it its own type, exported and claimed in the target's Info settings.
- [Core Spotlight indexing](wiki/cssearchableindex.md) (updated): Build an attribute set and a searchable item and add it to the index. Delete or re-index items when the data changes.
- [DataScannerViewController](wiki/datascannerviewcontroller.md): Scans text and barcodes in the live camera feed. Check support and availability, pick data types and quality, and stop scanning before you dismiss.
- [Document scanning and text recognition](wiki/vndocumentcameraviewcontroller.md) (updated): The document camera returns page images only. Run a Vision text request on each page, off the main thread, and choose accuracy or speed.
- [Drag and drop in SwiftUI](wiki/drag-and-drop-swiftui.md) (updated): Make a view draggable with a Transferable value. Accept drops with dropDestination, or with onDrop and a DropDelegate when you need enter and exit events.
- [Drag and drop in table and collection views](wiki/table-view-drag-and-drop.md) (updated): Lists get their own drag and drop delegates in index-path terms. Reordering with a diffable data source needs a subclass that moves items in the snapshot.
- [Extension activation rules and input handling](wiki/nsextensioncontext.md) (updated): Declare the accepted data in the activation rule, read input items and their item providers by type identifier, then complete or cancel the request.
- [Handling incoming URLs](wiki/url-scheme-handling.md) (updated): Parse the URL with URLComponents in the scene delegate, or in the handle(_:) that the book's SwiftUI app calls from the openURL modifier. Validate, then navigate. Markdown links can use the scheme.
- [iCloud account status and changes](wiki/cloudkit-account-status.md): Check the account status at startup before any sync, handle the case of no iCloud account, and observe account changes.
- [Interactive widgets](wiki/interactive-widgets.md) (updated): A Button or Toggle in a widget runs an App Intent, and the widget then reloads its timeline. The book's sample keeps its counter in an app group's shared defaults.
- [Keychain storage](wiki/keychain.md): Store passwords, keys and other credentials in the keychain with SecItemAdd, and report the error when a write fails.
- [Language identification with Natural Language](wiki/nllanguagerecognizer.md): Feed text to NLLanguageRecognizer and show the language it identifies under a readable Locale name.
- [Live Text with ImageAnalysisInteraction](wiki/imageanalysisinteraction.md): Add an image analysis interaction to an image view, analyze the image and assign the result to get Live Text, subject lifting and Visual Lookup.
- [Loading and showing Live Photos](wiki/phlivephotoview.md) (updated): Filter the system picker to Live Photos, load the result through its item provider and show it in PHLivePhotoView, wrapped in a representable for SwiftUI.
- [Local notifications and triggers](wiki/local-notifications.md) (updated): Build content, pick a time-interval, calendar or location trigger, wrap both in a request and add it to the notification center.
- [Look Around previews](wiki/lookaroundpreview.md): Request a Look Around scene for the selected place and show it in a LookAroundPreview, which expands to full screen on tap.
- [Map search and marker selection](wiki/mklocalsearch.md) (updated): Search for nearby places with MKLocalSearch, show the results as markers and bind the map's selection to the chosen item.
- [NSItemProvider](wiki/nsitemprovider.md) (updated): An item provider promises data in one or more type identifiers and delivers it only when asked. Drag and drop, extensions and pickers all hand you one.
- [NSUserActivity](wiki/nsuseractivity.md) (updated): One object behind state restoration, Handoff, Spotlight and new windows. Declare its types in Info.plist, keep the payload to identifiers, and consider a version number.
- [PKCanvasView and PKToolPicker](wiki/pkcanvasview.md) (updated): Add a canvas, show the tool picker by making the canvas first responder, and add your own undo and redo buttons in compact size classes.
- [ProcessInfo](wiki/processinfo.md) (updated): ProcessInfo reports Low Power Mode, the thermal state and environment variables. Wrap it in one observable object that serves UIKit and SwiftUI.
- [Reading the interface style](wiki/interface-style.md) (updated): Read light or dark from the trait collection in UIKit and from colorScheme in SwiftUI, and expect the style to flip when the app goes to the background.
- [Scenes in SwiftUI](wiki/multiple-windows-swiftui.md) (updated): An App is made of scenes. A WindowGroup can open many windows, a Window only one, and openWindow opens the group whose value type matches.
- [Scenes in UIKit](wiki/multiple-windows-uikit.md) (updated): Declare the scene manifest, return a scene configuration, build the window in the scene delegate, and open more windows with an activation request and a user activity.
- [SFSafariViewController](wiki/sfsafariviewcontroller.md) (updated): Create it with a URL and an optional configuration, tint its bars, prewarm slow sites, and wrap it in a representable for SwiftUI.
- [Smart Stack relevance](wiki/smart-stack-relevance.md) (updated): Raise a widget's rank in Smart Stacks by donating intents, declaring relevant intents for a time or place, and scoring timeline entries.
- [Sound classification](wiki/snclassifysoundrequest.md): Run SNClassifySoundRequest over a file or a live stream and observe results with their time ranges and confidence. The built-in classifier knows over 300 sounds.
- [Speech recognition](wiki/sfspeechrecognizer.md) (updated): Feed audio buffers to a recognition request and publish the transcription. Recognition needs the user's consent and may use Apple's servers.
- [TimelineProvider and the widget building blocks](wiki/timelineprovider.md) (updated): A widget is a configuration, a SwiftUI view, an entry model and a provider that returns dated entries with a reload policy. Consider reloading only the kind that changed.
- [Transferable](wiki/transferable.md) (updated): Declare once how a model moves by copy and paste, drag and drop, the share sheet and files. List representations in order of preference: receivers take the first type they support.
- [UIActivityItemSource](wiki/uiactivityitemsource.md): In UIKit, wrap a model in an object that implements UIActivityItemSource and reports the custom type identifier to the share sheet.
- [UIApplicationShortcutItem](wiki/uiapplicationshortcutitem.md) (updated): Handle a quick action in the scene delegate twice: from the connection options at launch and from the perform-action callback while running. SwiftUI needs an adaptor.
- [UIDragInteraction and UIDropInteraction](wiki/uidraginteraction.md) (updated): A drag interaction's delegate returns drag items. A drop interaction's delegate says what it accepts, proposes an operation and loads the data.
- [UIPrintInteractionController](wiki/uiprintinteractioncontroller.md) (updated): Assign printingItem for images, URLs and data, or a print formatter for text, markup and view content, set a UIPrintInfo, then present.
- [UNUserNotificationCenter and its delegate](wiki/unusernotificationcenter.md) (updated): Set the delegate at launch, request authorization, read the payload when a notification is tapped, and implement willPresent: without it, the book says, nothing shows.
- [Vision requests and bounding boxes](wiki/vnimagerequesthandler.md) (updated): Create a handler, perform the requests, check for errors and hop to the main queue. Convert normalized bounding boxes, which start at the lower left, to view coordinates.
- [Where launches and hand-ins arrive](wiki/scene-entry-points.md) (updated): Each way into the app and the callback that receives it: restored state, Handoff, URLs, AirDrop files, quick actions, Spotlight taps and CloudKit shares.
- [Wrapping UIKit controllers and views for SwiftUI](wiki/uiviewcontrollerrepresentable.md) (updated): Where SwiftUI has no native view, wrap the UIKit one in a representable and receive delegate callbacks through a coordinator.

#### Playbooks

- [Add a widget](wiki/add-a-widget.md) (updated): From an empty extension to a shipped widget: entry model, provider and reload policy, a view per family, shared data, interactivity, then a callout so users find it.
- [Choose and build a deep-link strategy](wiki/deep-linking.md) (updated): Use a custom scheme for deep links only and Universal Links when the link must also work on the web. Validate every URL before you navigate, and test with simctl.
- [Let people share and export content](wiki/share-content.md) (updated): Pick the route for each case: share sheet, AirDrop of a custom model, drag and drop, printing, a share extension. Make a custom model Codable and tie it to its type first.
- [Polish an app for iPad](wiki/polish-for-ipad.md) (updated): From a scaled-up iPhone app to a real iPad app: adaptive layout, sidebar navigation, inline editing, keyboard shortcuts, pointer effects, windows, drag and drop.
- [Route every entry point through one function](wiki/route-user-activities.md) (updated): State restoration, Handoff, Spotlight, URLs and quick actions all end at the same screens. Validate each input, then navigate through shared routing code at scene connect and continue time.
- [Surface app content across the system](wiki/surface-app-content.md) (updated): Match each kind of content to a surface: Spotlight for things to find, App Shortcuts for actions, widgets for glanceable state, quick actions for frequent tasks.
- [Sync data with CloudKit](wiki/sync-data-with-cloudkit.md) (updated): The steps for a sync layer, with CKSyncEngine or by hand: container and zone, a model mapped to records, sending and fetching changes, account handling.

#### Checklists

- [CloudKit sync checklist](wiki/cloudkit-sync-checklist.md) (updated): Checks for a sync layer: schema deployed to production, account states handled, tokens saved, zones created, deletions explicit, a local export available.
- [Dark Mode checklist](wiki/dark-mode-checklist.md) (updated): Checks for both appearances: semantic colors, asset variants for custom colors and images, contrast, elevation, materials and live switching.
- [iPad readiness checklist](wiki/ipad-readiness-checklist.md) (updated): Checks for iPad: no idiom checks, layouts that survive narrow windows, discoverable shortcuts, focus and pointer behavior, multi-window state, drops accepted.
- [Notification checklist](wiki/notification-checklist.md) (updated): Checks for notifications: permission asked in context, taps routed from the payload, the banner allowed in willPresent, correct interruption level, a settings link, payloads tested.
- [Privacy and security checklist](wiki/privacy-and-security-checklist.md) (updated): Checks: permissions re-checked on use, tracking explained and switchable, content types on inputs, secrets in the keychain, sensitive screens gated, URLs validated.
- [Widget checklist](wiki/widget-checklist.md) (updated): Checks for a widget: content is glanceable, reloads respect the budget, every supported family has a layout, signed-out and empty states exist, users are told it exists.

#### Tools

- [Testing App Clips and their size](wiki/app-clip-testing-and-size.md) (updated): Run the clip target with a test URL in an environment variable or a Local Experience, check the association file with SWCutil, and export a size report.

### Tooling

#### Hubs

- [Developer tooling](wiki/developer-tooling.md): Map of the tool pages: launch arguments, environment variables, schemes, simctl, vmmap, plutil, and the testing and profiling tools from the other books.

#### Topics

- [Focus for side projects](wiki/focus-for-side-projects.md): Three habits for finishing a project next to a job: believe slow progress counts, set your own deadlines, and do the task you like least first.

#### API pages

- [Info.plist keys](wiki/info-plist-keys.md) (updated): The lesser-known Info.plist keys from the Journal, each with its type and purpose, plus pointers to the keys other pages require.

#### Tools

- [Accessibility Inspector](wiki/accessibility-inspector.md) (updated): The macOS tool that inspects a running app on the Simulator or a device: read an element's accessibility values, hear what VoiceOver would say, perform its actions.
- [Accessibility shortcuts for testing](wiki/accessibility-shortcuts.md) (updated): Map a triple press of the side button to the features you test most, add the accessibility controls to Control Center, and toggle settings by voice.
- [Auditing a screen with Accessibility Inspector](wiki/accessibility-inspector-audit.md): Run Audit on each screen and fix what it lists, such as missing Big Three values, low contrast and text that does not scale. Narrow the categories when you test one concern.
- [Development assets](wiki/development-assets.md): Put preview images, mock JSON and test files in a development asset catalog. Xcode leaves it out of archives, so none of it ships.
- [Environment variables](wiki/environment-variables.md): Name and value pairs in a scheme, read through ProcessInfo. Use Apple's diagnostic variables and your own flags to force paid features or demo data.
- [Launch arguments](wiki/launch-arguments.md) (updated): Dash-prefixed arguments in a scheme override user defaults for one run. The book's list covers localization, focus debugging and trait logging.
- [Measuring launch time](wiki/measuring-launch-time.md) (updated): Measure Release builds, if you can on an old, a common and a Pro device and in Airplane Mode, with the XCTest launch metric, Organizer, the App Launch template and MetricKit.
- [plutil](wiki/plutil.md): Convert a property list to JSON, XML, binary or a Swift dictionary, edit keys from the command line, and lint the file afterwards.
- [simctl](wiki/simctl.md) (updated): Drive the Simulator from Terminal: record video, take screenshots, open URLs to test deep links, send push payloads, install and launch apps.
- [Testing App Clips and their size](wiki/app-clip-testing-and-size.md) (updated): Run the clip target with a test URL in an environment variable or a Local Experience, check the association file with SWCutil, and export a size report.
- [Testing Dynamic Type](wiki/dynamic-type-testing.md) (updated): Check the smallest and largest sizes with Xcode's Environment Overrides, the Control Center text size control and previews of every size category.
- [Testing other languages and regions](wiki/testing-localization.md) (updated): Preview both layout directions, pass language and locale launch arguments, and keep a scheme per region so testing another territory is one click.
- [Toggling accessibility settings from the Mac](wiki/accessibility-inspector-settings.md) (updated): The Inspector's Settings mode switches device accessibility settings and the Dynamic Type size while the app runs, so you can test each condition quickly.
- [vmmap](wiki/vmmap.md): Run vmmap --summary on a memory graph to see memory by region, and look at dirty and swapped sizes. The book uses it to find an image that was not downsampled.
- [Xcode schemes](wiki/xcode-schemes.md) (updated): A scheme stores settings per action: build, run, test, profile, analyze, archive. Extra schemes can cover a language you test, each store you ship to, or a team's streamlined setup.

### General

#### Topics

- [What the book covers and what it leaves out](wiki/book-scope.md) (updated): The five parts, the standard chapter layout, and the frameworks the book does not cover at all (ARKit, CarPlay, HomeKit, Apple Pay and others). Say so when a question falls outside.

## Source cards

One card per chapter, with its summary, takeaways and section map.

### Introduction · pp.1-15

- [intro-welcome](sources/intro-welcome.md): Welcome · pp.5-8
- [intro-how-to-use](sources/intro-how-to-use.md): How to Use These Books · pp.8-14
- [intro-scope](sources/intro-scope.md): What's Not in this Book Series · pp.14-15

### Book One: Accessibility · pp.16-386

- [a11y-mindset](sources/a11y-mindset.md): Developing an Accessibility Mindset · pp.16-21
- [a11y-basics](sources/a11y-basics.md): The 10,000 Foot View: Basics · pp.21-34
- [a11y-voiceover](sources/a11y-voiceover.md): VoiceOver · pp.34-50
- [a11y-rotor](sources/a11y-rotor.md): The Rotor Control · pp.50-76
- [a11y-actions](sources/a11y-actions.md): Custom and System Actions · pp.76-88
- [a11y-switch-control](sources/a11y-switch-control.md): The Switch Control · pp.88-99
- [a11y-voice-control](sources/a11y-voice-control.md): Voice Control · pp.99-112
- [a11y-custom-content](sources/a11y-custom-content.md): Customized Accessibility Content · pp.112-124
- [a11y-behaviors](sources/a11y-behaviors.md): Behaviors Overview · pp.124-125
- [a11y-focus](sources/a11y-focus.md): Focus · pp.126-136
- [a11y-reading](sources/a11y-reading.md): Reading Content · pp.136-152
- [a11y-images](sources/a11y-images.md): Image Adjustments · pp.152-162
- [a11y-textual-context](sources/a11y-textual-context.md): Textual Context · pp.162-172
- [a11y-navigation](sources/a11y-navigation.md): Navigation and Interactions · pp.172-191
- [a11y-dynamic-type](sources/a11y-dynamic-type.md): Dynamic Type · pp.191-227
- [a11y-adaptable](sources/a11y-adaptable.md): Adaptable Interfaces · pp.227-246
- [a11y-notifications](sources/a11y-notifications.md): Posting and Consuming Accessibility Notifications · pp.246-270
- [a11y-preferences](sources/a11y-preferences.md): User Preferences in SwiftUI · pp.270-289
- [a11y-convenience](sources/a11y-convenience.md): Convenience Functions · pp.289-302
- [a11y-scenarios](sources/a11y-scenarios.md): Contextual Scenarios · pp.302-318
- [a11y-swiftui](sources/a11y-swiftui.md): SwiftUI Techniques · pp.318-344
- [a11y-settings](sources/a11y-settings.md): Accessibility Settings · pp.344-355
- [a11y-assistive-access](sources/a11y-assistive-access.md): Assistive Access · pp.355-356
- [a11y-inspector](sources/a11y-inspector.md): Accessibility Inspector · pp.356-378
- [a11y-shortcuts](sources/a11y-shortcuts.md): Accessibility Shortcuts · pp.378-384
- [a11y-epilogue](sources/a11y-epilogue.md): Epilogue: Are You Done? · pp.384-386

### Book Two: Design · pp.387-605

- [design-learning](sources/design-learning.md): Can You Learn Design? · pp.387-398
- [design-your-app](sources/design-your-app.md): What, Exactly, Is Your App? · pp.398-416
- [design-scattering](sources/design-scattering.md): Embracing Scattering Thoughts · pp.416-428
- [design-fidelity](sources/design-fidelity.md): The Fidelity Problem · pp.428-438
- [design-voice](sources/design-voice.md): Finding Your App's Voice · pp.438-450
- [design-navigation](sources/design-navigation.md): Navigation · pp.450-469
- [design-bars](sources/design-bars.md): Bars · pp.469-492
- [design-modality](sources/design-modality.md): Modality · pp.492-505
- [design-feedback](sources/design-feedback.md): Feedback and Reinforcement · pp.505-520
- [design-color](sources/design-color.md): Color · pp.520-541
- [design-copy](sources/design-copy.md): Copy · pp.541-551
- [design-playfulness](sources/design-playfulness.md): Playfulness · pp.551-563
- [design-gestures](sources/design-gestures.md): Gestures · pp.563-572
- [design-devices](sources/design-devices.md): Device Considerations · pp.572-585
- [design-home](sources/design-home.md): Feeling at Home · pp.585-597
- [design-keep-or-cut](sources/design-keep-or-cut.md): Keep or Cut · pp.597-603
- [design-epilogue](sources/design-epilogue.md): Epilogue: An Endless Cycle of Tiny Improvements · pp.603-605

### Book Three: User Experience · pp.606-1011

- [ux-easy-flying](sources/ux-easy-flying.md): Easy Flying · pp.606-612
- [ux-onboarding](sources/ux-onboarding.md): Onboarding · pp.612-627
- [ux-launch-time](sources/ux-launch-time.md): Launch Time · pp.627-641
- [ux-on-demand-resources](sources/ux-on-demand-resources.md): On-Demand Resources · pp.641-653
- [ux-scrolling](sources/ux-scrolling.md): Scrolling Performance · pp.653-675
- [ux-quick-look](sources/ux-quick-look.md): Quick Look Preview · pp.675-688
- [ux-purchases](sources/ux-purchases.md): In-App Purchases and Subscriptions · pp.688-706
- [ux-search](sources/ux-search.md): Search · pp.706-722
- [ux-loading-states](sources/ux-loading-states.md): Loading States · pp.722-736
- [ux-state-restoration](sources/ux-state-restoration.md): State Restoration · pp.736-752
- [ux-transitions](sources/ux-transitions.md): Custom View Controller Transitions · pp.752-774
- [ux-localization](sources/ux-localization.md): Localization and Internationalizations · pp.774-791
- [ux-micro-animations](sources/ux-micro-animations.md): Micro Animations · pp.791-802
- [ux-haptics](sources/ux-haptics.md): Haptics · pp.802-812
- [ux-undo](sources/ux-undo.md): Undo and Redo · pp.812-831
- [ux-context-menus](sources/ux-context-menus.md): Context Menus · pp.831-856
- [ux-reloading-data](sources/ux-reloading-data.md): Reloading Data · pp.856-877
- [ux-keyboards](sources/ux-keyboards.md): Leveraging Hardware Keyboards · pp.877-897
- [ux-pointer](sources/ux-pointer.md): The Pointer on iPadOS · pp.897-913
- [ux-handoff](sources/ux-handoff.md): Handoff · pp.913-924
- [ux-text](sources/ux-text.md): Text that Works · pp.924-945
- [ux-sf-symbols](sources/ux-sf-symbols.md): SF Symbols · pp.945-968
- [ux-data-io](sources/ux-data-io.md): Getting Data In and Out · pp.968-987
- [ux-controllers](sources/ux-controllers.md): Controller Considerations · pp.987-999
- [ux-website](sources/ux-website.md): Your App's Website · pp.999-1010
- [ux-epilogue](sources/ux-epilogue.md): Epilogue: The Feeling of Feeling Right · pp.1010-1011

### Book Four: iOS Technologies and Frameworks · pp.1012-1420

- [tech-heart](sources/tech-heart.md): The Heart of iOS · pp.1012-1018
- [tech-app-clips](sources/tech-app-clips.md): App Clips · pp.1018-1031
- [tech-airprint](sources/tech-airprint.md): AirPrint · pp.1031-1042
- [tech-airdrop](sources/tech-airdrop.md): AirDrop · pp.1042-1055
- [tech-cloudkit](sources/tech-cloudkit.md): CloudKit · pp.1055-1078
- [tech-cksyncengine](sources/tech-cksyncengine.md): CKSyncEngine · pp.1078-1102
- [tech-dark-mode](sources/tech-dark-mode.md): Dark Mode · pp.1102-1115
- [tech-drag-and-drop](sources/tech-drag-and-drop.md): Drag and Drop · pp.1115-1140
- [tech-low-power](sources/tech-low-power.md): Reacting to Low Power Mode · pp.1140-1149
- [tech-live-photos](sources/tech-live-photos.md): Live Photos · pp.1149-1163
- [tech-machine-learning](sources/tech-machine-learning.md): Machine Learning · pp.1163-1188
- [tech-maps](sources/tech-maps.md): Maps · pp.1188-1205
- [tech-scenes](sources/tech-scenes.md): Multiple Windows and Scenes · pp.1205-1222
- [tech-notifications](sources/tech-notifications.md): Notifications · pp.1222-1239
- [tech-pencilkit](sources/tech-pencilkit.md): PencilKit · pp.1239-1257
- [tech-security](sources/tech-security.md): Security and Privacy · pp.1257-1275
- [tech-safari](sources/tech-safari.md): Safari Services · pp.1275-1291
- [tech-siri-shortcuts](sources/tech-siri-shortcuts.md): Siri Shortcuts · pp.1291-1308
- [tech-extensions](sources/tech-extensions.md): Share and Action Extensions · pp.1308-1325
- [tech-spotlight](sources/tech-spotlight.md): Spotlight Search · pp.1325-1338
- [tech-quick-actions](sources/tech-quick-actions.md): Quick Actions · pp.1338-1356
- [tech-visionkit](sources/tech-visionkit.md): VisionKit · pp.1356-1378
- [tech-widgetkit](sources/tech-widgetkit.md): WidgetKit · pp.1378-1406
- [tech-url-schemes](sources/tech-url-schemes.md): URL Schemes · pp.1406-1419
- [tech-epilogue](sources/tech-epilogue.md): Always Onward · pp.1419-1420

### The Journal: Quick Tips from over a Decade of iOS Development · pp.1421-1461

- [journal-intro](sources/journal-intro.md): Preface · pp.1421-1422
- [journal-environment](sources/journal-environment.md): Environment Variables and Launch Arguments · pp.1422-1430
- [journal-plist-keys](sources/journal-plist-keys.md): Property List Keys · pp.1430-1435
- [journal-simctl](sources/journal-simctl.md): simctl · pp.1435-1440
- [journal-vmmap](sources/journal-vmmap.md): vmmap · pp.1440-1444
- [journal-plutil](sources/journal-plutil.md): plutil · pp.1445-1448
- [journal-schemes](sources/journal-schemes.md): Leveraging Schemes · pp.1448-1453
- [journal-assets](sources/journal-assets.md): Development Assets · pp.1453-1456
- [journal-focus](sources/journal-focus.md): How to Focus · pp.1456-1461
<!-- /generated:index -->
