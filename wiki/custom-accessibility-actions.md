---
type: topic
title: Custom accessibility actions
summary: "Expose swipe actions, hidden buttons and other shortcuts as named custom actions so VoiceOver and Switch Control users get the same functions as touch users."
aliases: [UIAccessibilityCustomAction, accessibilityCustomActions, "accessibilityAction(named:)", accessibilityAction, Actions rotor, Actions Available]
domains: [accessibility]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [a11y-actions pp.76-85, a11y-preferences pp.273-274]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Custom accessibility actions

A custom action is a named function attached to an element, such as "Toggle Favorite" on a list row. It hands users who cannot swipe or hit a small control the same shortcuts as everyone else, and the system offers it in several places: while VoiceOver reads the element, in the rotor, in Voice Control and in Switch Control [@a11y-actions p.76]. Actions the system already defines (activate, increment, decrement, scroll, escape, Magic Tap) are overrides, not objects; they are on [UIAccessibilityAction](uiaccessibilityaction.md) [@a11y-actions pp.77-78].

## Rules

- If the action is specific to your controls or flows → make it a custom action. If it fits a system action (activate, increment, decrement, scroll, escape, Magic Tap) → override that instead. Many screens need both. [@a11y-actions p.78]
- If a table's swipe actions come from the `UITableViewDelegate` methods that return a swipe configuration → add nothing; VoiceOver reports those actions by itself. [@a11y-actions p.79]
- If a function is reachable only through a small control, such as the favorite star in each row → add a custom action for it. [@a11y-actions pp.79-80]
- Prefer stock UIKit and SwiftUI components: their accessibility, actions included, comes for free, and a custom interface means building it yourself at a higher cost. [@a11y-actions p.79]
- Name each action for what it does ("Toggle Favorite"), run the logic in its handler, and in UIKit return whether it worked. [@a11y-actions pp.80-81]
- After flattening a cell, give back what its hidden children could do: a custom action or any other applicable accessibility API. See [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md). [@a11y-actions pp.83-84]
- If a feature works only through a gesture recognizer → a system action fits: `accessibilityActivate`, or Magic Tap when the action is critical for the whole screen. See [Gesture-driven controls and navigation](accessible-gesture-controls.md). [@a11y-actions pp.84-85]
- Consider giving a UIKit custom action an image, for example an SF Symbol: assistive technologies such as Switch Control can benefit, and can show the action with it. [@a11y-actions p.83]
- In SwiftUI, if VoiceOver is on → reconsider inline controls that may clutter or hinder navigation. The book's game list hides the star in every row and offers favoriting as an action on the row instead. [@a11y-preferences pp.273-274]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Create an action | `UIAccessibilityCustomAction(name:) { action in … }` | `.accessibilityAction(named:) { … }` | [@a11y-actions pp.80-81] |
| Attach it | Assign an array to `accessibilityCustomActions` on the element | The modifier on the view | [@a11y-actions pp.78-81] |
| Handler result | `Bool`: whether it worked | None | [@a11y-actions pp.80-81] |
| With an image | `UIAccessibilityCustomAction(name:image:) { … }` | not shown | [@a11y-actions p.83] |
| System actions | Overrides of `UIAccessibilityAction` | A similar modifier, such as `.accessibilityAction(.magicTap, …)` | [@a11y-actions pp.81-82] |

- In UIKit, custom and system actions are separate mechanisms: an object you create and hand over, or a method you override. In SwiftUI the line blurs; the custom action modifier resembles the system action protocol more than UIKit's custom actions. [@a11y-actions p.81]
- The API resembles that of custom rotors. Your part: a name that says what the action does, the logic to run when it is used, and in UIKit a `Bool` for the outcome. [@a11y-actions pp.80-81]
- When an element has actions, VoiceOver says "Actions Available" on focus, and a swipe up or down moves through them. The rotor has an "Actions" entry as well. [@a11y-actions p.79]

## Implementation

### SwiftUI

The game row gets a named action [@a11y-actions p.81]; [full listing](../raw/chapters/a11y-actions.md#p81). Magic Tap uses a similar modifier: see [Magic Tap](magic-tap.md).

```swift
// Adapted from [@a11y-actions p.81]
VideoGameCell(game: game)
    // … .accessibilityLabel with the game's name, platform, rating and favorite state
    .accessibilityAction(named: "Toggle Favorite") {
        // dataModel.toggleFavoriteStatus()
    }
```

A game list that shows its favorite star only while VoiceOver is off, and keeps favoriting reachable through `.accessibilityAction { … }` on the row, is on [Detecting assistive technologies](assistive-technology-status.md) [@a11y-preferences pp.273-274]. The environment value it reads is on [Accessibility environment values in SwiftUI](accessibility-environment-values.md).

### UIKit

The cell builds a "Toggle Favorite" action and assigns it; the table's data source calls the helper for every cell it dequeues [@a11y-actions p.80]; [full listing](../raw/chapters/a11y-actions.md#p80).

```swift
// Adapted from [@a11y-actions p.80]
extension FlattenCell {
    func addCustomAction() {
        let favoriteAction = UIAccessibilityCustomAction(name: "Toggle Favorite") { ac in
            // dataModel.toggleFavoriteStatus()
            return true
        }
        accessibilityCustomActions = [favoriteAction]
    }
}

// … in the cell provider of the TableDataSource
let cell = tableView.dequeueReusableCell(withIdentifier: FlattenCell.cellID, for: indexPath) as! FlattenCell
cell.setData(from: model)
cell.addCustomAction()
return cell
```

An action with an SF Symbol for Switch Control [@a11y-actions p.83]. The sample only creates the action; assign it as above.

```swift
// Adapted from [@a11y-actions p.83]
let trashImg = UIImage(systemName: "trash")
let actionDelete = UIAccessibilityCustomAction(name: "Delete", image: trashImg) { action in
    // Delete
    return true
}
```

## Pitfalls

- The SwiftUI closure returns nothing, while the UIKit handler has to return a `Bool`. [@a11y-actions p.81]
- **Not in the book:** the prose on p.273 treats favoriting as one more custom action, but the game-list sample on p.274 adds `.accessibilityAction { … }` without `named:`, unlike the named action on p.81. The book does not say what VoiceOver offers for an action without a name. [@a11y-preferences pp.273-274; @a11y-actions p.81]
- **Not in the book:** with VoiceOver on, that game-list sample removes the star, the only part of the row that shows whether the game is a favorite, and puts the state in no label or value. [@a11y-preferences pp.273-274]
- Printed typos: `UIAccessbilityCustomAction` (p.80) is `UIAccessibilityCustomAction`, as p.83 prints it. The p.79 footnote names the swipe configuration type `UISwipeConfiguration`; the book prints no other spelling, so it is kept as printed. [@a11y-actions pp.79-80; @a11y-actions p.83]

## How to test

- Turn VoiceOver on and focus the element: it should say "Actions Available". Swipe up or down to hear each action, or turn the rotor to "Actions". [@a11y-actions p.79] See [The VoiceOver rotor](voiceover-rotor.md).
- With Switch Control, check that the actions appear, with their images. [@a11y-actions p.83] See [Switch Control](switch-control.md).

## Since the book

- **iOS 18:** Custom actions can carry a category. In UIKit, set `category` on a `UIAccessibilityCustomAction` to `UIAccessibilityCustomAction.editCategory`, which helps VoiceOver organize the action into the edit rotor; in SwiftUI, `accessibilityActions(category:_:)` groups actions under an `AccessibilityActionCategory` such as `.edit`. ([Apple: category](https://developer.apple.com/documentation/uikit/uiaccessibilitycustomaction/category), [Apple: editCategory](https://developer.apple.com/documentation/uikit/uiaccessibilitycustomaction/editcategory), [Apple: accessibilityActions(category:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityactions(category:_:)), checked 2026-12-01)
- **Book gap:** `.accessibilityAction { … }` without a name is `accessibilityAction(_:_:)` with its kind left at `.default`, the default accessibility action, not an action with its own name. For a named action, use `accessibilityAction(named:_:)`. ([Apple: accessibilityAction(_:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityaction(_:_:)), [Apple: AccessibilityActionKind](https://developer.apple.com/documentation/swiftui/accessibilityactionkind), [Apple: accessibilityAction(named:_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityaction(named:_:)), checked 2026-12-01)

## Related

- [UIAccessibilityAction](uiaccessibilityaction.md): the system action overrides, with the slide-to-confirm example for `accessibilityActivate`
- [Magic Tap](magic-tap.md): the one action that stands for the whole screen, in UIKit and SwiftUI
- [Flattening the accessibility hierarchy](flattening-accessibility-hierarchy.md): why a flattened row needs its functions back as actions
- [Gesture-driven controls and navigation](accessible-gesture-controls.md): auditing features that only work by gesture
- [Switch Control](switch-control.md): how switch users reach actions
- [Accessible drag and drop](accessible-drag-and-drop.md): drag sources and drop points for VoiceOver users
- [The VoiceOver rotor](voiceover-rotor.md): the dial whose "Actions" entry lists custom actions
- [Detecting assistive technologies](assistive-technology-status.md): the game list that hides its star while VoiceOver runs
- [Accessibility environment values in SwiftUI](accessibility-environment-values.md): `accessibilityVoiceOverEnabled` and the other settings a view can read
- [VoiceOver](voiceover.md): what VoiceOver needs from every screen
- Playbooks and checklists that use this page: [Accessibility audit checklist](accessibility-audit-checklist.md), [Make a custom control accessible](make-a-custom-control-accessible.md), [Make a list cell accessible](make-a-list-cell-accessible.md)
