---
type: topic
title: Accessibility input labels
summary: "Give elements with long or icon-only labels a short list of spoken names. The first entry shows in the overlay and any entry activates the element."
aliases: [accessibilityUserInputLabels, accessibilityInputLabels, spoken names, input labels, localized input labels]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-voice-control pp.104-110]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Accessibility input labels

Input labels are the names Voice Control accepts for an element. Without them, the item names overlay shows the accessibility label; with them, an element can have a shorter name, or several names users might say [@a11y-voice-control p.104; @a11y-voice-control p.106]. UIKit sets the `accessibilityUserInputLabels` property, SwiftUI the `accessibilityInputLabels` modifier [@a11y-voice-control pp.104-106].

## Rules

- If an element has several names people would naturally use (settings, cog or gear for a gear icon) → put all of them in the array. [@a11y-voice-control pp.105-106]
- Put the name you want displayed first. The item names overlay shows only the first entry; saying any entry works. [@a11y-voice-control p.106]
- If the accessibility label is too long to say, like a flattened row's "$4.25 spent at Starbucks for Espresso" → add a short input label, such as name plus vendor. [@a11y-voice-control pp.106-108]
- Don't leave users only the grid or numbers overlay because the names are too long to say; give them the choice. [@a11y-voice-control p.107]
- Keep the long, flattened label for VoiceOver and add the input label on top. VoiceOver and Voice Control never run together, so neither takes anything from the other. [@a11y-voice-control p.109]
- Expect to spend time on traits, the container strategy and labels in SwiftUI lists, and run them through Voice Control a few times. The book's row needs `.accessibilityElement(children: .combine)`; see Pitfalls. [@a11y-voice-control pp.109-110]
- If an input label doesn't come from user content → localize it. [@a11y-voice-control p.110]

## How it works

Both frameworks take an array; the first entry is the one the overlay shows [@a11y-voice-control pp.104-106].

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| API | `accessibilityUserInputLabels: [String]!`, part of the `UIAccessibility` protocol | `.accessibilityInputLabels(_:)`, which takes `[Text]` | [@a11y-voice-control p.104; @a11y-voice-control pp.105-106] |
| Localized entry | a string from `NSLocalizedString` | `Text` made from a `LocalizedStringKey` | [@a11y-voice-control p.110] |
| No input labels set | the overlay shows the accessibility label | the overlay shows the accessibility label | [@a11y-voice-control p.104] |

## Implementation

### SwiftUI

A gear image answers to three names [@a11y-voice-control pp.105-106]:

```swift
// Adapted from [@a11y-voice-control pp.105-106]
private let cogInputLabels: [Text] = [Text("Settings"),
                                      Text("Cog"),
                                      Text("Gear")]
Image(systemName: "gear")
  .resizable()
  .foregroundColor(.blue)
  .accessibilityInputLabels(cogInputLabels)
```

A list row is combined into one element, gets the button trait and one short name [@a11y-voice-control p.108]; [full listing](../raw/chapters/a11y-voice-control.md#p108):

```swift
// Adapted from [@a11y-voice-control p.108]
HStack {
    VStack(alignment: .leading) {
        Text(item.name)
            .padding(.bottom, 4)
        Text(item.vendor)
            // …
    }
    Spacer()
    Text(item.amount)
        .fontWeight(.medium)
}
.padding(.all, 8)
.accessibilityElement(children: .combine)
.accessibilityAddTraits([.isButton])
.accessibilityInputLabels([Text(item.name + " " + item.vendor)])
```

A localized input label wraps a `LocalizedStringKey` in `Text` [@a11y-voice-control p.110]; [full listing](../raw/chapters/a11y-voice-control.md#p110). The book's call that uses `inputLabels` looks wrong; see Pitfalls.

```swift
// Adapted from [@a11y-voice-control p.110]
let localizedHeader: LocalizedStringKey = "headerInput"
let inputLabels = [Text(localizedHeader)]
// …
```

### UIKit

The gear as a bar button item [@a11y-voice-control p.105]:

```swift
// Adapted from [@a11y-voice-control p.105]
let cogBarButtonItem = UIBarButtonItem(title: "Settings", image: UIImage(systemName: "gear"), primaryAction: nil, menu: nil)
cogBarButtonItem.accessibilityUserInputLabels = ["Settings", "Cog", "Gear"]
```

A table cell keeps its long custom accessibility label and adds a short input label [@a11y-voice-control pp.107-108]; [full listing](../raw/chapters/a11y-voice-control.md#p107):

```swift
// Adapted from [@a11y-voice-control pp.107-108]
let datasource = LineItemTableDataSource(tableView: tableView, cellProvider: { (tableView, indexPath, model) -> UITableViewCell? in
    let cell = tableView.dequeueReusableCell(withIdentifier: BasicTableViewCell.cellID, for: indexPath) as! BasicTableViewCell
    cell.setData(withTopText: model.name, bottomText: model.vendor, trailingText: model.amount, customAccessibilityLabel: model.amount + " spent at " + model.vendor + " for " + model.name)
    cell.accessibilityUserInputLabels = [model.name + " " + model.vendor]
    return cell
})
```

A localized input label [@a11y-voice-control p.110]:

```swift
// Adapted from [@a11y-voice-control p.110]
let localizedHeader = NSLocalizedString("headerInput", comment: "Header input for accessibility input labels")

// Later on, in your UIView
view.accessibilityUserInputLabels = [localizedHeader]
```

## Pitfalls

- Without `.accessibilityElement(children: .combine)` on the SwiftUI row, the engine puts an input label over every element in the row. [@a11y-voice-control p.109]
- p.108 prints the argument label cut short, `trailingTex model.amount`; the snippet uses `trailingText:`. [@a11y-voice-control p.108]
- The SwiftUI localization sample on p.110 passes `[inputLabels]`, which wraps the `[Text]` array in a second array, inside a declaration printed as `struct HeaderView: some View`. As printed it probably does not compile; not compiled here. The snippet stops before those lines. [@a11y-voice-control p.110]
- The tip on p.106 sends readers to the "Voice-Control" chapter for flattening, which is the chapter they are reading. The technique is on [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md). [@a11y-voice-control p.106]
- **Not in the book:** how `BasicTableViewCell` applies the `customAccessibilityLabel` passed to `setData`; the cell class is not printed. [@a11y-voice-control pp.107-108]

## How to test

Turn on Voice Control and show item names. Each element should show its first input label, such as "Espresso Starbucks" in place of the full sentence, and saying any of its names should activate it [@a11y-voice-control p.106; @a11y-voice-control p.109]. Setup and the other overlays: [Voice Control](voice-control.md#how-to-test).

## Since the book

- **Book gap:** Apple says Full Keyboard Access uses input labels as well as Voice Control, and asks for them in descending order of importance. ([Apple: accessibilityInputLabels(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityinputlabels(_:)), checked 2026-12-01)
- **iOS 27.3 (beta):** Apple's documentation marks `foregroundColor(_:)`, used in the gear sample, deprecated (iOS 27.3, in beta on the check date); use `foregroundStyle(_:)`. ([Apple: foregroundColor(_:)](https://developer.apple.com/documentation/swiftui/view/foregroundcolor(_:)), checked 2026-12-01)

## Related

- [Voice Control](voice-control.md): the overlays and commands that use these names
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): why list rows end up with long labels
- [Labels, hints and values](accessibility-labels-hints-values.md): the accessibility label Voice Control shows when no input label is set
- [accessibilityElement(children:)](accessibilityelement-children.md): combining a SwiftUI row into one element
- [Customized accessibility content](accessibility-custom-content.md): secondary details that VoiceOver reads only on request
- [Internationalization](internationalization.md): designing for a global audience from the start
- Playbooks that use this page: [Make a custom control accessible](make-a-custom-control-accessible.md), [Make a list cell accessible](make-a-list-cell-accessible.md)
