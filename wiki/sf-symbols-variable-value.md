---
type: topic
title: Variable-value symbols
summary: "A value from 0 to 1 fills part of a symbol and dims the rest. Use it for a level such as volume or signal strength, or for progress such as a loading indicator."
aliases: [variableValue, variable fill, variable color, symbol progress indicator]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-sf-symbols pp.951-953, ux-sf-symbols pp.958-959, ux-sf-symbols pp.961-963]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Variable-value symbols

Some symbols support a variable fill: part of the symbol is filled and the rest is drawn at reduced opacity [@ux-sf-symbols p.951]. You set the amount with the `variableValue` argument when you create the image, in SwiftUI and UIKit alike [@ux-sf-symbols pp.958-959].

## Rules

- Use a variable fill to show a level, such as volume, battery health or Wi-Fi strength, or to show a sequence, steps or progress. [@ux-sf-symbols pp.951-952]
- Pass the fill as a fraction from 0 to 1; the system applies it to the right layers. [@ux-sf-symbols p.952; @ux-sf-symbols p.962]
- Passing the argument costs nothing: a symbol without a variable fill ignores it, without an error. [@ux-sf-symbols p.952]
- For a loading indicator → keep the progress from 0 to 1 in a variable, the way Foundation's `Progress` API does, and pass it as `variableValue`. The book's recipe also swaps in `checkmark.circle.fill` once its export completes. [@ux-sf-symbols pp.961-962]
- Drive the value from the app's real loading logic; the book's timer only fakes an export. [@ux-sf-symbols p.962]

## How it works

- The book's figure shows a speaker with none, one, two and then all three sound waves filled, the steps of a volume control. [@ux-sf-symbols p.952]
- In the sample app, an export overlay shows a ring of ticks that fills as the export runs, about half in one screenshot and nearly all in the next. [@ux-sf-symbols p.953]
- The book uses Combine for its loading sample and says the technique works the same in SwiftUI and UIKit. [@ux-sf-symbols pp.961-962]

The `.variableColor` animation is a separate effect, on [symbolEffect and magic replace](symboleffect.md).

## Implementation

### SwiftUI

A fixed fill [@ux-sf-symbols p.959]:

```swift
Image(systemName: "badge.plus.radiowaves.forward",
      variableValue: 0.1)
```

The export indicator: the progress fills `timelapse`, and `checkmark.circle.fill` replaces it once the export completes [@ux-sf-symbols p.962]; [full listing](../raw/chapters/ux-sf-symbols.md#p962).

```swift
Image(systemName: exportComplete ?
                  "checkmark.circle.fill" :
                  "timelapse",
      variableValue: loadingProgress)
    .font(.system(size: 60))
```

A timer stands in for the export and raises the progress until it passes 1 [@ux-sf-symbols p.962]. See Pitfalls before you copy the step line.

```swift
// Adapted from [@ux-sf-symbols p.962]
private func exportVideo() {
    Timer.publish(every: 0.05, on: .main, in: .default)
        .autoconnect()
        .sink { _ in
            guard self.loadingProgress <= 1.0 else {
                withAnimation {
                    exportComplete = true
                    subs.removeAll()
                }
                return
            }
            loadingProgress += [0.01..<0.10].randomElement().lowerBound
        }.store(in: &subs)
}
```

### UIKit

A fixed fill [@ux-sf-symbols p.958]:

```swift
let badgeViewBaseImageView = UIImageView(image: .init(systemName: "badge.plus.radiowaves.forward", variableValue: 0.1))
```

## Pitfalls

- Not every symbol supports a variable fill, and one that doesn't ignores the value silently, so check the symbol you pick. [@ux-sf-symbols p.952]
- The step line, `[0.01..<0.10].randomElement().lowerBound`, calls `randomElement()` on an array that holds one range and reads `lowerBound` from the optional result. As printed it probably doesn't compile. Not compiled here. [@ux-sf-symbols p.962]
- **Not in the book:** the declarations of `loadingProgress`, `exportComplete` and `subs`, and what calls `exportVideo()`. [@ux-sf-symbols p.962]
- **Not in the book:** UIKit code for the loading indicator. p.961 says the technique applies to UIKit too, but only the SwiftUI version is printed. [@ux-sf-symbols pp.961-962]

## Since the book

- **iOS 26:** Variable Draw (SF Symbols 7) shows the value by drawing a layer's length instead of switching its opacity on or off: `symbolVariableValueMode(_:)` with `.draw` or `.color` in SwiftUI, `UIImage.SymbolConfiguration(variableValueMode:)` in UIKit. ([Apple: SF Symbols](https://developer.apple.com/sf-symbols/), [Apple: SymbolVariableValueMode](https://developer.apple.com/documentation/swiftui/symbolvariablevaluemode), [Apple: init(variableValueMode:)](https://developer.apple.com/documentation/uikit/uiimage/symbolconfiguration-swift.class/init(variablevaluemode:)), checked 2026-12-01)
- **Book gap:** Apple points to the SF Symbols app (version 4.0 or later) to find the system symbols that support a variable value. ([Apple: init(systemName:variableValue:)](https://developer.apple.com/documentation/swiftui/image/init(systemname:variablevalue:)), checked 2026-12-01)

## Related

- [SF Symbols](sf-symbols.md): sizing, weights, variants and the SF Symbols app
- [Loading states](loading-states.md): when to show progress, and how long a load may take
- [symbolEffect and magic replace](symboleffect.md): animated effects, `.variableColor` among them, and smooth symbol swaps
- [SF Symbols rendering modes](sf-symbols-rendering-modes.md): the other recipes from the same set
