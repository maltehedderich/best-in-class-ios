---
type: api
title: Reading the interface style
summary: "Read light or dark from the trait collection in UIKit and from colorScheme in SwiftUI, and expect the style to flip when the app goes to the background."
aliases: [UIUserInterfaceStyle, UITraitCollection, traitCollectionDidChange, colorScheme, preferredColorScheme, user interface style]
domains: [technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [tech-dark-mode pp.1104-1106, tech-dark-mode p.1113]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Reading the interface style

Whether Dark Mode is on is a *user interface style*. UIKit exposes it as `UIUserInterfaceStyle` on the trait collection; SwiftUI puts the same information in the environment as the color scheme [@tech-dark-mode pp.1104-1105]. With semantic colors in place, the book says, Dark Mode support is practically done; reading the style is where it goes a bit deeper [@tech-dark-mode p.1104].

## When to use

- If only colors need to change with the style → start with [semantic colors](semantic-colors.md); the book says that with them you are practically done with Dark Mode. [@tech-dark-mode p.1104]
- If UIKit code depends on the style → read `traitCollection.userInterfaceStyle`, and override `traitCollectionDidChange(_:)` to refresh when it changes. [@tech-dark-mode pp.1104-1105]
- If a SwiftUI view depends on the style → read `@Environment(\.colorScheme)`. [@tech-dark-mode pp.1105-1106]
- If SwiftUI code must force light or dark → use `preferredColorScheme(_:)`. Setting `colorScheme` yourself is possible, but typically not the route you want (Gotchas). [@tech-dark-mode p.1106]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIUserInterfaceStyle` | enum | Whether Dark Mode is on; the samples compare it with `.light` | [@tech-dark-mode pp.1104-1105] |
| `self.traitCollection.userInterfaceStyle` | property | The current style, read from a view controller | [@tech-dark-mode p.1104] |
| `UITraitCollection` | class | The state of the display: screen scale factors, size classes, the interface style. Elevation can be queried here too | [@tech-dark-mode p.1104; @tech-dark-mode p.1113] |
| `traitCollectionDidChange(_ previousTraitCollection: UITraitCollection?)` | method to override | Called when the traits change; refresh style-dependent UI here | [@tech-dark-mode pp.1104-1105] |
| `@Environment(\.colorScheme)` | SwiftUI environment value | The SwiftUI counterpart of `UIUserInterfaceStyle`; compare with `.light` | [@tech-dark-mode pp.1105-1106] |
| `preferredColorScheme(_:)` | SwiftUI modifier | Sets the scheme and passes it up the view tree | [@tech-dark-mode p.1106] |
| `colorSchemeContrast` | SwiftUI environment value | `.increased` asks you to keep colors easy to read; see [Semantic colors](semantic-colors.md) | [@tech-dark-mode p.1106] |

## Example

### SwiftUI

A view that names the active style [@tech-dark-mode pp.1105-1106]; [full listing](../raw/chapters/tech-dark-mode.md#p1106).

```swift
struct DarkModeFig1View: View {
    @Environment(\.colorScheme) private var scheme

    var body: some View {
        ZStack {
            if scheme == .light {
                Text("Light Mode Enabled")
            } else {
                Text("Dark Mode Enabled")
            }
        }
    }
}
```

### UIKit

The same in a view controller: set the label once in `viewDidLoad()`, then again whenever the traits change. The label text is the book's; see Gotchas [@tech-dark-mode pp.1104-1105]; [full listing](../raw/chapters/tech-dark-mode.md#p1104).

```swift
// Adapted from [@tech-dark-mode pp.1104-1105]
class DarkModeFig1ViewController: BaseSampleViewController {
    // … styleLbl, a UILabel with textColor .label
    override func viewDidLoad() {
        super.viewDidLoad()
        view.addSubview(styleLbl)
        // …
        updateLbl()
    }

    private func updateLbl() {
        styleLbl.text = traitCollection.userInterfaceStyle == .light ? "Regular" : "Light"
    }

    override func traitCollectionDidChange(_ previousTraitCollection: UITraitCollection?) {
        updateLbl()
    }
}
```

## Gotchas

- Setting `colorScheme` in the environment changes only that view and its children; views higher in the tree keep the old scheme, with unexpected results. `preferredColorScheme(_:)` passes the value up the tree instead. [@tech-dark-mode p.1106]
- The style flips between light and dark when the user leaves your app. iOS redraws your hierarchy in the other style to take the snapshot that multitasking shows, so code that reacts to the style runs although the user changed nothing. [@tech-dark-mode p.1113]
- The UIKit sample sets the text "Light" for every style but `.light`, while the prose says the label reads "regular" (light mode) or dark mode. The Example keeps the book's code. [@tech-dark-mode pp.1104-1105]
- **Not in the book:** how to tell a snapshot flip from a real change of style; the page explains only why it happens. [@tech-dark-mode p.1113]
- **Not in the book:** the body of `BaseSampleViewController`, the sample project's base class. [@tech-dark-mode p.1104]

## Since the book

- **iOS 17:** `traitCollectionDidChange(_:)` is deprecated; observe the traits you need with `registerForTraitChanges(_:handler:)` instead. ([Apple: traitCollectionDidChange](https://developer.apple.com/documentation/uikit/uitraitenvironment/traitcollectiondidchange%28_:%29), [Apple: registerForTraitChanges](https://developer.apple.com/documentation/uikit/uitraitchangeobservable-67e94/registerfortraitchanges%28_:handler:%29), checked 2026-12-01)
- **Book gap:** To force a style in UIKit, set `overrideUserInterfaceStyle` on a window, view or view controller; it applies to everything below it, and the default, `.unspecified`, inherits the style from the system or the parent. The `UIUserInterfaceStyle` Info.plist key set to `Light` opts the whole app out, which Apple advises only as a temporary measure. ([Apple: overrideUserInterfaceStyle](https://developer.apple.com/documentation/uikit/uiviewcontroller/overrideuserinterfacestyle), [Apple: Choosing a specific interface style for your iOS app](https://developer.apple.com/documentation/uikit/choosing-a-specific-interface-style-for-your-ios-app), checked 2026-12-01)

## Related

- [Dark Mode](dark-mode.md): when the style matters, elevation, and how to switch it while testing
- [Semantic colors](semantic-colors.md): colors that follow the style without reading it, and the dynamic provider
- [App themes](app-themes.md): why a light, dark or system picker is cheap and an app-wide theme is not
- Checklists that use this page: [Dark Mode checklist](dark-mode-checklist.md)
