---
type: tool
title: Toggling accessibility settings from the Mac
summary: "The Inspector's Settings mode switches device accessibility settings and the Dynamic Type size while the app runs, so you can test each condition quickly."
aliases: [Settings mode, toggle accessibility settings, change Dynamic Type from the Mac]
domains: [accessibility, tooling]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-inspector pp.369-373]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Toggling accessibility settings from the Mac

Settings is the third mode of [Accessibility Inspector](accessibility-inspector.md). Despite the name, it does not configure the Inspector: it toggles accessibility settings of the connected device or Simulator with a click. [@a11y-inspector p.369]

## When to use

- If your screen has blur views, animations, custom typefaces or its own text stack → run it with these options on. [@a11y-inspector pp.369-370]
- If you need to check that a layout adapts to every text size → drag the Dynamic Type slider while the app runs. [@a11y-inspector p.370]
- If you want to see how another app behaves at the smallest and largest text sizes → open that app and set the size from the Inspector. [@a11y-inspector p.373]

## Setup

Choose the device or Simulator in the process field and switch to the Settings mode, as described on [Accessibility Inspector](accessibility-inspector.md).

## Usage

| Control | What the screenshot shows | Page |
|---|---|---|
| Nine checkboxes | toggles for color inversion, contrast, transparency, motion, bold fonts, on/off labels, button shapes, grayscale and color differentiation | [@a11y-inspector p.369] |
| Dynamic type slider | Small A on the left to large A on the right | [@a11y-inspector p.369] |
| Restore Defaults | A button; what it resets is not shown | [@a11y-inspector p.369] |

1. Open the screen under test in the running app. [@a11y-inspector p.370]
2. Tick an option, or move the Dynamic Type slider. [@a11y-inspector p.369]
3. Look at the screen and fix what breaks. For the options, the book points to its chapters on adaptable interfaces, accessibility notifications and user preferences in SwiftUI. See [Accessibility preferences](accessibility-preferences.md). [@a11y-inspector pp.369-370]

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| Text is cut off with ellipses at a large size | The container is too narrow or the label limits its lines | Give the container a greater width and do not limit the lines. See [Dynamic Type layout](dynamic-type-layout.md) | [@a11y-inspector pp.370-371] |
| The item labels wrap and nothing is truncated | The layout passes the test | Nothing more to do | [@a11y-inspector p.372] |

The UIKit fix in the book anchors the stack's width to the readable content guide, sets a minimum height, and sets `numberOfLines = 0` on the labels. [@a11y-inspector p.371]

```swift
// Adapted from [@a11y-inspector p.371]
// Fix 4 (UIKit)
detailsContainerStackView.widthAnchor.constraint(equalTo: view.readableContentGuide.widthAnchor)
detailsContainerStackView.heightAnchor.constraint(greaterThanOrEqualToConstant: 100)
label.numberOfLines = 0
```

## Tips

- Text that responds to Dynamic Type can still clip: fixing the text controls is not enough, so check that the interface adapts. [@a11y-inspector p.370]
- The SwiftUI version of the demo does not show this clipping, because of how its layout system works. [@a11y-inspector p.370]
- For the full test routine across all sizes, see [Testing Dynamic Type](dynamic-type-testing.md). [@a11y-inspector p.370]
- **Not in the book:** the list of settings appears only in a screenshot, and the text does not say which iOS settings they change or whether they persist after you close the Inspector. [@a11y-inspector p.369]
- **Not in the book:** the book prints the Fix 4 constraint lines abbreviated and without `isActive` or an `activate` call. [@a11y-inspector p.371]

## Since the book

- **Book gap:** Each toggle updates the matching setting in the Accessibility section of the target device's system settings. Apple's article lists Invert colors, Increase contrast, Reduce transparency, Grayscale, Reduce motion, Full Keyboard Access, Differentiate without color, Button shapes, On/Off labels and Bold fonts, plus the Dynamic type control; Full Keyboard Access is not in the book's screenshot. The Color Contrast Calculator is under Window > Show Color Contrast Calculator. ([Apple: Testing system accessibility features in your app](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app), checked 2026-12-01)
- **Xcode 27:** Xcode runs simulated devices in Device Hub, whose Settings inspector changes environment settings of a simulated device, such as Appearance, Liquid Glass and Text Size; the Xcode 27 release notes also name VoiceOver and Color Filter options in its appearance settings inspector. It is a second way to change these settings while the app runs. ([Apple: Configuring the environment of a simulated device](https://developer.apple.com/documentation/xcode/configuring-the-environment-of-a-simulated-device), [Apple: Xcode 27 Release Notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes), checked 2026-12-01)

## Related

- [Accessibility Inspector](accessibility-inspector.md): how to open the tool and choose a process
- [Testing Dynamic Type](dynamic-type-testing.md): how to test every text size
- [Reacting to accessibility settings](accessibility-preferences.md): what to do for each toggled setting
- [Layouts that survive large text](dynamic-type-layout.md): adapting layouts so large text does not clip
- Playbooks that use this page: [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md), [Test a screen with assistive technologies](test-accessibility.md)
