---
type: playbook
title: Polish an app for iPad
summary: "From a scaled-up iPhone app to a real iPad app: adaptive layout, sidebar navigation, inline editing, keyboard shortcuts, pointer effects, windows, drag and drop."
aliases: [optimize for iPad, iPad port, scaled-up iPhone app]
domains: [design, ux, technologies]
frameworks: [swiftui, uikit]
platforms: [ipad]
sources: [design-devices pp.578-585, design-navigation pp.461-464, ux-keyboards pp.877-887, ux-pointer pp.900-908, tech-scenes pp.1205-1221, tech-drag-and-drop pp.1115-1123]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Polish an app for iPad

When this playbook is done, the iPad app is no longer the iPhone app stretched to fill the screen, which the book calls only the baseline [@design-navigation p.464]. It adapts to the room it gets, navigates and edits in place, works with a hardware keyboard and the pointer, opens several windows and takes drops. Reach for it before the first iPad release, or when an existing iPad version still looks like a large iPhone; each device has its own constraints and pays to be designed for on its own [@design-devices p.585].

## Before you start

- If the app is SwiftUI → every step applies, but step 7 has no SwiftUI code in the book: the keyboard chapter prints none for keyboard focus. Steps 2, 3, 6 and 8 to 11 name the SwiftUI API next to UIKit's. [@ux-keyboards pp.881-887]
- If the app is UIKit and its Info.plist has no `UIApplicationSceneManifest` → step 9 starts by adding it; the book expects any modern iOS app to have it already. [@tech-scenes p.1211]
- If the app is one of the rare specialized apps that need the whole screen, like the medical app with 3D body models the author has seen → skip steps 9 and 10. Every other iPadOS app should support multiple windows. [@tech-scenes p.1210]
- If the navigation structure is not settled yet → run [Choose navigation and bars for an app](choose-navigation-and-bars.md) first; its last step is step 3 here.
- If people will draw or write in the app → plan Apple Pencil support as well; the book notes that people on iPad often use a keyboard, a mouse or the Pencil [@design-devices p.580]. No step here covers it: see [PencilKit](pencilkit.md).

## Steps

1. **Design the iPad screens on purpose.** The author encourages holding off the iPadOS release until you have designed for it intentionally [@design-devices p.578]. Set the North Star: on iPhone people want to see or do something quickly, on iPad they want to see and do more and have more time, often with a keyboard, a mouse or Apple Pencil. [@design-devices p.580] See [Designing for iPad](ipad-design.md).
2. **Design for limited space as well, and branch on the size class.** Slide Over, a side-by-side split and several windows can leave the app limited space on an iPad, where the "iPhone" design comes up too, so plan layouts as "a lot of space" and "limited space", not by device. [@design-devices pp.581-583] In code, don't branch on `UIDevice.current.userInterfaceIdiom == .pad`, which the book calls almost never what you want: UIKit reads `traitCollection.horizontalSizeClass`, SwiftUI the `horizontalSizeClass` environment value. [@design-navigation pp.463-464] Let views resize: Auto Layout instead of hard frame calculations in UIKit, `ViewThatFits` and size classes in SwiftUI. [@tech-scenes pp.1216-1217] **Not in the book:** where the UIKit check runs and which size class each multitasking window reports; see [Adapt with size classes, not device checks](size-classes.md). A sample that updates the screen when the size class changes is on [PKCanvasView and PKToolPicker](pkcanvasview.md).
3. **Consider rethinking the navigation for regular width.** The iPhone structure may not work as well on the larger screen. For flat navigation, a split view at regular width keeps the same flat structure, and the tab bar stays at compact width. [@design-navigation pp.461-463] UIKit gives a `UISplitViewController` a controller for `.primary`, `.supplementary` and `.secondary` and a `UITabBarController` for `.compact`, each with `setViewController(_:for:)` [@design-navigation p.462]; the SwiftUI sample switches between `TabView()` and `SplitView()` on the size class [@design-navigation pp.463-464]. **Not in the book:** `SplitView()` is never defined, and the compact tab bar's tabs are not wired up; see [Navigation on iPad](navigation-on-ipad.md).
4. **Flatten the hierarchy with a sidebar.** Put the highest-impact flows within reach without extra work; fewer taps is the book's measure of easier navigation, and flattening does not mean piling information on screen. [@design-devices pp.583-584] **Not in the book:** an API or code for the sidebar, its toggle or its nested levels; see [Sidebars](sidebars.md).
5. **Edit inline and keep information on screen.** Consider letting people rename an item or change a quantity in place instead of presenting a view, and consider moving what a popover used to show to a place that stays visible, where it fits tactfully, as Calendar did with its list of calendars. [@design-devices pp.579-580] **Not in the book:** an API for inline editing, or for falling back to the modal at compact sizes; see [Reducing modality on iPad](reducing-modality-on-ipad.md).
6. **Add keyboard shortcuts, grouped.** People find shortcuts in the overlay that appears while they hold Command, so give every shortcut a category there. [@ux-keyboards pp.879-880] UIKit: `UIKeyCommand` items in a `UIMenu` that the app delegate inserts in `buildMenu(with:)`; the older `keyCommands` override still works, but the author would move away from it [@ux-keyboards pp.878-881]. SwiftUI: `.keyboardShortcut` on a `Button`, with `modifiers: []` for a key without Command [@ux-keyboards pp.881-883]. **Not in the book:** SwiftUI overlay categories, and a UIKit sample that binds Command plus a key; see [Hardware keyboard support](hardware-keyboard-support.md). Code: [UIKeyCommand and the menu builder](uikeycommand.md), [keyboardShortcut](keyboardshortcut.md).
7. **Let lists follow the arrow keys (UIKit).** One way the book shows: set `allowsFocus` and `selectionFollowsFocus` on the table or collection view, and move the code that opens an item from `didSelectRowAt` into `tableView(_:performPrimaryActionForRowAt:)`, which runs on a tap and on the enter key. [@ux-keyboards pp.886-887] Tab already moves focus through most screens as expected. [@ux-keyboards p.885] **Not in the book:** the primary-action callback for collection views; see [Keyboard focus and selection](keyboard-focus-navigation.md).
8. **Audit the pointer, then add the effects that are missing.** Use the app with a pointer: check the padding around bar button items, segmented controls and menus, effects wider than their content, and two-finger pinches and swipes. Then decide which buttons and custom controls need an effect. [@ux-pointer pp.900-902] Lift suits controls that already have a background, hover larger elements; the p.904 slide sums the effects up as highlight for small transparent elements, lift for small opaque ones, hover for larger ones. [@ux-pointer pp.903-904] UIKit: a `UIPointerInteraction` whose delegate returns a `UIPointerStyle`; buttons opt in with `isPointerInteractionEnabled` and `pointerStyleProvider` [@ux-pointer pp.904-905]. SwiftUI: `.hoverEffect(.highlight)` or `.hoverEffect(.lift)`, and `.onHover` for a hover effect [@ux-pointer pp.907-908]. **Not in the book:** an API for narrowing the effect of a wide control; see [Pointer support](pointer-support.md). UIKit code: [UIPointerInteraction](uipointerinteraction.md).
9. **Support multiple windows.** UIKit declares `UIApplicationSceneManifest` with `UIApplicationSupportsMultipleScenes` in Info.plist, returns a `UISceneConfiguration` from the app delegate and builds the window in the scene delegate [@tech-scenes pp.1211-1212]; a SwiftUI app gets a `WindowGroup` scene out of the box [@tech-scenes pp.1214-1215]. Keep state that belongs to one window off singletons, and react when another window deletes or changes the data on screen. [@tech-scenes pp.1217-1218] **Not in the book:** code that notices the change in another window; see [Multiple windows](multiple-windows.md). Setup: [Scenes in UIKit](multiple-windows-uikit.md), [Scenes in SwiftUI](multiple-windows-swiftui.md).
10. **Offer ways to open a window.** Put "Open in a New Window" in context menus, as Apple's apps do. [@tech-scenes p.1219] UIKit: a `UISceneSessionActivationRequest` with a user activity, passed to `activateSceneSession(for:)`, and the activity type registered under `NSUserActivityTypes` [@tech-scenes pp.1213-1214]. SwiftUI: `openWindow(value:)` with the model's identifier, matched by a `WindowGroup(for:)` of that type [@tech-scenes pp.1219-1220]. In UIKit, a pinch out can open one too: `collectionView(_:sceneActivationConfigurationForItemAt:point:)` or `UIWindowScene.ActivationInteraction`. [@tech-scenes p.1221] **Not in the book:** code for the collection view's pinch to open; see [Multiple windows](multiple-windows.md). `UIWindowScene.ActivationInteraction` has a sample on [QLPreviewController](qlpreviewcontroller.md). Code: [Scenes in UIKit](multiple-windows-uikit.md), [Scenes in SwiftUI](multiple-windows-swiftui.md).
11. **Accept drags and drops.** On iPad people drag data between windows and to other apps, so let every control that holds user-editable data (a profile photo, text, a URL) accept drops, and drags. [@tech-drag-and-drop p.1116; @tech-scenes p.1220] UIKit: a `UIDragInteractionDelegate` builds the drag items and a `UIDropInteractionDelegate` takes the drop [@tech-drag-and-drop p.1118]; SwiftUI: modifiers such as `.draggable(_:)`, preferably with a `Transferable` value [@tech-drag-and-drop pp.1122-1123]. See [Drag and drop](drag-and-drop.md), with the code on [UIDragInteraction and UIDropInteraction](uidraginteraction.md) and [Drag and drop in SwiftUI](drag-and-drop-swiftui.md).

## Done when

- In a small Slide Over window, the app shows its compact navigation, not the one for a full screen. [@design-navigation p.464]
- Holding Command with a hardware keyboard shows every shortcut, under a category. [@ux-keyboards pp.879-880]
- The arrow keys move the selection through a list without opening anything until the enter key. [@ux-keyboards pp.886-887]
- Two windows of the app side by side each show the current data. [@tech-scenes p.1206]
- A photo or text dragged from another app lands in the control that holds that kind of data. [@tech-scenes p.1220]
- The [iPad readiness checklist](ipad-readiness-checklist.md) passes.

## Related

- [iPad](ipad.md): every iPad page, by theme
- [iPad readiness checklist](ipad-readiness-checklist.md): the review that goes with this playbook
- [Designing for iPad](ipad-design.md): the design principles behind steps 1, 2, 4 and 5
- [Adapt with size classes, not device checks](size-classes.md): the size-class code in both frameworks
- [Navigation on iPad](navigation-on-ipad.md): the split view sample and its gaps
- [Sidebars](sidebars.md): what a sidebar holds, nesting and the toggle
- [Reducing modality on iPad](reducing-modality-on-ipad.md): inline editing and persistent information
- [Hardware keyboard support](hardware-keyboard-support.md): shortcuts, categories, dimming and the key conventions
- [Keyboard focus and selection](keyboard-focus-navigation.md): arrow keys in lists and focus debugging
- [Pointer support](pointer-support.md): the pointer audit and the effects
- [Multiple windows](multiple-windows.md): windows as scenes, state and ways to open one
- [Drag and drop](drag-and-drop.md): drop zones, multi-item drags and undo
- [Choose navigation and bars for an app](choose-navigation-and-bars.md): the navigation decision this playbook builds on
- [PencilKit](pencilkit.md): drawing with Apple Pencil
- [Spring loading](spring-loading.md): activating controls while a drag hovers over them
