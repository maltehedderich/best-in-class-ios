---
type: source
id: tech-visionkit
title: "VisionKit"
book: tech
pages: [1356, 1378]
frameworks: [uikit]
ingested: 2026-11-30
---

# VisionKit

Raw text: [raw/chapters/tech-visionkit.md](../raw/chapters/tech-visionkit.md) · Digest: [meta/digests/tech-visionkit.json](../meta/digests/tech-visionkit.json)

## Summary

VisionKit is the high-level companion to the Vision framework: ready-made UIKit controls for finding data in live video, annotating existing images and scanning paper documents. The chapter centers on `DataScannerViewController` (text and barcodes from the camera), `ImageAnalysisInteraction` with `ImageAnalyzer` (Live Text, subject lifting, Visual Lookup and machine-readable codes in image views) and `VNDocumentCameraViewController` (document capture, whose result is then run through Vision text recognition). Each control comes with a UIKit sample, the permission it needs and the delegate methods that deliver results. The tips cover tuning accuracy against speed and returning to the main queue before touching UI. It assumes UIKit delegates and interactions, async/await and GCD; no control in the chapter has a SwiftUI version.

## Three Key Takeaways

1. VisionKit lets an app work with images, video and other media in new ways. [@tech-visionkit p.1378]
2. Fit its features into the app where they feel natural, for example Live Text so people can copy text out of images. [@tech-visionkit p.1378]
3. Move to the Vision framework for advanced use cases beyond the ready-made controls. [@tech-visionkit p.1378]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-visionkit.md#p1358) | 1358 |
| [Tips](../raw/chapters/tech-visionkit.md#p1376) | 1376 |
| › [Find the Right Balance with Requests](../raw/chapters/tech-visionkit.md#p1376) | 1376 |
| › [Consider the Main Thread When Processing Results](../raw/chapters/tech-visionkit.md#p1377) | 1377 |
| [Three Key Takeaways](../raw/chapters/tech-visionkit.md#p1378) | 1378 |

## Notes

- The tip on p.1376 says to vary the quality level of the "document scanner" between `.balanced`, `.fast` and `.accurate`, but `qualityLevel` is an argument of the data scanner initializer (p.1363) and the document scanner sample (pp.1371-1374) has no such setting. The digest files the advice under the data scanner. [@tech-visionkit pp.1363-1376]
- The text-recognition listing appends the first candidate from `topCandidates(1)` straight to a `String` (p.1372). Its only pointer to the sample project is the comment on error callbacks at the end of the delegate (p.1374). [@tech-visionkit pp.1372-1374]

## Derived pages

<!-- generated:derived -->
- [VisionKit](../wiki/visionkit.md) · topic · pp.1356-1359, pp.1362-1363, p.1370, pp.1376-1378
- [DataScannerViewController](../wiki/datascannerviewcontroller.md) · api · pp.1358-1366, pp.1376-1377
- [Document scanning and text recognition](../wiki/vndocumentcameraviewcontroller.md) (updated) · api · pp.1370-1376
- [Live Text with ImageAnalysisInteraction](../wiki/imageanalysisinteraction.md) · api · pp.1366-1370
- [Vision requests and bounding boxes](../wiki/vnimagerequesthandler.md) (updated) · api · pp.1357-1358, pp.1376-1378
<!-- /generated:derived -->
