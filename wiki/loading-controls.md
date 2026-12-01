---
type: topic
title: Loading controls
summary: "Use the system controls first: a progress bar for measurable work, a refresh control to reload what is on screen, an activity indicator for the rest."
aliases: [progress bar, refresh control, pull to refresh, activity indicator, spinner, custom loading screen]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-loading-states pp.725-728]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Loading controls

UIKit and SwiftUI both ship controls for determinate and indeterminate loading, and the book's advice is to use them [@ux-loading-states p.725; @ux-loading-states p.728]. This page picks the control; [Loading states](loading-states.md) says which style of loading a task needs, and [Progress, ProgressView and UIProgressView](progress.md) has the code for a progress bar.

## Rules

- If you can measure the load (work done and work left) → use a progress bar. [@ux-loading-states p.725]
- A progress bar can feel heavy and somewhat out of place for a quick load, because people expect a bar to mean a few seconds at least, and possibly much longer, like an hour-long photo backup. [@ux-loading-states pp.725-726]
- If data already on screen can change → offer a refresh control, which people pull down on a scrolling view such as a table view. [@ux-loading-states p.726]
- Don't use a refresh control for the initial load. It needs the user's action and only updates what is already there. [@ux-loading-states p.726]
- If you cannot measure the load → use an activity indicator. [@ux-loading-states p.727]
- Activity indicators often come with text that says what is loading; if the context is crystal clear, you can leave it out. [@ux-loading-states p.727]
- If a spinner runs long and determinate loading is not possible → consider adding text while it runs, such as "Loading Workouts..." after five seconds or so. [@ux-loading-states pp.727-728]
- Prefer these controls to a custom loading screen. Custom experiences fit long loads in other genres, such as games. [@ux-loading-states p.728]

## How it works

| Control | Loading style | Use it for | Not for | Page |
|---|---|---|---|---|
| Progress bar | Determinate | Measurable work, from a few seconds to an hour | Quick loads, where it can feel heavy | [@ux-loading-states pp.725-726] |
| Refresh control | A reload of existing data, started by the user | Content already on screen that can change | The initial load | [@ux-loading-states p.726] |
| Activity indicator | Indeterminate | Loads you cannot measure; the most common kind | not stated; if it runs long, consider adding text | [@ux-loading-states pp.727-728] |
| Custom loading experience | not stated | Long loads in games and similar genres | Most apps | [@ux-loading-states p.728] |

The refresh control is a known pattern on iOS, which makes it easy to fit into many designs. [@ux-loading-states p.726]

## Examples

- **Safari's address bar:** a thin progress line under the bar while a page loads. [@ux-loading-states p.725]
- **Pulling down a Safari page:** a refresh spinner above the content signals a reload of the page already shown. [@ux-loading-states p.726]
- **Settings › General › Software Update:** an activity indicator with the label "Checking for Update...". [@ux-loading-states p.727]
- **A workouts screen:** a bare spinner gains the text "Loading Workouts..." after about five seconds. [@ux-loading-states p.728]
- **Games:** a screen that cycles through game tips while a level loads, or a small playable game while a content update downloads. [@ux-loading-states p.728]

## Pitfalls

- **Not in the book:** pp.725-728 name the three controls in words only. They print no class or modifier name and no code for the refresh control or the activity indicator, in either framework. The progress bar code is on [Progress, ProgressView and UIProgressView](progress.md). [@ux-loading-states pp.725-728]
- **Not in the book:** the chapter does not say how a refresh control should end, for example when the refresh fails or returns nothing. [@ux-loading-states p.726]

## Related

- [Loading states](loading-states.md): determinate or indeterminate, thresholds, labels and skeleton UI
- [Progress, ProgressView and UIProgressView](progress.md): a progress bar driven by a `Progress` object in SwiftUI and UIKit
- [Search tokens, scopes, suggestions and filters](search-refinements.md): tokens, scopes, suggestions and filters
- Playbooks that use this page: [Polish a list screen](polish-a-list-screen.md)
