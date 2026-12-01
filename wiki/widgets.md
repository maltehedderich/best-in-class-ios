---
type: topic
title: Widgets
summary: "A widget shows glanceable, timely content from a timeline the system refreshes on a budget. Start with one small widget and handle the signed-out and empty states."
aliases: [WidgetKit, Home Screen widget, Lock Screen widget, StandBy, widget families, widgetFamily, supportedFamilies, widget update budget, reload budget, widget gallery]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-widgetkit pp.1378-1387, tech-widgetkit p.1391, tech-widgetkit pp.1396-1398, tech-widgetkit pp.1400-1402, ux-loading-states p.731]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Widgets

WidgetKit (iOS 14 and later) puts small, glanceable pieces of an app on the Home Screen, in Smart Stacks and in the Today View; widgets have since spread to the Lock Screen, StandBy, Live Activities, watchOS, the iPad Lock Screen and macOS Sonoma [@tech-widgetkit pp.1378-1379]. People now expect third-party apps to offer them [@tech-widgetkit p.1380]. A widget lives in its own extension, is built only with SwiftUI, and updates from a timeline that the system schedules [@tech-widgetkit pp.1381-1382].

## Rules

- Show information that is useful and timely enough to act on; that is what a widget is for. [@tech-widgetkit p.1381]
- Start with one widget and get it right. Ask three questions: what quick, useful information can it show, should the user act on it (an interactive widget), and which sizes fit. Ship that, then add sizes, options and places. [@tech-widgetkit p.1400]
- For a fuller plan, the book relays the questions Apple's article on getting started with WidgetKit proposes: which features each platform has, other frameworks to use, the required appearances and sizes, what powers content updates, animation, interactivity (deep links, buttons, toggles), configuration options, Smart Stack visibility and functional constraints. [@tech-widgetkit p.1387]
- Limit the sizes on offer with `.supportedFamilies`; the book's first widget passes `[.systemSmall]`. Without it the widget offers every size. [@tech-widgetkit p.1391]
- Add the widget as a WidgetKit extension target, where the usual extension rules apply: data or models in a framework or Swift package will help, and you will want shared app groups. [@tech-widgetkit p.1381]
- Ask for the fewest updates that keep the widget useful: once a day for some apps, once a minute for others. The system decides, and no update is guaranteed. [@tech-widgetkit pp.1381-1382]
- Expect production questions such as a user who is not signed in. The book's adapted production view answers them before it lays out content: it checks for a signed-out user, then for empty data, and shows a sign-in or empty view instead. [@tech-widgetkit p.1397]
- Read `widgetFamily` from the environment and give each size its own view where the content needs it. [@tech-widgetkit p.1385; @tech-widgetkit pp.1397-1398]
- If users should act from the widget → use a `Button` or `Toggle` driven by an App Intent (iOS 17 and later); the details are on [Interactive widgets](interactive-widgets.md). [@tech-widgetkit pp.1384-1385]
- Widgets can still be tricky to set up, so the author thinks it a good idea to tell people the app has widgets, and even how to add them, with a callout, a tip or something similar. Up Ahead has a widget guide in its settings; Buffer lists its widgets, like the system gallery, with the steps to add one. [@tech-widgetkit pp.1400-1402]

## How it works

- WidgetKit renders the widget's views in a separate process, so the system knows ahead of time what each widget will show. [@tech-widgetkit p.1381]
- A `TimelineProvider` vends dated entries plus a policy that says what to do when the entries run out: `atEnd`, `.after(Date)` or `.never`. The provider, entry and reload calls are on [TimelineProvider and the widget building blocks](timelineprovider.md). [@tech-widgetkit pp.1382-1383]
- Every requested update spends from a budget. The system weighs whether the app is in the foreground, the last reload and how often the widget is viewed, and keeps retuning from the last 24 hours of use. [@tech-widgetkit pp.1381-1382]
- Widgets have always been able to open their app through a link; on iOS 17 and later its buttons and toggles can also change data and reload with animation. [@tech-widgetkit p.1384]
- Some reloads cost no budget, as Apple documents: while the app is in the foreground or has an active audio or navigation session, when the widget runs an app intent (a tapped button, a flipped toggle) or an animation, and when the locale, Dynamic Type or accessibility settings change. [@tech-widgetkit p.1382]
- A widget's placeholder looks like a skeleton screen, but the book says the two are not the same, for two reasons: its placement promises the finished interface, which it always matches one to one, and it masks sensitive data. [@ux-loading-states p.731]

Where each family can appear, as the book's table lists it (accessory corner is watchOS only) [@tech-widgetkit pp.1385-1387]:

| Family | iPhone | iPad | watchOS | macOS |
|---|---|---|---|---|
| Small (`.systemSmall`) | Home, Today, StandBy | Home, Today, Lock | none | Desktop, Notification |
| Medium (`.systemMedium`) | Home, Today | Home, Today | none | Desktop, Notification |
| Large (`.systemLarge`) | Home, Today | Home, Today | none | Desktop, Notification |
| Extra large | none | Home, Today | none | Desktop, Notification |
| Accessory circular | Lock Screen | Lock Screen | Stacks, Complications | none |
| Accessory corner | none | none | Complications | none |
| Accessory rectangular | Lock Screen | Lock Screen | Stacks, Complications | none |
| Accessory inline | Lock Screen | Lock Screen | Complications | none |

## Implementation

### SwiftUI

A production widget view from the book checks sign-in, then empty data, then switches on the family; the large case reuses the medium view [@tech-widgetkit pp.1397-1398] ([full listing](../raw/chapters/tech-widgetkit.md#p1397)):

```swift
// Adapted from [@tech-widgetkit pp.1397-1398]
@Environment(\.widgetFamily) var family: WidgetFamily
let hasPasswordSet = WidgetData.hasPasswordSet
var entry: UpcomingWeatherTimelineProvider.Entry
@ViewBuilder
var body: some View {
    if (!hasPasswordSet && !entry.isShowingInPreview) {
        SignInView().padding()
    } else if entry.forecast.isEmpty {
        NoForecastFoundView().padding()
    } else {
        switch family {
        case .systemSmall:
            UpcomingWeatherSmallWidgetView(entry: entry)
        // …
        default:
            UpcomingWeatherMediumWidgetView(entry: entry)
        }
    }
}
```

## Pitfalls

- Only `Button` and `Toggle` are interactive; the other limits are on [Interactive widgets](interactive-widgets.md). [@tech-widgetkit pp.1383-1384]
- **Not in the book:** the sample reads `WidgetData.hasPasswordSet` and `entry.isShowingInPreview` but does not show where either value comes from, nor the bodies of `SignInView` and `NoForecastFoundView`. [@tech-widgetkit p.1397]
- **Not in the book:** the pages name eight families, but print case names only for small, medium and large. [@tech-widgetkit p.1385; @tech-widgetkit pp.1397-1398]
- **Not in the book:** p.1384 says widgets have always been able to open their app through a link, but no page prints how a tap on a widget leads to a screen in the app. [@tech-widgetkit p.1384]
- **Not in the book:** p.1391 says a widget whose content users choose needs a dynamic configuration instead of a static one, and p.1400 suggests making a widget configurable later; neither prints the code. [@tech-widgetkit p.1391; @tech-widgetkit p.1400]

## How to test

- Run the widget and look for the red X: it marks a view the widget does not support. [@tech-widgetkit p.1384]
- Add the widget the way a user would: press and hold the Home Screen, tap the + button, find the app and choose a widget. Buffer prints these steps in its own widget guide. [@tech-widgetkit p.1402]

## Since the book

- **iOS 26:** Widgets reach more places: small system widgets also appear in CarPlay, where, as in StandBy, the system scales the small family up and removes its background, and widgets run on Apple Vision Pro. The HIG (updated 2026-10) adds Apple HomeView, which shows small widgets on its Home Screen and Modular face. ([Apple: Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets), [Apple: WidgetKit updates](https://developer.apple.com/documentation/updates/widgetkit), checked 2026-12-01)
- **iOS 27:** `WidgetFamily` gains `systemExtraLargePortrait`. Its reference says it can appear on the iOS Home Screen, while the HIG's table (updated 2026-10) still lists both extra-large sizes as not supported on iPhone. ([Apple: WidgetFamily.systemExtraLargePortrait](https://developer.apple.com/documentation/widgetkit/widgetfamily/systemextralargeportrait), [Apple: Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets), checked 2026-12-01)
- **Book gap:** The family cases the book does not spell are `systemExtraLarge` (iPadOS and macOS), `accessoryCircular`, `accessoryRectangular`, `accessoryInline` (Lock Screen) and `accessoryCorner` (watchOS only). ([Apple: WidgetFamily](https://developer.apple.com/documentation/widgetkit/widgetfamily), [Apple: Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets), checked 2026-12-01)
- **iOS 26:** With Liquid Glass, people choose a light, dark, clear or tinted look for Home Screen widgets. In clear and tinted the system renders the widget in the `accented` rendering mode: it removes the background, replaces it with glass or a tint, and tints content white. Read `widgetRenderingMode` from the environment, group views with `widgetAccentable(_:)`, set `widgetAccentedRenderingMode(_:)` on images, and keep full-color images for media such as album art. ([Apple: Optimizing your widget for accented rendering mode and Liquid Glass](https://developer.apple.com/documentation/widgetkit/optimizing-your-widget-for-accented-rendering-mode-and-liquid-glass), [Apple: Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets), checked 2026-12-01)
- **Apple docs:** The list of reloads that cost no budget now also includes reloads while the app is the current Now Playing app (`MPNowPlayingInfoCenter`); in StandBy the system refreshes the widget at its own rate, also free. Don't request a reload for locale or appearance changes: the system updates widgets itself. ([Apple: Keeping a widget up to date](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date), checked 2026-12-01)
- **Book gap:** Apple puts numbers on the budget: a widget the user views often typically gets 40 to 70 refreshes a day, roughly every 15 to 60 minutes, and timeline entries should be at least about 5 minutes apart. ([Apple: Keeping a widget up to date](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date), checked 2026-12-01)
- **Book gap:** To open a screen from a tap, put `widgetURL(_:)` on one view of the widget (more than one is undefined); from `systemSmall` and `accessoryRectangular` up, `Link` views can target several screens. Without either, the app gets an `NSUserActivity` whose `userInfo` names the widget's kind and family. ([Apple: Linking to specific app scenes from your widget or Live Activity](https://developer.apple.com/documentation/widgetkit/linking-to-specific-app-scenes-from-your-widget-or-live-activity), checked 2026-12-01)
- **iOS 18:** Apple's guide adds a widget through Edit, not a + button: touch and hold the Home Screen background until the apps jiggle, tap Edit, then Add Widget. Since iOS 26 people can also touch and hold an app icon and pick a widget size to turn it into a widget. ([Apple Support: Add, edit, and remove widgets on iPhone](https://support.apple.com/guide/iphone/add-edit-and-remove-widgets-iphb8f1bf206/ios), checked 2026-12-01)

## Related

- [TimelineProvider and the widget building blocks](timelineprovider.md): entries, reload policies, the configuration, and reloading one widget kind from the app
- [Interactive widgets](interactive-widgets.md): buttons and toggles that run App Intents, and the shared counter sample
- [Smart Stack relevance](smart-stack-relevance.md): intent donation and relevance scores that raise a widget in a Smart Stack
- [Add a widget](add-a-widget.md): the steps from an empty extension to a shipped widget
- [Widget checklist](widget-checklist.md): what to verify before you ship
- [App Shortcuts](app-shortcuts.md): the App Intents a widget button runs, which the book teaches in the Siri Shortcuts chapter
- [App Groups](app-groups.md): sharing user defaults between the app and the widget extension
- [Loading states](loading-states.md): why widget placeholders differ from skeleton screens
- Playbooks that use this page: [Surface app content across the system](surface-app-content.md)
