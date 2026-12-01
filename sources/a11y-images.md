---
type: source
id: a11y-images
title: "Image Adjustments"
book: a11y
pages: [152, 162]
frameworks: [uikit]
ingested: 2026-11-30
---

# Image Adjustments

Raw text: [raw/chapters/a11y-images.md](../raw/chapters/a11y-images.md) · Digest: [meta/digests/a11y-images.json](../meta/digests/a11y-images.json)

## Summary

Image adjusting lets glyphs and icons grow with the user's accessibility content size, the same way text does with Dynamic Type. It centers on the one-property `UIAccessibilityContentSizeCategoryImageAdjusting` protocol, which `UIImageView`, `UIButton` and `NSTextAttachment` already adopt, so the work is switching on `adjustsImageSizeForAccessibilityContentSizeCategory`, supplying vector artwork and keeping Auto Layout constraints flexible. It also covers when a custom control should not adopt the protocol and how to judge whether an image deserves to scale. It assumes familiarity with UIKit, trait collections, Auto Layout and asset catalogs, and points ahead to the Dynamic Type chapter for text scaling.

## Three Key Takeaways

1. Scaling images with the user's content size preference helps people with visual impairments. [@a11y-images p.162]
2. The system does most of the work for buttons and image views. [@a11y-images p.162]
3. Supply vector assets so the scaling stays smooth. [@a11y-images p.162]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/a11y-images.md#p157) | 157 |
| [Tips](../raw/chapters/a11y-images.md#p159) | 159 |
| › [Custom Implementations?](../raw/chapters/a11y-images.md#p159) | 159 |
| › [Constraints](../raw/chapters/a11y-images.md#p160) | 160 |
| › [Should You Scale?](../raw/chapters/a11y-images.md#p160) | 160 |
| [Three Key Takeaways](../raw/chapters/a11y-images.md#p162) | 162 |

## Notes

- The sentence on when images update is hard to parse; the code comment beside it says the image resizes when `isAccessibilityCategory` is true, so resizing applies to the accessibility size ranges. [@a11y-images p.154]
- The chapter relies on a sample file, `ImageAdjustingFig1ViewController.swift`, that is not reproduced; the constraint snippet on p.160 is the only part shown. [@a11y-images pp.157-160]

## Derived pages

<!-- generated:derived -->
- [Scaling images at accessibility sizes](../wiki/image-scaling-for-accessibility-sizes.md) · topic · pp.152-162
- [Dynamic Type and text checklist](../wiki/dynamic-type-checklist.md) (updated) · checklist · pp.160-161
<!-- /generated:derived -->
