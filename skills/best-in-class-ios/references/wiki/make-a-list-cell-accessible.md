---
type: playbook
title: Make a list cell accessible
summary: "Steps for a dense cell: flatten it into one element, expose its small controls' functions such as a favorite star as custom actions, add short input labels, move details into custom content."
aliases: [accessible table view cell, accessible list row, list cell VoiceOver]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-voiceover pp.43-45, a11y-actions pp.78-84, a11y-voice-control pp.106-110, a11y-custom-content pp.119-121]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Make a list cell accessible

When this playbook is done, a row that shows several facts about one item (a title, a platform, a rating, a favorite star) is one stop for VoiceOver, keeps every function it offers by touch, has a name a Voice Control user can say, and holds back detail until the user asks for it. Use it for any table view cell or list row that VoiceOver would otherwise read piece by piece [@a11y-voiceover pp.43-44].

## Before you start

- If the row is SwiftUI → in step 1, combine it with `.accessibilityElement(children: .combine)`; step 4 needs it, or every view in the row gets its own Voice Control name [@a11y-voice-control pp.108-109]. Skip step 3: the book prints it for UIKit only [@a11y-actions p.83].
- If the row is UIKit → do every step. The label is built where the cell's data is set; the action and the input labels are added in the data source's cell provider. [@a11y-voiceover p.44; @a11y-actions p.80; @a11y-voice-control pp.107-108]
- If the row's swipe actions come from the `UITableViewDelegate` methods that return a swipe configuration → step 3 adds nothing for them; VoiceOver lists them by itself. Step 2 still applies to functions that only a small control offers. [@a11y-actions p.79]
- If the row's label already carries everything the user needs → skip step 5. [@a11y-custom-content pp.120-121]
- What `.combine` keeps of a row's buttons is on [accessibilityElement(children:)](accessibilityelement-children.md). Grouping controls that should stay separate elements, and fixing the order VoiceOver reads them in, is on [VoiceOver reading order and grouping](voiceover-reading-order.md).

## Steps

1. **Flatten the row into one element.** Take the subviews out of accessibility and give the row one label with all their facts, item first, so no value is read apart from the item it belongs to; rebuild the label whenever the data changes. [@a11y-voiceover pp.43-44] UIKit sets `isAccessibilityElement = false` on each subview and `accessibilityLabel` in `setData(from:)`; SwiftUI puts `.accessibilityLabel` on the row view [@a11y-voiceover p.44], or `.accessibilityElement(children: .combine)` [@a11y-voice-control p.108]. **Not in the book:** neither sample on p.44 makes the row itself an element (no `isAccessibilityElement` on the UIKit cell, no `.accessibilityElement` on the SwiftUI row), and the cell class that holds `setData(from:)` is not printed; a11y-actions p.80 calls it on a `FlattenCell`. [@a11y-voiceover p.44; @a11y-actions p.80] See [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md).
2. **Give back what the hidden subviews did.** Flattening takes the subviews' functions out of the accessibility engine along with them. Expose each one, such as the favorite star, as a custom action or through another accessibility API that applies. [@a11y-actions pp.83-84] Name the action for what it does ("Toggle Favorite") and run the logic in its handler. UIKit builds a `UIAccessibilityCustomAction(name:)` whose handler returns whether it worked and assigns it to the cell's `accessibilityCustomActions` [@a11y-actions p.80]; SwiftUI adds `.accessibilityAction(named:)` to the row [@a11y-actions p.81]. See [Custom accessibility actions](custom-accessibility-actions.md).
3. **Show actions in Switch Control (UIKit).** Optional: create the action with `UIAccessibilityCustomAction(name:image:)`, for example with an SF Symbol, so Switch Control can show the image. [@a11y-actions p.83] The cited pages show no SwiftUI code for this. See [Custom accessibility actions](custom-accessibility-actions.md).
4. **Give the row a short spoken name.** A flattened label such as "$4.25 spent at Starbucks for Espresso" is too long to say in Voice Control. Keep it for VoiceOver and add a short input label, such as the item's name and vendor; the two technologies never run together. [@a11y-voice-control pp.106-109] UIKit sets `accessibilityUserInputLabels` on the cell; SwiftUI adds `.accessibilityInputLabels` after `.combine`. [@a11y-voice-control p.108] Localize an input label that doesn't come from user content. [@a11y-voice-control p.110] **Not in the book:** how the sample cell applies the long label passed to its `setData` method; the cell class is not printed. [@a11y-voice-control pp.107-108] See [Accessibility input labels](accessibility-input-labels.md).
5. **Move the rest into custom content.** Ask of the row: does it have useful detail too big for the label, must any of it be heard every time, and is there data you meant to leave out? If yes → UIKit adopts `AXCustomContentProvider`, SwiftUI uses the `accessibilityCustomContent` modifier. [@a11y-custom-content pp.120-121] If the label already describes the row well enough, there is little reason to give an item `.high` importance, and each one lengthens what VoiceOver says; if one detail must be heard with the label every time, by all means use it. [@a11y-custom-content p.119] See [Customized accessibility content](accessibility-custom-content.md).

## Done when

- One swipe moves VoiceOver exactly one row, and it reads all of that row. [@a11y-voiceover pp.44-45]
- Every function the row offers by touch can be reached with VoiceOver: as an action (on the row VoiceOver says "Actions Available", and swiping up or down lists them) or through another accessibility API. [@a11y-actions p.79; @a11y-actions p.84]
- Voice Control's item names overlay shows one short name per row, such as "Espresso Starbucks", and not one per view in the row. [@a11y-voice-control p.109]
- Unless the user picks "More Content", VoiceOver reads the row's label plus any `.high` item, and no other detail. [@a11y-custom-content pp.119-120]
- The [Accessibility audit checklist](accessibility-audit-checklist.md) passes for the screen.

## Since the book

- **Book gap:** Step 1 in SwiftUI: Apple documents that `.combine` merges properties from all non-hidden children, transforms or ignores some, merges not all traits, and may turn a `default` action into a named action. See [accessibilityElement(children:)](accessibilityelement-children.md). ([Apple: combine](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior/combine), checked 2026-12-01)
- **iOS 18:** Step 2's custom actions can carry a category: set `category` on a `UIAccessibilityCustomAction` to `UIAccessibilityCustomAction.editCategory`, or group SwiftUI actions with `accessibilityActions(category:_:)`. See [Custom accessibility actions](custom-accessibility-actions.md). ([Apple: category](https://developer.apple.com/documentation/uikit/uiaccessibilitycustomaction/category), [Apple: editCategory](https://developer.apple.com/documentation/uikit/uiaccessibilitycustomaction/editcategory), [Apple: accessibilityActions(category:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityactions(category:_:)), checked 2026-12-01)
- **Book gap:** Step 4: Apple says Full Keyboard Access uses input labels as well as Voice Control, and asks for them in descending order of importance. See [Accessibility input labels](accessibility-input-labels.md). ([Apple: accessibilityInputLabels(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityinputlabels(_:)), checked 2026-12-01)

## Related

- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): why a row becomes one element, with both samples
- [Custom accessibility actions](custom-accessibility-actions.md): naming and attaching actions, with code for both frameworks
- [Accessibility input labels](accessibility-input-labels.md): short Voice Control names for long labels
- [Customized accessibility content](accessibility-custom-content.md): detail read only on request, and when to mark it important
- [accessibilityElement(children:)](accessibilityelement-children.md): SwiftUI's combine, contain and ignore
- [VoiceOver reading order and grouping](voiceover-reading-order.md): grouping controls that stay separate, and the reading order
- [Make a custom control accessible](make-a-custom-control-accessible.md): when the row holds a control you built yourself
- [Accessibility audit checklist](accessibility-audit-checklist.md): reviewing the finished screen
- [Polish a list screen](polish-a-list-screen.md): taking a list screen from working to finished, step by step
