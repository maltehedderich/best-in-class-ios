---
type: hub
title: User experience
summary: "Map of the UX pages: launch and onboarding, performance, loading and empty states, search, motion, undo, menus, text, iPad input, continuity, localization."
aliases: [UX, Book Three, app feel, snappy]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-easy-flying pp.606-612, ux-epilogue pp.1010-1011]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# User experience

Book Three treats user experience as how an app feels rather than how it looks: whether it is snappy, whether things work without thought, and whether people trust it to do what they expect [@ux-easy-flying p.607]. Unlike the design book it is technical, and it ties each goal to Apple APIs, such as deferring network requests or fetching large assets with on-demand resources [@ux-easy-flying pp.609-610]. The pages here cover the first launch, performance, the states of a screen, feedback, menus and text, iPad input, continuity, sharing and localization.

## Start here

| If you need to… | Read |
|---|---|
| build the first launch: onboarding, login, paywall | [Build the first-run experience](first-run-experience.md) |
| add a paywall or review a purchase flow | [Add a paywall](add-a-paywall.md) · [Paywall checklist](paywall-checklist.md) |
| review launch and scrolling performance | [Launch and scrolling performance checklist](performance-checklist.md) |
| finish a list screen: loading, empty state, search, menus | [Polish a list screen](polish-a-list-screen.md) |
| route restored state, Handoff, Spotlight, URLs and quick actions | [Route every entry point through one function](route-user-activities.md) |
| localize the app, or review a language before it ships | [Localize an app](localize-an-app.md) · [Localization checklist](localization-checklist.md) |
| make the app launch faster | [Launch time](launch-time.md) |
| fix a list that stutters | [Scrolling performance](scrolling-performance.md) |
| show progress while something loads | [Loading states](loading-states.md) |
| reopen where the user left off | [State restoration](state-restoration.md) |
| add undo and redo | [Undo and redo](undo-and-redo.md) |
| add a context menu | [Context menus](context-menus.md) |

## Pages

### First run and launch

- [Build the first-run experience](first-run-experience.md): the first launch from icon tap to first value, step by step
- [Onboarding](onboarding.md): show just enough, keep it quick, let people skip it · [Showing onboarding once](onboarding-state.md)
- [Deferring sign-up and login](deferred-login.md): let people in before you ask for an account
- [Launch time](launch-time.md): about 400 ms to the first interactive view · [The phases of a cold launch](cold-launch-phases.md) · [Measuring launch time](measuring-launch-time.md)
- [On-demand resources](on-demand-resources.md): download what the first launch does not need · [NSBundleResourceRequest](nsbundleresourcerequest.md)

### Purchases and the app's website

- [When to show the paywall](paywall-timing.md): not at launch; in place, after onboarding or after metered use · [Add a paywall](add-a-paywall.md)
- [Paywall design](paywall-design.md): sell the value, honestly, in the app's voice · [Paywall checklist](paywall-checklist.md)
- [Refunds, subscription status and trial timelines](subscription-management.md): purchase information inside the app
- [The app's website](app-website.md): voice, press kit, Open Graph tags and a Smart Banner

### Performance

- [Scrolling performance](scrolling-performance.md): meet the frame deadline, keep the main thread free · [Launch and scrolling performance checklist](performance-checklist.md)
- [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md): prepare cells early, use lazy stacks
- [Cell layout cost and blended layers](cell-layout-and-blending.md): Auto Layout first, cached heights, opaque views
- [Image decoding and downsampling](image-downsampling.md): decoded size follows pixels; shrink to the view

### Loading, empty states and search

- [Loading states](loading-states.md): informative, sensible, truthful feedback · [Loading controls](loading-controls.md) · [Progress, ProgressView and UIProgressView](progress.md)
- [Reloading data](reloading-data.md): a short, quiet change from old to new content · [Animating list updates](animated-list-updates.md)
- [Empty states](empty-states.md): hint at what will appear, offer an action
- [Search](search.md): where search goes and its standard parts · [Search tokens, scopes, suggestions and filters](search-refinements.md)
- [Polish a list screen](polish-a-list-screen.md): a list from working to finished, step by step

### Feedback, motion and undo

- [Micro animations](micro-animations.md): short animations tied to an event
- [Haptics](haptics.md): impact, notification and selection, used sparingly · [Feedback generators](haptic-feedback-generators.md)
- [Undo and redo](undo-and-redo.md): the system entry points and named actions · [UndoManager](undomanager.md)

### Presentation and conventions

- [Modal presentation styles](modal-presentation-styles.md): sheet, full screen, popover and how each is dismissed
- [Half-height sheets and detents](sheets-and-detents.md): a sheet that stops halfway
- [Custom view controller transitions](custom-view-controller-transitions.md): only when stock styles cannot do it · [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md) · [UIPresentationController](uipresentationcontroller.md) · [Transition coordinator](uiviewcontrollertransitioncoordinator.md)
- [Status bar and home indicator preferences](system-chrome-preferences.md): override, then ask for an update
- [Breaking conventions tactfully](breaking-conventions.md): when to leave a standard pattern

### Menus and text

- [Context menus](context-menus.md): a few high-value actions, as shortcuts to actions people can also reach elsewhere · [Context menu previews](context-menu-previews.md) · [UIMenu and UIAction](uimenu.md)
- [Pull-down buttons](pull-down-buttons.md): actions behind a button
- [Text that works](text-principles.md): wrap, scale and use platform text features · [ViewThatFits](viewthatfits.md) · [Custom actions in the text edit menu](edit-menu-custom-actions.md)
- [Text content types](text-content-types.md): autofill, one-time codes and the right keyboard

### SF Symbols

- [SF Symbols](sf-symbols.md): treat symbols like text · [SF Symbols rendering modes](sf-symbols-rendering-modes.md) · [Variable-value symbols](sf-symbols-variable-value.md) · [symbolEffect and magic replace](symboleffect.md)

### iPad input

- [Hardware keyboard support](hardware-keyboard-support.md): discoverable shortcuts and key conventions · [UIKeyCommand and the menu builder](uikeycommand.md) · [keyboardShortcut](keyboardshortcut.md)
- [Keyboard focus and selection](keyboard-focus-navigation.md): selection that follows focus
- [Pointer support](pointer-support.md): the right effect for each control · [UIPointerInteraction](uipointerinteraction.md) · [Band selection](band-selection.md)
- [Polish an app for iPad](polish-for-ipad.md): from a scaled-up iPhone app to an iPad app · [iPad readiness checklist](ipad-readiness-checklist.md)

### Continuity and entry points

- [State restoration](state-restoration.md): reopen where the user left off · [State restoration in UIKit](state-restoration-uikit.md) · [State restoration in SwiftUI](state-restoration-swiftui.md)
- [Handoff](handoff.md): continue the main flow on another device · [NSUserActivity](nsuseractivity.md)
- [Where launches and hand-ins arrive](scene-entry-points.md): each way in and its callback · [Route every entry point through one function](route-user-activities.md)
- [Universal Links and the site association file](universal-links.md): links to your site that open the app · [Choose and build a deep-link strategy](deep-linking.md)

### Files, data and sharing

- [Quick Look](quick-look.md): preview files instead of an error · [QLPreviewController and quickLookPreview](qlpreviewcontroller.md)
- [Data import and export](data-import-and-export.md): people own their data · [Transferable](transferable.md) · [Content types and custom UTTypes](uttype.md)
- [The share sheet](share-sheet.md): the system sheet behind the share glyph · [Let people share and export content](share-content.md)

### Localization

- [Internationalization](internationalization.md): design for a global audience from the start · [Localize an app](localize-an-app.md) · [Localization checklist](localization-checklist.md)
- [Text direction and length across languages](text-direction-and-length.md): natural alignment, room to grow · [Testing other languages and regions](testing-localization.md)
- [Measurement and MeasurementFormatter](measurement.md): units that follow the locale
- [Color meaning across cultures](cultural-color-meaning.md): check meaningful colors per territory

## Principles

- User experience is how an app feels: it is snappy, things work without people having to think, and people trust it to do what they need. [@ux-easy-flying p.607]
- Design and user experience are separate topics that are closely related, and an app needs both. For a splash screen, design decides the layout, fonts and colors; user experience keeps it snappy, informative and out of the way. [@ux-easy-flying p.608]
- Good experience comes from the right APIs used the right way at the right time: making a screen snappy or deferring its network request is quickly a technical question. [@ux-easy-flying pp.609-610]
- People sense a good experience even when they cannot say why, and a poor one stands out. [@ux-easy-flying p.612]
- Watch for small "paper cut" flaws. Sometimes a simple platform control feels much better than a customized one; sometimes a little flair is exactly what part of the app needs. [@ux-epilogue p.1011]
- Keep the person using the app at the center: learn who they are and what they are after, and let their feedback guide decisions. [@ux-epilogue p.1011]

## Related

- [What the book covers and what it leaves out](book-scope.md): UX topics and frameworks outside the book
- [Design](design.md): how the app looks, the other half of the same screens
- [Accessibility](accessibility.md): VoiceOver, Dynamic Type and the settings that the UX pages lean on
- [iOS technologies and frameworks](technologies.md): widgets, notifications, CloudKit and the system surfaces
- [iPad](ipad.md): everything the book says about iPad, keyboard and pointer included
- [Developer tooling](developer-tooling.md): schemes, simctl and the profiling tools used for launch and scrolling
