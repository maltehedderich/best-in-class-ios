---
type: checklist
title: Design review checklist
summary: "Checks for a screen or a flow: the three iOS themes, tactful departures, the right bar for each job, justified modals, no gesture-only actions, restrained color and feedback."
aliases: [design review, UI review, HIG compliance review]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-home pp.585-597, design-bars pp.480-488, design-modality pp.498-501, design-gestures pp.563-565, design-color pp.520-530, design-color p.537, design-feedback pp.518-520]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Design review checklist

Run this against a screen or a flow, in the design file or in the running app, before it is built and again before it ships. Its yardstick is the book's "feeling at home": an app that uses iOS's design patterns, is easy to get around and uses system features [@design-home pp.585-586].

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app; items that start with **Mockup:** need the design file, a mockup or a screenshot of the screen. If you have only the code, mark both kinds not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation. Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail.

## Checks

### Clarity, deference and depth

- [ ] **Mockup:** Text stays legible at every size, larger sizes included. [@design-home pp.586-587] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** Icons are crisp and sized correctly, never blurry. [@design-home pp.587-588] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** Negative space is applied in moderation: enough for the screen to feel right, never so much that the content feels cramped. **Not in the book:** how much is too much; see [Clarity, deference and depth](ios-design-themes.md). [@design-home pp.588-589]
- [ ] **Mockup:** The content is the hero: bezels, gradients and drop shadows are minimal and draw no attention to themselves. [@design-home pp.589-591] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] Drill-down content is pushed on a navigation stack, so people feel they go deeper and know how they got there. [@design-home pp.591-592] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** Layers show what needs attention now: what sits on top is what to act on, and an alert on top leaves no other choice. [@design-home p.593] → [Clarity, deference and depth](ios-design-themes.md)
- [ ] **Mockup:** **Consider:** Clarity comes first: the author ranks it the most important theme, since deference and depth do not save a screen that lacks it. [@design-home p.589] → [Clarity, deference and depth](ios-design-themes.md)

### Departures from convention

- [ ] **Mockup:** **Consider:** Every departure from a standard iOS pattern is, like the Things 3 drag and drop the book praises, understandable, great to use and fitting for the app's context. **Not in the book:** a stricter test; see [Breaking conventions tactfully](breaking-conventions.md). [@design-home p.594]
- [ ] **Mockup:** No screen is different only to feel different. [@design-home p.594] → [Breaking conventions tactfully](breaking-conventions.md)
- [ ] **Mockup:** A list that shows data inline instead of on a detail screen, as Health does, serves people who skim for quick numbers, and its taller rows carry that data well. [@design-home pp.594-595] → [Breaking conventions tactfully](breaking-conventions.md)

### Bars

- [ ] Each bar does its own job: navigation in a tab bar or sidebar, actions for what is on screen in a toolbar. [@design-bars pp.480-481] → [Choosing the right bar](choosing-a-bar.md)
- [ ] **Consider:** At regular width the screen's actions sit in the navigation bar, as the book advises; at compact width in a toolbar, which the book calls great there. [@design-bars p.481] → [Choosing the right bar](choosing-a-bar.md)
- [ ] No screen shows a toolbar and a tab bar together, unless the toolbar is a keyboard input accessory. [@design-bars p.488] → [Choosing the right bar](choosing-a-bar.md)
- [ ] Next to a back button, the navigation bar holds no other leading item. [@design-bars p.485] → [Choosing the right bar](choosing-a-bar.md)
- [ ] **Consider:** The navigation bar holds at most three trailing items at compact width and four at regular width, the author's own limits. [@design-bars p.485] → [Choosing the right bar](choosing-a-bar.md)
- [ ] **Consider:** The items of a bar are all glyphs or all text, since mixing them typically doesn't work visually, and glyphs are used with care, since they draw more attention. [@design-bars pp.485-486] → [Choosing the right bar](choosing-a-bar.md)
- [ ] A toolbar holds only high-impact actions for what is showing, and a segmented control in it only filters the data in view. [@design-bars p.481] → [Toolbars](toolbars.md)
- [ ] Search uses a search bar, not a plain text field. [@design-bars p.482] → [Search](search.md)
- [ ] **Mockup:** Where content scrolls under the status bar, a blur view or an opaque color sits under it to keep it legible. [@design-bars pp.484-485] → [The status bar and home indicator in design](status-bar.md)

### Modality

- [ ] Each modal serves a focused task that is different enough from the current context. **Not in the book:** a test for "different enough"; see [Modality](modality.md). [@design-modality pp.498-499]
- [ ] Each modal holds one contained task with a beginning and an end, and is dismissed when the task ends. [@design-modality pp.499-500] → [Modality](modality.md)
- [ ] Every modal has a way out; a presentation that brings none has an explicit close control. [@design-modality p.501] → [Modality](modality.md)
- [ ] On iPad, content with room to sit inline or in the sidebar is not presented modally. [@design-modality p.499; @design-modality p.501] → [Modality](modality.md); the layouts are on [Reducing modality on iPad](reducing-modality-on-ipad.md)

### Gestures

- [ ] No core interaction is reachable only through a gesture. [@design-gestures pp.563-564] → [Gesture design](gesture-design.md)
- [ ] **Consider:** The app avoids obscure gestures and gestures that make people relearn familiar ones; the book says that direction rarely works. [@design-gestures p.563] → [Gesture design](gesture-design.md)
- [ ] **Consider:** The app avoids gestures near the screen edges as much as it can, unless it is a game. [@design-gestures p.564] → [Gesture design](gesture-design.md)
- [ ] **Run:** On every screen, Notification Center, Control Center and the swipe home work as they do in other apps. [@design-gestures pp.564-565] → [Gesture design](gesture-design.md)

### Color

- [ ] **Mockup:** Text colors came first: headings, subheadings, body and description text each have a color, and these colors set the hierarchy. [@design-color pp.523-524; @design-color p.529] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** **Consider:** Lower-ranking text, such as a subheading, is a few shades lighter than its heading, as the author likes it. [@design-color p.524] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** **Consider:** Rows that lead somewhere carry the app's tint, so they read as tappable; the book says you could. [@design-color pp.524-525] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** **Consider:** Rows and background work as a pair: soft white rows on a gray background; on a white background, the author typically leans towards soft gray rows. [@design-color pp.525-527] → [Color starts with typography](color-hierarchy.md)
- [ ] **Mockup:** **Consider:** The palette holds few colors, fewer than a web palette; the book calls that a sign you are probably on the right path. **Not in the book:** how many is too many; see [Color starts with typography](color-hierarchy.md). [@design-color pp.522-523]
- [ ] **Mockup:** Every text and background pair has its contrast checked, pairs of system colors too, since some fall short. [@design-color p.537] → [Color contrast](color-contrast.md)
- [ ] **Mockup:** **Consider:** Every text and background pair reaches 7:1, the ratio the book calls the gold standard on iOS. [@design-color p.537] → [Color contrast](color-contrast.md)

### Feedback

- [ ] Routine input gets no celebration: entering a name brings no "Name Entered Successfully!" banner. [@design-feedback p.518] → [Feedback and reinforcement](feedback-and-reinforcement.md)
- [ ] No alert appears without value to the user, and no reinforcement blocks an interaction. [@design-feedback p.518] → [Feedback and reinforcement](feedback-and-reinforcement.md)
- [ ] Haptics are reserved for spots where a small bump makes an interaction livelier or reinforces it, not added to every control. [@design-feedback p.518] → [Feedback and reinforcement](feedback-and-reinforcement.md)

## Since the book

- **HIG, 2026-06:** The HIG's reintroduced design principles name eight principles: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft and delight; clarity, deference and depth, the yardstick of the first group of items, are not among them. Simplicity includes establishing hierarchy; see [Clarity, deference and depth](ios-design-themes.md). ([Apple: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), checked 2026-12-01)
- **iOS 26:** For the items on the content as hero and on layers: controls and navigation such as tab bars and sidebars now float in a Liquid Glass layer above the content. Don't use Liquid Glass in the content layer, and use it sparingly on custom controls; see [Clarity, deference and depth](ios-design-themes.md). ([Apple: Materials](https://developer.apple.com/design/human-interface-guidelines/materials), checked 2026-12-01)
- **HIG, 2026-06:** For the departure items, the design principles weigh both sides: familiarity says to ground the experience in established patterns and apply them consistently, purpose to find new ways to solve the problem and define what sets the product apart; see [Breaking conventions tactfully](breaking-conventions.md). ([Apple: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), checked 2026-12-01)
- **iPadOS 18:** The iPad tab bar shares space with the navigation bar, and the HIG suggests considering a toolbar and a tab bar in the same horizontal space at the top of an iPad view, which runs against the toolbar-and-tab-bar item for iPad; see [Choosing the right bar](choosing-a-bar.md). ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Elevating your iPad app with a tab bar and sidebar](https://developer.apple.com/documentation/uikit/elevating-your-ipad-app-with-a-tab-bar-and-sidebar), checked 2026-12-01)
- **iOS 26:** For the glyphs-or-text item, the HIG prefers simple symbols over text for toolbar items, except for actions such as Edit that symbols do not represent well, which runs against the caution about glyphs. Apple still says not to mix text and icons across items that share a background; see [Choosing the right bar](choosing-a-bar.md). ([Apple: Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), checked 2026-12-01)
- **iOS 26:** For the search item, the HIG places search in a tab of the tab bar, or in a toolbar at the bottom (preferred when there is room) or at the top, where it appears as a button; see [Search](search.md). ([Apple: Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), checked 2026-12-01)
- **iOS 26:** For the status bar item, the HIG now prefers a scroll edge effect, which places a blurred view behind the status bar (`ScrollEdgeEffectStyle`, `UIScrollEdgeEffect`); see [The status bar and home indicator in design](status-bar.md). ([Apple: Status bars](https://developer.apple.com/design/human-interface-guidelines/status-bars), checked 2026-12-01)
- **HIG, 2026-03:** For the way-out item, the exit now has a set place in a sheet: in a single-view sheet, Cancel (or Close) goes on the leading edge of the top toolbar and Done on the trailing edge, and a Done button always comes with Cancel or Back; see [Modality](modality.md). ([Apple: Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), checked 2026-12-01)
- **HIG:** For the system-gesture item, the HIG lists more gestures people expect: a three-finger swipe for undo and redo, a three-finger pinch for copy and paste, a four-finger swipe to switch apps (iPadOS only), and shake for undo and redo. It also says a custom gesture is never the only way to perform an important action; see [Gesture design](gesture-design.md). ([Apple: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures), checked 2026-12-01)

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
