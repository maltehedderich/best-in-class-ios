---
type: hub
title: iPad
summary: "Everything the book says about iPad in one place: layout and navigation, less modality, keyboard and pointer, multiple windows, drag and drop, Apple Pencil."
aliases: [iPadOS, iPad app, tablet]
domains: [design, ux, technologies]
frameworks: []
platforms: [ipad]
sources: [design-devices pp.578-583, design-your-app pp.414-415]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# iPad

The book has no iPad volume: its iPad advice is spread over the design, user experience and technologies books, from layout and navigation to the hardware keyboard, the pointer, windows, drag and drop and Apple Pencil. Its stance is that nearly every app should ship on iPad [@design-your-app p.414], and that a universal app is only the baseline: iPad design is often overlooked and deserves its own care [@design-devices p.578]. This hub lists every iPad-only page, and the pages for both devices that matter most on iPad.

## Start here

| If you need to… | Read |
|---|---|
| turn a scaled-up iPhone app into an iPad app, step by step | [Polish an app for iPad](polish-for-ipad.md) |
| review an iPad build before it ships | [iPad readiness checklist](ipad-readiness-checklist.md) |
| decide what changes between the iPhone and the iPad design | [Designing for iPad](ipad-design.md) |
| replace an `== .pad` check with something that survives Slide Over | [Adapt with size classes, not device checks](size-classes.md) |
| show a sidebar at full width and a tab bar in a narrow window | [Navigation on iPad](navigation-on-ipad.md) |
| plan the whole navigation, iPad included | [Choose navigation and bars for an app](choose-navigation-and-bars.md) |
| replace a modal or popover with inline content | [Reducing modality on iPad](reducing-modality-on-ipad.md) |
| add keyboard shortcuts that show up when people hold Command | [Hardware keyboard support](hardware-keyboard-support.md) |
| let the arrow keys move through a list | [Keyboard focus and selection](keyboard-focus-navigation.md) |
| give a custom control the right pointer effect | [Pointer support](pointer-support.md) |
| let people open a second window of the app | [Multiple windows](multiple-windows.md) |
| accept a photo or text dragged in from another app or window | [Drag and drop](drag-and-drop.md) |

## Pages

### Design and layout

- [Designing for iPad](ipad-design.md): iPad as its own design, multitasking and limited space · [Polish an app for iPad](polish-for-ipad.md) · [iPad readiness checklist](ipad-readiness-checklist.md)
- [Adapt with size classes, not device checks](size-classes.md): branching on the room the app has · [ViewThatFits](viewthatfits.md)
- [Reducing modality on iPad](reducing-modality-on-ipad.md): inline editing and information that stays on screen · [Modal presentation styles](modal-presentation-styles.md): popovers and form sheets, which differ on iPad
- [Text direction and length across languages](text-direction-and-length.md): a readable line width, which matters most on iPad

### Navigation

- [Navigation on iPad](navigation-on-ipad.md): a split view at regular width, a tab bar at compact width · [Sidebars](sidebars.md): the split view's navigation list
- [Tab bars](tab-bars.md): the compact-width fallback · [Toolbars](toolbars.md): where actions go at each size class · [Choose navigation and bars for an app](choose-navigation-and-bars.md)

### Hardware keyboard

- [Hardware keyboard support](hardware-keyboard-support.md): shortcuts, the Command overlay and the key conventions · [UIKeyCommand and the menu builder](uikeycommand.md) · [keyboardShortcut](keyboardshortcut.md)
- [Keyboard focus and selection](keyboard-focus-navigation.md): arrow keys in lists, the focus halo and focus debugging · [Launch arguments](launch-arguments.md): the focus debugger overlay

### Pointer

- [Pointer support](pointer-support.md): the pointer audit and the highlight, lift and hover effects · [UIPointerInteraction](uipointerinteraction.md) · [Band selection](band-selection.md)
- [Micro animations](micro-animations.md): animations that answer a pointer hover
- [Context menus](context-menus.md): opened by a right-click on iPad; the "Open in a New Window" item is on [Multiple windows](multiple-windows.md)

### Multiple windows

- [Multiple windows](multiple-windows.md): windows as independent scenes, per-window state, ways to open one · [Scenes in UIKit](multiple-windows-uikit.md) · [Scenes in SwiftUI](multiple-windows-swiftui.md)
- [State restoration](state-restoration.md): reopening each scene where the user left it · [Where launches and hand-ins arrive](scene-entry-points.md): the scene delegate as the plug-in point
- [QLPreviewController and quickLookPreview](qlpreviewcontroller.md): Quick Look, which opens previews in a prominent window

### Drag and drop

- [Drag and drop](drag-and-drop.md): move, copy and reorder between windows and apps · [Drag and drop in SwiftUI](drag-and-drop-swiftui.md) · [UIDragInteraction and UIDropInteraction](uidraginteraction.md) · [Drag and drop in table and collection views](table-view-drag-and-drop.md)
- [Spring loading](spring-loading.md): navigating while a drag is in progress

### Apple Pencil

- [PencilKit](pencilkit.md): the canvas, the tool picker and what you still handle · [PKCanvasView and PKToolPicker](pkcanvasview.md) · [Apple Pencil interactions](apple-pencil-interactions.md): Pencil-only drawing, double tap and Scribble

### Other iPad details

- [AirPrint](airprint.md): presenting the print controller on iPad, and ⌘P
- [Haptics](haptics.md): why an iPad guard skips game controllers
- [Info.plist keys](info-plist-keys.md): keys that apply to iPad only
- [Status bar and home indicator preferences](system-chrome-preferences.md): the multitasking indicator

## Principles

- Ship on iPad, nearly always: if not in the first version, then shortly after. Auto Layout, SwiftUI and UIKit make iPadOS support easier than it has ever been. [@design-your-app p.414]
- The author encourages holding off the iPadOS release until its design is intentional; a universal app on its own is only the baseline. [@design-devices p.578]
- Use the room: consider editing data inline instead of presenting a view, and consider keeping information on screen instead of in a popover, which the author recommends where it can be done tactfully. [@design-devices pp.579-580]
- On iPhone people want to see or do something quickly; on iPad they want to see and do more, often with a keyboard, a mouse or Apple Pencil. Optimize for that. [@design-devices p.580]
- Design for "a lot of space" and "limited space", not for iPhone and iPad: multitasking brings the "iPhone" design to iPad, and size classes express the same idea in code. [@design-devices pp.581-583]
- Flatten navigation: saving taps is one of the highest-impact changes a design can make. [@design-devices p.583]

## Since the book

- **iPadOS 26:** People choose full-screen or windowed apps; windowed apps resize freely, two apps can tile side by side, and Slide Over remains as one window kept on top. Opting out with `UIRequiresFullScreen` is deprecated, so every iPad layout must handle any window size. ([Apple: Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking), [Apple: UIRequiresFullScreen](https://developer.apple.com/documentation/bundleresources/information-property-list/uirequiresfullscreen), [Apple Support: Change the layout of windows on iPad](https://support.apple.com/guide/ipad/change-the-layout-of-windows-ipadfe7c65e9/27/ipados/27), checked 2026-12-01)

## Related

- [Design](design.md): the design book, where layout, navigation and modality live
- [User experience](user-experience.md): the user experience book, with the keyboard, pointer and context menu chapters
- [iOS technologies and frameworks](technologies.md): the technologies book, with windows, drag and drop and PencilKit
- [Accessibility](accessibility.md): keyboard and pointer input meet the accessibility behaviors
- [Accessibility focus](accessibility-focus.md): the focus of assistive technologies, apart from keyboard focus
- [What the book covers and what it leaves out](book-scope.md): the frameworks and topics the book does not cover
