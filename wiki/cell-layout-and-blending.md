---
type: topic
title: Cell layout cost and blended layers
summary: "Start with Auto Layout and move to manual frames with cached heights only when profiling says so. Give views opaque backgrounds to avoid blending."
aliases: [Auto Layout versus manual layout, boundingRect, heightForRowAt, cached row heights, autoresizingMask, viewWillLayoutSubviews, Color Blended Layers, opaque views, blended layers]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-scrolling pp.666-670]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Cell layout cost and blended layers

In UIKit lists where performance becomes an issue, two choices weigh on scrolling: how cells are laid out (Auto Layout or manual frames) and whether their views are transparent [@ux-scrolling p.666; @ux-scrolling pp.668-669]. The layout advice applies to UIKit only [@ux-scrolling p.666]. The frame deadline that both choices serve is on [Scrolling performance](scrolling-performance.md).

## Rules

- Start with Auto Layout. Consider manual layout only if Instruments proves that the Auto Layout solver takes a noticeable amount of time. [@ux-scrolling p.666]
- Don't *start* with manual frames and cached heights, but don't shy away from them when Auto Layout does not give you the performance you need. [@ux-scrolling p.668]
- With manual layout, override `viewWillLayoutSubviews` or a similar method to calculate positions and sizes when the available size changes. [@ux-scrolling p.666]
- If a view only has to fill its container → set its frame to the container's bounds and let `autoresizingMask` (`.flexibleWidth`, `.flexibleHeight`) handle resizing. [@ux-scrolling pp.666-667]
- If Auto Layout falls short and the available width is known (any table view, some collection view layouts) → you can calculate each cell's height yourself and cache it. For text, `boundingRect(with:options:attributes:context:)` gives the height from the string, its font and the width. [@ux-scrolling p.667]
- Return the cached heights from the table view delegate's `heightForRowAt`, or from a collection view layout (a flow layout or `UICollectionViewCompositionalLayout`). [@ux-scrolling p.668]
- Make views opaque whenever you can. [@ux-scrolling p.668]
- Don't give cells a `.clear` background to match the list. Set the background color the containing control actually has. [@ux-scrolling pp.668-669]

## How it works

| Option | Use when | Cost | Page |
|---|---|---|---|
| Auto Layout | The default for every list | Generally slower than manual layout, though much faster since iOS 12: O(n) instead of O(n²) for several common layouts | [@ux-scrolling p.666] |
| Manual frames | Instruments shows the solver taking noticeable time | You lose Auto Layout's flexibility across sizes and recalculate frames yourself | [@ux-scrolling p.666] |
| Calculated, cached heights | Cells vary in height but the width is fixed | Measuring and caching code of your own | [@ux-scrolling pp.667-668] |

Calculating a cell's height is often a source of choppy scrolling, which is why a cached height helps [@ux-scrolling pp.667-668]. The author used cached heights in a previous app whose cells changed height with user input while the width stayed constant [@ux-scrolling p.667].

Blending: when a view is transparent, iOS has to work out what shows through it every time it renders a frame. When it knows the view is a solid color, it skips blending the layers behind [@ux-scrolling p.669]. The book holds that an opaque view is always more efficient than a transparent one, in the author's experience [@ux-scrolling p.668].

## Implementation

The cited pages show no SwiftUI code; the layout advice is for UIKit only.

### UIKit

A manual frame that fills the view and resizes with it [@ux-scrolling pp.666-667]:

```swift
// Adapted from [@ux-scrolling pp.666-667]
let fillView = UIView(frame: .zero)
view.addSubview(fillView)
fillView.frame = view.bounds
// Expand its width and height
fillView.autoresizingMask = [.flexibleWidth, .flexibleHeight]
```

The height of a label's text at a known width [@ux-scrolling p.667]:

```swift
let lbl = UILabel(frame: .zero)
lbl.text = "I need the height of this text. No matter if Dynamic Type is small, large or anything else."

let textAtts: [NSAttributedString.Key : Any] = [.font: lbl.font]
let size = lbl.text!.boundingRect(with: CGSize(width: collectionView.bounds.size.width, height: CGFloat.greatestFiniteMagnitude), options: .usesLineFragmentOrigin, attributes: textAtts, context: nil)

// size.height gives you the label's resulting height.
```

Return a cached height, or calculate and store it, as printed [@ux-scrolling p.668]:

```swift
// For a tableview
class TableViewDelegate: NSObject, UITableViewDelegate {
    func tableView(_ tableView: UITableView, heightForRowAt indexPath: IndexPath) -> CGFloat {
        guard let cachedHeight = cachedHeight[indexPath.row] {
            return cachedHeight
        } else {
            let height = self.calculatedHeightsFor(indexPath.row)
            cachedHeight[indexPath.row] = height
            return height
        }
    }
}
```

## Pitfalls

- The cache sample writes `guard let … { … } else { … }`, a body before `else`, and binds the name `cachedHeight`, which is also the dictionary's name. As printed it probably does not compile; not compiled. Its logic: return the cached height, otherwise calculate it, store it and return it. [@ux-scrolling p.668]
- The manual-frame sample declares `lable` with `UILabel(frame. zero)`, then sets `label.frame`. It is not shown above for that reason. [@ux-scrolling p.666]
- `boundingRect` gets you very close to the resulting size, not an exact one. [@ux-scrolling p.667]
- **Not in the book:** the storage behind `cachedHeight` and the body of `calculatedHeightsFor(_:)`. [@ux-scrolling p.668]
- **Not in the book:** when to throw cached heights away (a new text size, a new width). The sample string mentions Dynamic Type sizes, but the cited pages say nothing about recalculating. [@ux-scrolling pp.667-668]
- **Not in the book:** code for returning cached sizes from a flow layout or a compositional layout; p.668 says the same idea applies. [@ux-scrolling p.668]
- **Not in the book:** which Instruments template shows the Auto Layout solver's time. [@ux-scrolling p.666]

## How to test

- In the Simulator, turn on Debug → Color Blended Layers. Blended views get a red box and the others green; aim for as much green as you can. The book's screenshots of Apple's Health app show red over text labels and cards. [@ux-scrolling pp.669-670]

## Since the book

- **iOS 26:** `viewWillLayoutSubviews()` and `layoutSubviews()` track the `Observable` properties they read and rerun when those change (on iOS 18, opt in with the `UIObservationTrackingEnabled` Info.plist key); since iOS 18 they also track the traits they read. In iOS 27, compositional layout section providers take part too, so the layout invalidates when an observable object changes. ([Apple: Updating views automatically with observation tracking in UIKit](https://developer.apple.com/documentation/uikit/updating-views-automatically-with-observation-tracking-in-uikit), [Apple: Automatic trait tracking](https://developer.apple.com/documentation/uikit/automatic-trait-tracking), [Apple: UIKit updates](https://developer.apple.com/documentation/updates/uikit), checked 2026-12-01)
- **iOS 26:** Apple's rendering guidance prefers simple backgrounds, such as solid colors, to complex effects like `UIVisualEffectView`, and warns that screen updates around Liquid Glass cost extra work. In Xcode, Debug > View Debugging > Rendering > Flash Updated Regions shows which regions redraw. ([Apple: Improving your app's rendering efficiency](https://developer.apple.com/documentation/xcode/improving-your-app-s-rendering-efficiency), checked 2026-12-01)
- **Book gap:** `boundingRect(with:options:attributes:context:)` returns fractional sizes; round them up with `ceil` before you size views, and pass `usesLineFragmentOrigin` for multi-line text. ([Apple: boundingRect(with:options:attributes:context:)](https://developer.apple.com/documentation/foundation/nsstring/boundingrect(with:options:attributes:context:)), checked 2026-12-01)

## Related

- [Scrolling performance](scrolling-performance.md): the frame deadline, the main thread and the Animation Hitches template
- [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md): the preparation phase in which a cell sizes itself, and prefetching
- Checklists that use this page: [Launch and scrolling performance checklist](performance-checklist.md)
