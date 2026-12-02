---
type: topic
title: Color contrast
summary: "Check the contrast of every text and background pair, in both appearances, with the Color Contrast Calculator, and fix failures with system label colors."
aliases: [contrast ratio, Color Contrast Calculator, Contrast Calculator, low contrast text]
domains: [design, accessibility]
frameworks: []
platforms: [iphone, ipad]
sources: [design-color p.533, design-color pp.537-538, a11y-inspector pp.367-369, a11y-inspector pp.375-376, tech-dark-mode p.1109]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Color contrast

Contrast heads the book's list of accessibility concerns to weigh when you choose colors, and it sets the bar on iOS at a ratio of 7:1 [@design-color p.537]. Accessibility Inspector's audit flags text that falls short [@a11y-inspector p.367]. Use this page when you pick text and background colors, and when an audit flags them.

## Rules

- Aim for a contrast ratio of 7:1, which the book calls the gold standard on iOS. [@design-color p.537]
- Never let two colors fall below 4.5:1. For custom foreground and background colors, aim for 7:1, more so for small text such as captions and footnotes. [@tech-dark-mode p.1109]
- Stay with the system's semantic colors where you can; they reach that ratio easily. [@design-color p.537; @a11y-inspector p.375]
- Check every pair anyway: some combinations of system colors still fall short. [@design-color p.537]
- Check contrast in the design tool while you design, and with Accessibility Inspector's color contrast calculator while you test as a developer. [@design-color p.537]
- Check dark mode on a device from the start; contrast is the easiest color mistake to make there. [@design-color p.533]
- If the app has custom colors, as nearly every app does for its brand → make sure each pair passes the contrast threshold. [@a11y-inspector p.375]
- If a pair fails → put both colors into the Contrast Calculator and change them until the result passes. It updates as you edit the values. [@a11y-inspector pp.375-376]
- If the audit flags the text of plain labels → switch them to the system label color: `.label` in UIKit, `Color(uiColor: .label)` in SwiftUI. The code is on [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md#fix-3-contrast-and-dynamic-type). [@a11y-inspector p.368]

How your colors hold up with Increase Contrast and Reduce Transparency on is covered on [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md).
## How it works

The audit reports low contrast as "Contrast failed" or "Contrast nearly passed". The question mark icon of a warning opens a fix suggestion: a text or a background color that would raise the ratio, and a "Show Contrast Calculator" link [@a11y-inspector p.367].

The Color Contrast Calculator, as the book's screenshot shows it [@a11y-inspector p.376]:

| Field | Holds | Book's example |
|---|---|---|
| Text | Text color in RGB and hex | #6418CC (purple) |
| Background | Background color in RGB and hex | #F2F2F6 (light gray) |
| Text Size | Slider, in points | 13 pt |
| Contrast ratio | The computed ratio | 7.4:1 |
| Result | Whether the pair passes | Passes for any text size |
| Preview | Sample text in the two colors | Lorem ipsum text |

## Pitfalls

- The fix suggestion in the book's screenshot aims for a ratio above 3.0, short of the 7:1 the book calls the gold standard; the book never says which ratio clears an audit warning. [@a11y-inspector p.367; @design-color p.537]
- **Not in the book:** which threshold the Calculator applies, and how it depends on the text size. The text speaks only of the "recommended" threshold, and the fields appear only in a screenshot. [@a11y-inspector pp.375-376]
- **Not in the book:** a way to open the Calculator other than the link in a fix suggestion. [@a11y-inspector p.367; @a11y-inspector p.375]

## How to test

- Run Accessibility Inspector's audit on each screen, use the eyeball icon to find the flagged element, and the question mark icon for the fix. [@a11y-inspector p.367]
- After the fix, run the audit again to confirm the warnings are gone. [@a11y-inspector pp.368-369]

The full audit workflow is on [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md).

## Since the book

- **Book gap:** Accessibility Inspector judges contrast by WCAG Level AA: 4.5:1 for text up to 17 pt, 3:1 for text at 18 pt, and 3:1 for bold text, below the 7:1 the book aims for. If an app misses the minimum by default, the HIG asks at least for a higher-contrast color scheme under Increase Contrast, checked in light and dark. ([Apple: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), checked 2026-12-01)
- **Book gap:** Open the calculator in Accessibility Inspector with Window > Show Color Contrast Calculator (⌥⌘C). ([Apple: Testing system accessibility features in your app](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app), checked 2026-12-01)

## Related

- [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md): running the audit and the Fix 3 code
- [Differentiate Without Color, Invert Colors and Increase Contrast](accessibility-color-settings.md): the settings that change your colors after you chose them
- [Semantic colors](semantic-colors.md): system colors that start with good contrast, and the Dark Mode chapter's targets for custom colors
- [Dark Mode](dark-mode.md): the appearance where contrast mistakes are easiest to make
- [Color starts with typography](color-hierarchy.md): ranking content with text colors and their shades
- [Tint and accent color](tint-and-accent-color.md): where iOS applies the app's tint, and the brand color as a likely fit for it
- [Reduce Transparency](reduce-transparency.md): opaque backgrounds instead of blur
- Checklists that use this page: [Dark Mode checklist](dark-mode-checklist.md), [Design review checklist](design-review-checklist.md)
