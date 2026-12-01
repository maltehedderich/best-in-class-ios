---
type: topic
title: Apple's machine learning frameworks
summary: "There is no single ML import. Core ML runs models, Create ML trains them, and Vision, Natural Language, Speech and Sound Analysis cover common tasks, mostly on the device."
aliases: [Core ML, Create ML, Vision, Natural Language, Speech, Sound Analysis, on-device ML, ML]
domains: [technologies]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-machine-learning pp.1163-1172, tech-machine-learning p.1176, tech-machine-learning p.1179, tech-machine-learning p.1188]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Apple's machine learning frameworks

Machine learning on iOS is not one framework to import but several, some alike in API design and some unlike anything else, all built on Core ML [@tech-machine-learning p.1164]. The book surveys them instead of teaching one in depth, so that you know what exists before you pick [@tech-machine-learning p.1171; @tech-machine-learning p.1188]. Each framework's sample code is on its own page, linked below.

## Rules

- Pick the framework by the data you work with [@tech-machine-learning pp.1164-1172; @tech-machine-learning p.1179]:

| Option | Use when | Cost |
|---|---|---|
| Vision | You process, change or analyze images or video | not shown |
| Natural Language | You analyze text: words, languages, entities, sentiment | not shown |
| Speech | You transcribe live or recorded speech | May run on Apple's servers; needs the user's consent |
| Sound Analysis | You recognize sounds, such as a baby crying or an audience laughing | not shown |
| Create ML | No ready-made model fits and you have the data to train one | You supply the training data |

- If none of Apple's models fits your case and you have training data → build a custom model with Create ML, which exports it in a format Core ML understands. [@tech-machine-learning p.1168]
- Get a broad picture of what is available before you go deep on one API: knowing what you can do comes before how. [@tech-machine-learning p.1171; @tech-machine-learning p.1188]
- Don't force machine learning into an app; look for use cases that fit what the app does. [@tech-machine-learning p.1188]
- If you use Speech → assume a network connection, add `NSSpeechRecognitionUsageDescription` with a plain account of what you do with the audio, and get the user's consent first. The other ML APIs in the chapter need no consent. [@tech-machine-learning p.1179]

## How it works

- The stack, from top to bottom: your app; Vision, Natural Language, Speech and Sound Analysis; Core ML; Accelerate and BNNS next to Metal Performance Shaders. [@tech-machine-learning p.1166]
- Core ML runs trained models inside apps and converts models from other formats into its own. It powers nearly all machine learning on Apple platforms. [@tech-machine-learning pp.1164-1165]
- Apple runs most of its models on the device, though not all. That keeps the user's data private, avoids the wait for a network call, and removes a point of failure on a poor connection. [@tech-machine-learning pp.1166-1167]
- Apple offers ready-made models, for images among them depth prediction, handwritten digit classification and an updatable drawing classifier. Each one generates a Swift or Objective-C interface for your app. Usually you don't have to worry about the model at all: the API often abstracts it away. [@tech-machine-learning p.1167]
- Xcode supports Core ML with sample data files, model encryption, performance reports and profiling in Instruments. [@tech-machine-learning p.1167]
- Create ML is both a macOS app and a framework. The app trains models from templates, takes video or audio from an iPhone over Continuity as training data, and lets you pause and resume training. [@tech-machine-learning pp.1168-1169]

What each task framework can do, as the book lists it:

| Framework | Capabilities | Page |
|---|---|---|
| Vision | Classification, saliency, alignment, similarity, object detection, tracking, trajectories, contours, text detection and recognition, faces (detection, tracking, landmarks, capture quality), human bodies, body and hand poses, animals (cats and dogs only), barcodes, rectangles, horizon, optical flow, person segmentation, documents | [@tech-machine-learning pp.1169-1171] |
| Natural Language | Tokenization, language identification, named entities, parts of speech, word and sentence embeddings, sentiment | [@tech-machine-learning pp.1171-1172] |
| Speech | Transcriptions of live or recorded audio, with confidence levels and alternative readings | [@tech-machine-learning p.1172] |
| Sound Analysis | Classifying the sounds in audio | [@tech-machine-learning p.1172] |

## Pitfalls

- The overview gives Speech "saliency features", but the book's own Vision list has saliency, where it means the parts of an image people are most likely to look at. [@tech-machine-learning p.1165; @tech-machine-learning p.1169]
- The Natural Language example calls the framework small and focused on identifying a language, yet the overview lists seven capabilities for it. [@tech-machine-learning pp.1171-1172; @tech-machine-learning p.1176]
- **Not in the book:** the Core ML and Create ML sections print no code for adding a model to an app or calling it. [@tech-machine-learning pp.1165-1169]
- **Not in the book:** the Vision list names over 20 capabilities but not the request types that provide them. [@tech-machine-learning pp.1169-1171]

## Since the book

- **iOS 18:** Vision has a Swift-only API next to the original one, which stays documented: `ImageRequestHandler` and request types that conform to `VisionRequest`, built on Swift concurrency. It added `CalculateImageAestheticsScoresRequest`, which the book's capability list lacks. ([Apple: Vision updates](https://developer.apple.com/documentation/updates/vision), [Apple: Vision](https://developer.apple.com/documentation/vision), checked 2026-12-01)
- **iOS 26:** Vision adds `RecognizeDocumentsRequest`, which returns a document's structure (paragraphs, tables, lists) as `DocumentObservation`, and `DetectLensSmudgeRequest`. ([Apple: Vision updates](https://developer.apple.com/documentation/updates/vision), [Apple: RecognizeDocumentsRequest](https://developer.apple.com/documentation/vision/recognizedocumentsrequest), checked 2026-12-01)
- **iOS 27:** Animal recognition (`RecognizeAnimalsRequest`) still knows only cats and dogs: next to the `Animal` enum (`cat`, `dog`; iOS 18), Apple lists an `Identifier` enum (iOS 27) with `cat`, `catHead`, `dog` and `dogHead`. ([Apple: RecognizeAnimalsRequest.Animal](https://developer.apple.com/documentation/vision/recognizeanimalsrequest/animal), [Apple: RecognizeAnimalsRequest.Identifier](https://developer.apple.com/documentation/vision/recognizeanimalsrequest/identifier), checked 2026-12-01)
- **iOS 26:** Speech adds `SpeechAnalyzer` with the `SpeechTranscriber` and `DictationTranscriber` modules. Their transcription does not send the user's audio to Apple's servers; the models download through `AssetInventory`, and the speech permission flow applies to `SFSpeechRecognizer`. See [Speech recognition](sfspeechrecognizer.md). ([Apple: Asking Permission to Use Speech Recognition](https://developer.apple.com/documentation/speech/asking-permission-to-use-speech-recognition), [Apple: SpeechAnalyzer](https://developer.apple.com/documentation/speech/speechanalyzer), [Apple: DictationTranscriber](https://developer.apple.com/documentation/speech/dictationtranscriber), checked 2026-12-01)
- **iOS 26:** The Foundation Models framework gives apps the on-device language model behind Apple Intelligence (`SystemLanguageModel`) for text tasks such as summarization and entity extraction; it needs a device that supports Apple Intelligence. iOS 27 adds Private Cloud Compute and other model providers. ([Apple: Foundation Models](https://developer.apple.com/documentation/foundationmodels), [Apple: Foundation Models updates](https://developer.apple.com/documentation/updates/foundationmodels), checked 2026-12-01)
- **iOS 27:** Core AI runs neural network models with the latest architectures on Apple silicon; Core ML remains for other model types, such as decision trees, and still underlies Vision, Natural Language, Speech and Sound Analysis. ([Apple: Core AI](https://developer.apple.com/documentation/coreai), [Apple: Core ML](https://developer.apple.com/documentation/coreml), checked 2026-12-01)
- **Book gap:** To use a Core ML model, add it to the Xcode project; Xcode generates a class with an initializer and a `prediction` method for the model's inputs and outputs. In Vision each capability is a request type (`ClassifyImageRequest`, `DetectBarcodesRequest`, `RecognizeTextRequest` and so on), and `CoreMLRequest` runs your own image model. ([Apple: Integrating a Core ML Model into Your App](https://developer.apple.com/documentation/coreml/integrating-a-core-ml-model-into-your-app), [Apple: CoreMLRequest](https://developer.apple.com/documentation/vision/coremlrequest), checked 2026-12-01)

## Related

- [Vision requests and bounding boxes](vnimagerequesthandler.md): the Vision request flow, face detection and normalized coordinates
- [Language identification with Natural Language](nllanguagerecognizer.md): identifying the language of a string
- [Speech recognition](sfspeechrecognizer.md): live transcription, the usage description and consent
- [Sound classification](snclassifysoundrequest.md): the built-in sound classifier, observers and confidence
- [VisionKit](visionkit.md): ready-made scanner, Live Text and document camera interfaces for common Vision tasks
- [Privacy principles and permissions](privacy-principles.md): processing on the device and asking for permission
