---
type: api
title: UIAccessibilityCustomRotor
summary: "UIKit custom rotors: assign rotor objects to the view that owns the content and return the next item, or nil at the ends, for the search direction."
aliases: [UIAccessibilityCustomRotor, accessibilityCustomRotors, UIAccessibilityCustomRotorItemResult, UIAccessibilityCustomRotorSearchPredicate, searchDirection, NSAttributedString.Key, custom rotor in UIKit, text range rotor]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-rotor pp.53-58, a11y-rotor pp.68-73]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# UIAccessibilityCustomRotor

The UIKit class for a custom VoiceOver rotor. You assign rotors to a view's `accessibilityCustomRotors`; each one has a name (or a system type) and a search closure that returns the element to move to next [@a11y-rotor p.53]. SwiftUI uses [accessibilityRotor](accessibilityrotor.md) instead.

## When to use

- If a UIKit screen has a category users would jump between and no system rotor covers it → create a named rotor and return elements. [@a11y-rotor pp.53-55]
- If users scan long text by section (release notes by version) → return the text view plus a text range; [full listing](../raw/chapters/a11y-rotor.md#p57). [@a11y-rotor pp.57-58]
- If you can reconfigure the view setup to support the element rotor above → the book says to do so; the text-range rotor needs more tact. [@a11y-rotor p.58]
- If the category is a `SystemRotorType` (images) → create the rotor with `systemType:` instead of a name. [@a11y-rotor pp.69-70]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `accessibilityCustomRotors` | property of `NSObject`, `[UIAccessibilityCustomRotor]?` | The rotors offered while this object has focus | [@a11y-rotor p.53; @a11y-rotor p.68] |
| `UIAccessibilityCustomRotor(name:) { … }` | initializer | A rotor listed under your name, with its search closure | [@a11y-rotor p.55] |
| `UIAccessibilityCustomRotor(systemType:) { … }` | initializer | A rotor for a `SystemRotorType` such as `.image`, shown under the system's name | [@a11y-rotor p.70] |
| `Search` | type alias | `(UIAccessibilityCustomRotorSearchPredicate) -> UIAccessibilityCustomRotorItemResult?` | [@a11y-rotor p.53] |
| `UIAccessibilityCustomRotorSearchPredicate` | class | What was focused last and which way the user swiped | [@a11y-rotor pp.53-54] |
| `predicate.currentItem.targetElement` | property | The element focused before this swipe | [@a11y-rotor p.72] |
| `predicate.searchDirection` | property, `.next` or `.previous` | Swipe down is `.next`, swipe up is `.previous` (the samples' code disagrees; see Gotchas) | [@a11y-rotor pp.53-54; @a11y-rotor p.72] |
| `UIAccessibilityCustomRotorItemResult(targetElement:targetRange:)` | initializer | The element to focus, plus a `UITextRange` for text or `nil` | [@a11y-rotor p.56; @a11y-rotor p.58; @a11y-rotor p.73] |
| `NSAttributedString.Key` | extension | A custom attribute that marks the text a rotor jumps to | [@a11y-rotor pp.72-73] |
| `enumerateAttribute(_:in:options:) { … }` | method of `NSAttributedString` | Finds the ranges carrying that attribute | [@a11y-rotor p.73] |

## Example

One rotor per row of a grid: the user picks "Red", "Blue" or "Green", and each swipe moves through that row's squares [@a11y-rotor pp.55-56]; [full listing](../raw/chapters/a11y-rotor.md#p55). The direction mapping is the book's; see Gotchas before you copy it.

```swift
// Adapted from [@a11y-rotor pp.55-56]
private func colorRowRotor(forColor color:String, stack:UIStackView) -> UIAccessibilityCustomRotor {
    return UIAccessibilityCustomRotor(name: color) { searchPredicate in
        guard let currentFocusedSquare = searchPredicate.currentItem.targetElement as? UIView else { return nil }
        let indexOfCurrentSquare = stack.arrangedSubviews.firstIndex(of: currentFocusedSquare)
        let nextIndex: Int
        switch searchPredicate.searchDirection {
        case .next: nextIndex = (indexOfCurrentSquare ?? 1) - 1
        case .previous: nextIndex = (indexOfCurrentSquare ?? -1) + 1
        @unknown default: fatalError()
        }
        // nil signals the end or the beginning of the elements
        guard 0..<stack.arrangedSubviews.count ~= nextIndex else { return nil }
        return UIAccessibilityCustomRotorItemResult(targetElement: stack.arrangedSubviews[nextIndex], targetRange: nil)
    }
}
```

The image rotor on p.70 has the same closure, over a stack of image views, and is created with `systemType: .image` [@a11y-rotor p.70]; [full listing](../raw/chapters/a11y-rotor.md#p70).

For text, tag each version header with a custom attribute, then find its range again when the rotor runs [@a11y-rotor pp.72-73]. The rotor that returns a text range is on pp.57-58: [full listing](../raw/chapters/a11y-rotor.md#p57).

```swift
// Adapted from [@a11y-rotor pp.72-73]
extension NSAttributedString.Key {
    static let versionHeader = NSAttributedString.Key.init("versionHeader")
}

// Note the Version header attribute added last
let attributes: [NSAttributedString.Key:Any] = [.font: UIFont.systemFont(ofSize: 24, weight: .heavy),
    .foregroundColor: UIColor.label,
    .versionHeader: NSNumber(booleanLiteral: true)]
attributedText.addAttributes(attributes, range: rangeOfVersion(in: textView))

// Search the text view by our custom attribute
textView.attributedText.enumerateAttribute(.versionHeader, in: NSMakeRange(0, textView.text.count), options: []) { valueAttribute, matchedRange, stop in
    guard valueAttribute != nil else { return }
    // Use matchedRange to get a UITextPosition from the text view
    stop.pointee = true
}
```

## Gotchas

- Return `nil` when there is nothing further in that direction; VoiceOver tells the user they reached a beginning or an end. [@a11y-rotor p.71]
- The stack samples look reversed. The prose says a swipe up is `.previous` and a swipe down is `.next` (pp.53-54), and the text rotor moves forward on `.next` (p.58). The stack samples move to the lower index on `.next` and to the higher one on `.previous` (pp.55-56, p.70). The Example keeps the book's code. [@a11y-rotor pp.53-56; @a11y-rotor p.58; @a11y-rotor p.70]
- In the same samples, a focused element that is not in the stack makes both directions land on index 0. [@a11y-rotor pp.55-56; @a11y-rotor p.70]
- The result always needs an element; the text range is the optional part. [@a11y-rotor p.58; @a11y-rotor p.71]
- **Not in the book:** the text rotor calls `versionTextPosition(in:)` (p.58) and the attribute sample calls `rangeOfVersion(in:)` (p.73). Neither body is printed, and neither is the step from `matchedRange` to the text range the rotor returns. [@a11y-rotor p.58; @a11y-rotor p.73]
- Comparing the search predicate with `NSPredicate` is not accurate here. The author finds it helps to think of it as "Previous Rotor Item", since that is what it often represents. [@a11y-rotor pp.71-72]
- Rotors sit on a view and are offered while that view is focused, so attach them where the content is. [@a11y-rotor p.68]
- p.68 says a parent can collect its children's rotors into its own array, and prints `[view1.accessibilityCustomRotors, view2.accessibilityCustomRotors, view3.accessibilityCustomRotors].flatMap { $0 }`. On an array of optional arrays, `flatMap { $0 }` drops the nils but does not flatten, so as printed the line probably does not type-check against `[UIAccessibilityCustomRotor]?`. Not compiled here. [@a11y-rotor p.68]
- A rotor that never shows up usually returns elements that aren't accessible. See [The VoiceOver rotor](voiceover-rotor.md). [@a11y-rotor p.73]

## Since the book

- **Book gap:** For the step from a matched `NSRange` to the `UITextRange` that `UIAccessibilityCustomRotorItemResult(targetElement:targetRange:)` takes, Apple documents the `UITextInput` methods: `position(from:offset:)` returns the text position at an offset from another text position, and `textRange(from:to:)` returns the range between two positions. ([Apple: position(from:offset:)](https://developer.apple.com/documentation/uikit/uitextinput/position(from:offset:)), [Apple: textRange(from:to:)](https://developer.apple.com/documentation/uikit/uitextinput/textrange(from:to:)), [Apple: UIAccessibilityCustomRotorItemResult](https://developer.apple.com/documentation/uikit/uiaccessibilitycustomrotoritemresult), checked 2026-12-01)

## Related

- [The VoiceOver rotor](voiceover-rotor.md): when a custom rotor is worth it, and the system rotor types
- [accessibilityRotor](accessibilityrotor.md): the SwiftUI equivalent
- [Accessibility traits](accessibility-traits.md): traits the system rotors depend on
- [Accessibility scrolling and page turns](accessibility-scrolling.md): custom paging views, page-scrolled notifications and page turns
