---
type: source
id: ux-context-menus
title: "Context Menus"
book: ux
pages: [831, 856]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Context Menus

Raw text: [raw/chapters/ux-context-menus.md](../raw/chapters/ux-context-menus.md) · Digest: [meta/digests/ux-context-menus.json](../meta/digests/ux-context-menus.json)

## Summary

Context menus and pull-down buttons are the system menus that expose extra actions for an item or a screen, and both are built on the same API. The chapter shows how to attach them in UIKit (`UIContextMenuConfiguration`, `UIMenu`, `UIAction`) and SwiftUI (`.contextMenu`), including destination previews, multi-item menus, inline dividers, menu sizes and deferred async items. Most of it is a Tips section on keeping menus consistent, short and shallow, on when to add titles, and on delaying navigation until the menu has gone. It assumes the reader knows table and collection view delegates and basic SwiftUI lists, and it uses Photos, Mail, Notes and Files as reference designs.

## Three Key Takeaways

1. Context menus are the system way to offer options for one selected item or several. [@ux-context-menus p.856]
2. Pull-down buttons offer actions for the element they come from or for the screen as a whole. [@ux-context-menus p.856]
3. Use menus with restraint across the app: they are the system way to offer flexible options that would otherwise clutter the interface. [@ux-context-menus p.856]

## Section map

| Section | Page |
|---|---|
| [Navigation Previews](../raw/chapters/ux-context-menus.md#p836) | 836 |
| [Tips](../raw/chapters/ux-context-menus.md#p840) | 840 |
| › [Consistency is Key](../raw/chapters/ux-context-menus.md#p840) | 840 |
| › [Consider Hinting at Context Menu Options](../raw/chapters/ux-context-menus.md#p841) | 841 |
| › [Delay Presentations from Menus](../raw/chapters/ux-context-menus.md#p841) | 841 |
| › [So, What Should Go in a Context Menu?](../raw/chapters/ux-context-menus.md#p843) | 843 |
| › [Context Menus and Exclusivity](../raw/chapters/ux-context-menus.md#p844) | 844 |
| › [Limit Submenus](../raw/chapters/ux-context-menus.md#p845) | 845 |
| › [Limit Dividers to 3](../raw/chapters/ux-context-menus.md#p846) | 846 |
| › [Don't Default to Titles](../raw/chapters/ux-context-menus.md#p849) | 849 |
| › [Using Context Menus to Add or Create App Specific Data](../raw/chapters/ux-context-menus.md#p849) | 849 |
| › [Clip Context Menu Previews Correctly](../raw/chapters/ux-context-menus.md#p850) | 850 |
| › [Menu Sizes](../raw/chapters/ux-context-menus.md#p851) | 851 |
| › [Deferred Actions](../raw/chapters/ux-context-menus.md#p853) | 853 |
| › [Replacing Entire Views with Pull-Down Buttons](../raw/chapters/ux-context-menus.md#p854) | 854 |
| [Three Key Takeaways](../raw/chapters/ux-context-menus.md#p856) | 856 |

## Notes

- The UIKit snippet for clipped previews assigns the rounded path to the `params` constant itself rather than to a property of it, so it does not compile as printed. [@ux-context-menus p.850]
- The SwiftUI divider sample labels the first action "Make as Favorite", while the surrounding list and table call it "Mark as Favorite". [@ux-context-menus p.847]
- The heading says to limit dividers to 3, the text says to stay under about three sections, and the sample has two dividers (three sections). [@ux-context-menus pp.846-848]
- The first listing on p.837 is only a file-path comment; its code lives in the sample project, not in the chapter. [@ux-context-menus p.837]

## Derived pages

<!-- generated:derived -->
- [Context menus](../wiki/context-menus.md) (updated) · topic · pp.831-836, pp.840-841, pp.843-850
- [Pull-down buttons](../wiki/pull-down-buttons.md) (updated) · topic · pp.832-835, pp.854-856
- [Context menu previews](../wiki/context-menu-previews.md) (updated) · api · pp.836-840, pp.841-843, pp.850-851
- [UIMenu and UIAction](../wiki/uimenu.md) (updated) · api · p.833, pp.837-839, pp.846-849, pp.851-854
- [Polish a list screen](../wiki/polish-a-list-screen.md) (updated) · playbook · pp.840-849
<!-- /generated:derived -->
