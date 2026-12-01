---
type: api
title: Context menu previews
summary: "Return a preview provider to show the destination above the menu. Without one, the book recommends considering a delay of about 0.33 s, so the menu dismisses before you push or present."
aliases: [UIContextMenuConfiguration, UIContextMenuInteractionDelegate, contextMenuConfigurationForItemsAt, UITargetedPreview, previewProvider, peek and pop, navigation preview, delay presentation from a menu]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-context-menus pp.836-840, ux-context-menus pp.841-843, ux-context-menus pp.850-851]
currency: unchecked
status: draft
last_reviewed: 2026-12-01
---

# Context menu previews

A context menu can show the destination its item leads to above the menu, which Apple calls a previewing destination; the book likens it to peek and pop [@ux-context-menus pp.836-838]. UIKit exposes it through `UIContextMenuConfiguration`, SwiftUI through a `preview` closure on `.contextMenu` [@ux-context-menus pp.838-839]. When and why to use menus at all is on [Context menus](context-menus.md).

## When to use

- If the item leads to a navigation destination anyway (a photo, a place) → return a preview of that destination, so the menu offers options and navigation together. [@ux-context-menus pp.836-839]
- If you build the menu on a table or collection view → implement its context menu delegate method; you skip `UIContextMenuInteractionDelegate`. [@ux-context-menus p.837]
- If the menu comes from a custom view → build the configuration yourself through `UIContextMenuInteractionDelegate`, which also lets you animate the presenting control. [@ux-context-menus p.837]
- If several collection view items are selected → implement the `ForItemsAt` variant (iOS 16, collection view only); it keeps the system animation and previews. [@ux-context-menus p.839]
- If an action pushes or presents a view and you give no preview provider → consider a delay of about a third of a second, so the menu dismisses before the presentation starts. The author prefers it, and says to try it with and without the delay and decide. [@ux-context-menus pp.841-842]
- If the lifted view has rounded corners and the preview shows a square → return a `UITargetedPreview` with clipped `UIPreviewParameters`. [@ux-context-menus p.850]

For menu content (groups, titles, submenus) see [Context menus](context-menus.md); the building blocks are on [UIMenu and UIAction](uimenu.md).

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIContextMenuConfiguration` | class | Describes the menu in UIKit, with an optional preview provider | [@ux-context-menus p.837] |
| `UIContextMenuInteractionDelegate` | protocol | Builds the configuration from a custom location | [@ux-context-menus p.837] |
| `collectionView(_:contextMenuConfigurationForItemAt:point:)` | delegate method | Returns the configuration for one item | [@ux-context-menus p.838] |
| `collectionView(_:contextMenuConfigurationForItemsAt:point:)` | delegate method | Same for several selected items, collection view only, iOS 16 | [@ux-context-menus p.839] |
| `previewProvider` | closure argument | Returns the view controller that previews the destination | [@ux-context-menus p.838] |
| `actionProvider` | closure argument | Receives `suggestedActions` and returns the `UIMenu` | [@ux-context-menus p.838] |
| `.contextMenu { } preview: { }` | SwiftUI modifier variant | The `preview` closure returns the destination view | [@ux-context-menus pp.838-839] |
| `UITargetedPreview` | class | A preview built for a view; returned by a delegate method | [@ux-context-menus p.850] |
| `UIPreviewParameters` | class | Used with `UITargetedPreview` to fix corners and other paper cuts | [@ux-context-menus p.850] |

## Example

### SwiftUI

The `preview` closure sits after the menu content and returns the destination view [@ux-context-menus pp.838-839] ([full listing](../raw/chapters/ux-context-menus.md#p838)):

```swift
List(Place.places()) { place in
    NavigationLink(destination: PlaceView(place: place)) {
        Text(place.name)
        .contextMenu {
            Button {

            } label: {
                Label("Edit", systemImage: "pencil")
            }
        } preview: {
            PlaceView(place: place)
        }
    }
}
```

To delay a presentation, the book wraps it in `DispatchQueue.main.asyncAfter` with 0.33 seconds [@ux-context-menus pp.842-843] ([full listing](../raw/chapters/ux-context-menus.md#p842)):

```swift
// Adapted from [@ux-context-menus p.843]
.contextMenu {
    Button {
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.33) {
            self.selectedFood = food
        }
    } label: {
        Text("Open Delay")
    }
    // …
}
```

### UIKit

The collection view delegate returns a configuration whose `previewProvider` produces the destination view controller [@ux-context-menus p.838] ([full listing](../raw/chapters/ux-context-menus.md#p838)):

```swift
// Adapted from [@ux-context-menus p.838]
func collectionView(_ collectionView: UICollectionView, contextMenuConfigurationForItemAt indexPath: IndexPath, point: CGPoint) -> UIContextMenuConfiguration? {
    if let place = datasource.itemIdentifier(for: indexPath) {
        return UIContextMenuConfiguration(identifier: nil, previewProvider: {
           return PlaceViewController(place)
        }, actionProvider: { suggestedActions in
            let mockAction = UIAction(title: "Edit", image: UIImage(systemName: "pencil")) { _ in
            }
            return UIMenu(title: "", children: [mockAction])
        })
    } else {
        return nil
    }
```

The same delay in UIKit, next to an action without it [@ux-context-menus pp.842-843]:

```swift
let open = UIAction(title: "Open Delay", image: UIImage(systemName: "arrow.up.forward")) { _ in
    DispatchQueue.main.asyncAfter(deadline: .now() + 0.33) { [weak self] in
        self?.present(FoodViewController(food), animated: true)
    }
}
let openNoDelay = UIAction(title: "Open No Delay", image: UIImage(systemName: "arrow.up.forward")) { _ in
    self.present(FoodViewController(food), animated: true)
}
return UIMenu(title: "", children: [open, openNoDelay])
```

Clip the lifted preview by returning a `UITargetedPreview` built with `UIPreviewParameters`. The book's version as printed, not compiled here [@ux-context-menus pp.850-851]:

```swift
let params = UIPreviewParameters()
let presentingRect = cell.contentView.bounds.insetBy(dx: -8, dy: -8)
let clippedPath = UIBezierPath(roundedRect: presentingRect,
                               cornerRadius: 10.0)

params = clippedPath

return UITargetedPreview(view: cell.contentView,
                         parameters: params)
```

## Gotchas

- The clipping sample does not compile as printed: it assigns `clippedPath` to the `params` constant itself, not to a property of it, and `params` is a `let`. The book prints no property name. [@ux-context-menus p.850]
- The UIKit configuration listing ends without the closing brace of the function; the Example keeps it as printed and does not add one. [@ux-context-menus p.838]
- Previews belong to context menus. Pull-down buttons have none. [@ux-context-menus p.836]
- Without a preview provider, a pushed or presented view appears while the menu is still dismissing, a mix the author finds odd. The delay is his preference, not a requirement: his demo offers both an "Open Delay" and an "Open No Delay" action. [@ux-context-menus pp.841-842]
- **Not in the book:** a way to detect that the menu has finished dismissing; the samples wait a fixed 0.33 seconds. [@ux-context-menus pp.842-843]
- **Not in the book:** the first UIKit listing on p.837 is only a file-path comment; the sample project holds its code. [@ux-context-menus p.837]
- **Not in the book:** which delegate method returns the `UITargetedPreview` for a plain view or a table view, or the SwiftUI way to clip. The book says to look for any delegate method that returns one. [@ux-context-menus p.850]

## Related

- [Context menus](context-menus.md): when to offer a menu, what goes in it, and how to group it
- [UIMenu and UIAction](uimenu.md): the menu objects that the action provider returns
- [QLPreviewController and quickLookPreview](qlpreviewcontroller.md): a different preview, of files
- [UIPointerInteraction](uipointerinteraction.md): pointer effects and shapes for custom views
