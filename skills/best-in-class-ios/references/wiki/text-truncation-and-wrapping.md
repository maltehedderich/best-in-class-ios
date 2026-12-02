---
type: topic
title: Wrap text instead of truncating it
summary: "Give labels flexible height so text wraps instead of being cut off. If the height must stay fixed, a minimum scale factor shrinks the text to fit, though it can still clip."
aliases: [minimumScaleFactor, truncation, clipping, ellipsis, wrapping text]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-text p.928, ux-text pp.932-934, a11y-dynamic-type pp.192-193]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Wrap text instead of truncating it

Truncated or clipped text takes away content the user probably wants to read [@a11y-dynamic-type p.193]. Avoiding it is the third of the book's rules for text, after Dynamic Type support and an adaptable layout [@a11y-dynamic-type p.192]. It matters most at large text sizes, where text that fit before is suddenly cut off [@a11y-dynamic-type p.193].

## Rules

- Strive to avoid truncating or clipping text. [@a11y-dynamic-type pp.192-193]
- If the text is a headline that leads to more content, as in a news feed → it may truncate; users understand that the headline hints at the rest. [@a11y-dynamic-type p.193]
- Never let text that explains a feature clip at a larger text size. Content a user could read at a small size must stay readable when they raise the size they rely on. [@a11y-dynamic-type p.193]
- Avoid cutting off text that is part of a larger body of information, and above all text that confirms an action; the book grants a few design reasons to clip. "Sign up with …" leaves the user guessing which method the button uses. [@ux-text p.932]
- Give text a flexible height, and optionally a flexible width; not a flexible width with a fixed height. [@ux-text p.932]
- If the height must stay fixed → set a minimum scale factor, so the text shrinks to fit down to a floor. [@ux-text pp.932-933]
- UIKit: set `numberOfLines = 0` on a label so its text can wrap; the book's Dynamic Type sample does it to account for wrapping. [@ux-text p.928]
- Put the screen in a scroll view: wrapping is easier when the view scrolls ([Layouts that survive large text](dynamic-type-layout.md)). [@ux-text p.932]

| Option | Use when | Cost | Page |
|---|---|---|---|
| Flexible height | By default | The control grows: a button gets taller and its label wraps to two lines | [@ux-text pp.932-933] |
| Minimum scale factor | The height has to stay fixed | The text gets smaller, and still clips if even the floor does not fit | [@ux-text pp.933-934] |

## How it works

- `minimumScaleFactor` takes a value from 0 to 1: the share of the control's current font size the text may shrink to. [@ux-text p.933]
- With a 10 point font and a factor of 0.5, the text ends up anywhere from 10 to 5 points. If no size in that range fits, it is truncated. [@ux-text pp.933-934]

## Implementation

### SwiftUI

The book applies one factor in both frameworks [@ux-text p.933]:

```swift
Text(markdown)
    .minimumScaleFactor(0.4)
```

### UIKit

The same factor on a label [@ux-text p.933]:

```swift
someLbl.minimumScaleFactor = 0.4
```

## Pitfalls

- A minimum scale factor is no guarantee: when the text does not fit even at the floor, it is clipped anyway. [@ux-text p.934]
- **Not in the book:** pp.933-934 measure the shrink from the control's current font size, but do not say whether shrinking text below the size the user picked is acceptable at accessibility sizes. [@ux-text pp.933-934]
- **Not in the book:** the wrapping button appears as a screenshot only. The pages print no code for a control whose height follows its label, and no SwiftUI code for wrapping. [@ux-text pp.932-933]

## How to test

Compare the screen at a small and at a large text size. Everything readable at the small size must still be readable at the large one, without a trailing ellipsis as in "Customize Fe..". [@a11y-dynamic-type p.193] The ways to change the size are on [Testing Dynamic Type](dynamic-type-testing.md).

## Since the book

- **Book gap:** On a `UILabel`, `minimumScaleFactor` takes effect only when `adjustsFontSizeToFitWidth` is `true` (both default to off), and Apple intends this autoshrinking for single-line labels. ([Apple: adjustsFontSizeToFitWidth](https://developer.apple.com/documentation/uikit/uilabel/adjustsfontsizetofitwidth), [Apple: UILabel.minimumScaleFactor](https://developer.apple.com/documentation/uikit/uilabel/minimumscalefactor), checked 2026-12-01)
- **Book gap:** SwiftUI text wraps by default: the `lineLimit` environment value is `nil`, so text uses as many lines as it needs until `lineLimit(_:)` caps it. In UIKit, `numberOfLines` defaults to 1, and 0 removes the limit. ([Apple: lineLimit](https://developer.apple.com/documentation/swiftui/environmentvalues/linelimit), [Apple: numberOfLines](https://developer.apple.com/documentation/uikit/uilabel/numberoflines), checked 2026-12-01)

## Related

- [Layouts that survive large text](dynamic-type-layout.md): scroll views, stack flips and the Inspector's fix for truncated labels
- [Text direction and length across languages](text-direction-and-length.md): translations that run longer need room to wrap as well
- [ViewThatFits](viewthatfits.md): swapping a long string for a shorter one when space is tight
- [Text that works](text-principles.md): the principle "wrap, don't clip" among the chapter's text rules
- [Dynamic Type](dynamic-type.md): the size setting that makes text outgrow its space
- [Testing Dynamic Type](dynamic-type-testing.md): checking the smallest and largest sizes
- Playbooks and checklists that use this page: [Stress-test a design against real data](design-robustness-checklist.md), [Dynamic Type and text checklist](dynamic-type-checklist.md), [Support Dynamic Type on a screen](support-dynamic-type.md)
