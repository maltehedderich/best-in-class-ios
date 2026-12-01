---
type: checklist
title: Stress-test a design against real data
summary: "Mockups assume ideal data. Check each screen with long and short text, no data, the largest text size, right-to-left layout, Dark Mode and rotation."
aliases: [golden path check, happy path mockup, ideal data design]
domains: [design]
frameworks: []
platforms: [iphone, ipad]
sources: [design-fidelity pp.433-434, ux-onboarding pp.618-619, a11y-dynamic-type pp.192-194, ux-reloading-data pp.866-867, ux-search p.718]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Stress-test a design against real data

Run this against a high fidelity design file before anyone builds from it, and against the built screens before they ship. Polished mockups tend to follow a "golden path" (perfect input, text that fits just right, conveniently matched font sizes), and real data hardly ever behaves that way [@design-fidelity p.433]. Screens with no data at all are checked under [No data](#no-data).

## How to use

Go through the items in order. Mark each one pass, fail, not applicable or not verified. Items that start with **Run:** need the running app; items that start with **Mockup:** need the design file or a mockup. If you have only the code, mark both kinds not verified, never pass. For a fail, follow the link to the page with the fix. Report failed and not verified items with their citation.

## Checks

### The design file

- [ ] **Mockup:** The screens show realistic data, not only the golden path. [@design-fidelity pp.433-434] → [High or low fidelity](high-or-low-fidelity.md)
- [ ] **Mockup:** Each screen is drawn with names longer and shorter than the sample data. [@design-fidelity p.433] → [High or low fidelity](high-or-low-fidelity.md); text length per language is on [Text direction and length across languages](text-direction-and-length.md)
- [ ] **Mockup:** Each screen is drawn with text that runs right to left. [@design-fidelity p.433] → [High or low fidelity](high-or-low-fidelity.md); alignment that follows the language direction is on [Text direction and length across languages](text-direction-and-length.md)
- [ ] **Mockup:** Each screen is drawn at large Dynamic Type sizes, not only at the default. [@design-fidelity pp.433-434] → [High or low fidelity](high-or-low-fidelity.md)
- [ ] **Mockup:** Each screen has a Dark Mode version. [@design-fidelity p.434] → [High or low fidelity](high-or-low-fidelity.md); designing it is on [Dark Mode](dark-mode.md)
- [ ] **Mockup:** The file shows where images clip, where elements have to stack and where a row changes its axis. [@design-fidelity p.434] → [High or low fidelity](high-or-low-fidelity.md)
- [ ] Where someone else's design file leaves these cases out, they went back to its designer as questions, or you worked them out yourself. [@design-fidelity p.434] → [High or low fidelity](high-or-low-fidelity.md)

### No data

- [ ] **Mockup:** Each list or collection screen has an empty state for no data, a network error, and a first launch. [@ux-reloading-data pp.866-867; @ux-search p.718] → [Empty states](empty-states.md)
- [ ] **Mockup:** Each empty state hints at what will appear once there is data and offers a clear call to action to get it. [@ux-reloading-data p.866] → [Empty states](empty-states.md)
- [ ] **Mockup:** A search screen shows an empty state in the middle of the view before anything is searched and when nothing matched. [@ux-search p.718] → [Empty states](empty-states.md)

### Text size

- [ ] All text responds to Dynamic Type. [@a11y-dynamic-type p.192] → [Dynamic Type](dynamic-type.md)
- [ ] Layouts adapt to small and large text, and can flip from a horizontal to a vertical axis. [@a11y-dynamic-type pp.193-194] → [Layouts that survive large text](dynamic-type-layout.md)
- [ ] Text does not truncate or clip; only text whose meaning survives a cut, such as a News headline, may truncate. [@a11y-dynamic-type pp.192-193] → [Wrap text instead of truncating it](text-truncation-and-wrapping.md)
- [ ] **Run:** At the largest text size, no text that showed at a smaller size is cut off, such as a feature explanation. [@a11y-dynamic-type p.193] → [Wrap text instead of truncating it](text-truncation-and-wrapping.md)
- [ ] **Run:** At the largest text size, content laid out side by side at the default size switches to a vertical stack, as in Apple's stock apps. [@a11y-dynamic-type pp.193-194] → [Layouts that survive large text](dynamic-type-layout.md)

### Rotation and view sizes

The book asks these questions of its simplest onboarding screen, a page with three features [@ux-onboarding p.618].

- [ ] **Run:** Rotated while it is on screen, each screen still reads and works. [@ux-onboarding p.618] → [Onboarding](onboarding.md)
- [ ] **Run:** Launched in landscape, the first screen still reads and works. [@ux-onboarding p.618] → [Onboarding](onboarding.md)
- [ ] **Run:** With the maximum Dynamic Type setting on, each screen still reads and scrolls. [@ux-onboarding pp.618-619] → [Onboarding](onboarding.md)
- [ ] Each screen scrolls, responds to accessibility settings and adapts to different view sizes. [@ux-onboarding p.619] → [Onboarding](onboarding.md)

## Related

- [High or low fidelity](high-or-low-fidelity.md): the golden path problem and the cost of a design file
- [Layouts that survive large text](dynamic-type-layout.md): flipping axes and adaptable layouts
- [Wrap text instead of truncating it](text-truncation-and-wrapping.md): when text may truncate
- [Dynamic Type](dynamic-type.md): text styles and scaling
- [Text direction and length across languages](text-direction-and-length.md): right-to-left layouts and text that grows in translation
- [Dark Mode](dark-mode.md): designing the dark appearance
- [Onboarding](onboarding.md): the rotation, landscape and text size questions in context
- [Empty states](empty-states.md): screens with no data
- [Dynamic Type and text checklist](dynamic-type-checklist.md): the full text size review
- [Dark Mode checklist](dark-mode-checklist.md): the full review of the dark appearance
- [Design review checklist](design-review-checklist.md): the visual review of the same screens
- [Build the first-run experience](first-run-experience.md): the path from icon tap to first value, step by step
- [Start an app design from nothing](start-an-app-design.md): the order the book designs an app in, from mission statement to voice
