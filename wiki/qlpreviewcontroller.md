---
type: api
title: QLPreviewController and quickLookPreview
summary: "UIKit: a data source returns the item count and a preview item per index. SwiftUI: bind a URL to quickLookPreview, or wrap the controller for delegate access."
aliases: [QLPreviewController, QLPreviewControllerDataSource, QLPreviewControllerDelegate, QLPreviewItem, quickLookPreview, previewItemTitle, transitionViewFor, QLPreviewSceneActivationConfiguration, initialPreviewIndex, UIWindowScene.ActivationInteraction, QLPreviewingController]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-quick-look pp.678-683, ux-quick-look pp.684-688, tech-scenes p.1210]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# QLPreviewController and quickLookPreview

`QLPreviewController` is the UIKit view controller that previews files; you present it like any other and give it data [@ux-quick-look p.678]. SwiftUI has the `quickLookPreview` presentation modifier for the same job [@ux-quick-look p.678]. Quick Look reads each file URL's `UTType` to decide how to show it [@ux-quick-look p.679]. When to use Quick Look at all is on [Quick Look](quick-look.md).

## When to use

- If the app is UIKit → adopt `QLPreviewControllerDataSource` and return one `QLPreviewItem` per index. [@ux-quick-look pp.678-679]
- If the app is SwiftUI and a bound `URL?` is enough → use `.quickLookPreview($url)`; for several files add `in:` with the array. [@ux-quick-look p.678; @ux-quick-look p.687]
- Adopt `QLPreviewControllerDelegate`, as the author highly recommends: it gives the transition from the tapped view and callbacks for dismissal, presentation and in-place edits. SwiftUI has no modifier for it, so [wrap the controller](uiviewcontrollerrepresentable.md). [@ux-quick-look pp.680-681]
- If the preview needs a readable title → return your own `QLPreviewItem` class. [@ux-quick-look p.684]
- If a context menu or a pinch should open the preview in its own window → use `QLPreviewSceneActivationConfiguration`. The system shows it in the prominent window style. [@ux-quick-look p.685; @tech-scenes p.1210]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `QLPreviewController` | class | Previews files; present it, set a data source | [@ux-quick-look p.678] |
| `quickLookPreview(_:)` | SwiftUI modifier | Previews the bound `URL?`; the URL you set is the one selected | [@ux-quick-look p.678; @ux-quick-look p.687] |
| `quickLookPreview(_:in:)` | SwiftUI modifier | Same, with the whole array of URLs to page through | [@ux-quick-look p.687] |
| `QLPreviewControllerDataSource` | protocol | `numberOfPreviewItems(in:)` and `previewController(_:previewItemAt:)` | [@ux-quick-look p.679] |
| `QLPreviewItem` | protocol | One previewable item. `NSURL` already adopts it | [@ux-quick-look pp.679-680] |
| `previewItemURL`, `previewItemTitle` | properties of `QLPreviewItem` | The file and the title shown for it; without a title the URL is used | [@ux-quick-look p.684] |
| `QLPreviewControllerDelegate` | protocol | Callbacks for the transition, dismissal, presentation and in-place edits | [@ux-quick-look p.680] |
| `previewController(_:transitionViewFor:)` | delegate method | Returns the view the preview animates from, or `nil` | [@ux-quick-look p.680] |
| `QLPreviewSceneActivationConfiguration(itemsAt:options:)` | initializer | Opens the files in a Quick Look scene | [@ux-quick-look p.685] |
| `QLPreviewSceneActivationConfiguration.Options` | class | Its `initialPreviewIndex` selects the first item | [@ux-quick-look p.685; @ux-quick-look p.687] |
| `UIWindowScene.ActivationAction` | initializer | A menu action that returns the configuration | [@ux-quick-look p.685] |
| `UIWindowScene.ActivationInteraction` | class | Lets any `UIView` open the preview; add it with `addInteraction` | [@ux-quick-look pp.686-687] |
| `QLPreviewingController` | protocol | For your own file types; named in the takeaways, not shown | [@ux-quick-look p.688] |

## Example

The UIKit data source and delegate for a collection of image files. `NSURL` stands in for `QLPreviewItem`, and the delegate names the image view the preview animates from [@ux-quick-look pp.679-680]; [full listing](../raw/chapters/ux-quick-look.md#p679).

```swift
// Adapted from [@ux-quick-look pp.679-680]
extension QuickLookPreviewFig1ViewController: QLPreviewControllerDataSource {
    func numberOfPreviewItems(in controller: QLPreviewController) -> Int {
        return datasource.snapshot().numberOfItems
    }

    func previewController(_ controller: QLPreviewController, previewItemAt index: Int) -> QLPreviewItem {
        let snap = datasource.snapshot()
        let data = snap.itemIdentifiers[index].generateURLData()
        return data.url
    }
}
```

```swift
extension QuickLookPreviewFig1ViewController: QLPreviewControllerDelegate {
    func previewController(_ controller: QLPreviewController, transitionViewFor item: QLPreviewItem) -> UIView? {
        guard let cell = collectionView.cellForItem(at: IndexPath(item: tappedIndex, section: 0)) as? CustomListCell else { return nil }
        return cell.imageView
    }
}
```

In SwiftUI, a wrapper hands the delegate callbacks to a coordinator that is both data source and delegate [@ux-quick-look pp.681-682]; [full listing](../raw/chapters/ux-quick-look.md#p681). The pattern itself is on [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md).

```swift
// Adapted from [@ux-quick-look pp.681-682]
struct WrappedPreviewView: UIViewControllerRepresentable {
    typealias UIViewControllerType = QLPreviewController
    let fileLocation: URL
    // …
    func makeUIViewController(context: Context) -> QLPreviewController {
        let controller = QLPreviewController()
        controller.dataSource = context.coordinator
        controller.delegate = context.coordinator
        return controller
    }

    func makeCoordinator() -> Coordinator {
        Coordinator(parent: self)
    }

    class Coordinator: NSObject, QLPreviewControllerDataSource, QLPreviewControllerDelegate {
        // …
    }
}
```

The coordinator's data source returns one item, the file the wrapper was given, as `parent.fileLocation as NSURL` [@ux-quick-look p.682].

Present it like any view, for example in a sheet: `WrappedPreviewView(withFile: url as URL)` [@ux-quick-look pp.682-683].

A custom title needs your own item class, which the data source returns instead of the `NSURL` [@ux-quick-look p.684]:

```swift
class PreviewingImage: NSObject, QLPreviewItem {
    var previewItemURL: URL?
    var previewItemTitle: String?
}

let preview = PreviewingImage()
preview.previewItemURL = myURL
preview.previewItemTitle = "WWDC Sign"
```

Any `UIView` can open the preview in a prominent window through an interaction [@ux-quick-look pp.686-687]; the context menu form is on [p.685](../raw/chapters/ux-quick-look.md#p685).

```swift
// Adapted from [@ux-quick-look pp.686-687]
let options = QLPreviewSceneActivationConfiguration.Options()
options.initialPreviewIndex = datasource.indexPath(for: item)?.item ?? 0

let url = item.generateURLData().url
let quickLookActivation = QLPreviewSceneActivationConfiguration(itemsAt: [url as URL], options: options)

let interaction = UIWindowScene.ActivationInteraction { interaction, point in
    return quickLookActivation
} errorHandler: { error in
}
view.addInteraction(interaction)
```

## Gotchas

- Prefer `NSURL` as the item, and cast a Swift `URL` with `as NSURL`. Write your own `QLPreviewItem` class only when you need the title. [@ux-quick-look p.684]
- The SwiftUI modifier asks for a `URL` and does the `QLPreviewItem` work itself. [@ux-quick-look p.680]
- With `quickLookPreview(_:in:)`, the URL you assign is the selected item, so it must be in the array. [@ux-quick-look p.687]
- The book contradicts itself on the starting index. p.687 says the index was set "at the start of the chapter", but the samples there (p.678) set none. `initialPreviewIndex` first appears on p.685. [@ux-quick-look p.678; @ux-quick-look pp.685-687]
- The p.678 sample pushes the controller with `navigationController?.push(quickLookController, animated: true)`. The book prints no other `push(_:animated:)`, so the method name is probably wrong. Not compiled here. [@ux-quick-look p.678]
- The coordinator comment on p.681 prints `Cooridnator`; the class is `Coordinator`. [@ux-quick-look p.681]
- **Not in the book:** `tappedIndex` in the delegate sample is not declared, and the p.678 `createURL()` body is not printed. [@ux-quick-look p.678; @ux-quick-look p.680]
- **Not in the book:** `QLPreviewingController` (for your own file types) and custom thumbnails appear only in the takeaways. No sample or prose shows them. [@ux-quick-look p.688]
- The interaction sample passes an empty `errorHandler` closure; the book does not say what to do with the error. [@ux-quick-look p.686]

## Related

- [Quick Look](quick-look.md): when to reach for Quick Look and its limits
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the representable and coordinator pattern behind the wrapper above
- [Context menu previews](context-menu-previews.md): context menus that open previews
- [Multiple windows](multiple-windows.md): the prominent window style and scenes
