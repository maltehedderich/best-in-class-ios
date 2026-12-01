---
type: api
title: Custom actions in the text edit menu
summary: Return the suggested actions plus your own from the edit menu callback, add selection-only actions only for a selection, and keep the menu open for repeatable actions.
aliases: [editMenuForTextIn, edit menu, editing controller, suggestedActions, keepsMenuPresented]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-text p.927, ux-text pp.935-937]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Custom actions in the text edit menu

The editing controller is the bar that appears when someone selects text and holds on it, with Cut, Copy, Paste and Replace. iOS fills it with sensible actions, and a `UITextViewDelegate` method lets you add your own [@ux-text pp.935-936]. For the principles around text, see [Text that works](text-principles.md).

## When to use

- If an action helps with the text being edited (the book's example: a "# H1" heading style in a markdown editor) → add it to the edit menu; the book encourages adding helpful actions. [@ux-text pp.936-937]
- If the action needs selected text → add it only when the range is not empty, and leave it out otherwise. [@ux-text pp.936-937]
- If the action makes sense with or without a selection (the book suggests "Add Divider") → add it every time. [@ux-text p.937]
- If people may repeat the action, such as indenting → give the `UIAction` the `.keepsMenuPresented` attribute. [@ux-text p.937]
- If your control is a custom text control → override the common editing methods such as `paste(_:)` and be first responder, and the system actions still show. [@ux-text pp.935-936]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `textView(_:editMenuForTextIn:suggestedActions:)` | `UITextViewDelegate` method | Returns the `UIMenu` for the selected range, or `nil` | [@ux-text p.936] |
| `suggestedActions` | `[UIMenuElement]` argument | The system's actions; append yours to keep them | [@ux-text pp.936-937] |
| `range.length` | `NSRange` property | Greater than zero when text is selected | [@ux-text p.936] |
| `UIAction(title:)` | initializer | One custom action | [@ux-text p.936] |
| `UIAction(title:attributes:)` with `.keepsMenuPresented` | initializer, attribute | The menu stays open after the tap | [@ux-text p.937] |
| `UIMenu(children:)` | initializer | Wraps the system and custom actions | [@ux-text p.936] |

## Example

The cited pages show no SwiftUI code. The delegate method returns the system actions plus the custom one, and adds it only when text is selected [@ux-text pp.936-937] ([full listing](../raw/chapters/ux-text.md#p936)):

```swift
// Adapted from [@ux-text pp.936-937]
func textView(_ textView: UITextView,
              editMenuForTextIn range: NSRange,
              suggestedActions: [UIMenuElement]) -> UIMenu? {
    var customActions: [UIMenuElement] = []

    // If text is selected, add the custom action
    if range.length > 0 {
        let highlightAction = UIAction(title: "# H1") { _ in
            // …
        }
        customActions.append(highlightAction)
    }

    // Return the system actions, plus our own
    return UIMenu(children: suggestedActions + customActions)
}
```

The cut body builds an `AttributedString`, sets the selected text to a 24 pt bold system font and assigns it to `textView.attributedText`. To keep the menu open after a tap, change the initializer [@ux-text p.937]:

```swift
let highlightAction = UIAction(title: "# H1", attributes: .keepsMenuPresented) { _ in }
```

## Gotchas

- Append to `suggestedActions` rather than building a menu from scratch: that is how your actions appear alongside the system ones. [@ux-text p.937]
- The cut body uses `textView.text.substring(with: range)` on a `String` and assigns `UIFont` values on an `AttributedString`. Both look doubtful without a compiler, so the Example leaves the body out. [@ux-text p.936]
- The cut body sets a fixed 24 pt bold font [@ux-text p.936], although the chapter says a new font should typically use a text style rather than a hardcoded size, so that it scales with Dynamic Type [@ux-text p.927].
- **Not in the book:** what happens to the selection after the action runs, and how to restore the text style at the end of the range. [@ux-text pp.936-937]
- **Not in the book:** a SwiftUI route to the same menu. [@ux-text pp.935-937]
- **Not in the book:** `paste(_:)` is named for custom controls, with a pointer to the keyboard chapter. The pages print no override. [@ux-text pp.935-936]

## Since the book

- **iOS 27:** Apple deprecates `textView(_:editMenuForTextIn:suggestedActions:)` on iOS and iPadOS. Implement `textView(_:editMenuForTextInRanges:suggestedActions:)` (iOS 26) instead: it receives the selected text ranges as an array of `NSValue`, to match the text view's `selectedRanges` (iOS 26). A delegate that implements only the old method gets the union range; appending your actions to `suggestedActions` works as before. ([Apple: textView(_:editMenuForTextIn:suggestedActions:)](https://developer.apple.com/documentation/uikit/uitextviewdelegate/textview(_:editmenufortextin:suggestedactions:)), [Apple: textView(_:editMenuForTextInRanges:suggestedActions:)](https://developer.apple.com/documentation/uikit/uitextviewdelegate/textview(_:editmenufortextinranges:suggestedactions:)), [Apple: selectedRanges](https://developer.apple.com/documentation/uikit/uitextview/selectedranges-70g3h), checked 2026-12-01)

## Related

- [Text that works](text-principles.md): why to use platform text features, so people can handle text their way
- [UIMenu and UIAction](uimenu.md): the menu and action types returned here
- [UIKeyCommand and the menu builder](uikeycommand.md): key commands and the `canPerformAction` sample
