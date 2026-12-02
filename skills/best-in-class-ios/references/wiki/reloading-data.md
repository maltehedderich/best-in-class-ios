---
type: topic
title: Reloading data
summary: "Show a loading indicator and animate the change from old to new content with a short, quiet effect. Skip the animation for data that was ready before display."
aliases: [reload experience, blink reload, when not to animate, hard reload, batch reload]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-reloading-data pp.856-861, ux-reloading-data pp.864-866, ux-reloading-data pp.876-877]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Reloading data

How an app loads, shows and then reloads its data is one of its most important interactions, and it is easy to get wrong [@ux-reloading-data p.856]. A reload is done well when people see that something is happening and then see the new content arrive with a brief animation; data that "blinks" into place makes an app feel rushed or unfinished [@ux-reloading-data pp.856-859]. The code for both frameworks is on [Animating list updates](animated-list-updates.md).

## Rules

- Show a loading indicator while the data loads, and animate the change when it arrives. An indicator alone is only the middle of the book's three tiers. [@ux-reloading-data pp.858-859]
- Avoid blink reloads, where data appears with no animation. Keep them as a last resort, or for prototypes. [@ux-reloading-data p.861]
- Keep the reload animation short and deliberate. It only has to convey the switch from "nothing here" to "here is your data"; in most cases a brief opacity fade in or out is enough. [@ux-reloading-data pp.859-860]
- Animate additions and removals in data already on screen too, so people can see what was added or removed and where. [@ux-reloading-data pp.860-861]
- Design for repetition: people see a reload animation many times, and one that goes overboard is novel once and annoying after that. [@ux-reloading-data p.860]
- If the data is ready before the interface appears (a local cache read from disk, the app returning to the foreground) → show it at once, without animation. The sooner people reach content, the better. [@ux-reloading-data p.864]
- If the reload changes the view hierarchy a lot (a row of items becomes several rows plus a new section) → you likely want to skip the animation; the author finds it better to swap the views. A small change, such as adding or removing a log in button, probably looks nice animated. [@ux-reloading-data pp.864-865]
- On interface elements, such as a like count, an animation may carry the app's voice, but only if it adds to the experience and would not annoy after hundreds of repeats. A little goes a long way. [@ux-reloading-data p.876]
- If there is no data to show → show an empty data view; see [Empty states](empty-states.md). [@ux-reloading-data p.866]

## How it works

The book's tiers, which it calls the compass for reloading data [@ux-reloading-data pp.857-859]:

| Experience | Shows a loading indicator | Animates the change |
|---|---|---|
| Bad | No | No |
| Better | Yes | No |
| Best | Yes | Yes |

- A good reload has three steps: loading begins, the app shows that loading is happening, and the loaded data appears. The short animation reinforces that sequence. [@ux-reloading-data p.860]
- Animated "batch reloads" used to mean tracking which indices were added, removed or changed: error-prone work, and the source of the infamous "index out of bounds" crashes. SwiftUI's state-driven updates and UIKit's diffable data sources take that bookkeeping over. [@ux-reloading-data p.861]
- Leaving out the animation for a big hierarchy change is a judgment of feel: the book finds the animated version looks worse and feels slower. [@ux-reloading-data pp.864-865]

## Examples

- **A list of video games in three tiers** (`ReloadingDataFig1.swift`): the bad tier shows nothing until the list appears, the better one a spinner first, the best one a spinner and then a quick fade-in of the list. The stills only hint at it; the book asks you to run the sample. [@ux-reloading-data pp.857-859]
- **Adding a game at a random place in the list** (`ReloadingDataFig2View.swift`): without animation it is hard to tell where the new row went; with it, it is clear. [@ux-reloading-data pp.860-861]
- **Odd and even numbers:** a segmented control switches between one row of numbers and three rows plus an extra "Allow Selection" section; the book prefers no animation here. [@ux-reloading-data pp.864-865]
- **Likes:** Facebook's like reactions and Twitter's exploding heart are reloads too, a count goes up and the interface shows it, with room for personality. [@ux-reloading-data p.876]

## Pitfalls

- **Not in the book:** the three-tier sample, a spinner followed by a fade-in, is not printed. pp.857-859 show stills only, and the code on [Animating list updates](animated-list-updates.md) animates the data change without a loading indicator. [@ux-reloading-data pp.857-859]
- The animation is where developers and designers often trip up: a reload is not the time to show off, only to mark the change of context. [@ux-reloading-data p.859]

## How to test

- Place each load and reload in the tier table: is there an indicator, and does the change animate? Aim for "best". [@ux-reloading-data p.859]
- Repeat the reload many times: if the animation starts to annoy, tone it down. [@ux-reloading-data p.860; @ux-reloading-data p.876]
- Reopen the app with cached data: it should appear at once, not animate in. [@ux-reloading-data p.864]

## Related

- [Animating list updates](animated-list-updates.md): `withAnimation`, `.animation(_:value:)`, transitions and diffable snapshots
- [Empty states](empty-states.md): what to show when a reload brings back nothing
- [Loading states](loading-states.md): which loading indicator, and what it should say
- [Micro animations](micro-animations.md): duration and purpose of small animations, which reload effects on interface elements are
- [App voice](app-voice.md): the tone an expressive reload animation should match
- Playbooks that use this page: [Polish a list screen](polish-a-list-screen.md)
