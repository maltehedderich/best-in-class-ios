---
type: checklist
title: Design review checklist
summary: "Checks for a screen or a flow: the three iOS themes, tactful departures, the right bar for each job, justified modals, no gesture-only actions, restrained color and feedback."
aliases: [design review, UI review, HIG compliance review]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-home pp.585-597, design-bars pp.480-488, design-modality pp.498-501, design-gestures pp.563-565, design-color pp.520-530, design-color p.537, design-feedback pp.518-520]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Design review checklist

Run this against a screen or a flow, in the design file or in the running app, before it is built and again before it ships. Its yardstick is the book's "feeling at home": an app that uses iOS's design patterns, is easy to get around and uses system features [@design-home pp.585-586].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app; items that start with **Mockup:** need the design file, a mockup or a screenshot of the screen. If you have only the code, mark both kinds not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation.

## Checks

### Clarity, deference and depth

- [ ] **Mockup:** Text stays legible at every size, larger sizes included. [@design-home pp.586-587] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** Icons are crisp and sized correctly, never blurry. [@design-home pp.587-588] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** Negative space is applied in moderation: enough for the screen to feel right, never so much that the content feels cramped. **Not in the book:** how much is too much; see [Clarity, deference and depth](ios-design-themes.md). [@design-home pp.588-589]
- [ ] **Mockup:** The content is the hero: bezels, gradients and drop shadows are minimal and draw no attention to themselves. [@design-home pp.589-591] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] Drill-down content is pushed on a navigation stack, so people feel they go deeper and know how they got there. [@design-home pp.591-592] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** Layers show what needs attention now: what sits on top is what to act on, and an alert on top leaves no other choice. [@design-home p.593] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** Where the themes pull against each other, clarity wins; the author ranks it first. [@design-home p.589] → [Clarity, deference and depth](ios-design-themes.md)

### Departures from convention

- [ ] Every departure from a standard iOS pattern is understandable, feels good and makes sense in the app's context, as Things 3's drag and drop does. **Not in the book:** a stricter test; see [Breaking conventions tactfully](breaking-conventions.md). [@design-home p.594]
- [ ] No screen is different only to feel different. [@design-home p.594] → [Breaking conventions tactfully](breaking-conventions.md)
- [ ] **Mockup:** A list that shows data inline instead of on a detail screen, as Health does, serves people who skim for quick numbers, and its taller rows carry that data well. [@design-home pp.594-595] → [Breaking conventions tactfully](breaking-conventions.md)

### Bars

- [ ] Each bar does its own job: navigation in a navigation bar, tab bar or sidebar, actions for what is on screen in a toolbar. [@design-bars pp.480-481] → [Choosing the right bar](choosing-a-bar.md)
- [ ] At regular width the screen's actions sit in the navigation bar; at compact width in a toolbar. [@design-bars p.481] → [Choosing the right bar](choosing-a-bar.md)
- [ ] No screen shows a toolbar and a tab bar together, unless the toolbar is a keyboard input accessory. [@design-bars p.488] → [Choosing the right bar](choosing-a-bar.md)
- [ ] Next to a back button, the navigation bar holds no other leading item. [@design-bars p.485] → [Choosing the right bar](choosing-a-bar.md)
- [ ] The navigation bar holds at most three trailing items at compact width and four at regular width, the author's limits. [@design-bars p.485] → [Choosing the right bar](choosing-a-bar.md)
- [ ] The items of a bar are all glyphs or all text, and glyphs are used with care, since they draw more attention. [@design-bars pp.485-486] → [Choosing the right bar](choosing-a-bar.md)
- [ ] A toolbar holds only high-impact actions for what is showing, and a segmented control in it only filters the data in view. [@design-bars p.481] → [Toolbars](toolbars.md)

### Modality

- [ ] Each modal serves a focused task that is different enough from the current context. **Not in the book:** a test for "different enough"; see [Modality](modality.md). [@design-modality pp.498-499]
- [ ] Each modal holds one contained task with a beginning and an end, and is dismissed when the task ends. [@design-modality pp.499-500] → [Modality](modality.md)
- [ ] Every modal has a way out; a presentation that brings none has an explicit close control. [@design-modality p.501] → [Modality](modality.md)
- [ ] On iPad, content with room to sit inline or in the sidebar is not presented modally. [@design-modality p.499; @design-modality p.501] → [Modality](modality.md); the layouts are on [Reducing modality on iPad](reducing-modality-on-ipad.md)

### Gestures

- [ ] No core interaction is reachable only through a gesture. [@design-gestures pp.563-564] → [Gesture design](gesture-design.md)
- [ ] The app invents no obscure gestures and does not make people relearn familiar ones. [@design-gestures p.563] → [Gesture design](gesture-design.md)
- [ ] The app adds no gestures near the screen edges, unless it is a game. [@design-gestures p.564] → [Gesture design](gesture-design.md)
- [ ] **Run:** On every screen, Notification Center, Control Center and the swipe home work as they do in other apps. [@design-gestures pp.564-565] → [Gesture design](gesture-design.md)

### Color

- [ ] **Mockup:** Text colors came first: headings, subheadings, body and description text each have a color, and these colors set the hierarchy. [@design-color pp.523-524; @design-color p.529] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** Lower-ranking text, such as a subheading, is a few shades lighter than its heading. [@design-color p.524] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** Rows that lead somewhere carry the app's tint, so they read as tappable. [@design-color pp.524-525] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** Rows and background work as a pair: soft white rows on a gray background, soft gray rows on a white one. [@design-color pp.525-527] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** The palette holds few colors, fewer than a web palette. **Not in the book:** how many is too many; see [Color starts with typography](color-hierarchy.md). [@design-color pp.522-523]
- [ ] **Mockup:** Every text and background pair reaches 7:1, the ratio the book calls the gold standard on iOS; pairs of system colors are checked too, since some fall short. [@design-color p.537] → [Color contrast](color-contrast.md)

### Feedback

- [ ] Routine input gets no celebration: entering a name brings no "Name Entered Successfully!" banner. [@design-feedback p.518] → [Feedback and reinforcement](feedback-and-reinforcement.md)
- [ ] No alert appears without value to the user, and no reinforcement blocks an interaction. [@design-feedback p.518] → [Feedback and reinforcement](feedback-and-reinforcement.md)
- [ ] Haptics are reserved for spots where a small bump makes an interaction livelier or reinforces it, not added to every control. [@design-feedback p.518] → [Feedback and reinforcement](feedback-and-reinforcement.md)

## Related

- [Clarity, deference and depth](ios-design-themes.md): the three themes behind most items
- [Breaking conventions tactfully](breaking-conventions.md): when a departure is justified
- [Choosing the right bar](choosing-a-bar.md): bar roles, item limits and consistency
- [Modality](modality.md): when to present modally, and the exit rule
- [Gesture design](gesture-design.md): gesture rules and the list of expected gestures
- [Color starts with typography](color-hierarchy.md): text colors, hierarchy and palette size
- [Feedback and reinforcement](feedback-and-reinforcement.md): the four kinds of feedback and when to hold back
- [Stress-test a design against real data](design-robustness-checklist.md): the same screens with long text, large type, right-to-left and Dark Mode
- [Copy review checklist](copy-review-checklist.md): the screens' text and voice
- [Dark Mode checklist](dark-mode-checklist.md): the dark appearance of the same screens
- [Color contrast](color-contrast.md): checking each text and background pair
