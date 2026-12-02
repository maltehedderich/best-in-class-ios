---
type: topic
title: Assistive Access
summary: "Detect the simplified Assistive Access mode, test your layouts under it and consider a streamlined interface. The book gives it one section and an empty chapter."
aliases: [isAssistiveAccessEnabled, accessibilityAssistiveAccessEnabled, UISupportsFullScreenInAssisstiveAccess, simplified iOS mode]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-settings pp.351-353, a11y-assistive-access pp.355-356]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Assistive Access

Assistive Access is a system mode, introduced in iOS 17, that strips iOS down to its essentials to lower cognitive load. Text grows, transitions slow down, call-to-action buttons stand out and distractions go away [@a11y-settings p.351]. It is for people who would otherwise find iOS overwhelming: people with cognitive disabilities, older parents, children [@a11y-settings pp.351-352]. All the book says about it is in one section of the Accessibility Settings chapter; the chapter titled "Assistive Access" has no body [@a11y-settings pp.351-353; @a11y-assistive-access pp.355-356].

## Rules

- Turn Assistive Access on yourself to see what it does; it needs a few setup steps in the Accessibility settings first. [@a11y-settings p.352]
- Test your layouts under it. Apps get less room to draw in, because the mode keeps its navigation controls on screen at all times. [@a11y-settings p.352]
- The mode does not necessarily ask you to rework your app into something entirely different. [@a11y-settings p.352]
- If you opt out of the smaller area with the Info.plist key `UISupportsFullScreenInAssisstiveAccess` (spelled as printed) → make sure your layout hides no navigation and no interactive element. Apple's own apps set the key, but it is not the default, for good reason. [@a11y-settings p.352]
- Detect the mode with `AccessibilitySettings.isAssistiveAccessEnabled` in UIKit, or the `accessibilityAssistiveAccessEnabled` environment value in SwiftUI. Both arrived in iOS 18. [@a11y-settings p.352]
- If the mode is on → consider a streamlined interface or a simplified mode of your app. Apple's Messages and Camera do this, and the book suggests following them. [@a11y-settings pp.352-353]

## How it works

The mode shipped in iOS 17, but for over a year apps had no way to tell whether it was on; iOS 18 added the two checks [@a11y-settings p.352].

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Is the mode on? | `AccessibilitySettings.isAssistiveAccessEnabled` | `@Environment(\.accessibilityAssistiveAccessEnabled)` | [@a11y-settings p.352] |
| Use the full screen | `UISupportsFullScreenInAssisstiveAccess` in Info.plist | the same key | [@a11y-settings p.352] |
| Notice a change | not shown | not shown | [@a11y-settings p.353] |

## Implementation

The book prints the two checks together, as bare expressions [@a11y-settings p.352].

### SwiftUI

```swift
// Adapted from [@a11y-settings p.352]
@Environment(\.accessibilityAssistiveAccessEnabled)
```

### UIKit

```swift
// Adapted from [@a11y-settings p.352]
AccessibilitySettings.isAssistiveAccessEnabled
```

## Pitfalls

- The book prints the Info.plist key as `UISupportsFullScreenInAssisstiveAccess`, with a double "s" in "Assisstive", while the feature is spelled "Assistive" everywhere else. This page keeps the printed form; it has not been checked against Apple's documentation. [@a11y-settings p.352]
- The chapter titled "Assistive Access" is empty: p.355 holds only its heading, and the takeaways on p.356 compare SwiftUI and UIKit accessibility APIs and say nothing about the mode. [@a11y-assistive-access pp.355-356]
- **Not in the book:** the setup steps for turning the mode on are not listed. [@a11y-settings p.352]
- **Not in the book:** p.352 prints the SwiftUI check as a bare `@Environment(...)` with no property name or type, and no sample branches on either check. [@a11y-settings p.352]
- **Not in the book:** what a streamlined interface should keep or drop, and how much room the navigation controls take. [@a11y-settings pp.352-353]
- **Not in the book:** p.353 says the chapter's properties have change notifications, but names none for this one. [@a11y-settings p.353]

## How to test

Turn on Assistive Access in the Accessibility settings, after its setup steps, and open your app: the layout should fit the smaller area and keep navigation and controls in view [@a11y-settings p.352]. Compare with Apple's Messages and Camera to see how far they simplify [@a11y-settings pp.352-353].

## Since the book

- **Book gap:** Apple spells the key `UISupportsFullScreenInAssistiveAccess` (iOS 17); the book's double "s" is a typo. With `YES` the app's UI expands into all the space above the Back button and the app is listed as Optimized for Assistive Access; keep the UI adaptive, with safe areas and layout guides. Without the key, the system draws the app in a reduced frame that matches a smaller iPhone or iPad screen. ([Apple: UISupportsFullScreenInAssistiveAccess](https://developer.apple.com/documentation/bundleresources/information-property-list/uisupportsfullscreeninassistiveaccess), [Apple: Optimizing your app for Assistive Access](https://developer.apple.com/documentation/accessibility/optimizing-your-app-for-assistive-access), checked 2026-12-01)
- **iOS 26:** For a streamlined interface, set `UISupportsAssistiveAccess` to `YES` and add an `AssistiveAccess` scene next to the app's `WindowGroup`; its view hierarchy is used while Assistive Access is on and matches the prominent style of its controls. `assistiveAccessNavigationIcon(_:)` sets the icon shown beside the navigation title. ([Apple: Optimizing your app for Assistive Access](https://developer.apple.com/documentation/accessibility/optimizing-your-app-for-assistive-access), [Apple: AssistiveAccess](https://developer.apple.com/documentation/swiftui/assistiveaccess), [Apple: assistiveAccessNavigationIcon(_:)](https://developer.apple.com/documentation/swiftui/view/assistiveaccessnavigationicon(_:)), checked 2026-12-01)
- **Book gap:** For small adjustments, read `@Environment(\.accessibilityAssistiveAccessEnabled)` into a property in SwiftUI, or `AccessibilitySettings.isAssistiveAccessEnabled`, and branch on it. The value does not change during a process's lifetime, so there is nothing to observe. ([Apple: Optimizing your app for Assistive Access](https://developer.apple.com/documentation/accessibility/optimizing-your-app-for-assistive-access), [Apple: isAssistiveAccessEnabled](https://developer.apple.com/documentation/accessibility/accessibilitysettings/isassistiveaccessenabled), checked 2026-12-01)
- **HIG, 2025-06:** With Assistive Access on, identify the app's core functionality and consider removing noncritical workflows and UI elements, break multistep workflows into one interaction per screen, and ask twice before an action that is hard to recover from. ([Apple: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), checked 2026-12-01)
- **Book gap:** To test, use a physical device (Assistive Access is not available in Simulator). In Settings > Accessibility > Assistive Access, set it up, add your app to the available apps and tap Start Assistive Access. Learn how to exit first, for example by triple-clicking the Side or Home button. Edge swipes are off, so use the Back button and in-app buttons. ([Apple: Performing accessibility testing for your app](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app), checked 2026-12-01)

## Related

- [AccessibilitySettings](accessibilitysettings.md): the struct that reports the mode, with its other preferences
- [Accessibility](accessibility.md): the hub for every accessibility page
