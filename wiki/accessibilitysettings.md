---
type: api
title: AccessibilitySettings
summary: "A struct of read-only system preferences plus openSettings, which deep links to one of two accessibility screens in Settings."
aliases: [AccessibilitySettings, AccessibilitySettings.Feature, openSettings, allowAppsToAddAudioToCalls, prefersHorizontalTextLayout, prefersNonBlinkingTextInsertionIndicator, prefersNonBlinkingTextInsertionIndicatorDidChangeNotification, deep link to accessibility settings]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-settings pp.344-345, a11y-settings pp.347-353, a11y-settings p.355, a11y-notifications pp.258-259]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# AccessibilitySettings

A struct that reports system-wide accessibility preferences (animated images, text layout, the blinking cursor, whether Assistive Access runs) and opens Settings at an accessibility screen [@a11y-settings pp.344-345; @a11y-settings p.355]. It adds to the other accessibility APIs and does not replace them [@a11y-settings p.344].

## When to use

- If you need one of the preferences it exposes → read the property directly. Every value is read-only. [@a11y-settings p.345; @a11y-settings p.350]
- If the app speaks with the user's custom voice or uses the audio calling APIs → the book calls the deep link `openSettings(for:)` useful there; its sample builds one button per Settings screen. [@a11y-settings pp.348-349]
- If you render or edit text yourself → respect `prefersNonBlinkingTextInsertionIndicator`. [@a11y-notifications p.259; @a11y-settings p.350]
- If a preference may change while the app runs → observe its change notification and read the property again. [@a11y-settings p.350; @a11y-settings p.353]

Reduce Motion, VoiceOver and the other settings come from `UIAccessibility` and the SwiftUI environment: see [Reacting to accessibility settings](accessibility-preferences.md).

## Symbols

The samples read every property on the type itself, as `AccessibilitySettings.animatedImagesEnabled` [@a11y-settings p.345; @a11y-settings p.351].

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `AccessibilitySettings` | struct | Read-only accessibility preferences and a Settings deep link | [@a11y-settings pp.344-345; @a11y-settings p.355] |
| `animatedImagesEnabled` | `Bool` property | Whether animated images may play. Use: [Animated images preference](animated-images-preference.md) | [@a11y-settings p.345] |
| `animatedImagesEnabledDidChangeNotification` | notification name | Tells you the Animated Images setting changed | [@a11y-settings p.353] |
| `prefersHorizontalTextLayout` | `Bool` property | The user prefers horizontal text in languages that can run both horizontally and vertically | [@a11y-settings p.350] |
| `prefersNonBlinkingTextInsertionIndicator` | `Bool` property | The insertion point in editable text should not blink | [@a11y-settings p.350; @a11y-notifications p.259] |
| `prefersNonBlinkingTextInsertionIndicatorDidChangeNotification` | `NSNotification.Name`, observed | Tells you the user switched the cursor setting | [@a11y-notifications pp.258-259] |
| `prefersHeadAnchorAlternative` | property | visionOS only: lets content follow the user's head position | [@a11y-settings p.350] |
| `isAssistiveAccessEnabled` | property | Assistive Access is running. Use: [Assistive Access](assistive-access.md) | [@a11y-settings p.352] |
| `AccessibilitySettings.Feature` | enum | The Settings screens `openSettings(for:)` can open | [@a11y-settings p.347] |
| `.personalVoiceAllowAppsToRequestToUse` | `Feature` case | Personal Voice settings | [@a11y-settings pp.347-349] |
| `.allowAppsToAddAudioToCalls` | `Feature` case | The setting that lets apps add audio to calls; iOS 18.2 and later | [@a11y-settings pp.348-349] |
| `openSettings(for:)` | `async`, `throws` | Opens the Settings screen of a `Feature` | [@a11y-settings p.348] |

## Example

### SwiftUI

The sample makes `Feature` iterable so it can build one button per case, and lists the second case only where iOS 18.2 is available [@a11y-settings pp.348-349]; [full listing](../raw/chapters/a11y-settings.md#p348).

```swift
// Adapted from [@a11y-settings pp.348-349]
extension AccessibilitySettings.Feature: @retroactive CaseIterable,
                                         @retroactive CustomStringConvertible,
                                         @retroactive Identifiable {
    public var id: Self { self }

    public static var allCases: [AccessibilitySettings.Feature] {
        if #available(iOS 18.2, *) {
            [.personalVoiceAllowAppsToRequestToUse, .allowAppsToAddAudioToCalls]
        } else {
            [.personalVoiceAllowAppsToRequestToUse]
        }
    }
    // …
}
```

Each button opens its screen from a `Task`, because the call is asynchronous and can throw [@a11y-settings pp.349-350]; [full listing](../raw/chapters/a11y-settings.md#p349):

```swift
// Adapted from [@a11y-settings pp.349-350]
// …
ForEach(AccessibilitySettings.Feature.allCases) { axCase in
    Button("Open \(axCase.description)") {
        Task {
            await openAXSetting(for: axCase)
        }
    }
}
// …
private func openAXSetting(for feature: AccessibilitySettings.Feature) async {
    do {
        try await AccessibilitySettings.openSettings(for: feature)
    } catch {
        print("Unable to open setting: \(error.localizedDescription)")
    }
}
```

The text preferences are plain reads [@a11y-settings p.351]:

```swift
// Adapted from [@a11y-settings p.351]
Text(AccessibilitySettings.prefersHorizontalTextLayout ? "Horizontal" : "Vertical")
    .foregroundColor(.blue)
// …
Text(AccessibilitySettings.prefersNonBlinkingTextInsertionIndicator ? "On" : "Off")
    .foregroundColor(.purple)
```

### UIKit

The cursor preference, observed through the book's `AXPublisher` wrapper (see [Reacting to accessibility settings](accessibility-preferences.md)) [@a11y-notifications p.259]:

```swift
let closedCaptioningChanged = axPublisher.prefersNonBlinkingCursorChanged
    .sink { _ in
        if AccessibilitySettings.prefersNonBlinkingTextInsertionIndicator {
            // Disable blinking cursor for text entry
        } else {
            // Or, enable it
        }
}
```

## Gotchas

- The chapter dates the struct twice: introduced in iOS 17 and also backported (p.344), and added in iOS 18 (p.345). [@a11y-settings pp.344-345]
- `Feature` has two cases, and `.allowAppsToAddAudioToCalls` needs iOS 18.2; gate it with `#available(iOS 18.2, *)`. The book expects more cases, because the call takes an enum instead of opening one fixed screen. [@a11y-settings pp.347-349]
- `openSettings(for:)` is `async` and `throws`: call it with `try await` from a `Task`, and handle the error. [@a11y-settings pp.348-350]
- In the sample, `allCases` and `description` are written by hand, and `description` calls `fatalError()` for any case it does not list. [@a11y-settings pp.348-349]
- p.350 says to read a property or subscribe to its change notification, but the text-preferences sample only reads the properties inside the view. **Not in the book:** whether such a view refreshes when the setting changes. [@a11y-settings pp.350-351]
- **Not in the book:** p.353 says every property in the chapter has a change notification, but names only the animated-images one; the cursor one comes from the notifications chapter (p.258). The names for `prefersHorizontalTextLayout` and `isAssistiveAccessEnabled` are not printed. [@a11y-settings p.353; @a11y-notifications p.258]
- **Not in the book:** p.258 prints the cursor notification as a bare `static let` of type `NSNotification.Name`, without the type that declares it, and the `prefersNonBlinkingCursorChanged` publisher the sample reads is not printed. [@a11y-notifications pp.258-259]
- The UIKit sample stores its subscription in `closedCaptioningChanged`, the variable name of the Closed Captioning sample before it. [@a11y-notifications pp.258-259]

## Related

- [Reacting to accessibility settings](accessibility-preferences.md): when and how to read a setting and observe its change, for every setting, and the book's hand-written helper class of the same name
- [Animated images preference](animated-images-preference.md): `animatedImagesEnabled` in use, with a GIF
- [Assistive Access](assistive-access.md): detecting the simplified mode and testing layouts under it
- [UIAccessibility notifications](uiaccessibility-notifications.md): the other settings and their notifications
