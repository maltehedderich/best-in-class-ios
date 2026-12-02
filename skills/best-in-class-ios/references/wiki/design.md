---
type: hub
title: Design
summary: "Map of the design pages: defining the app, sketching and fidelity, voice and copy, navigation, bars, modality, color, gestures and device fit."
aliases: [Book Two, UI design, visual design, app design, design versus user experience]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-learning pp.395-398, design-home pp.585-586]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Design

Book Two is about how an app looks and how that look backs up the app's goal; how the app feels and works is user experience, which gets a book of its own [@design-learning pp.395-396]. It moves from starting the design process, through shaping an idea into something buildable, to designing for iOS in particular: navigation, the platform's rules, and when to break them [@design-learning p.397]. Near its end, the book brings this together under one idea, an app that feels at home on iOS [@design-home pp.585-586].

## Start here

| If you need to… | Read |
|---|---|
| design a new app from nothing | [Start an app design from nothing](start-an-app-design.md) |
| plan an app's navigation and bars | [Choose navigation and bars for an app](choose-navigation-and-bars.md) |
| turn an iPhone app into a real iPad app | [Polish an app for iPad](polish-for-ipad.md) |
| review a screen or a flow | [Design review checklist](design-review-checklist.md) |
| check a mockup before it is built | [Stress-test a design against real data](design-robustness-checklist.md) |
| review the text of a screen | [Copy review checklist](copy-review-checklist.md) |
| check both appearances | [Dark Mode checklist](dark-mode-checklist.md) |
| check an app before it ships on iPad | [iPad readiness checklist](ipad-readiness-checklist.md) |
| decide whether to present a screen modally | [Modality](modality.md) |
| pick the colors of a screen | [Color starts with typography](color-hierarchy.md) |
| give the app a consistent tone | [App voice](app-voice.md) |
| add a gesture | [Gesture design](gesture-design.md) |

## Pages

### From idea to design

- [Learning design](learning-design.md): design can be learned like programming; the author's route via the HIG and apps he liked; revise often
- [App mission statement](app-mission-statement.md): one sentence for the one thing the app does
- [Target audience and positioning](target-audience.md): who the app is for, how it stands out, which apps to learn from
- [Scoping version one](version-one-scope.md): now, later and never; cut features, never quality
- [Sketching flows at low fidelity](flow-sketching.md): every version-one screen on paper, quickly, for the flow
- [High or low fidelity](high-or-low-fidelity.md): a design file up front or the look found in code · [Stress-test a design against real data](design-robustness-checklist.md)
- [Keep or cut](keep-or-cut.md): what serves the mission statement stays, the rest goes
- [Start an app design from nothing](start-an-app-design.md): the whole sequence as steps

### Voice, copy and delight

- [App voice](app-voice.md): one tone, from audience and purpose, everywhere · [Voice types](voice-types.md)
- [Interface copy](interface-copy.md): write for the audience, verbs on controls, one or two sentences · [Copy review checklist](copy-review-checklist.md)
- [Dates, numbers and plurals in copy](formatting-dates-numbers-plurals.md): formats by context, wording that agrees with the count
- [Playfulness](playfulness.md): small optional delights that stay out of the way
- [Feedback and reinforcement](feedback-and-reinforcement.md): confirm, inform, offer a way back; most interactions need none

### Navigation and bars

- [Navigation structure](navigation-structure.md): hierarchical, flat or experience-driven, from the shape of the content · [Choose navigation and bars for an app](choose-navigation-and-bars.md)
- [Navigation on iPad](navigation-on-ipad.md): a split view with a sidebar at regular width, tabs at compact width
- [Keeping the selected row highlighted](row-selection-on-pop.md): deselect alongside the pop · [Transition coordinator](uiviewcontrollertransitioncoordinator.md)
- [Choosing the right bar](choosing-a-bar.md): navigation, actions or filtering, each in its own bar
- [Navigation bars](navigation-bars.md): leading items, title and trailing items, kept sparse
- [Tab bars](tab-bars.md): one mode per tab, an image and a title, fewer than five
- [Sidebars](sidebars.md): the navigation list of a split view on large screens
- [Toolbars](toolbars.md): high-impact actions for what is on screen
- [The status bar and home indicator in design](status-bar.md): leave them alone, hide them only for media and games · [Status bar and home indicator preferences](system-chrome-preferences.md)
- [Bar materials and appearance](bar-material-appearance.md): when a bar shows its background material
- [Spring loading](spring-loading.md): navigate while dragging by holding over a bar item

### Modality and presentation

- [Modality](modality.md): a short, self-contained task that differs from the current context, always with an exit
- [System modals](system-modals.md): alerts, action sheets and the share sheet
- [Modal presentation styles](modal-presentation-styles.md): sheet, full screen and popover · [UIPresentationController](uipresentationcontroller.md)
- [Half-height sheets and detents](sheets-and-detents.md): keep the content behind visible
- [Custom view controller transitions](custom-view-controller-transitions.md): only when stock styles cannot do the job · [Transitioning delegate and animators](uiviewcontrolleranimatedtransitioning.md)
- [Reducing modality on iPad](reducing-modality-on-ipad.md): inline editing instead of modals and popovers

### Color, Dark Mode and materials

- [Color starts with typography](color-hierarchy.md): text colors first, hierarchy from shades, fewer colors
- [Semantic colors](semantic-colors.md): name colors by role; system colors and asset catalog colors
- [Tint and accent color](tint-and-accent-color.md): the brand color as the app's tint
- [Color contrast](color-contrast.md): check every pair in both appearances
- [Dark Mode](dark-mode.md): design both appearances from the start · [Reading the interface style](interface-style.md) · [Dark Mode checklist](dark-mode-checklist.md)
- [Materials and vibrancy](materials-and-vibrancy.md): blur for depth, vibrancy for legible text on it
- [App themes](app-themes.md): an appearance picker is not a theme; real themes are costly

### Feeling at home on iOS

- [Clarity, deference and depth](ios-design-themes.md): the three iOS themes, in that order · [Design review checklist](design-review-checklist.md)
- [Breaking conventions tactfully](breaking-conventions.md): depart only when the result is understandable and fits
- [Gesture design](gesture-design.md): no gesture-only actions, hands off the system's edge gestures
- [Safe areas](safe-area.md): keep content clear of the notch, Dynamic Island and home indicator

### Devices and iPad

- [Designing for iPad](ipad-design.md): its own design, not an enlarged iPhone layout · [Polish an app for iPad](polish-for-ipad.md) · [iPad readiness checklist](ipad-readiness-checklist.md)
- [Adapt with size classes, not device checks](size-classes.md): branch on the horizontal size class

### SF Symbols

- [SF Symbols](sf-symbols.md): size symbols like text and match weights · [symbolEffect and magic replace](symboleffect.md)
- [SF Symbols rendering modes](sf-symbols-rendering-modes.md): monochrome, hierarchical, palette and multicolor
- [Variable-value symbols](sf-symbols-variable-value.md): fill part of a symbol for volume, strength and progress

## Principles

- For its purposes, the book treats design and user experience as separate, closely related topics, and says an app needs both: design is how it looks and how that look serves its goal, user experience is how it feels and works. People see the relationship differently, and the book says that's okay. [@design-learning pp.395-396]
- A splash screen shows the split: its layout, fonts, colors and behavior on rotation are design; staying snappy and not stalling on a network request are user experience. [@design-learning p.396]
- The advice is opinionated, a mix of Apple designers and evangelists, the Human Interface Guidelines and the author's own views; the pages state it as rules, and the book invites you to put your own spin on it. [@design-learning p.397]
- Work in the book's order: define what you are designing, shape it into something tangible, then design it for iOS. [@design-learning p.397]
- Aim for an app that feels at home on iOS: it uses the platform's design paradigms, is easy to get around, uses system features, and people look forward to using it. [@design-home pp.585-586]
- Anyone can learn design, and it pays off: it takes bad apps to good and good apps to great. [@design-learning p.398]

## Since the book

- **iOS 26:** Apple's design language moved to Liquid Glass, a material for a functional layer of controls and navigation (tab bars, sidebars, toolbars) that floats above the content layer. Standard components from SwiftUI and UIKit adopt it automatically; custom backgrounds on bars can interfere with it. The bar, material, icon and SF Symbols pages carry the details under Since the book. ([Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)

## Related

- [What the book covers and what it leaves out](book-scope.md): the book's parts and the frameworks it does not cover
- [Accessibility](accessibility.md): Dynamic Type, contrast and assistive technologies that the design must hold up to
- [User experience](user-experience.md): how the app feels and works, the other half of the split
- [iOS technologies and frameworks](technologies.md): the frameworks behind Dark Mode, scenes and sharing
- [iPad](ipad.md): everything the book says about iPad in one place
- [Developer tooling](developer-tooling.md): Xcode and Simulator workflows for testing a design
