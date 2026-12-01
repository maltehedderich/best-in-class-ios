---
type: source
id: design-bars
title: "Bars"
book: design
pages: [469, 492]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Bars

Raw text: [raw/chapters/design-bars.md](../raw/chapters/design-bars.md) · Digest: [meta/digests/design-bars.json](../meta/digests/design-bars.json)

## Summary

The iOS bar family and the job each bar does: navigation bar, tab bar, sidebar, toolbar, search bar and status bar. The chapter's central test is whether a bar offers navigation (navigation bar, tab bar, sidebar) or actions (toolbar), and it covers how each bar is composed, how it adapts to size classes, and how many items it should hold. A tips section adds spring-loaded bar items, size-class-specific item placement, input accessory toolbars, bar material appearance, search tokens and scope controls. The few API names are `UIBarButtonItem`, `.toolbar`, `UISpringLoadedInteractionSupporting` and `UITabBarAppearance`. It assumes the reader knows size classes and the basics of navigation structure from the previous chapter.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- Bars are central to iOS design; pick the right bar for the situation, and use a bar for navigation (navigation bar, tab bar, sidebar) or for actions (toolbar), not for both. [@design-bars p.492]
- A navigation bar has leading items, a title view and trailing items; its leading slot is a back button below the first level, and a modal screen usually gets a Done button. [@design-bars pp.470-474]
- Prefer a tab bar on compact widths and a sidebar on regular widths, with stable, always-enabled tab items, each with an image and a title, fewer than five. [@design-bars pp.475-477]
- Use the system search bar for in-app search, and extend it with tokens and a scope control; leave the status bar alone except to hide it for media or to keep content from sliding under it. [@design-bars pp.481-485]
- Keep bars uncrowded and consistent (all glyphs or all text), and never show a toolbar and a tab bar together unless the toolbar is an input accessory. [@design-bars pp.485-488]

## Section map

| Section | Page |
|---|---|
| [Navigation Bars](../raw/chapters/design-bars.md#p470) | 470 |
| [Tab Bars](../raw/chapters/design-bars.md#p475) | 475 |
| [Sidebars](../raw/chapters/design-bars.md#p477) | 477 |
| [Toolbars](../raw/chapters/design-bars.md#p480) | 480 |
| [Search Bars](../raw/chapters/design-bars.md#p481) | 481 |
| [Status Bars](../raw/chapters/design-bars.md#p483) | 483 |
| [Tips](../raw/chapters/design-bars.md#p485) | 485 |
| › [Don't Overcrowd Bars](../raw/chapters/design-bars.md#p485) | 485 |
| › [Strive for Bar Item Consistency](../raw/chapters/design-bars.md#p485) | 485 |
| › [Navigation Bars Don't Have to Push and Pop Exclusively](../raw/chapters/design-bars.md#p486) | 486 |
| › [Springloading Navigation Bars](../raw/chapters/design-bars.md#p486) | 486 |
| › [Changing Bar Button Positions](../raw/chapters/design-bars.md#p487) | 487 |
| › [Masking Custom Mask Images for Navigation Bars](../raw/chapters/design-bars.md#p487) | 487 |
| › [Leveraging Tool Bars for Accessory Views](../raw/chapters/design-bars.md#p487) | 487 |
| › [Tool bars and Tab Bars are Mutually Exclusive](../raw/chapters/design-bars.md#p488) | 488 |
| › [Retooling Navigation and Tab Bar Material Appearances](../raw/chapters/design-bars.md#p488) | 488 |
| › [Leverage Tokens in Search Bars](../raw/chapters/design-bars.md#p489) | 489 |
| › [Scope Bars for Searching](../raw/chapters/design-bars.md#p490) | 490 |

## Notes

- The text asks for fewer than five tab bar items, but the Apple News screenshot used as the tab bar example shows five. [@design-bars p.475]
- The tips on custom push and pop transitions (Wallet, iOS 15) and on per-size-class bar item placement (Photos, iOS 15) only point at those apps and carry no image or detail, so the exact behavior is not recoverable from the book. [@design-bars pp.486-487]
- The nearby "item prompt" is described as displayed "right about the title view", a typo for above it. [@design-bars p.471]

## Derived pages

<!-- generated:derived -->
- [Bar materials and appearance](../wiki/bar-material-appearance.md) (updated) · topic · pp.487-489
- [Choosing the right bar](../wiki/choosing-a-bar.md) (updated) · topic · pp.469-470, p.475, p.477, pp.480-481, p.483, pp.485-486, p.488
- [Navigation bars](../wiki/navigation-bars.md) (updated) · topic · pp.470-475, pp.486-487
- [Search](../wiki/search.md) (updated) · topic · pp.481-483
- [Search tokens, scopes, suggestions and filters](../wiki/search-refinements.md) (updated) · topic · pp.489-492
- [SF Symbols](../wiki/sf-symbols.md) (updated) · topic · p.475
- [Sidebars](../wiki/sidebars.md) (updated) · topic · pp.477-480
- [Spring loading](../wiki/spring-loading.md) · topic · pp.486-487
- [Tab bars](../wiki/tab-bars.md) (updated) · topic · pp.475-477, p.488
- [The status bar and home indicator in design](../wiki/status-bar.md) (updated) · topic · pp.483-485
- [Toolbars](../wiki/toolbars.md) (updated) · topic · pp.470-471, pp.480-481, pp.487-488
- [Choose navigation and bars for an app](../wiki/choose-navigation-and-bars.md) (updated) · playbook · pp.469-492
- [Design review checklist](../wiki/design-review-checklist.md) (updated) · checklist · pp.480-488
<!-- /generated:derived -->
