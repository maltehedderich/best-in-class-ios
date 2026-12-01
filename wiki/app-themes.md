---
type: topic
title: App themes
summary: "A light, dark or system picker is not a theme. Real app-wide themes are costly to build; if one is critical to the app, tell the developers early."
aliases: [theme, custom theme, appearance picker, light dark system picker]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-color pp.534-536]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# App themes

Some apps let users pick an app-wide theme. The book separates that from a much smaller feature that looks similar: a picker that keeps the app in light mode, in dark mode, or with the system [@design-color pp.534-535]. Use this page when a design calls for either one.

## Rules

- If an app-wide theme option is critical to the app → tell the developers early (and, the book adds, buy them lunch). It is complex to build and full of edge cases. [@design-color p.534]
- Don't count a light, dark or follow-the-system picker as a theme. The system is built to work that way, so it is cheap for developers. [@design-color p.535]
- The author usually advocates following the system. If you still design a picker, it should not cause developers any trouble. [@design-color p.535]

## How it works

| Option | What it is | Cost for developers | Page |
|---|---|---|---|
| App-wide theme | A theme option that changes the whole app | High: complex, technical, a fight with many edge cases | [@design-color p.534] |
| Appearance picker | Always light, always dark, or follow the system | Low: the system is built to work this way | [@design-color p.535] |

The book's reasoning: themes are fun for designers, who get to try many ideas, but the work lands on the developers [@design-color p.534].

## Examples

- **Fantastical's Appearance settings:** two rows of three phone thumbnails, one row for light mode and one for dark mode, each offering Fantastical, Light and Dark. The book's example of a picker that is not a theme. [@design-color p.535]

## Pitfalls

- Don't judge the cost of a theme by screens like Fantastical's Appearance settings. Those are the cheap picker, not a theme. [@design-color p.535]
- **Not in the book:** which edge cases make themes hard, or how to build one. [@design-color p.534]
- **Not in the book:** code for the picker on these pages. The SwiftUI modifier that forces a scheme is on [Reading the interface style](interface-style.md). [@design-color p.535]

## Since the book

- **HIG:** The HIG says to avoid an app-specific appearance setting: people then have to adjust more than one setting, and may think the app is broken when it ignores their system choice. That is firmer than the author's preference for following the system. In rare cases, such as immersive media viewing, the HIG suggests a permanently dark appearance. ([Apple: Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode), checked 2026-12-01)
- **Book gap:** A light, dark or system picker maps to `preferredColorScheme(_:)` in SwiftUI, where `nil` defers to the system, and to `overrideUserInterfaceStyle` in UIKit, where `.unspecified` inherits the system style. ([Apple: preferredColorScheme](https://developer.apple.com/documentation/swiftui/view/preferredcolorscheme%28_:%29), [Apple: overrideUserInterfaceStyle](https://developer.apple.com/documentation/uikit/uiviewcontroller/overrideuserinterfacestyle), checked 2026-12-01)

## Related

- [Dark Mode](dark-mode.md): the system appearance, and why to support it through the system APIs
- [Reading the interface style](interface-style.md): reading the style and forcing it with `preferredColorScheme(_:)`
- [Tint and accent color](tint-and-accent-color.md): the brand color as the app's tint
