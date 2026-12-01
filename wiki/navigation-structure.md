---
type: topic
title: Navigation structure
summary: "Pick hierarchical, flat or experience-driven navigation from the shape of the content, combine them where needed, and use the stock controls."
aliases: [hierarchical navigation, flat navigation, experience-driven navigation, drill-down, right chevron, stock navigation controls]
domains: [design]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [design-navigation pp.450-461, design-navigation pp.466-469]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Navigation structure

Navigation should work in the background. People only notice it when it is bad, confusing or broken, so if they talk or think about it, the design has gone wrong [@design-navigation p.451; @design-navigation p.469]. Apple recommends three structures (hierarchical, flat, and content- or experience-driven), and the book adds a fourth: a mix of the first two [@design-navigation pp.451-452]. The bars that carry each structure are on [Choosing the right bar](choosing-a-bar.md).

## Rules

- Derive the structure from the content. Ask how different each chunk of content you will show is from the others. [@design-navigation p.466]
- If the app's primary content is of one central type (Settings holds settings, Mail holds mail) → use hierarchical navigation: a navigation controller that drills down one level per tap. [@design-navigation p.452; @design-navigation p.454]
- If the content is centralized and its ideas build on one another → hierarchical. [@design-navigation p.466]
- If the app has several distinct content categories that would make little sense bundled together → use flat navigation, usually a tab bar with one tab per path ([Tab bars](tab-bars.md)). [@design-navigation pp.454-455; @design-navigation p.466]
- If the experience itself should lead (a game, an immersive magazine, a learning app for kids, an IDE) → use context- or experience-driven navigation, where people discover content along the way instead of seeing it all at once. [@design-navigation p.456; @design-navigation p.466]
- Combine structures when the content calls for it: hierarchical navigation inside one tab of a flat app, or a page control for magazines, books and other reading content. [@design-navigation pp.457-458]
- Hold any structure to three goals: no guesswork (if people get lost, simplify), clarity (useful titles in navigation bars, copy that says where people are), and an easy way back (a clear exit at every point). [@design-navigation p.458]
- Use the stock UIKit and SwiftUI navigation controls, and use navigation bars and tab bars the way they were designed. The book calls this the most fundamental and important navigation tip. [@design-navigation pp.458-460]
- Don't reinvent navigation: people want to reach the content, not learn a new way to move around. [@design-navigation p.460]
- In a left-to-right locale, a pushed screen slides in from the right edge. A push from the left feels wrong, and stock controls make it nearly impossible. [@design-navigation pp.459-460]
- Show a right chevron on a row or button only when tapping it pushes a view onto the navigation stack, never when it presents modally. The glyph promises a push. [@design-navigation p.467]
- Don't navigate with a segmented control. A segmented control swaps data of the current context in and out, by filtering the same view or by showing something different. [@design-navigation p.467] A segmented control as a navigation bar's title view is on [Navigation bars](navigation-bars.md).
- Don't rely on a toolbar for navigation. Give it the most common actions of the view on screen, actions that only make sense for that view. [@design-navigation pp.467-468]

## How it works

The four structures, as the book draws them [@design-navigation pp.452-458]:

| Structure | Shape | Carried by | Page |
|---|---|---|---|
| Hierarchical | One route per destination, like a trail of breadcrumbs; drawn as an org chart from a root view down | Navigation controller and back buttons | [@design-navigation pp.452-454] |
| Flat | Peer categories whose only link may be that they live in the same app | Tab bar, one tab per path | [@design-navigation pp.454-455] |
| Context or experience driven | Content revealed along the way; a chart would be circles with arrows making detours | The experience itself | [@design-navigation p.456] |
| Combination | Hierarchical stacks inside a flat layout, or a page control for reading | Tab bar plus navigation stacks; page control | [@design-navigation pp.457-458] |

Hierarchical navigation is the most common and the most time-consuming. It allows few shortcuts, by design: each step is purposeful and repeatable, and people can back out and start over without doubt about how [@design-navigation pp.452-453]. Distinct categories make no sense as a hierarchy, and moving between them that way would be cumbersome; flat navigation makes just as little sense for an app with one central content type [@design-navigation p.455].

Stock controls also bring later system features for free. When iOS added a long press on the back button to choose the screen to pop to, every app with the stock bar got it [@design-navigation pp.460-461]. Apps with home-grown navigation are found out quickly [@design-navigation p.460].

## Examples

- **Home Screen, iPhone OS 1 next to iOS 15:** the same icon grid and dock, to show how little navigation has changed. [@design-navigation pp.450-451]
- **Settings → General → About**, then the same screens with arrows pointing back: drilling down, and back buttons that name the screen you return to. [@design-navigation pp.452-453]
- **Org charts:** Root View above View 1 for hierarchical; Tab A, Tab B and Tab 3 above a root view for flat. [@design-navigation p.454; @design-navigation p.455]
- **News on iOS 15.3:** five distinct experiences (Today, News+, Audio, Following, Search) as flat navigation. [@design-navigation pp.454-455]
- **Swift Playgrounds on iPad:** the My Playgrounds grid as experience-driven navigation. [@design-navigation p.456]
- **Photos, Albums tab → Long Exposure album:** the tab bar stays while a stack drills down inside the tab. [@design-navigation p.457]
- **Books mid page-flip:** a page animation presenting the next view of reading content. [@design-navigation p.458]
- **Podcasts, Library → Shows:** the right push direction (sliding in from the right) and the wrong one (from the left). [@design-navigation pp.459-460]
- **Long press on a back button:** a menu offers the earlier screens of the stack (Groundhog Day, February, Feb 2022) to jump back to. [@design-navigation p.461]
- **Photos with a segmented control** (All, Photos, Screenshots): switching data in the current context, not navigating. [@design-navigation p.467]

## Pitfalls

- The push direction is stated twice, and the second time unclearly. p.461 says that where people read left to right, navigation bars "push the opposite way, too", without saying opposite to what; read as opposite to p.459, it contradicts it. Only p.459 names the direction: from the right edge in left-to-right locales. [@design-navigation p.459; @design-navigation p.461]
- The heading on p.467 says right chevrons, but its sentence calls the glyph the "leading arrow chevron icon". [@design-navigation p.467]
- The toolbar rule walks a thin line, the book admits: a toolbar action can present a modal view, which is a form of navigation. The book accepts it, because the modal comes from an action of the current view. [@design-navigation pp.467-468]
- **Not in the book:** which SwiftUI views build each structure. The cited pages name navigation controllers, tab bars and a page control, but print no code and name no SwiftUI container. [@design-navigation pp.452-458] The chapter's size-class sample, with `TabView()` for compact width, is on [Adapt with size classes](size-classes.md).

## How to test

- Ask of the design whether anyone would get lost, or have to think about how to get around. If so, simplify it. [@design-navigation p.451; @design-navigation p.458]
- Push a screen in a left-to-right locale and compare it with Podcasts: the new screen should slide in from the right edge. [@design-navigation pp.459-460]

## Since the book

- **iOS 26:** Bars, tab bars and sidebars now float in a Liquid Glass layer above the content, so the navigation chrome looks different from the book's screenshots. Standard components from SwiftUI and UIKit pick up the new look automatically, and Apple asks for a clear navigation structure kept apart from the content. ([Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **Book gap:** The SwiftUI containers for the structures are `NavigationStack` (hierarchical), `TabView` with `Tab` (flat), `TabView` with the `page` style (paging), and `NavigationSplitView` (a sidebar with columns). ([Apple: NavigationStack](https://developer.apple.com/documentation/swiftui/navigationstack), [Apple: Tab](https://developer.apple.com/documentation/swiftui/tab), [Apple: TabViewStyle.page](https://developer.apple.com/documentation/swiftui/tabviewstyle/page), [Apple: NavigationSplitView](https://developer.apple.com/documentation/swiftui/navigationsplitview), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `NavigationView` deprecated in favor of `NavigationStack` and `NavigationSplitView`. ([Apple: NavigationView](https://developer.apple.com/documentation/swiftui/navigationview), checked 2026-12-01)

## Related

- [Choosing the right bar](choosing-a-bar.md): which bar carries navigation and which carries actions
- [Tab bars](tab-bars.md): the bar for flat navigation, its item count and badges
- [Navigation bars](navigation-bars.md): titles, back buttons and bar items for hierarchical navigation
- [Toolbars](toolbars.md): actions for the current screen, not navigation
- [Navigation on iPad](navigation-on-ipad.md): a split view with a sidebar at regular width, a tab bar at compact width
- [Sidebars](sidebars.md): flat and hierarchical navigation in one list on large screens
- [Keeping the selected row highlighted](row-selection-on-pop.md): the breadcrumb a hierarchical stack should keep
- [Spring loading](spring-loading.md): going back or acting in the middle of a drag, by holding it over a bar item
- [Modality](modality.md): when to present modally instead of pushing
- [Accessible navigation](accessible-navigation.md): getting around and back out with VoiceOver
- [Choose navigation and bars for an app](choose-navigation-and-bars.md): the whole decision, step by step
- [Sketching flows at low fidelity](flow-sketching.md): sketching every screen on paper to find the flow
- [Clarity, deference and depth](ios-design-themes.md): clarity, deference and depth
- Playbooks that use this page: [Start an app design from nothing](start-an-app-design.md)
