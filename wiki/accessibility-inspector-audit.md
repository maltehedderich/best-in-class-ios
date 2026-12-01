---
type: tool
title: Auditing a screen with Accessibility Inspector
summary: "Run Audit on each screen and fix what it lists, such as missing Big Three values, low contrast and text that does not scale. Narrow the categories when you test one concern."
aliases: [Run Audit, Audit mode, accessibility scan, audit options]
domains: [accessibility, tooling]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-inspector p.359, a11y-inspector pp.365-369, a11y-inspector pp.374-375]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Auditing a screen with Accessibility Inspector

Audit is the second mode of [Accessibility Inspector](accessibility-inspector.md). It scans the interface of the chosen process and lists potential accessibility issues, for example elements that lack some of their "Big Three" values [@a11y-inspector p.359], where they are, and how to fix them [@a11y-inspector pp.365-367].

## When to use

- If you want a fast pass over a screen before you test by hand → click Run Audit and read every warning. [@a11y-inspector pp.365-368]
- If the list is noisy and you test one concern, such as Dynamic Type → narrow the audit with Options. [@a11y-inspector pp.374-375]
- If you changed colors or text → run the audit again to confirm the fix. [@a11y-inspector pp.368-369]

## Setup

Choose the process first; which one to pick is on [Accessibility Inspector](accessibility-inspector.md). Then switch to the Audit mode. [@a11y-inspector pp.365-366]

## Usage

1. Open the screen and click Run Audit. [@a11y-inspector p.365]
2. Click the eyeball icon of a warning to see where the issue is; the element is boxed in the preview. [@a11y-inspector pp.366-367]
3. Click the question mark icon for a fix suggestion. For a contrast failure it proposes a text or background color to reach the threshold and offers the Contrast Calculator. [@a11y-inspector p.367]
4. Read every warning and plan the fixes. [@a11y-inspector p.368]
5. Apply the fixes and run the audit again. [@a11y-inspector pp.368-369]

The Options button limits the audit to the categories you pick; only those are reported. [@a11y-inspector pp.374-375]

| Option | Page |
|---|---|
| Element Description | [@a11y-inspector p.375] |
| Contrast | [@a11y-inspector p.375] |
| Hit Region | [@a11y-inspector p.375] |
| Element Detection | [@a11y-inspector p.375] |
| Clipped Text | [@a11y-inspector p.375] |
| Traits | [@a11y-inspector p.375] |
| Large Text | [@a11y-inspector p.375] |

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| "Contrast failed" or "Contrast nearly passed" | Text color against its background is below the threshold | Use the fix suggestion or the Contrast Calculator; see [Color contrast](color-contrast.md) | [@a11y-inspector pp.366-367] |
| "Dynamic Text font sizes are unsupported" | The text does not respond to Dynamic Type | Fix 3 below; see [Dynamic Type](dynamic-type.md) for the rule | [@a11y-inspector pp.366-368] |
| "Potentially inaccessible text" (or any "Potentially …") | May be a false positive | Check it by hand | [@a11y-inspector pp.366-368] |

### Fix 3: contrast and Dynamic Type

The book's fix for the demo screen uses system colors and text styles. [@a11y-inspector pp.368-369] The SwiftUI listing starts from `.font(.system(size: 28))` on the "Summary" title (p.365). [@a11y-inspector p.365]

```swift
// Adapted from [@a11y-inspector pp.368-369]
// Fix 3 (SwiftUI)
private let textColor: Color = Color(uiColor: .label)

Text("Summary")
    .font(.title)
    .accessibilityAddTraits(.isHeader)
Text("MacBook Pro - M1 Pro")
    .font(.title3)
Text("MacBook Polish Cloth")
    .font(.title3)
```

The UIKit fix sets each label's color to `.label` and turns on `adjustsFontForContentSizeCategory`. [@a11y-inspector p.368] See [Dynamic Type in UIKit text controls](dynamic-type-uikit.md) for that API. [full listing](../raw/chapters/a11y-inspector.md#p368)

## Tips

- Audit on SwiftUI can give unexpected results, the book says. Check the Xcode inspector pane too, and run on a device. [@a11y-inspector p.365]
- **Not in the book:** the seven option categories appear only in a screenshot; the text does not say what each one checks. [@a11y-inspector p.375]
- **Not in the book:** the SwiftUI Fix 3 listing is headed `AXInspectorFig4ViewController.swift`, a name that does not match the other SwiftUI files, and it shows `textColor` declared but not applied to a view. [@a11y-inspector p.368]

## Since the book

- **Book gap:** Apple's article on audits says what each option checks. Element description: every element has a descriptive label. Hit region: elements too small to interact with. Contrast: color contrast between overlapping elements. Element detection: content that may need to be exposed as separate accessibility children. Clipped text: labels that may clip at larger Dynamic Type sizes. Traits: the element implements what its traits require. Dynamic Type (the book's screenshot shows Large Text): text supports Dynamic Type. Clearing every issue does not guarantee an accessible app, so still test with VoiceOver. ([Apple: Performing accessibility audits for your app](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app), checked 2026-12-01)
- **Book gap:** `performAccessibilityAudit(for:_:)` on `XCUIApplication` (iOS 17) runs the same audit in a UI test, and the test fails on any issue it finds. File > Save Audit Report As… exports the Inspector's audit results as one HTML file to share. ([Apple: performAccessibilityAudit(for:_:)](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit(for:_:)), [Apple: Performing accessibility audits for your app](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app), checked 2026-12-01)

## Related

- [Accessibility Inspector](accessibility-inspector.md): the Inspection mode and how to open the tool
- [Color contrast](color-contrast.md): the contrast thresholds behind the Contrast results
- [Dynamic Type](dynamic-type.md): the rule behind the text-style fix
- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): `adjustsFontForContentSizeCategory` and friends
- [Accessibility audit checklist](accessibility-audit-checklist.md): the full review that uses the audit as one step
- [Testing Dynamic Type](dynamic-type-testing.md): testing text sizes with overrides, Control Center and previews
- Playbooks that use this page: [Test a screen with assistive technologies](test-accessibility.md)
