---
type: topic
title: Color starts with typography
summary: "Choose the text colors first, rank content with shades of them, and use fewer colors than you would on the web."
aliases: [typography colors, text color hierarchy, fewer colors, color for hierarchy]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-color pp.520-530]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Color starts with typography

The book sums up color on iOS in three rules: get the colors of your text right, build hierarchy out of color, and don't overdo it [@design-color p.520]. It calls color the shortest route to a much better looking app, and the first place it sends developers who want to get better at design [@design-color p.520]. Use this page when you pick the palette of a new screen or app, or when a screen's colors don't work and you cannot say why.

## Rules

1. Start with the colors of your text, after your brand color. They decide how users find their way through the hierarchy by eye. [@design-color pp.523-524] Where the brand color goes as the app's tint is on [Tint and accent color](tint-and-accent-color.md).
2. Settle four text colors before anything else: headings, subheadings, body text, and description or callout text. [@design-color p.529]
3. Pick the background color early too, since it shapes how the chunks of content on it should look. [@design-color pp.528-529]
4. Black works for the boldest, most eye-catching text, the heading. [@design-color p.524]
5. To show that subheadings rank lower, the author likes to make them a few shades lighter than their heading. A smaller weight or size would also work; on a page about color, the book picks color. [@design-color p.524]
6. If rows lead somewhere (they are actionable, not just information) → you can give them the app's tint, your brand color, so they read better as tappable. [@design-color pp.524-525]
7. If the screen has a gray background → that opens up a soft white for the rows, which can make the grouping clearer. [@design-color pp.525-526]
8. If the screen needs a white background → the author still typically leans toward rows on a soft gray, less harsh than the default gray. [@design-color pp.526-527]
9. Expect fewer colors than on the web: rules learned on other platforms may not apply as much. Managing fewer colors is a sign you are probably on the right path. [@design-color pp.522-523]
10. Keep applying color theory and balance from other platforms; what changes is the amount of color. [@design-color p.523]

## How it works

The book's reasoning: the color of each piece of text tells the eye what matters most, so once the text colors work, the rest of the design falls into place much more easily [@design-color p.524; @design-color p.529]. Changing colors alone, with the layout untouched, changes how a screen feels [@design-color p.527].

Rows and background work as a pair. Decide one and the other follows: a gray background takes white rows, a white background takes soft gray rows [@design-color pp.525-528].

"Less" has limits both ways: the book says there are upper and lower bounds to it, but on iOS you will usually manage fewer colors than on the web. Other Apple platforms, such as macOS and tvOS, vary their colors in their own ways too [@design-color pp.522-523].

## Examples

The book walks one screen ("Chapter Two", "All About Color", three "Code Sample" rows) from the iOS defaults to its final colors [@design-color pp.523-528]:

| Step | Change | Page |
|---|---|---|
| Start | iOS default colors: black heading, subheading and rows; rows on a light gray group | [@design-color p.523] |
| Subheading | A lighter gray than the black heading | [@design-color p.524] |
| Tint | The rows take the app's blue tint to show they are tappable | [@design-color pp.524-525] |
| Grouping | Gray screen background, rows on soft white | [@design-color pp.525-526] |
| White variant | White screen, rows on a very soft gray, less harsh than the default | [@design-color pp.526-527] |
| Side by side | Default and final next to each other: same layout, only the colors differ | [@design-color p.528] |

- **Spend Stack, before and after:** the author's first app had clashing colors and contrasts (white text on a saturated magenta-to-pink background); years later, mostly white screens with dark text and blue accents. [@design-color pp.520-522]
- **GitHub and Flighty:** GitHub uses a grouped gray background with white rows, Flighty a white background with soft gray rows. [@design-color pp.528-529]
- **A web palette generator:** the large palettes common on the web; designing for iOS typically means fewer colors. [@design-color p.522]

## Pitfalls

- The author thinks the web's large palettes can make sense there, but iOS is different: you will typically have fewer colors to manage. [@design-color pp.522-523]
- The default gray behind rows on a white screen is harsher than the soft gray the author leans toward. [@design-color pp.526-527]
- **Not in the book:** how many colors is too few or too many. The book mentions upper and lower bounds to "less" but gives no numbers. [@design-color p.523]
- **Not in the book:** values for "a few shades lighter", "soft white" and "soft gray"; the steps exist only as screenshots. [@design-color pp.524-527]

## Related

- [Semantic colors](semantic-colors.md): turn the chosen text and background colors into named colors with light and dark values
- [Tint and accent color](tint-and-accent-color.md): the brand color as the tint that marks tappable rows
- [Color contrast](color-contrast.md): check that each text color still reads on its background
- [Dark Mode](dark-mode.md): the same hierarchy in the dark appearance
- [Text that works](text-principles.md): hierarchy from size and weight as well as color
- Checklists that use this page: [Design review checklist](design-review-checklist.md)
