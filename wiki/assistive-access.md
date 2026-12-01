---
type: topic
title: Assistive Access
summary: "Detect the simplified Assistive Access mode, test your layouts under it and consider a streamlined interface. The book gives it one section and an empty chapter."
aliases: [isAssistiveAccessEnabled, accessibilityAssistiveAccessEnabled, UISupportsFullScreenInAssisstiveAccess, simplified iOS mode]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-settings pp.351-353, a11y-assistive-access pp.355-356]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Assistive Access

Assistive Access is a system mode, introduced in iOS 17, that strips iOS down to its essentials to lower cognitive load. Text grows, transitions slow down, call-to-action buttons stand out and distractions go away [@a11y-settings p.351]. It is for people who would otherwise find iOS overwhelming: people with cognitive disabilities, older parents, children [@a11y-settings pp.351-352]. All the book says about it is in one section of the Accessibility Settings chapter; the chapter titled "Assistive Access" has no body [@a11y-settings pp.351-353; @a11y-assistive-access pp.355-356].

## Rules

- Turn Assistive Access on yourself to see what it does; it needs a few setup steps in the Accessibility settings first. [@a11y-settings p.352]
- Test your layouts under it. Apps get less room to draw in, because the mode keeps its navigation controls on screen at all times. [@a11y-settings p.352]
- Don't treat the mode as a reason to rebuild your app as something else; it does not ask for that. [@a11y-settings p.352]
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

## Related

- [AccessibilitySettings](accessibilitysettings.md): the struct that reports the mode, with its other preferences
- [Accessibility](accessibility.md): the hub for every accessibility page
