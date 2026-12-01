---
type: api
title: symbolEffect and magic replace
summary: "symbolEffect animates a symbol, with an on/off form for one-off effects and a value-and-options form for others. Magic replace animates only the parts that differ between two related symbols."
aliases: [symbolEffect, ".replace.magic", contentTransition, magic replace, symbol animation]
domains: [ux]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [ux-sf-symbols pp.964-968]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# symbolEffect and magic replace

SwiftUI's `symbolEffect` modifier animates an SF Symbol. Effects can repeat or play once, and can choose which of the symbol's layers take part [@ux-sf-symbols p.964]. Magic replace, applied with `contentTransition(.symbolEffect)`, smooths the change from one symbol to a related one [@ux-sf-symbols p.966].

## When to use

- If an effect is a one-off → the book calls its API an on/off situation; the sample passes an `isActive:` argument to `symbolEffect(_:isActive:)`. [@ux-sf-symbols p.966]
- For other effects, a value and options suffice: the sample passes `.repeat(.continuous)` and a `value` to `symbolEffect(_:options:value:)`. [@ux-sf-symbols p.966]
- If an image switches between two related symbols, such as `pencil` and `pencil.slash` for a disabled state → `.contentTransition(.symbolEffect)`. [@ux-sf-symbols p.966]
- If the two symbols aren't related → you still get the classic down-to-up replace, not the magic one. [@ux-sf-symbols pp.966-967]

## Symbols

The modifiers first, then the effects in the book's three groups: transition and replacement, discrete, appearance.

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `symbolEffect(_:isActive:)` | modifier | The on/off form for one-off effects; the sample passes `.disappear` | [@ux-sf-symbols p.966] |
| `symbolEffect(_:options:value:)` | modifier | The form where a value and options suffice; the sample passes `.breathe` | [@ux-sf-symbols p.966] |
| `.repeat(.continuous)` | option | Keeps the effect repeating | [@ux-sf-symbols p.966] |
| `contentTransition(.symbolEffect)` | modifier | Magic replace when the symbol's name changes | [@ux-sf-symbols p.966] |
| `.appear` | transition effect | Brings the symbol in, whole or layer by layer | [@ux-sf-symbols p.964] |
| `.disappear` | transition effect | Fades the symbol out or breaks it apart | [@ux-sf-symbols p.964] |
| `.replace` | replacement effect | Swaps one symbol for another, up and down by default | [@ux-sf-symbols p.965] |
| `.replace.magic` | replacement effect | Animates only the parts that changed, when the two symbols share a structure | [@ux-sf-symbols p.965] |
| `.automatic` | replacement effect | The system picks from the context | [@ux-sf-symbols p.965] |
| `.bounce` | discrete animation | A short, snappy scale in and out | [@ux-sf-symbols p.965] |
| `.pulse` | discrete animation | Pulses the opacity | [@ux-sf-symbols p.965] |
| `.rotate` | discrete animation | Turns the symbol around an anchor you choose | [@ux-sf-symbols p.965] |
| `.scale` | discrete animation | Makes the symbol bigger or smaller | [@ux-sf-symbols p.965] |
| `.wiggle` | discrete animation | A small jitter | [@ux-sf-symbols p.965] |
| `.breathe` | discrete animation | A slow scale in and out, like breathing | [@ux-sf-symbols p.965] |
| `.variableColor` | appearance effect | Animates multicolor symbols over time; options `.iterative`, `.cumulative`, `.reversing`, `.dimInactiveLayers`, `.hideInactiveLayers` | [@ux-sf-symbols p.965] |

## Example

The flag form, the value form with a repeat option, and magic replace [@ux-sf-symbols p.966]; [full listing](../raw/chapters/ux-sf-symbols.md#p966).

```swift
// Adapted from [@ux-sf-symbols p.966]
Image(systemName: "moon.fill")
    .symbolEffect(.disappear, isActive: disappear)

Image(systemName: "lungs.fill")
    .symbolEffect(.breathe,
                  options: .repeat(.continuous),
                  value: breathe)

Image(systemName: showSmartReplace ? "pencil.slash" : "pencil")
    .contentTransition(.symbolEffect)
```

## Gotchas

- The effect list names `.replace.magic`, but the magic replace sample uses `.contentTransition(.symbolEffect)` and a flag called `showSmartReplace`; the book doesn't connect the two. [@ux-sf-symbols pp.965-966]
- p.966 introduces the flag form for discrete animations that are one-offs, yet its example passes `.disappear`, which p.964 lists under transition effects, not discrete ones. [@ux-sf-symbols pp.964-966]
- Magic replace needs two symbols with a similar structure, such as slash or badge variants: the slash draws itself on or off, the badge appears or disappears. [@ux-sf-symbols pp.966-967]
- To preview magic replace, turn on "Prefer Magic Replace" while previewing animations in the SF Symbols app on macOS. [@ux-sf-symbols p.966]
- The list is the book's "as of now", the effects available when it was written. [@ux-sf-symbols p.964]
- **Not in the book:** the declarations of `disappear`, `breathe` and `showSmartReplace`, what changes them, and what `isActive` and `value` do beyond the book's "on/off" and "a value and options suffice". The demo of every effect is in `SFSymbolsFig4View.swift`, which is named but not printed. [@ux-sf-symbols p.966]
- **Not in the book:** how to choose the layers an effect animates; p.964 says effects can, and prints no API for it. [@ux-sf-symbols p.964]
- **Not in the book:** code for `.variableColor` or its options; p.965 only lists them. [@ux-sf-symbols p.965]

## Since the book

- **iOS 26:** SF Symbols 7 adds Draw On and Draw Off, which draw a symbol in or out along its paths (`drawOn`, `drawOff`; whole symbol, by layer or individually). The HIG suggests them for progress, such as a download, or to reinforce a symbol's meaning. ([Apple: SF Symbols (HIG)](https://developer.apple.com/design/human-interface-guidelines/sf-symbols), [Apple: drawOn](https://developer.apple.com/documentation/symbols/symboleffect/drawon), checked 2026-12-01)
- **Book gap:** In code, magic replace is `magic(fallback:)` on `ReplaceSymbolEffect` (iOS 18): it prefers magic replace and plays the replace effect you pass when it is not possible. The HIG calls magic replace the default replace animation between related symbols. ([Apple: magic(fallback:)](https://developer.apple.com/documentation/symbols/replacesymboleffect/magic(fallback:)), [Apple: SF Symbols (HIG)](https://developer.apple.com/design/human-interface-guidelines/sf-symbols), checked 2026-12-01)
- **Book gap:** Most effects choose their layers with a `byLayer` or `wholeSymbol` variant. In SwiftUI, `symbolEffect(_:options:value:)` plays a discrete effect each time `value` changes, and `symbolEffect(_:options:isActive:)` runs an indefinite one while `isActive` is true. `variableColor` takes `iterative`, `cumulative`, `reversing`, `nonReversing`, `dimInactiveLayers` and `hideInactiveLayers`, and only affects symbols with variable color layers. ([Apple: symbolEffect(_:options:value:)](https://developer.apple.com/documentation/swiftui/view/symboleffect(_:options:value:)), [Apple: symbolEffect(_:options:isActive:)](https://developer.apple.com/documentation/swiftui/view/symboleffect(_:options:isactive:)), [Apple: VariableColorSymbolEffect](https://developer.apple.com/documentation/symbols/variablecolorsymboleffect), checked 2026-12-01)

## Related

- [SF Symbols](sf-symbols.md): what symbols are and how to size, weight and vary them
- [Micro animations](micro-animations.md): when a small animation earns its place
- [Variable-value symbols](sf-symbols-variable-value.md): static partial fills, and the progress indicator that swaps to a checkmark
- [SF Symbols rendering modes](sf-symbols-rendering-modes.md): the rendering modes, with SwiftUI and UIKit recipes
