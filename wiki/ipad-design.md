---
type: topic
title: Designing for iPad
summary: "iPad needs its own design, not an enlarged iPhone layout. Multitasking gives it limited space, so the iPhone design shows up on iPad too. Ship iPad support early."
aliases: [iPhone versus iPad, universal app, Slide Over, Split View, iPad multitasking, iPad support]
domains: [design]
frameworks: []
platforms: [ipad]
sources: [design-devices p.572, design-devices pp.578-583, design-your-app pp.414-415]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Designing for iPad

A universal app runs on both iOS and iPadOS, and the book finds iPad design often overlooked [@design-devices p.578]. Its position has two halves: nearly every app should ship on iPad, soon [@design-your-app p.414], and the iPad version needs a design of its own, not the iPhone experience blown up to a bigger screen [@design-devices p.572; @design-devices p.578]. Use this page to decide what changes between the iPhone and the iPad design; the steps are on [Polish an app for iPad](polish-for-ipad.md).

## Rules

- Plan to ship on iPad: the author thinks the answer should nearly always be yes, and that if iPad is not in the first version, it should follow shortly after. [@design-your-app p.414]
- Don't just enlarge the iPhone design for iPad; use the extra space the iPad gives you. [@design-devices p.572]
- The author encourages holding off the iPadOS release until you have designed for iPad on purpose. [@design-devices p.578]
- Design for what people do on iPad: on iPhone they want to see or do something quickly, on iPad they want to see and do more, and they likely have more time. [@design-devices p.580]
- Expect a keyboard, a mouse or Apple Pencil as input on iPad. [@design-devices p.580]
- Reduce modality: consider letting people edit a name or a quantity inline instead of presenting another view. This holds on iPhone too ([Reducing modality on iPad](reducing-modality-on-ipad.md)). [@design-devices p.579]
- Consider using the extra space to keep information on screen instead of in a popover; where it can be done tactfully, the author recommends it. It speeds up workflows and adds clarity. [@design-devices pp.579-580]
- Design for multitasking: the app may run in Slide Over, side by side with another app in a resizable split, or as several windows of its own. [@design-devices pp.581-582]
- Specify layouts as "lots of space" and "limited space", not "iPhone" and "iPad". The iPhone-sized layout will show up on iPad too ([Adapt with size classes, not device checks](size-classes.md)). [@design-devices p.583]
- Flatten navigation, for example with a sidebar: saving taps is among the highest-impact changes a design can make ([Sidebars](sidebars.md)). [@design-devices p.583]

## How it works

The book's North Star for iPad design is the difference in what people come to each device for [@design-devices p.580]:

| | iPhone | iPad | Page |
|---|---|---|---|
| What people want | To see or do something quickly | To see and do more, with more time | [@design-devices p.580] |
| Input | not shown | Often a keyboard, a mouse or Apple Pencil | [@design-devices p.580] |
| Space for the app | Limited | Lots, or limited in a multitasking window | [@design-devices pp.581-583] |

The three forms of iPad multitasking the book shows [@design-devices pp.581-582]:

| Form | What it looks like | Page |
|---|---|---|
| Slide Over | A narrow app floats over the right edge of a full-screen app | [@design-devices p.581] |
| Side by side (Split View; the chapter gives it no name) | Two apps side by side, divided by a bar that resizes them | [@design-devices p.582] |
| Multiple windows | One app with several windows, shown together in the app switcher | [@design-devices p.582] |

The book calls multitasking paramount on iPadOS [@design-devices p.581]. Because of it, an iPad shows the iPhone-sized design as well, while the reverse holds much less; the space-based view also matches how Apple exposes layout to developers, through size classes [@design-devices p.583].

Auto Layout, SwiftUI and UIKit make iPadOS support easier than it has ever been [@design-your-app p.414]. Adapting to form factors is part of the job even on iPhone alone: Apple's display table, which stops at the iPhone X, already runs from 320 × 568 points (iPhone SE) to 414 × 736 (iPhone 8 Plus) and 375 × 812 (iPhone X) [@design-your-app p.414].

## Examples

- **Calendar on iPad, sidebar versus popover:** Apple moved the list of calendars from a popover into a permanent sidebar, the book's example of persistent information. [@design-devices pp.579-580]
- **Safari with Photos in Slide Over:** a narrow Photos window with its own tab bar floats over Safari. [@design-devices p.581]
- **Safari and Messages side by side,** divided by a resize bar. [@design-devices p.582]
- **Four Safari windows** in the app switcher: one app, several windows. [@design-devices p.582]

## Pitfalls

- The two chapters stress different halves of the release question: ship on iPad nearly always, in version one or soon after (design-your-app p.414), and hold off the iPadOS release until its design is intentional (design-devices p.578). Page 414 itself promises a lean route that does not skip quality design. [@design-your-app p.414; @design-devices p.578]
- A design planned only for the full iPad screen has no answer for the Slide Over or side-by-side window, where the app has limited space and the "iPhone" design will come up on iPad. [@design-devices pp.581-583]
- Using space well does not mean filling the screen with information; the aim is that the highest-impact flows need no extra work. [@design-devices p.583]
- **Not in the book:** window widths for Slide Over and the side-by-side split, or which size class each one gets. [@design-devices pp.581-583]
- **Not in the book:** the chapter names keyboard, mouse and Pencil input but gives no design rules for them here; they are on [Hardware keyboard support](hardware-keyboard-support.md), [Pointer support](pointer-support.md) and [PencilKit](pencilkit.md). [@design-devices p.580]

## How to test

- Ask of each iPad screen whether it lets people see and do more than the iPhone screen does. [@design-devices p.580]
- Look at the design in limited space as well: the app as the Slide Over window and as one side of a split. [@design-devices pp.581-583]
- Count the taps to the app's highest-impact flows and look for ones to save. [@design-devices p.583]

## Since the book

- **iPadOS 26:** People choose full-screen or windowed apps. Windowed apps resize freely, with window controls at the leading edge of the toolbar; two apps can tile side by side, and Slide Over remains as one resizable window kept on top in Windowed Apps or Stage Manager. Apps get no indication of the configuration people choose. Opting out with `UIRequiresFullScreen` is deprecated: support resizing, and use `UISceneSizeRestrictions` and `prefersInterfaceOrientationLocked` where needed. ([Apple: Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking), [Apple: Windows](https://developer.apple.com/design/human-interface-guidelines/windows), [Apple: UIRequiresFullScreen](https://developer.apple.com/documentation/bundleresources/information-property-list/uirequiresfullscreen), [Apple Support: Change the layout of windows on iPad](https://support.apple.com/guide/ipad/change-the-layout-of-windows-ipadfe7c65e9/27/ipados/27), checked 2026-12-01)
- **iPadOS 18:** The iPad tab bar sits at the top and can turn into a sidebar (`sidebarAdaptable` in SwiftUI, `UITabBarController.Mode.tabSidebar` in UIKit). The HIG now says to consider this tab bar first and use its sidebar form when the app has more areas than fit in a tab bar. ([Apple: Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **HIG, 2026-09:** The HIG Layout page prints no per-device table of screen sizes; it lists the characteristics a layout must handle (size classes, screen sizes and orientations, the Dynamic Island, resizable windows on iPad, text size) and points to Apple Design Resources for templates. ([Apple: Layout](https://developer.apple.com/design/human-interface-guidelines/layout), [Apple: Apple Design Resources](https://developer.apple.com/design/resources/), checked 2026-12-01)

## Related

- [Polish an app for iPad](polish-for-ipad.md): the steps from a scaled-up iPhone app to a real iPad app
- [Adapt with size classes, not device checks](size-classes.md): branching on available width instead of the device
- [Reducing modality on iPad](reducing-modality-on-ipad.md): inline editing and persistent information, with the Calendar example
- [Sidebars](sidebars.md): flattening navigation on large screens
- [Navigation on iPad](navigation-on-ipad.md): a split view at regular width, a tab bar at compact width
- [Multiple windows](multiple-windows.md): supporting several windows of one app
- [iPad readiness checklist](ipad-readiness-checklist.md): the checks before an iPad release
- [iPad](ipad.md): every iPad page in one place
- [Safe areas](safe-area.md): keeping content clear of the notch, Dynamic Island and home indicator
- [Target audience and positioning](target-audience.md): who the app is for, and how that shapes its features
