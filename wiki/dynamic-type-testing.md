---
type: tool
title: Testing Dynamic Type
summary: Check the smallest and largest sizes with Xcode's Environment Overrides, the Control Center text size control and previews of every size category.
aliases: [Environment Overrides, Simulator Overrides, Control Center text size, size category previews, preview all Dynamic Type sizes]
domains: [accessibility, tooling]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-dynamic-type p.197, a11y-dynamic-type p.207, a11y-dynamic-type pp.222-227, ux-text pp.943-945, a11y-shortcuts pp.380-382]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Testing Dynamic Type

Xcode and iOS give you several ways to change the text size, on a device or in the Simulator: Xcode's Environment Overrides, the Control Center text size control, the Accessibility Shortcuts, and Xcode Previews [@a11y-dynamic-type p.222; @a11y-shortcuts pp.380-381; @ux-text p.943]. They answer one question: does the screen hold up at every size? [@a11y-dynamic-type p.222]

## When to use

- If you test with any method → test the smallest size, then the largest. A layout that survives both should survive the sizes between. [@a11y-dynamic-type pp.222-223]
- If the app is running and you want to change the size without leaving Xcode → use Environment Overrides. [@a11y-dynamic-type p.224]
- If you want to check that the app follows the setting immediately, as users change it → use the Control Center text size. A size that waits for a reload is a problem. [@a11y-dynamic-type p.224]
- If you want to see many sizes of one view side by side → use Xcode Previews, for SwiftUI and UIKit views. [@ux-text p.943; @a11y-dynamic-type p.225]

## Setup

Control Center: open Settings, then Control Center, and add Text Size. Accessibility Shortcuts is in the same list. [@a11y-dynamic-type p.224; @a11y-shortcuts pp.380-381] The shortcuts are covered on [Accessibility shortcuts for testing](accessibility-shortcuts.md).

## Usage

1. **Environment Overrides (Xcode, iOS 13 and later).** While the app runs, press the Environment Overrides button at the right of the debug area toolbar. The popover has Appearance, a Text switch with a Dynamic Type slider, and Accessibility checkboxes. [@a11y-dynamic-type pp.223-224]
2. **Control Center.** Swipe down from the top right and use the Text Size control. [@a11y-dynamic-type p.224] Long press the Text Size icon to see its options. [@a11y-shortcuts p.381]
3. **Accessibility Shortcuts.** The book's author calls this the technique he uses most for testing: a quick way to change Dynamic Type, turn on VoiceOver and more. [@a11y-shortcuts p.380]
4. **Previews, every size.** Loop over all size categories and set each in the environment [@a11y-dynamic-type p.225] ([full listing](../raw/chapters/a11y-dynamic-type.md#p225)):

```swift
// Adapted from [@a11y-dynamic-type p.225]
ForEach(ContentSizeCategory.allCases, id: \.self) { contentSize in
    DynamicTypeFig2View()
    .previewLayout(.sizeThatFits)
    .previewDisplayName("\(contentSize)")
    .environment(\.sizeCategory, contentSize)
}
```

5. **Previews, two sizes.** Preview the view at the smallest and the largest size only [@ux-text pp.943-944]:

```swift
// Adapted from [@ux-text pp.943-944]
TextThatWorksFig1View()
    .environment(\.sizeCategory, .extraSmall)

TextThatWorksFig1View()
    .environment(\.sizeCategory, .accessibilityExtraExtraExtraLarge)
```

6. **Accessibility Inspector.** Its Dynamic Type slider and its audit are on [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md) and [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md).

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| Text stays the same size at the largest setting | It uses a fixed size or lacks the UIKit opt-in | See [Dynamic Type](dynamic-type.md) and [Dynamic Type in UIKit text controls](dynamic-type-uikit.md) | [@a11y-dynamic-type p.197; @a11y-dynamic-type p.207] |
| Text does not change until the view reloads | The view does not react to size changes live | Observe the change; see [Dynamic Type in UIKit text controls](dynamic-type-uikit.md) | [@a11y-dynamic-type p.224] |
| Stack turns vertical and labels wrap at the AX sizes | The adaptable layout works | Nothing more; see [Layouts that survive large text](dynamic-type-layout.md) | [@a11y-dynamic-type pp.225-226] |

## Tips

- Compare other apps at the smallest and largest sizes through Control Center. Apple's stock apps are a good place to look when you are stuck on a design. [@a11y-dynamic-type pp.224-225]
- The book develops most of its UIKit samples as Xcode Previews, with helper code in the sample project under "Preview Helpers". [@ux-text p.944]
- The Environment Overrides screenshot shows a Text switch, but the page does not say what the other Accessibility checkboxes change. [@a11y-dynamic-type p.224]
- The prose under the preview on p.225 says the `AdaptableStack` turns horizontal at an accessibility size. The printed code uses a `VStack` there, and the screenshot's stacked lines on p.226 agree with the code. [@a11y-dynamic-type pp.225-226]
- The prose on p.380 says the Accessibility Shortcuts menu changes Dynamic Type, but the menu in the screenshot lists Background Sounds, VoiceOver, Switch Control and Voice Control. The Text Size control on p.381 is a separate button. [@a11y-shortcuts pp.380-381]
- The previews use `PreviewProvider`, `ContentSizeCategory` and the `sizeCategory` key, as printed. **Not in the book:** a Dynamic Type preview written with the `#Preview` macro or `dynamicTypeSize`; other chapters print `#Preview`, but none sets a size. [@a11y-dynamic-type p.225; @ux-text p.943]
- **Not in the book:** the Preview Helpers code for UIKit views is not printed; only its location in the sample project. [@ux-text p.944]

## Since the book

- **Apple docs:** Control Center is customized in Control Center itself: open it, tap the button at its top left, tap Add a Control, then choose a control from the gallery, which includes categories of accessibility controls. Touching and holding a control still shows its options. ([Apple: Use and customize Control Center on iPhone](https://support.apple.com/guide/iphone/use-and-customize-control-center-iph59095ec58/ios), [Apple: Quickly turn accessibility features on or off on iPhone](https://support.apple.com/guide/iphone/quickly-turn-accessibility-features-on-or-off-iph3e2e31a5/ios), checked 2026-12-01)
- **iOS 27:** Apple's documentation marks `PreviewProvider`, `previewLayout(_:)` and `previewDisplayName(_:)` deprecated; write previews with the `#Preview` macro (`Preview(_:body:)`), pass the name as its first argument and the `sizeThatFitsLayout` trait for the layout. `#Preview` also takes a `UIView` body, and iOS 26 adds `Preview(_:traits:arguments:body:)` for a group of previews over a list of arguments. ([Apple: PreviewProvider](https://developer.apple.com/documentation/swiftui/previewprovider), [Apple: previewLayout(_:)](https://developer.apple.com/documentation/swiftui/view/previewlayout(_:)), [Apple: previewDisplayName(_:)](https://developer.apple.com/documentation/swiftui/view/previewdisplayname(_:)), [Apple: Preview(_:traits:arguments:body:)](https://developer.apple.com/documentation/swiftui/preview(_:traits:arguments:body:)), [Apple: Preview init for UIView](https://developer.apple.com/documentation/developertoolssupport/preview/init(_:traits:body:)-3i54d), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks the `sizeCategory` environment value and `ContentSizeCategory` deprecated (iOS 27.3, in beta on the check date); set `dynamicTypeSize` in the environment with a `DynamicTypeSize` value instead. ([Apple: sizeCategory](https://developer.apple.com/documentation/swiftui/environmentvalues/sizecategory), [Apple: ContentSizeCategory](https://developer.apple.com/documentation/swiftui/contentsizecategory), [Apple: dynamicTypeSize](https://developer.apple.com/documentation/swiftui/environmentvalues/dynamictypesize), checked 2026-12-01)
- **Book gap:** The Xcode preview canvas has a Dynamic Type Variants mode that shows a view at different accessibility text sizes side by side, and its Device Settings have a Dynamic Type slider. ([Apple: Interacting with previews in the canvas](https://developer.apple.com/documentation/xcode/interacting-with-previews-in-the-canvas), checked 2026-12-01)
- **Xcode 27:** Simulated devices run in Device Hub. To change the text size of a simulated device, select it in the sidebar and set Text Size in the Settings inspector, then run the app and check that it adjusts. ([Apple: Configuring the environment of a simulated device](https://developer.apple.com/documentation/xcode/configuring-the-environment-of-a-simulated-device), [Apple: Device Hub](https://developer.apple.com/documentation/xcode/device-hub), [Apple: Xcode updates](https://developer.apple.com/documentation/updates/xcode), checked 2026-12-01)

## Related

- [Dynamic Type](dynamic-type.md): what to fix when a test fails
- [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md): the Inspector's Dynamic Type slider
- [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md): the audit that flags unscaled text
- [Accessibility shortcuts for testing](accessibility-shortcuts.md): the triple-press menu and Control Center buttons
- [Dynamic Type and text checklist](dynamic-type-checklist.md): the review to run once the sizes work
- [Development assets](development-assets.md): preview and test assets that never ship
- [Custom fonts and weights with Dynamic Type](dynamic-type-custom-fonts.md): custom fonts and weights that still scale
- [Layouts that survive large text](dynamic-type-layout.md): layouts that flip, wrap and scroll at large sizes
- [Limiting Dynamic Type sizes](dynamic-type-size-limits.md): capping the text size of views that cannot grow
- [Dynamic Type in UIKit text controls](dynamic-type-uikit.md): preferred fonts and size changes in UIKit text controls
- [Scaling images at accessibility sizes](image-scaling-for-accessibility-sizes.md): glyphs that grow with accessibility text sizes
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): wrapping text instead of cutting it off
- Playbooks that use this page: [Support Dynamic Type on a screen](support-dynamic-type.md), [Test a screen with assistive technologies](test-accessibility.md)
