---
type: topic
title: Textual context
summary: "Tell VoiceOver what kind of text an element shows (source code, file path, console, messaging) so it reads the text the way a person would."
aliases: [accessibilityTextualContext, UIAccessibilityTextualContext, accessibilityTextContentType, AccessibilityTextContentType, UIAccessibilityTextAttributeContext, text content type for VoiceOver, source code context]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-textual-context pp.162-172]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Textual context

People read a line of Swift differently from a line of a novel, and VoiceOver can too once it knows what kind of text it has [@a11y-textual-context pp.162-163]. A textual context marks text that should not be read verbatim as prose (code, paths, console commands, chat messages); with the source code context, for example, VoiceOver may speak every punctuation mark [@a11y-textual-context pp.162-163].

## Rules

- If an element shows text that a person would not read aloud as plain prose (source code, a file path, a console command, a chat message) → give it the matching textual context. [@a11y-textual-context pp.162-164]
- In UIKit, assign `accessibilityTextualContext`. It is an extension on `NSObject`, so it works on any control or custom view, not only on text controls. [@a11y-textual-context p.163; @a11y-textual-context pp.166-167]
- In SwiftUI, apply the `.accessibilityTextContentType(_:)` modifier; it works on any view. [@a11y-textual-context p.163; @a11y-textual-context pp.166-167]
- If only part of a string has a context (a code sample inside prose, in a `UITextView` or a TextKit view) → mark that range through an attributed string. You don't need to split the text across several controls to get two contexts. [@a11y-textual-context pp.168-170]
- Use the attributed-string route only with controls that take attributed text: `UILabel`, `UITextView`, `UITextField`, or an `AttributedString` shown in a SwiftUI text view. [@a11y-textual-context p.168]
- If a control's text can change (paging, an update from a server) → set a context that fits the new text. If it fits none of the seven contexts, set `nil` in UIKit or `.plain` in SwiftUI. [@a11y-textual-context p.170]
- If a container or custom control houses text of one context → set the context on the container as well. [@a11y-textual-context pp.170-171]

## How it works

UIKit's `UIAccessibilityTextualContext` has seven values; SwiftUI's `AccessibilityTextContentType` has the same seven plus `.plain` [@a11y-textual-context pp.164-166].

| Value | Text it marks, with the book's example | Page |
|---|---|---|
| `console` | Typed into or produced by a console, as in Terminal | [@a11y-textual-context pp.164-165] |
| `fileSystem` | Paths and other file-system text, as in a file browser like Finder | [@a11y-textual-context pp.164-165] |
| `messaging` | Messages, as in the Messages app | [@a11y-textual-context pp.164-165] |
| `narrative` | A book, play, story or poem, as in Books | [@a11y-textual-context pp.164-165] |
| `sourceCode` | Raw source code, as in a `.swift` file or Swift Playgrounds | [@a11y-textual-context pp.165-166] |
| `spreadsheet` | Cells of a grid of data, as in Numbers | [@a11y-textual-context pp.165-166] |
| `wordProcessing` | A word-processing document, as in Pages | [@a11y-textual-context pp.165-166] |
| `plain` | SwiftUI only: generic text with no specific type. UIKit uses `nil` instead | [@a11y-textual-context p.165; @a11y-textual-context p.170] |

The context reaches the accessibility engine by two routes [@a11y-textual-context pp.166-170]:

| Route | UIKit | SwiftUI | Page |
|---|---|---|---|
| On the element | `accessibilityTextualContext = .sourceCode` | `.accessibilityTextContentType(.sourceCode)` | [@a11y-textual-context pp.166-167] |
| Whole attributed string | `.UIAccessibilityTextAttributeContext` key in the attributes | `accessibilityTextualContext` on the `AttributedString` | [@a11y-textual-context pp.167-168] |
| Part of an attributed string | `addAttributes(_:range:)` with the same key | `accessibilityTextualContext` on a subrange | [@a11y-textual-context pp.168-170] |
| No context | `nil`, the default | `.plain` | [@a11y-textual-context p.170] |

## Implementation

### SwiftUI

The modifier goes on any view, a custom one included [@a11y-textual-context p.167]:

```swift
// Adapted from [@a11y-textual-context p.167]
MessagingTextView(message: messageModel)
    .accessibilityTextContentType(.messaging)

LocalPathView()
    .accessibilityTextContentType(.fileSystem)
```

To mark only the code inside a paragraph, find its range in an `AttributedString` and set the context on that subrange [@a11y-textual-context pp.169-170] ([full listing](../raw/chapters/a11y-textual-context.md#p169)):

```swift
// Adapted from [@a11y-textual-context pp.169-170]
private let sourceCode: String = "let foo: Bar = Bar()"
private var text: String
// … init() builds text as prose with sourceCode on its own line
var body: some View {
    Text(generateAttributedString())
}

private func generateAttributedString() -> AttributedString {
    var attString = AttributedString(text)
    guard let sourceCodeRange = attString.range(of: sourceCode) else {
        return attString
    }
    attString[sourceCodeRange].accessibilityTextualContext = .sourceCode
    return attString
}
```

### UIKit

The property goes on a label, a text view or a custom view alike [@a11y-textual-context pp.166-167]:

```swift
// Adapted from [@a11y-textual-context pp.166-167]
let messagingLabel = UILabel(frame: .zero)
messagingLabel.accessibilityTextualContext = .messaging

let pathsTextView = UITextView()
pathsTextView.accessibilityTextualContext = .fileSystem

let terminalOutput = CustomTerminalView()
terminalOutput.accessibilityTextualContext = .console
```

The range version adds the context attribute to the code's range only. As printed, two lines lack their closing brackets (see Pitfalls) [@a11y-textual-context pp.168-169] ([full listing](../raw/chapters/a11y-textual-context.md#p168)):

```swift
// Adapted from [@a11y-textual-context pp.168-169]
let sourceCode: String = "let foo: Bar = Bar()"
// … text: prose with sourceCode on its own line
let sourceRange = (text as NSString).range(of: sourceCode)
let attributedText = NSMutableAttributedString(string: text, attributes: [.font:UIFont.preferredFont(forTextStyle: .subheadline)

attributedText.addAttributes([.UIAccessibilityTextAttributeContext:UIAccessibilityTextualContext.sourceCode], range: sourceRange

textView.attributedText = attributedText
```

## Pitfalls

- The names differ by route: SwiftUI's modifier is `accessibilityTextContentType` with values of `AccessibilityTextContentType`, but the `AttributedString` property is `accessibilityTextualContext`, the same name as UIKit's property. [@a11y-textual-context p.163; @a11y-textual-context pp.166-168]
- UIKit has no `.plain`. To clear a context there, assign `nil`. [@a11y-textual-context p.165; @a11y-textual-context p.170]
- The UIKit attributed-string samples do not balance as printed. On p.167 the attributes dictionary ends in `])` and the initializer in `]`; on p.169 neither the `attributes:` dictionary nor the `addAttributes(_:range:)` call is closed. Not compiled here. [@a11y-textual-context pp.167-169]
- The book first says the property is found within `UIAccessibility`, then that it is an extension on `NSObject`. Either way it is set on the element itself, as all the samples do. [@a11y-textual-context p.163; @a11y-textual-context p.166]
- **Not in the book:** what VoiceOver does differently for each context. The only example is that it may speak all punctuation in source code; the rest is left to listening with the demo project's toggle. [@a11y-textual-context pp.163-164]
- **Not in the book:** how other assistive technologies use the context. p.170 says they all benefit, for navigation as well as for VoiceOver, but gives no example. [@a11y-textual-context p.170]

## How to test

Turn on [VoiceOver](voiceover.md) and listen to each element with and without its context; the book's demo project has a toggle at the top for this comparison [@a11y-textual-context p.164]. For `.sourceCode`, listen for the change the book names: VoiceOver may speak all of the punctuation [@a11y-textual-context p.163].

## Since the book

- **Book gap:** In UIKit, `accessibilityTextualContextBlock` (iOS 17) takes a closure that returns the context, one of the block-based setters for accessibility attributes, as an alternative to assigning `accessibilityTextualContext`. ([Apple: accessibilityTextualContextBlock](https://developer.apple.com/documentation/objectivec/nsobject-swift.class/accessibilitytextualcontextblock), [Apple: Accessibility updates](https://developer.apple.com/documentation/updates/accessibility), checked 2026-12-01)

## Related

- [Speech attributes for attributed strings](accessibility-speech-attributes.md): other attributed-string keys that change how VoiceOver speaks a range, such as language and punctuation
- [Labels, hints and values](accessibility-labels-hints-values.md): what VoiceOver says for an element; the context changes how it reads the text
- [UIAccessibilityReadingContent](uiaccessibilityreadingcontent.md): line-by-line reading for long-form TextKit views
- [VoiceOver](voiceover.md): the screen reader that uses the context
