---
type: topic
title: Accessible custom tab bars
summary: "A hand-built tab bar needs the isTabBar trait, or an accessibility representation, before VoiceOver treats it as a tab bar."
aliases: [isTabBar, custom tab bar, floating tab bar]
domains: [accessibility]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [a11y-swiftui pp.340-342]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Accessible custom tab bars

SwiftUI makes custom interfaces easy to build, and a hand-made tab bar is a common one: the book's example is a floating capsule of icon buttons that uses none of SwiftUI's built-in tab bar APIs [@a11y-swiftui pp.340-341]. Such a bar looks like a tab bar but is not one to assistive technologies until you say so [@a11y-swiftui pp.341-342].

## Rules

- If a tab bar is built by hand instead of with SwiftUI's tab bar APIs → add the tab bar trait to the view that holds the tabs: `.accessibilityAddTraits(.isTabBar)`. VoiceOver then recognizes the component as a tab bar. [@a11y-swiftui pp.341-342]
- As an alternative to the trait, stand a stock control in for the bar with [accessibilityRepresentation](accessibilityrepresentation.md). [@a11y-swiftui p.342]

## How it works

The book's bar is an `HStack` of four `Button`s, each labelled with an SF Symbol image. Padding and a `Capsule` filled with `.ultraThinMaterial` give it its floating shape, and the trait goes on the `HStack`, after the padding and background modifiers [@a11y-swiftui pp.341-342].

## Implementation

The cited pages show no UIKit code for a custom tab bar.

### SwiftUI

The trait is the last modifier on the bar [@a11y-swiftui pp.341-342] ([full listing](../raw/chapters/a11y-swiftui.md#p341)):

```swift
// Adapted from [@a11y-swiftui pp.341-342]
struct CustomizedTabBar: View {
    // … tabs: four pairs of SF Symbol name and Color
    var body: some View {
        HStack(spacing: 12) {
            ForEach(tabs, id: \.self.0) { tabData in
                Button {

                } label: {
                    Image(systemName: tabData.0)
                        // … rendering mode, color and font
                }
            }
        }
        // … padding and a Capsule background of .ultraThinMaterial
        .padding(.bottom, 64)
        // Mark to the AX Engine as tab bar
        .accessibilityAddTraits(.isTabBar)
    }
}
```

## Pitfalls

- **Not in the book:** what VoiceOver reads for each tab, and how it learns which tab is selected. The sample's buttons have only SF Symbol images, with no accessibility label and no selected state. [@a11y-swiftui pp.341-342]
- **Not in the book:** a representation for a tab bar. p.342 names the alternative but prints no code for it; the book's representation samples are a button and a chart, on [accessibilityRepresentation](accessibilityrepresentation.md). [@a11y-swiftui p.342]

## Since the book

- **iOS 26:** The system tab bar now floats above content at the bottom of the screen on Liquid Glass, the look the book's sample builds by hand, and can minimize on scroll (`tabBarMinimizeBehavior(_:)`). Standard components pick up Liquid Glass and adapt to settings such as reduced transparency automatically; test custom elements with those settings. The HIG reserves Liquid Glass for the functional layer of controls and navigation such as tab bars, and standard materials like the sample's `.ultraThinMaterial` for the content layer; on a custom control, apply glass (`glassEffect(_:in:)`) sparingly. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Apple: glassEffect(_:in:)](https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:)), [Apple: tabBarMinimizeBehavior(_:)](https://developer.apple.com/documentation/swiftui/view/tabbarminimizebehavior(_:)), checked 2026-12-01)
- **Book gap:** The HIG says to include a label with each tab, which the sample's icon-only buttons lack; the `isSelected` trait marks an element as currently selected. ([Apple: Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [Apple: isSelected](https://developer.apple.com/documentation/swiftui/accessibilitytraits/isselected), checked 2026-12-01)
- **Book gap:** In UIKit the trait is `tabBar`, for an element that represents an ordered list of tabs; an element with this trait returns `false` for `isAccessibilityElement`. ([Apple: UIAccessibilityTraits.tabBar](https://developer.apple.com/documentation/uikit/uiaccessibilitytraits/tabbar), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo the system moves the bars of navigation containers, such as a tab view's tab bar, to the side; Apple says to use that bar support rather than a custom bar if bars don't move. A hand-built bar like the sample's gets none of this placement, nor the overflow and compression behavior. ([Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), [Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), checked 2026-12-02)

## Related

- [Tab bars](tab-bars.md): when to use a tab bar and what each tab holds
- [Accessibility traits](accessibility-traits.md): traits in general, and how adding one differs from replacing them
- [accessibilityRepresentation](accessibilityrepresentation.md): the stand-in route the book names as the alternative
- [Labels, hints and values](accessibility-labels-hints-values.md): labelling icon-only buttons such as the tabs
