---
type: source
id: ux-keyboards
title: "Leveraging Hardware Keyboards"
book: ux
pages: [877, 897]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Leveraging Hardware Keyboards

Raw text: [raw/chapters/ux-keyboards.md](../raw/chapters/ux-keyboards.md) · Digest: [meta/digests/ux-keyboards.json](../meta/digests/ux-keyboards.json)

## Summary

Hardware keyboard support on iPad rests on two things: keyboard shortcuts that people can discover, and keyboard navigation that follows the focus system. In UIKit, shortcuts belong in `UIKeyCommand` items inside a `UIMenu` that the app delegate inserts through `UIMenuBuilder`, so the Command-key overlay shows them in categories; SwiftUI attaches the `keyboardShortcut` modifier to a `Button`, including semantic keys such as `defaultAction`. The tips cover selection that follows focus, `UIResponderStandardEditActions`, raw key presses, platform key conventions, discoverability titles and validation, focus halo styling and focus debugging with `UIFocusDebugger` and a launch argument. It assumes familiarity with the responder chain, `UIMenu` and table or collection view delegates, and leaves the pointer to the next chapter.

## Three Key Takeaways

1. Keyboard support serves a person's preferred input mode and the muscle memory that comes with it. [@ux-keyboards p.897]
2. Touch stays primary, but keyboard and mouse input will keep growing, most of all on iPadOS. [@ux-keyboards p.897]
3. The focus system is tied to navigation, so understanding it is required for effective keyboard experiences. [@ux-keyboards p.897]

## Section map

| Section | Page |
|---|---|
| [Keyboard Shortcuts](../raw/chapters/ux-keyboards.md#p878) | 878 |
| [Tips](../raw/chapters/ux-keyboards.md#p886) | 886 |
| › [Selection and Following Focus](../raw/chapters/ux-keyboards.md#p886) | 886 |
| › [UIResponderStandardEditActions](../raw/chapters/ux-keyboards.md#p887) | 887 |
| › [Raw Key Commands](../raw/chapters/ux-keyboards.md#p889) | 889 |
| › [Following Established Patterns](../raw/chapters/ux-keyboards.md#p890) | 890 |
| › [Creating Custom Categories in the Discoverability Window](../raw/chapters/ux-keyboards.md#p891) | 891 |
| › [Discoverability Title](../raw/chapters/ux-keyboards.md#p892) | 892 |
| › [Focus Styles](../raw/chapters/ux-keyboards.md#p893) | 893 |
| › [Debugging Focus](../raw/chapters/ux-keyboards.md#p894) | 894 |
| [Three Key Takeaways](../raw/chapters/ux-keyboards.md#p897) | 897 |

## Notes

- The launch argument is written `-UIFocusLookDebuggerEnabled YES` in the text, while the scheme-editor screenshot shows `-UIFocusLoopDebuggerEnabled YES` (Look versus Loop). [@ux-keyboards p.895]
- The prose calls the modifier `.keyboardModifier` where it means `.keyboardShortcut`. [@ux-keyboards p.883]
- The prose gives the focus callback label as `with coordinator:`, while the code sample uses `withAnimationCoordinator:`. [@ux-keyboards p.894]
- The custom-category sample has an unclosed string literal in `UIMenu(title:"Favorite Samples, …`. [@ux-keyboards p.891]
- The `validate` sample reads `isShowingWhiteBackground`, a property the earlier samples never define (they use `showGreenBackground`). [@ux-keyboards p.893]

## Derived pages

<!-- generated:derived -->
- [Hardware keyboard support](../wiki/hardware-keyboard-support.md) (updated) · topic · pp.877-885, pp.890-893
- [Keyboard focus and selection](../wiki/keyboard-focus-navigation.md) · topic · pp.886-887, pp.893-897
- [keyboardShortcut](../wiki/keyboardshortcut.md) · api · pp.881-886
- [UIKeyCommand and the menu builder](../wiki/uikeycommand.md) (updated) · api · pp.878-881, pp.887-893
- [Polish an app for iPad](../wiki/polish-for-ipad.md) (updated) · playbook · pp.877-887
- [iPad readiness checklist](../wiki/ipad-readiness-checklist.md) (updated) · checklist · pp.877-897
- [Launch arguments](../wiki/launch-arguments.md) (updated) · tool · pp.894-895
<!-- /generated:derived -->
