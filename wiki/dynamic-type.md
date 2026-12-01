---
type: topic
title: Dynamic Type
summary: "Choose fonts by text style, never by fixed point size, so all text follows the user's size setting. SwiftUI does this by default and UIKit needs an opt-in."
aliases: [text size, larger text, content size category, UIFont.TextStyle, Font.TextStyle, text styles, semantic font, hardcoded font size]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type pp.191-197, a11y-dynamic-type pp.207-210, ux-text pp.927-929, a11y-adaptable pp.242-244, a11y-inspector pp.365-368]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Dynamic Type

Dynamic Type, around since iOS 7, lets every user read text at the size they pick; after VoiceOver the book counts it as perhaps the accessibility API with the most impact [@a11y-dynamic-type p.191]. An app that ignores it can be unreadable for some people, and they may delete it [@a11y-dynamic-type pp.191-192]. The "Text that Works" chapter puts it first: if you take one thing away, use Dynamic Type [@ux-text p.927].

## Rules

- Make all text respond to Dynamic Type. It is the first of the book's three text rules; the other two are an adaptable layout and avoiding truncation (see [Layouts that survive large text](dynamic-type-layout.md) and [Wrap text instead of truncating it](text-truncation-and-wrapping.md)). [@a11y-dynamic-type p.192]
- Pick a font by the role its text plays ("a headline"), never by a point size ("24 point"). That role is the text style. [@a11y-dynamic-type p.195; @ux-text p.928]
- SwiftUI: leave the font alone or set a text style. `Text` without a font uses `.body` and already scales; `.font(.headline)` picks another style. [@a11y-dynamic-type p.207; @ux-text p.927]
- SwiftUI: don't pass a point size. `.font(.system(size: 10))` keeps the text at 10 points whatever the user's setting. [@a11y-dynamic-type p.207]
- SwiftUI: when you set a font, pass a text style, not a size: `system(_:design:weight:)` takes the style plus an optional design and weight. [@ux-text p.927]
- UIKit: opt in every `UILabel`, `UITextView` and `UITextField`. Assign `UIFont.preferredFont(forTextStyle:)` and set `adjustsFontForContentSizeCategory` to true. The API is on [Dynamic Type in UIKit text controls](dynamic-type-uikit.md). [@a11y-dynamic-type p.197; @ux-text p.928]
- If you replace a hardcoded size → choose the style whose default size and weight come closest, from Apple's table (below). [@a11y-adaptable pp.242-243]
- If the old font had a weight you want to keep → in SwiftUI, add `.fontWeight` after the style; in UIKit, the style's own weight replaces it unless you use the custom-weight approach on [Custom fonts and weights](dynamic-type-custom-fonts.md). [@a11y-adaptable pp.242-244]
- If you use a custom font, or a glyph or control should grow with the text → scale it with `UIFontMetrics` ([UIFontMetrics](uifontmetrics.md)); SwiftUI scales a custom font relative to a text style. [@a11y-dynamic-type p.197; @a11y-dynamic-type p.208]
- Plan for Dynamic Type when a feature or app is new. Retrofitting a mature app is painful, and the work spans design, accessibility and engineering. [@a11y-dynamic-type pp.209-210]
- Expect Dynamic Type to touch the architecture: a simple container view should probably be a stack view, so the layout can change its axis at large sizes. [@a11y-dynamic-type p.210]
- Check again for hardcoded sizes after quick design tweaks and messy merges; that is how they reach production. [@a11y-adaptable p.244]

## How it works

- A text style names the purpose of the text, not its size, the way semantic colors work for Dark Mode. [@a11y-dynamic-type p.195]
- The style is what makes the font dynamic: the system vends one of several sizes and weights for it, from the user's setting. A `.body` font may be 14 points at the extra small setting and 53 at the largest accessibility size. [@ux-text pp.928-929]
- Apple's reference table lists weight, size and leading of each style for every setting from xSmall to xxxLarge; the book reprints the Large (default) tab. [@a11y-adaptable p.243]

Style names from [@a11y-dynamic-type pp.195-197], roles from [@ux-text p.928], weight and size at the default Large setting from [@a11y-adaptable p.243]:

| UIKit `UIFont.TextStyle` | SwiftUI `Font.TextStyle` | Role | At Large |
|---|---|---|---|
| `largeTitle` | `largeTitle` | Primary or title headings | Regular, 34 pt |
| `title1` | `title` | First-level headings | Regular, 28 pt |
| `title2` | `title2` | Second-level headings | Regular, 22 pt |
| `title3` | `title3` | Third-level headings | Regular, 20 pt |
| `headline` | `headline` | Body headings | Semibold, 17 pt |
| `subheadline` | `subheadline` | Sub headlines under a headline | Regular, 15 pt |
| `body` | `body` | Primary and long-form text | Regular, 17 pt |
| `callout` | `callout` | Callouts such as tool tips | Regular, 16 pt |
| `footnote` | `footnote` | Footnotes | Regular, 13 pt |
| `caption1` | `caption` | Standard captions | Regular, 12 pt |
| `caption2` | `caption2` | Alternative captions | Regular, 11 pt |

The book's declarations mark `largeTitle` iOS 11, `title1` to `title3` and `callout` iOS 9 and the rest iOS 7 in UIKit, and SwiftUI's `title2`, `title3` and `caption2` iOS 14. [@a11y-dynamic-type pp.195-197]

## Implementation

### SwiftUI

Default, fixed size and text style side by side [@a11y-dynamic-type p.207] ([full listing](../raw/chapters/a11y-dynamic-type.md#p207)):

```swift
// Adapted from [@a11y-dynamic-type p.207]
// Responds to content size changes automatically
Text("Dynamic Type")

// Stays at 10 points no matter the content size change
Text("System Font: Size 10")
    .font(.system(size: 10))

Text("Text Style: Headline")
    .font(.headline)
```

The Adaptable Interfaces chapter fixes `.font(.system(size: 22, weight: .semibold))` with a style plus the old weight [@a11y-adaptable p.244]:

```swift
Text(benefitText)
    .font(.title2)
    .fontWeight(.semibold)
```

### UIKit

The two-step opt-in, its live updates and the reusable extension are on [Dynamic Type in UIKit text controls](dynamic-type-uikit.md). The Adaptable Interfaces fix replaces `UIFont.systemFont(ofSize: 32, weight: .heavy)` with a text style [@a11y-adaptable p.242]:

```swift
textLabel.adjustsFontForContentSizeCategory = true
textLabel.font = UIFont.preferredFont(forTextStyle: .title2)
```

## Pitfalls

- UIKit: a preferred font without `adjustsFontForContentSizeCategory` has the right size when it is assigned, then ignores later changes of the setting. Set both. [@a11y-dynamic-type p.197]
- A fixed SwiftUI size opts the text out silently. The Inspector chapter's demo title starts as `.font(.system(size: 28))`, and its fix switches to `.title` and `.title3`. [@a11y-inspector p.365; @a11y-inspector p.368]
- UIKit: moving from a hardcoded font to a text style changes the weight too; the book's example goes from semibold to regular. [@a11y-adaptable pp.242-243]
- The Adaptable Interfaces listings don't line up: the "before" sets a 32 pt heavy font on `whatsNewLabel`, the fix edits `textLabel`, and the prose speaks of semibold. [@a11y-adaptable pp.242-243]
- p.927 of "Text that Works" calls `system(_:design:weight:)` a modifier, but the printed signature returns `Font`: pass it to `.font(...)`. [@ux-text p.927]
- **Not in the book:** a full table of each style's size at the other settings. The pages give the default (Large) table and the body range of 14 to 53 points only. [@a11y-adaptable p.243; @ux-text p.929] [Custom fonts and weights](dynamic-type-custom-fonts.md) has the book's log of three styles at a few other settings.

## How to test

- Run the Audit in Accessibility Inspector: text that ignores Dynamic Type shows up as "Dynamic Text font sizes are unsupported". [@a11y-inspector pp.366-368] See [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md).

To change the text size while the app runs, see [Testing Dynamic Type](dynamic-type-testing.md).

## Since the book

- **Book gap:** The HIG's Typography specifications list the weight, size and leading of every text style at every iOS setting, from xSmall to AX5, not only Large; body runs from 14 points at xSmall to 53 at AX5. Apple Design Resources offer the same tables for download. ([Apple: Typography](https://developer.apple.com/design/human-interface-guidelines/typography), checked 2026-12-01)

## Related

- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): `adjustsFontForContentSizeCategory`, `preferredFont(forTextStyle:)` and reacting to size changes
- [UIFontMetrics](uifontmetrics.md): scaling custom fonts and plain values with a text style
- [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md): keeping a custom font or weight while the size scales
- [Layouts that survive large text](dynamic-type-layout.md): flipping stacks and scrolling at accessibility sizes
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): keeping large text readable
- [Limiting Dynamic Type sizes](dynamic-type-size-limits.md): when and how to cap a view's size range
- [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md): glyphs that grow with the text
- [Testing Dynamic Type](dynamic-type-testing.md): Environment Overrides, Control Center and previews
- [Support Dynamic Type on a screen](support-dynamic-type.md): the steps for a whole screen
- [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md): the audit that flags unscaled text
- [Bold Text and Button Shapes](bold-text-and-button-shapes.md): thicker custom borders and outlined text buttons
- [Clarity, deference and depth](ios-design-themes.md): clarity, deference and depth
- [Text that works](text-principles.md): the book's principles for text
- Playbooks and checklists that use this page: [Stress-test a design against real data](design-robustness-checklist.md), [Dynamic Type and text checklist](dynamic-type-checklist.md), [Adapt a screen to accessibility settings](adapt-to-accessibility-settings.md)
