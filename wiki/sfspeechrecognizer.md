---
type: api
title: Speech recognition
summary: "Feed audio buffers to a recognition request and publish the transcription. Recognition needs the user's consent and may use Apple's servers."
aliases: [SFSpeechRecognizer, SFSpeechAudioBufferRecognitionRequest, NSSpeechRecognitionUsageDescription, speech to text, live transcription]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-machine-learning pp.1179-1181]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Speech recognition

The Speech framework mostly revolves around one class, `SFSpeechRecognizer`. It recognizes or transcribes audio, much like dictation on the system keyboard, and each recognizer works on one language at a time [@tech-machine-learning p.1179]. The sample transcribes live audio into a `Text` control [@tech-machine-learning p.1179].

## When to use

- If you need live or recorded audio as text → create a recognizer, a request and a task. [@tech-machine-learning pp.1179-1181]
- If you transcribe live audio → use `SFSpeechAudioBufferRecognitionRequest` and test on a device. [@tech-machine-learning pp.1179-1180]
- If you want caption generators or video transcription → the book lists them as fitting uses. [@tech-machine-learning p.1181]

## Setup

- Add `NSSpeechRecognitionUsageDescription` to the Info.plist with a description that says plainly what you do with the audio. [@tech-machine-learning p.1179]
- Get the user's consent first. Unlike the other ML APIs in the chapter, Speech needs it. [@tech-machine-learning p.1179]
- Assume a network connection: some languages work locally, others do not, and the system alert says the text is processed on Apple's servers. [@tech-machine-learning p.1179]
- Run live transcription on a device; the book says it does not work in the Simulator. [@tech-machine-learning p.1179]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `SFSpeechRecognizer()` | class | The recognizer; one language per instance | [@tech-machine-learning pp.1179-1180] |
| `SFSpeechAudioBufferRecognitionRequest` | class | A request suited to live feeds | [@tech-machine-learning pp.1180-1181] |
| `shouldReportPartialResults` | property | Set to `true` in the sample | [@tech-machine-learning p.1180] |
| `recognitionTask(with:)` | method | Takes the request and a result closure, returns an `SFSpeechRecognitionTask` | [@tech-machine-learning p.1180] |
| `bestTranscription.formattedString` | property of the result | The text the sample publishes | [@tech-machine-learning p.1180] |
| `isFinal` | property of the result | True when recognition is finished | [@tech-machine-learning p.1180] |

## Example

Create the request and give it a task; the closure publishes the text and tears down when the result is final or an error arrives [@tech-machine-learning pp.1179-1180]; [full listing](../raw/chapters/tech-machine-learning.md#p1180). The book calls it abbreviated: `transcribeText()` in the sample project has the full version.

```swift
// Adapted from [@tech-machine-learning p.1180]
private let recognizer = SFSpeechRecognizer()
private var task: SFSpeechRecognitionTask! = nil
private lazy var request: SFSpeechAudioBufferRecognitionRequest = {
    let req = SFSpeechAudioBufferRecognitionRequest()
    req.shouldReportPartialResults = true
    return req
}()

task = recognizer.recognitionTask(with: request) { result, error in
    var finished = false
    if let analyzedResult = result {
        self.publishedText = analyzedResult.bestTranscription.formattedString
        finished = analyzedResult.isFinal
    }
    if error != nil || finished {
        // … stops the engine, removes the tap, builds `reason` from the error, or "Finished."
        self.tearDown(with: reason)
    }
}
```

## Gotchas

- The sample is one part of a larger engine: the recognizer lives in a class named `SpeechEngine`, and a lot of setup goes into live audio capture. [@tech-machine-learning pp.1179-1180]
- The sample calls `tearDown(with:)` with a `reason` built in the cut lines. Keep the book's full listing in view when you copy it. [@tech-machine-learning p.1180]
- The book describes two ways to transcribe: live audio, or a URL asset. Only the live route has code. [@tech-machine-learning p.1179]
- **Not in the book:** `audioEngine`, `audioNode`, `tearDown(with:)` and `publishedText` are used but their setup is not printed. [@tech-machine-learning pp.1179-1181]
- **Not in the book:** the book mentions the permission request code and the "permissions to record audio", but prints neither the request call nor any microphone usage key. [@tech-machine-learning pp.1179-1181]

## Since the book

- **iOS 26:** `SpeechAnalyzer` with a `SpeechTranscriber` or `DictationTranscriber` module is the newer transcription API: results arrive as an `AsyncSequence`, the models download through `AssetInventory`, and the modules do not send the user's audio to Apple's servers. `SFSpeechRecognizer` is not deprecated; its recognition may still use the network, and the permission flow applies to it. ([Apple: SpeechAnalyzer](https://developer.apple.com/documentation/speech/speechanalyzer), [Apple: DictationTranscriber](https://developer.apple.com/documentation/speech/dictationtranscriber), [Apple: AssetInventory](https://developer.apple.com/documentation/speech/assetinventory), [Apple: Asking Permission to Use Speech Recognition](https://developer.apple.com/documentation/speech/asking-permission-to-use-speech-recognition), [Apple: SFSpeechRecognizer](https://developer.apple.com/documentation/speech/sfspeechrecognizer), checked 2026-12-01)
- **iOS 27:** `CaptureInputSequenceProvider` reads microphone audio for a `SpeechAnalyzer`. Apple's sample that uses it with `DictationTranscriber` does not run in the Simulator either: it needs a physical device. ([Apple: CaptureInputSequenceProvider](https://developer.apple.com/documentation/speech/captureinputsequenceprovider), [Apple: Recognizing speech in live audio](https://developer.apple.com/documentation/speech/recognizing-speech-in-live-audio), checked 2026-12-01)
- **Book gap:** Call `SFSpeechRecognizer.requestAuthorization(_:)` before you use the recognizer, when the user reaches the feature; without `NSSpeechRecognitionUsageDescription` the app crashes on that call. Capturing from the microphone also needs `NSMicrophoneUsageDescription`. ([Apple: Asking Permission to Use Speech Recognition](https://developer.apple.com/documentation/speech/asking-permission-to-use-speech-recognition), [Apple: NSMicrophoneUsageDescription](https://developer.apple.com/documentation/bundleresources/information-property-list/nsmicrophoneusagedescription), checked 2026-12-01)
- **Book gap:** `supportsOnDeviceRecognition` tells whether a recognizer works without the network; set `requiresOnDeviceRecognition` on the request to keep audio on the device, at some cost in accuracy. Check `isAvailable` before you start, and plan for a one-minute limit per recognition task. ([Apple: supportsOnDeviceRecognition](https://developer.apple.com/documentation/speech/sfspeechrecognizer/supportsondevicerecognition), [Apple: requiresOnDeviceRecognition](https://developer.apple.com/documentation/speech/sfspeechrecognitionrequest/requiresondevicerecognition), [Apple: SFSpeechRecognizer](https://developer.apple.com/documentation/speech/sfspeechrecognizer), checked 2026-12-01)

## Related

- [Apple's machine learning frameworks](machine-learning-frameworks.md): the routing decision and why Speech differs from the other frameworks
- [Privacy principles and permissions](privacy-principles.md): asking for consent and explaining it
- [Info.plist keys](info-plist-keys.md): where usage description keys go
- [Sound classification](snclassifysoundrequest.md): classifying sounds in a file or a live stream
