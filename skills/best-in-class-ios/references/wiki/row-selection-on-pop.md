---
type: topic
title: Keeping the selected row highlighted
summary: "Keep the tapped row selected while its detail is on screen and deselect it as the user pops back; the book's sample also reselects it if the pop is cancelled."
aliases: [persist selection, deselect row on pop, breadcrumb selection, interactive pop]
domains: [design]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [design-navigation pp.464-466]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Keeping the selected row highlighted

When a tap on a table row, collection view cell or `List` item pushes a view, the row usually shows a highlight. That highlight is a breadcrumb: it tells people where they came from, and the book's rule is to leave things the way people left them [@design-navigation p.464]. Keep it while the pushed view is on screen and let it fade as people come back [@design-navigation pp.464-465].

## Rules

- Don't deselect the row when its view is pushed. Removing the highlight right after the tap erases the breadcrumb. [@design-navigation p.465]
- Deselect it when the user pops the pushed view off the stack, so the highlight fades during the way back. [@design-navigation pp.464-465]
- If the list is a table view controller, a collection view controller or a SwiftUI `List` → this should happen for you. [@design-navigation p.465]
- If you added the table or collection view to the hierarchy yourself → you have to manage it. The book's table view sample deselects the row in an animation that runs alongside the pop, and selects it again if the transition is cancelled. [@design-navigation pp.465-466]
- Look for similar places where people need to know where they came from, not only where they are going. [@design-navigation p.466]

## How it works

The view controller's `transitionCoordinator` runs the deselection in the same animation as the pop, so the highlight fades while the previous screen slides back. Its completion closure checks `context.isCancelled` and selects the row again when the transition did not finish [@design-navigation pp.465-466]. More on the coordinator is on [Transition coordinator](uiviewcontrollertransitioncoordinator.md).

## Implementation

The cited pages show no SwiftUI code; a SwiftUI `List` should deselect on its own [@design-navigation p.465].

### UIKit

The helper from the book's sample project, for a table view you embedded yourself [@design-navigation pp.465-466]:

```swift
extension UIViewController {
    func animateDeselectionOfSelectedRow(in tableView:UITableView) {
        guard let selectedIndexPath = tableView.indexPathForSelectedRow,
              let coordinator = self.transitionCoordinator else { return }

        coordinator.animate { context in
            tableView.deselectRow(at: selectedIndexPath, animated: true)
        } completion: { context in
            if context.isCancelled {
                tableView.selectRow(at: selectedIndexPath, animated: true, scrollPosition: .none)
            }
        }
    }
}
```

## Pitfalls

- **Not in the book:** the call site. The pages print the extension but not where to call it. When there is no `transitionCoordinator`, the guard returns and the row stays selected. [@design-navigation pp.465-466]
- **Not in the book:** a collection view version. The text names collection views too, but the sample handles a table view only. [@design-navigation pp.464-466]

## How to test

- Open Settings, tap any row, then slide back with the back gesture: the row's highlight fades as you go. Your screen should do the same. [@design-navigation p.465]
- Push a view from your list and look back at the list during the pop: the tapped row should still be highlighted, as the About row is in the book's screenshots. [@design-navigation pp.464-465]

## Since the book

- **Book gap:** `UITableViewController` and `UICollectionViewController` clear the selection when they receive `viewWillAppear(_:)`; `clearsSelectionOnViewWillAppear` is `true` by default, and `false` keeps the selection. For a collection view you embed yourself, the counterparts of the table view calls are `indexPathsForSelectedItems` and `deselectItem(at:animated:)`. ([Apple: UITableViewController.clearsSelectionOnViewWillAppear](https://developer.apple.com/documentation/uikit/uitableviewcontroller/clearsselectiononviewwillappear), [Apple: UICollectionViewController.clearsSelectionOnViewWillAppear](https://developer.apple.com/documentation/uikit/uicollectionviewcontroller/clearsselectiononviewwillappear), [Apple: UICollectionView.indexPathsForSelectedItems](https://developer.apple.com/documentation/uikit/uicollectionview/indexpathsforselecteditems), [Apple: UICollectionView.deselectItem](https://developer.apple.com/documentation/uikit/uicollectionview/deselectitem%28at:animated:%29), checked 2026-12-01)

## Related

- [Navigation structure](navigation-structure.md): hierarchical navigation and its trail of breadcrumbs
- [Transition coordinator](uiviewcontrollertransitioncoordinator.md): animating alongside a transition and detecting a cancelled one
- Playbooks that use this page: [Choose navigation and bars for an app](choose-navigation-and-bars.md)
