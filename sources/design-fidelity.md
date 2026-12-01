---
type: source
id: design-fidelity
title: "The Fidelity Problem"
book: design
pages: [428, 438]
frameworks: []
ingested: 2026-11-30
---

# The Fidelity Problem

Raw text: [raw/chapters/design-fidelity.md](../raw/chapters/design-fidelity.md) · Digest: [meta/digests/design-fidelity.json](../meta/digests/design-fidelity.json)

## Summary

Design fidelity is the choice between investing in a pixel-accurate high fidelity design in a tool such as Sketch or Figma, and working out visuals in code from a wireframe. The chapter frames this as deciding when to pay the time cost, upfront in the design file or later during implementation, and lists pros and cons for each side from the author's experience. It stresses that high fidelity mockups tend to assume ideal data, so they must be checked against Dynamic Type, text length, right-to-left layout, dark mode and accessibility. It builds on the wireframe sketch from the previous chapter and assumes the reader is deciding how to proceed from it.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- Fidelity is a question of when to pay the time cost: a detailed design up front, or open questions answered in code later. [@design-fidelity p.428]
- High fidelity designs give less guessing, faster implementation and predefined components, but cost time and tend to show only ideal data, so check them against real-world input. [@design-fidelity pp.430-434]
- Low fidelity gives quick visible progress and merges design with implementation, but its time cost is unpredictable and it lacks references, so keep a loose design system. [@design-fidelity pp.434-436]
- Neither approach is wrong; choose by personal strengths and team setup, mixing both is fine, and trying the approach that seems unlikely to suit you is worthwhile. [@design-fidelity p.437]
- A fully polished design or a rough draft are both acceptable starting points. [@design-fidelity p.438]

## Section map

| Section | Page |
|---|---|
| [Going High Fidelity](../raw/chapters/design-fidelity.md#p429) | 429 |
| › [Pros](../raw/chapters/design-fidelity.md#p430) | 430 |
| › [Cons](../raw/chapters/design-fidelity.md#p433) | 433 |
| [Going Low Fidelity](../raw/chapters/design-fidelity.md#p434) | 434 |
| › [Pros](../raw/chapters/design-fidelity.md#p434) | 434 |
| › [Cons](../raw/chapters/design-fidelity.md#p436) | 436 |
| [Going Forward](../raw/chapters/design-fidelity.md#p437) | 437 |

## Notes

- The chapter says low fidelity gets Xcode running sooner, yet later warns that it can take more total time than high fidelity because every change needs a simulator or device. [@design-fidelity pp.428-436]
- The cost bar chart on p.431 has no numbers; its two proportions are approximate and illustrative only. [@design-fidelity p.431]

## Derived pages

<!-- generated:derived -->
- [High or low fidelity](../wiki/high-or-low-fidelity.md) (updated) · topic · pp.428-438
- [Start an app design from nothing](../wiki/start-an-app-design.md) (updated) · playbook · pp.428-438
- [Stress-test a design against real data](../wiki/design-robustness-checklist.md) (updated) · checklist · pp.433-434
<!-- /generated:derived -->
