---
type: topic
title: The status bar and home indicator in design
summary: "Leave the status bar alone. Hide it or the home indicator only for full-screen media and games, and put a blur under it where content scrolls behind."
aliases: [status bar design, hide status bar, hide home indicator, immersive content, content under the status bar]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-bars pp.483-485, design-devices pp.575-578, ux-controllers pp.994-996]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# The status bar and home indicator in design

The status bar always shows at the top of the screen and carries critical information that people are used to seeing [@design-bars p.483]. Designers and developers control little of it, on purpose, so design comes down to two questions: when to hide and show it, and how to keep the design from obstructing it [@design-bars p.484]. The home indicator follows the same logic: hide it only when the content is immersive [@ux-controllers pp.995-996].

## Rules

- Leave the status bar alone in your design. [@design-bars p.483; @design-devices p.577]
- If the screen plays a video or shows other media → hiding the status bar for a while makes sense. [@design-bars p.484]
- If the experience is immersive and full screen (a full-screen photo, a movie, a game) → hiding system chrome such as the status bar and the home indicator is likely fine. [@ux-controllers p.995]
- Outside such cases, it rarely makes sense to hide or disable system chrome; it is there across the system because people use it often. [@ux-controllers p.996]
- Don't hide the status bar to put your own version in its place. The result feels fractured, like an app where something is slightly off. [@design-devices p.577]
- If the app is a game with touch controls → you likely want the system gestures at the screen edges deferred, so that a swipe meant for the game does not go home. [@ux-controllers p.996]
- Put content above or below the safe area almost only for media or games ([Safe areas](safe-area.md)). [@design-devices p.575]
- If content scrolls under the status bar (the design ignores the safe area insets, an element is transparent or clear, or there is no navigation bar) → put a blur view or an opaque color under the status bar so it stays legible. [@design-bars pp.484-485; @design-devices pp.577-578]
- Better still, design so that content never scrolls under the status bar. [@design-bars p.485]

## How it works

- The status bar is nearly always present because it holds mission-critical information that people want to see most of the time. [@design-devices p.575]
- What an app can change: hide the status bar with an animation, and switch its content between a light and a dark style. [@design-devices pp.575-576]
- A navigation bar keeps content from scrolling under the status bar for you. [@design-bars p.485]
- iOS's material system is the book's fix for content that is jarring as it scrolls under the status bar: a blur placed right under it. [@design-devices pp.577-578] What the book leaves out about that blur (material, height, pinning) is listed on [Materials and vibrancy](materials-and-vibrancy.md).
- When the system honors a request to hide the home indicator, the indicator fades out slowly. [@ux-controllers p.995]
- A status bar change can be animated by making the update inside an animation block. [@ux-controllers p.996]

The overrides behind these choices, including what a container or a modally presented view controller needs: [Status bar and home indicator preferences](system-chrome-preferences.md).

## Examples

- **Photos search screen:** the status bar outlined in yellow, with the time, the notch, signal, Wi-Fi and battery. [@design-bars p.484]
- **"Hiding Status Bars" slide:** the same screen before and after the status bar animates away. [@design-devices p.576]
- **"Status Bars Styles" slide:** dark status bar content on a light screen next to light content. [@design-devices p.576]
- **Blur under the status bar:** text scrolls up under a white status bar and makes it hard to read; with a small blur view under the status bar, it stays readable. [@design-devices p.578]
- **Full-screen "Sky" image:** a controller that shows one image full screen and asks to hide the home indicator, which then fades out. [@ux-controllers pp.995-996]

## Pitfalls

- Content that scrolls under the status bar can be jarring and makes the status bar hard to read. [@design-devices pp.577-578]
- **Not in the book:** the light and dark status bar styles are shown, but the cited pages do not say when to pick which. [@design-devices p.576]
- **Not in the book:** the cited pages recommend deferring the system gestures at the screen edges for games but name no API for it. [@ux-controllers p.996]

## Since the book

- **iOS 26:** To keep content that scrolls under the status bar from obscuring it, the HIG now prefers a scroll edge effect, which places a blurred view behind the status bar (`scrollEdgeEffectStyle(_:for:)` with `ScrollEdgeEffectStyle` in SwiftUI, `UIScrollEdgeEffect` in UIKit). Its advice on hiding still matches: hide the status bar only for a while, for full-screen media, and let a simple gesture bring it back. ([Apple: Status bars](https://developer.apple.com/design/human-interface-guidelines/status-bars), [Apple: ScrollEdgeEffectStyle](https://developer.apple.com/documentation/swiftui/scrolledgeeffectstyle), checked 2026-12-01)
- **Book gap:** `UIStatusBarStyle.darkContent` is meant for light backgrounds and `lightContent` for dark ones. The `default` style now picks a light or dark appearance by itself and updates it to keep contrast with the content below. ([Apple: UIStatusBarStyle](https://developer.apple.com/documentation/uikit/uistatusbarstyle), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **iOS 27.1:** On iPhone Duo's outer display, and its inner display in landscape, the status bar and the Dynamic Island sit in the vertical bar at the side, next to the app's bars. The HIG allows a full-width layout without bars for an immersive view that does not scroll, if nothing conflicts with the Dynamic Island or the status bar; an app built with Xcode 26 or earlier does not extend under the status bar and camera. ([Apple: Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo), [Apple: Preparing your app for iPhone Duo](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo), checked 2026-12-02)

## Related

- [Status bar and home indicator preferences](system-chrome-preferences.md): the overrides and the SwiftUI modifier that hide the status bar and the home indicator
- [Safe areas](safe-area.md): the margins that keep content clear of the status bar, the notch and the home indicator
- [Materials and vibrancy](materials-and-vibrancy.md): the blur materials to put under the status bar
- [Choosing the right bar](choosing-a-bar.md): the status bar among the other bars
- [Navigation bars](navigation-bars.md): the bar that sits right below the status bar
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
