---
type: checklist
title: iPad readiness checklist
summary: "Checks for iPad: no idiom checks, layouts that survive narrow windows, discoverable shortcuts, focus and pointer behavior, multi-window state, drops accepted."
aliases: [iPad review, iPad QA, iPad release check]
domains: [design, ux, technologies]
frameworks: [swiftui, uikit]
platforms: [ipad]
sources: [design-devices pp.578-585, ux-keyboards pp.877-897, ux-pointer pp.897-913, tech-scenes pp.1205-1222]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# iPad readiness checklist

Run this against an iPad build, or the diff that prepares one, before the iPad release. Many items need an iPad, or the iPad Simulator, with a hardware keyboard and a pointer. Apple Pencil is not covered: see [PencilKit](pencilkit.md).

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app on an iPad or in the iPad Simulator, some with a hardware keyboard or a pointer; if you have only the code, mark them not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Layout and design

- [ ] The iPad screens have a design of their own, made on purpose, not the iPhone design released as is. [@design-devices p.578] → [Designing for iPad](ipad-design.md)
- [ ] No layout or navigation decision tests `UIDevice.current.userInterfaceIdiom == .pad`; an app on iPad is not promised a large screen. [@tech-scenes pp.1216-1217] → [Adapt with size classes, not device checks](size-classes.md)
- [ ] Views adapt to the room they get: Auto Layout rather than hard frame calculations in UIKit, `ViewThatFits` and size classes in SwiftUI. [@tech-scenes p.1217] → [Adapt with size classes, not device checks](size-classes.md)
- [ ] Layouts are specified for "a lot of space" and "limited space", not for "iPhone" and "iPad". [@design-devices p.583] → [Designing for iPad](ipad-design.md)
- [ ] **Run:** As the Slide Over app, as one side of a split and as a small window in Stage Manager, the app resizes correctly and its layout fits the window. [@design-devices pp.581-583; @tech-scenes p.1206] → [Designing for iPad](ipad-design.md) · [Multiple windows](multiple-windows.md)
- [ ] **Consider:** Names, quantities and similar data are edited in place, not in a modal view presented for the edit. [@design-devices p.579] → [Reducing modality on iPad](reducing-modality-on-ipad.md)
- [ ] **Consider:** Information that a popover shows on iPad moves to a place that stays on screen, wherever it fits tactfully; the author recommends it, as Calendar did with its list of calendars. [@design-devices pp.579-580] → [Reducing modality on iPad](reducing-modality-on-ipad.md)
- [ ] The highest-impact flows are reachable with few taps, for example from a sidebar, without crowding the screen with information. [@design-devices pp.583-584] → [Sidebars](sidebars.md)

### Hardware keyboard

- [ ] The app's main actions have keyboard shortcuts. [@ux-keyboards pp.879-881] → [Hardware keyboard support](hardware-keyboard-support.md)
- [ ] **Consider:** UIKit shortcuts are `UIKeyCommand` items in `UIMenu` objects inserted in `buildMenu(with:)`; a `keyCommands` override still works, but the author would move away from it. [@ux-keyboards pp.878-881] → [UIKeyCommand and the menu builder](uikeycommand.md)
- [ ] Every UIKit shortcut sits in a stock menu (`.edit`, `.view`, `.file` …) or in a titled `UIMenu` of the app's own. [@ux-keyboards p.880; @ux-keyboards p.891] → [UIKeyCommand and the menu builder](uikeycommand.md)
- [ ] A SwiftUI shortcut meant as a single key passes `modifiers: []`, so it does not turn into a Command shortcut such as Command-Space, the system's search. [@ux-keyboards p.883] → [keyboardShortcut](keyboardshortcut.md)
- [ ] A shortcut that is unavailable in the current state is dimmed by returning `false` from `canPerformAction(_:withSender:)`, not removed. [@ux-keyboards pp.892-893] → [UIKeyCommand and the menu builder](uikeycommand.md)
- [ ] Every `pressesBegan` and `pressesEnded` override passes the keys it does not handle on to `super`. [@ux-keyboards pp.889-890] → [UIKeyCommand and the menu builder](uikeycommand.md)
- [ ] **Consider:** No `UIKeyCommand` sets `wantsPriorityOverSystemBehavior`; the author can't think of a great reason to override the system's keys and would look for another way. [@ux-keyboards p.891] → [Hardware keyboard support](hardware-keyboard-support.md)
- [ ] **Run:** With a hardware keyboard, holding Command shows every shortcut under a category, with a title people understand; unavailable ones are dimmed. [@ux-keyboards pp.879-880; @ux-keyboards pp.892-893] → [Hardware keyboard support](hardware-keyboard-support.md)
- [ ] **Run:** Tab moves between groups of the interface, the arrow keys move within the focused area, and Return or Space selects. [@ux-keyboards p.890] → [Hardware keyboard support](hardware-keyboard-support.md)

### Keyboard focus

- [ ] **Consider:** Table and collection views that people move through with the arrow keys set `allowsFocus` and `selectionFollowsFocus`, one way the book shows to support the arrow keys. [@ux-keyboards p.886] → [Keyboard focus and selection](keyboard-focus-navigation.md)
- [ ] Where selection follows focus, the code that opens an item sits in `tableView(_:performPrimaryActionForRowAt:)`, not in `didSelectRowAt`. **Not in the book:** the collection view counterpart; see the bullet on the linked page. [@ux-keyboards pp.886-887] → [Keyboard focus and selection](keyboard-focus-navigation.md)
- [ ] **Run:** Arrowing through a list moves the selection without opening anything; the enter key opens the selected row. [@ux-keyboards pp.886-887] → [Keyboard focus and selection](keyboard-focus-navigation.md)
- [ ] **Run:** The focus halo fits the shape of each focused view, such as one with a 20-point corner radius. [@ux-keyboards p.893] → [Keyboard focus and selection](keyboard-focus-navigation.md)
- [ ] **Run:** With the focus debugger launch argument on, holding Option shows a tab order that makes sense. [@ux-keyboards p.895] → [Keyboard focus and selection](keyboard-focus-navigation.md) · [Launch arguments](launch-arguments.md)

### Pointer

- [ ] **Run:** With a pointer (in Simulator, the circle button at the top right), bar button items, segmented controls and menus have comfortable padding around their effect. [@ux-pointer p.901; @ux-pointer pp.911-912] → [Pointer support](pointer-support.md)
- [ ] **Run:** No pointer effect is wider than what the control shows, such as a full-width text control with centered text. [@ux-pointer pp.900-901] → [Pointer support](pointer-support.md)
- [ ] **Run:** With a trackpad, scroll views respond to a two-finger pinch and table rows respond to two-finger swipes. [@ux-pointer pp.901-902] → [Pointer support](pointer-support.md)
- [ ] Each custom control has the right pointer effect, if it should have any: lift for controls that already have a background, hover for larger elements; the p.904 slide adds highlight for small elements on a transparent background. [@ux-pointer pp.902-904] → [Pointer support](pointer-support.md)
- [ ] UIKit custom views get their effect from a `UIPointerInteraction` and its delegate; buttons opt in with `isPointerInteractionEnabled` and `pointerStyleProvider`. [@ux-pointer pp.904-905] → [UIPointerInteraction](uipointerinteraction.md)
- [ ] SwiftUI controls use `.hoverEffect(.highlight)` or `.hoverEffect(.lift)`, and `.onHover` where a hover effect is needed. [@ux-pointer pp.907-908] → [Pointer support](pointer-support.md)
- [ ] Hover effects are not added to every table row or every button; the book says large buttons and rows don't really need one. [@ux-pointer p.911] → [Pointer support](pointer-support.md)
- [ ] Grids that allow multiple selection support band selection: a collection view without a list configuration implements `shouldBeginMultipleSelectionInteractionAt`, a custom grid adds a `UIBandSelectionInteraction`. [@ux-pointer pp.908-909] → [Band selection](band-selection.md)

### Windows and drag and drop

- [ ] The app supports multiple windows, unless it is one of the rare specialized apps that need the whole screen. [@tech-scenes p.1205; @tech-scenes p.1210] → [Multiple windows](multiple-windows.md)
- [ ] A UIKit app's Info.plist has `UIApplicationSceneManifest` with `UIApplicationSupportsMultipleScenes`, and registers under `NSUserActivityTypes` every activity type it opens windows with. [@tech-scenes p.1211; @tech-scenes p.1214] → [Scenes in UIKit](multiple-windows-uikit.md)
- [ ] State that belongs to one window, such as the signed-in profile, is not kept on a singleton. [@tech-scenes p.1218] → [Multiple windows](multiple-windows.md)
- [ ] A window notices when another window deletes or heavily changes its data, and offers to restore it or closes the view. **Not in the book:** code for noticing the change. [@tech-scenes pp.1217-1218] → [Multiple windows](multiple-windows.md)
- [ ] Context menus offer "Open in a New Window" for flows that deserve their own window. [@tech-scenes p.1207; @tech-scenes p.1219] → [Multiple windows](multiple-windows.md)
- [ ] SwiftUI's `openWindow(value:)` passes the model's identifier, not the model; the type is `Hashable` and `Codable` and matches a `WindowGroup(for:)` in the `App`. [@tech-scenes pp.1219-1220] → [Scenes in SwiftUI](multiple-windows-swiftui.md)
- [ ] Every control that holds user-editable data, such as a profile photo, text or a URL, accepts drops and offers drags. [@tech-scenes p.1220] → [Drag and drop](drag-and-drop.md)
- [ ] **Run:** With two windows of the app side by side, a change in one shows in the other. [@tech-scenes p.1206] → [Multiple windows](multiple-windows.md)
- [ ] **Run:** Content drags from one window of the app to another, and a photo dragged in from Photos lands in the control that holds photos. [@tech-scenes p.1207; @tech-scenes p.1220] → [Drag and drop](drag-and-drop.md) · [Multiple windows](multiple-windows.md)

## Since the book

- **iPadOS 26:** For the Run item on Slide Over, split and Stage Manager windows, the HIG now describes full-screen and windowed apps; windows resize freely, and apps get no indication of the configuration people choose. The system sets size classes from the window configuration and multitasking state, and any combination can occur, so check the layout across window sizes; see [Designing for iPad](ipad-design.md) and [Adapt with size classes, not device checks](size-classes.md). ([Apple: Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking), [Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), checked 2026-12-01)
- **iPadOS 26:** The multiple-windows item's exception for apps that need the whole screen has narrowed: opting out of multitasking and resizing with `UIRequiresFullScreen` is deprecated; use `UISceneSizeRestrictions` and `prefersInterfaceOrientationLocked` for the limits that remain; see [Designing for iPad](ipad-design.md). ([Apple: UIRequiresFullScreen](https://developer.apple.com/documentation/bundleresources/information-property-list/uirequiresfullscreen), checked 2026-12-01)
- **iOS 27:** The scene manifest of the Info.plist item is no longer optional: UIKit apps built with the latest SDK must use the scene-based life cycle or they fail to launch. Only the life cycle is required, and supporting multiple scenes is encouraged; see [Scenes in UIKit](multiple-windows-uikit.md). ([Apple: TN3187](https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle), checked 2026-12-01)
- **iPadOS 26:** Besides the Command overlay, iPad apps have a menu bar, revealed by moving the pointer to the top edge or swiping down from it, where people also discover shortcuts; `UIMainMenuSystem` configures it; see [Hardware keyboard support](hardware-keyboard-support.md). ([Apple: The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **iPadOS 26:** For the pointer effect item, the highlight effect now draws a Liquid Glass shape, and the HIG's matching rule changed: highlight for a group of controls in a Liquid Glass container, lift for a standalone Liquid Glass control or a small element with an opaque background, hover for large elements; see [Pointer support](pointer-support.md). ([Apple: Pointing devices](https://developer.apple.com/design/human-interface-guidelines/pointing-devices), checked 2026-12-01)
- **Xcode 27:** For the pointer Run items, simulated devices now run in Device Hub. Apple's article on interacting with an iPad app there maps clicks to taps and names no control that turns the Mac's pointer into an iPad pointer, so the Simulator button the first item names is no longer documented; see [Pointer support](pointer-support.md). ([Apple: Xcode updates](https://developer.apple.com/documentation/updates/xcode), [Apple: Interacting with your app in Device Hub](https://developer.apple.com/documentation/xcode/interacting-with-your-app-in-device-hub), checked 2026-12-01)
- **Apple docs:** For the focus debugger item, Apple documents the launch argument `-UIFocusLoggingEnabled YES`, which logs every focus event to the Xcode console and the Console app, and `UIFocusDebugger`, called from LLDB; neither of the book's spellings of the overlay argument appears in Apple's documentation; see [Launch arguments](launch-arguments.md). ([Apple: Debugging focus issues in your app](https://developer.apple.com/documentation/uikit/debugging-focus-issues-in-your-app), checked 2026-12-01)

## Related

- [Polish an app for iPad](polish-for-ipad.md): the steps that make these checks pass
- [iPad](ipad.md): every iPad page, by theme
- [Designing for iPad](ipad-design.md): the design principles behind the layout checks
- [Adapt with size classes, not device checks](size-classes.md): replacing idiom checks
- [Hardware keyboard support](hardware-keyboard-support.md): shortcuts, the Command overlay and key conventions
- [Keyboard focus and selection](keyboard-focus-navigation.md): focus in lists, the halo and the focus debugger
- [Pointer support](pointer-support.md): the pointer audit and the effects
- [Multiple windows](multiple-windows.md): scenes, per-window state and ways to open a window
- [Drag and drop](drag-and-drop.md): drop targets, multi-item drags and undo
- [The status bar and home indicator in design](status-bar.md): when to hide them, and a blur where content scrolls behind the status bar
- [Safe areas](safe-area.md): content kept clear of the notch, Dynamic Island and home indicator, with margins that differ per device
- [Accessibility audit checklist](accessibility-audit-checklist.md): the accessibility review to run on the same build
