---
type: api
title: State restoration in SwiftUI
summary: "Vend the activity with userActivity and consume it with onContinueUserActivity. For small per-scene values, SceneStorage works like State and restores itself."
aliases: ["@SceneStorage", SceneStorage, setTypedPayload, typed payload, scene storage]
domains: [ux]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [ux-state-restoration pp.743-747, ux-state-restoration pp.750-752]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# State restoration in SwiftUI

SwiftUI apps with scene-based navigation follow the UIKit pattern: register the activity type in Info.plist, vend the activity with a modifier, then check for it and navigate [@ux-state-restoration p.743]. `@SceneStorage` is a second route, built into SwiftUI, for small per-scene values [@ux-state-restoration p.745].

## When to use

- If a screen reflects "what the user is looking at" → vend an activity with `.userActivity` and handle it with `.onContinueUserActivity` where the `WindowGroup` content is defined. [@ux-state-restoration pp.744-745]
- If the value is a selected tab, a picker value or something similar → `@SceneStorage` suits it; the book calls it much easier than dealing with user activities. [@ux-state-restoration p.745; @ux-state-restoration p.750]
- If your model is `Codable` and you use SwiftUI with user activities → use the typed payload functions; the book recommends them. [@ux-state-restoration p.750]
- If the app is UIKit → see [State restoration in UIKit](state-restoration-uikit.md); the steps run in parallel. [@ux-state-restoration p.743]

## Setup

- iOS still needs the activity type registered in Info.plist's `NSUserActivityTypes`; see [NSUserActivity](nsuseractivity.md). [@ux-state-restoration p.743]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `.userActivity(_:)` | view modifier | Vends the activity; the closure fills in `userInfo` | [@ux-state-restoration p.744] |
| `.onContinueUserActivity(_:perform:)` | view modifier | Receives the activity at restoration, wherever you define a `WindowGroup` | [@ux-state-restoration pp.744-745] |
| `@SceneStorage` | property wrapper | Used like `@State`; the value comes back when the scene restores | [@ux-state-restoration p.745] |
| `setTypedPayload(_:)` | `NSUserActivity` method | Stores a `Codable` model; the system keys `userInfo` by its coding keys | [@ux-state-restoration p.750] |
| `typedPayload(_:)` | `NSUserActivity` method | Reads the model back | [@ux-state-restoration p.750] |

## Example

Vend the activity [@ux-state-restoration p.744]; the sample's `userInfo` keys and the helper types are on [NSUserActivity](nsuseractivity.md) ([full listing](../raw/chapters/ux-state-restoration.md#p744)):

```swift
// Adapted from [@ux-state-restoration p.744]
@State private var book: BookChapter = .StateRestoration

Text("All about \(book.rawValue)")
    .userActivity(BookChapterActivityPListString) { userActivity in
        userActivity.addUserInfoEntries(from: [MainActivityKeys.SelectedChapter.rawValue: book.rawValue])
        userActivity.addUserInfoEntries(from: [MainActivityKeys.SelectedInterface.rawValue: InterfaceFramework.SwiftUISample.rawValue])
    }
```

Receive it on the scene's content [@ux-state-restoration p.745] ([full listing](../raw/chapters/ux-state-restoration.md#p745)):

```swift
// Adapted from [@ux-state-restoration p.745]
WindowGroup {
    StateRestorationFig1View()
        .onContinueUserActivity(BookChapterActivityPListString) { userActivity in
            guard let userInfo: [AnyHashable:Any] = userActivity.userInfo,
                  let chapter = BookChapter(rawValue: userInfo[MainActivityKeys.SelectedChapter.rawValue] as? String ?? ""),
                  let interfaceChoice = InterfaceFramework(rawValue: userInfo[MainActivityKeys.SelectedInterface.rawValue] as? Int ?? 0) else {
                return
            }
            Swift.debugPrint("Restore \(chapter) using \(interfaceChoice)")
        }
}
```

`@SceneStorage` works like `@State`, with a key string [@ux-state-restoration pp.745-746] ([full listing](../raw/chapters/ux-state-restoration.md#p746)):

```swift
// Adapted from [@ux-state-restoration p.746]
// …
private let levels: [Difficulty] = Difficulty.allCases
@SceneStorage("GameView.difficulty") private var selectedDifficultyLevel: Difficulty = .Easy
// …
Picker("Choose Difficulty Level", selection: $selectedDifficultyLevel) {
    ForEach(levels, id: \.self) { level in
        Text(level.rawValue)
            .font(.body.bold())
    }
}
.pickerStyle(.segmented)
```

A `Codable` model skips the dictionary [@ux-state-restoration p.750]:

```swift
// When saving your activity
try? userActivity.setTypedPayload(book)

// When pulling it back out
try? userActivity.typedPayload(Book.self)
```

## Gotchas

- Each `@SceneStorage` key must be unique, but storage is local to the app, so the key needs no bundle identifier. [@ux-state-restoration p.747]
- You can store anything that can go in a property list in `@SceneStorage`. Keep it light: large models or data risk performance issues, and the system manages the storage, so keep sensitive information out. [@ux-state-restoration p.745; @ux-state-restoration p.750]
- The sample project is UIKit, so it cannot run the SwiftUI restoration code; the book wrote it as if it ran in a SwiftUI app. [@ux-state-restoration p.744]
- The book's `onContinueUserActivity` sample only prints the chapter and interface; navigation is not shown. [@ux-state-restoration p.745]
- p.750 makes the typed payload an exception, for `Codable` models, to the chapter's earlier advice that models don't belong in user activities; the full clash is on [State restoration](state-restoration.md#pitfalls). The sample says `Book`; the earlier samples declare `BookChapter`. [@ux-state-restoration p.744; @ux-state-restoration p.750]
- **Not in the book:** a SwiftUI counterpart of the UIKit opt-in (`stateRestorationActivity(for:)`); p.743 says only that you vend the activity with a modifier. [@ux-state-restoration p.743]
- **Not in the book:** the typed payload lines are printed as bare expressions, with no surrounding closure, and neither `book` nor `Book` is declared as `Codable`. [@ux-state-restoration p.750]
- Restoration matters most on iPadOS, where several windows are part of everyday work. [@ux-state-restoration p.752]

## Since the book

- **Book gap:** Apple's SwiftUI sample needs no counterpart of `stateRestorationActivity(for:)`: the system saves the activity that the `userActivity(_:isActive:_:)` modifier advertises for the scene and returns it at the next launch. Handlers run only while `isActive` is `true`, and when no modifier is active iOS advertises no activity. Apple's sample decodes a `Codable` model with `typedPayload(_:)` inside `onContinueUserActivity(_:perform:)`; both typed payload methods apply only to SwiftUI apps. ([Apple: Restoring your app’s state with SwiftUI](https://developer.apple.com/documentation/swiftui/restoring-your-app-s-state-with-swiftui), [Apple: setTypedPayload(_:)](https://developer.apple.com/documentation/foundation/nsuseractivity/settypedpayload(_:)), [Apple: typedPayload(_:)](https://developer.apple.com/documentation/foundation/nsuseractivity/typedpayload(_:)), checked 2026-12-01)

## Related

- [State restoration](state-restoration.md): rules, the UIKit and SwiftUI comparison, and how to test
- [NSUserActivity](nsuseractivity.md): the activity, its types and payload limits
- [State restoration in UIKit](state-restoration-uikit.md): the scene delegate route
- [Where launches and hand-ins arrive](scene-entry-points.md): `onContinueUserActivity` next to the other entry points
- [Scenes in SwiftUI](multiple-windows-swiftui.md): windows and scenes in SwiftUI
- Playbooks that use this page: [Route every entry point through one function](route-user-activities.md)
