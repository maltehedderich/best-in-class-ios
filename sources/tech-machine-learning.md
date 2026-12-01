---
type: source
id: tech-machine-learning
title: "Machine Learning"
book: tech
pages: [1163, 1188]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Machine Learning

Raw text: [raw/chapters/tech-machine-learning.md](../raw/chapters/tech-machine-learning.md) · Digest: [meta/digests/tech-machine-learning.json](../meta/digests/tech-machine-learning.json)

## Summary

A survey of Apple's machine learning frameworks rather than a deep dive into one. Core ML underlies Vision, Natural Language, Speech and Sound Analysis, and Create ML trains custom models for it. Short code samples cover face detection with Vision (including normalized bounding boxes and main-queue handling), language identification with `NLLanguageRecognizer`, live transcription with `SFSpeechRecognizer`, and sound classification with `SNClassifySoundRequest`. The chapter assumes familiarity with UIKit and SwiftUI view code.

## Three Key Takeaways

1. Several distinct machine learning APIs exist on iOS. [@tech-machine-learning p.1188]
2. A broad grasp of what is available matters more than depth in any one API. [@tech-machine-learning p.1188]
3. Do not force ML into an app; look for use cases that suit it. [@tech-machine-learning p.1188]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-machine-learning.md#p1164) | 1164 |
| › [Core ML](../raw/chapters/tech-machine-learning.md#p1165) | 1165 |
| › [Create ML](../raw/chapters/tech-machine-learning.md#p1168) | 1168 |
| › [Vision](../raw/chapters/tech-machine-learning.md#p1169) | 1169 |
| › [Natural Language](../raw/chapters/tech-machine-learning.md#p1171) | 1171 |
| › [Speech](../raw/chapters/tech-machine-learning.md#p1172) | 1172 |
| › [Sound](../raw/chapters/tech-machine-learning.md#p1172) | 1172 |
| [Examples](../raw/chapters/tech-machine-learning.md#p1172) | 1172 |
| [Three Key Takeaways](../raw/chapters/tech-machine-learning.md#p1188) | 1188 |

## Notes

- The sound-analysis samples contain printed typos: `SNClassifySoundReques (` on p.1185 and `timeRange.star` on p.1186. The correct names are `SNClassifySoundRequest` and `start`. [@tech-machine-learning pp.1185-1186]
- The applause sample reads `applause.confidence` directly from the result of `classification(forIdentifier:)`, which the earlier guard code treats as optional. [@tech-machine-learning p.1186]
- The overview says Speech covers saliency features, but saliency is listed under Vision. [@tech-machine-learning p.1165; @tech-machine-learning p.1169]
- The text calls Natural Language small and focused on language identification, yet its overview lists seven capabilities. [@tech-machine-learning pp.1171-1176]
- The Create ML template screenshot shows Multi-Label Image Classification with a prohibited badge; the text does not mention it. [@tech-machine-learning p.1168]

## Derived pages

<!-- generated:derived -->
- [Apple's machine learning frameworks](../wiki/machine-learning-frameworks.md) (updated) · topic · pp.1163-1172, p.1176, p.1179, p.1188
- [Language identification with Natural Language](../wiki/nllanguagerecognizer.md) · api · pp.1171-1172, pp.1176-1179
- [Sound classification](../wiki/snclassifysoundrequest.md) · api · pp.1181-1188
- [Speech recognition](../wiki/sfspeechrecognizer.md) (updated) · api · pp.1179-1181
- [Vision requests and bounding boxes](../wiki/vnimagerequesthandler.md) (updated) · api · pp.1172-1176
<!-- /generated:derived -->
