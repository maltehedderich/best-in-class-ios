---
type: api
title: Sound classification
summary: "Run SNClassifySoundRequest over a file or a live stream and observe results with their time ranges and confidence. The built-in classifier knows over 300 sounds."
aliases: [SNClassifySoundRequest, SNAudioFileAnalyzer, SNAudioStreamAnalyzer, SNResultsObserving, SNClassifierIdentifier, windowDuration, SNTimeDurationConstraint, sound classification, audio classification]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-machine-learning pp.1181-1188]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Sound classification

The Sound Analysis framework has one core job, sound classification. Its built-in model recognizes over 300 sounds, and you can supply your own Core ML model for other sounds [@tech-machine-learning p.1181]. The book prints the request name as `SNClassifySoundReques` in one sample; the name is `SNClassifySoundRequest` [@tech-machine-learning p.1185].

## When to use

- If you need to know when a sound (applause, a baby crying) occurs in audio → create a request and an observer, and run an analyzer over the audio. [@tech-machine-learning pp.1181-1184]
- If the audio is a file → use `SNAudioFileAnalyzer`. [@tech-machine-learning p.1184]
- If the audio is a live feed → use `SNAudioStreamAnalyzer`. [@tech-machine-learning p.1187]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `SNClassifySoundRequest(classifierIdentifier:)` | initializer, throws | A request for one classifier | [@tech-machine-learning p.1182] |
| `SNClassifierIdentifier.version1` | static property, iOS 15 | The first edition of the on-device classifier; the only one that ships | [@tech-machine-learning p.1182] |
| `knownClassifications` | property | The sounds the classifier knows, as identifiers such as `acoustic_guitar` | [@tech-machine-learning p.1182] |
| `SNAudioFileAnalyzer(url:)` | initializer, throws | Analyzes a local audio file | [@tech-machine-learning p.1184] |
| `add(_:withObserver:)`, `analyze()` | methods | Attach the request and observer, then start | [@tech-machine-learning p.1185] |
| `SNAudioStreamAnalyzer` | class | Streams audio and finds sounds on the fly; no sample is printed | [@tech-machine-learning p.1187] |
| `SNResultsObserving` | protocol | Required `request(_:didProduce:)`; optional `request(_:didFailWithError:)` and `requestDidComplete(_:)` | [@tech-machine-learning p.1184] |
| `SNClassificationResult` | class | `classification(forIdentifier:)` and `timeRange` | [@tech-machine-learning pp.1184-1186] |
| `confidence` | property | A value to compare against a threshold such as 0.7 | [@tech-machine-learning p.1186] |
| `windowDuration` | property, `CMTime` | The duration the sound may occur in | [@tech-machine-learning p.1186] |
| `SNTimeDurationConstraint` | enum | `enumeratedDurations([CMTime])` or `durationRange(CMTimeRange)` | [@tech-machine-learning pp.1186-1187] |

## Example

The flow is: get a classifier, decide which sounds to listen for, identify the audio, create an observer [@tech-machine-learning pp.1183-1184]. This detector collects the timestamps of applause in a file [@tech-machine-learning pp.1185-1186]; [full listing](../raw/chapters/tech-machine-learning.md#p1185).

```swift
// Adapted from [@tech-machine-learning pp.1185-1186]
class ApplauseDetector: NSObject, ObservableObject, SNResultsObserving {
    private let applauseID: String = "applause"
    @Published private(set) var timestamps: [Double] = []
    // …
    func processAudio() {
        guard let req = try? SNClassifySoundRequest(classifierIdentifier: .version1),
              let analyzer = try? SNAudioFileAnalyzer(url: audioURL) else { return }
        try? analyzer.add(req, withObserver: self)
        analyzer.analyze()
    }
    func request(_ request: SNRequest, didProduce result: SNResult) {
        guard let result = result as? SNClassificationResult,
              let _ = result.classification(forIdentifier: applauseID) else { return }
        timestamps.append(result.timeRange.start.seconds)
    }
}
```

To list the sounds the classifier knows [@tech-machine-learning p.1182]; [full listing](../raw/chapters/tech-machine-learning.md#p1182):

```swift
if let req = try? SNClassifySoundRequest(classifierIdentifier: .version1) {
    let sortedSounds: [String] = req.knownClassifications.sorted()
    sortedSounds.forEach { print($0) }
}
```

Tuning, after the first results come in [@tech-machine-learning p.1186]:

```swift
// Four second window for applause
req.windowDuration = CMTime(seconds: 4, preferredTimescale: 1000)
```

## Gotchas

- Two typos in the printed samples: `SNClassifySoundReques (` (p.1185) and `timeRange.star` (p.1186). The Example uses `SNClassifySoundRequest` and `start`. [@tech-machine-learning pp.1185-1186]
- The guard keeps any result that has a classification for the identifier (`let _ =`), so it does not test confidence. The separate confidence sample reads `applause.confidence` directly, although the classification lookup is treated as optional in the guard. [@tech-machine-learning p.1185; @tech-machine-learning p.1186]
- If you cannot give the sound a set duration, as with applause, use a list of ranges through `SNTimeDurationConstraint`. [@tech-machine-learning p.1186]
- Identifiers like `acoustic_guitar` do not suit an interface. The book shows a lookup in the main bundle's `SoundNames` table, built from Apple code it spotted, and is unsure it is officially supported. The helper turns the identifier into a display name: underscores become spaces, the words are capitalized, and the result is the key into the `SoundNames` table [@tech-machine-learning p.1183]:
  ```swift
  static func displayNameForLabel(_ label: String) -> String {
      let localizationTable = "SoundNames"
      let unlocalized = label
                       .replacingOccurrences(of: "_", with: " ")
                       .capitalized

      return Bundle
             .main
             .localizedString(forKey: unlocalized,
                              value: unlocalized,
                              table: localizationTable)
  }
  ```
  The book's call, `displayNameForLabel("acoustic_guitar")`, gives "Acoustic Guitar". [@tech-machine-learning p.1183]
- Samples differ: p.1184 declares `lastestTimeStamp` (one `CMTime`), and pp.1185-1186 keep an array `timestamps`. [@tech-machine-learning pp.1184-1186]
- **Not in the book:** `getVideoURL()` (p.1184) has no body, and `SNAudioStreamAnalyzer` has no sample. [@tech-machine-learning p.1184; @tech-machine-learning p.1187]

## Since the book

- **Book gap:** For a live stream, Apple's article starts an `AVAudioEngine`, creates `SNAudioStreamAnalyzer(format:)` with the input node's PCM format, adds the request and observer, and passes each buffer from a tap on the input node to `analyze(_:atAudioFramePosition:)`. If the input format changes, create a new analyzer. Microphone access needs `NSMicrophoneUsageDescription`. ([Apple: Classifying Sounds in an Audio Stream](https://developer.apple.com/documentation/soundanalysis/classifying-sounds-in-an-audio-stream), checked 2026-12-01)

## Related

- [Apple's machine learning frameworks](machine-learning-frameworks.md): when Sound Analysis fits
- [Speech recognition](sfspeechrecognizer.md): the sibling framework for spoken words
