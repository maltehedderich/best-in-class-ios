---
type: topic
title: The share sheet
summary: "Export through the system share sheet (ShareLink or UIActivityViewController) behind the standard share glyph. The author sees no reason to rebuild it."
aliases: [UIActivityViewController, ShareLink, SharePreview, excludedActivityTypes, UIPasteBoard, "square.and.arrow.up", activity view controller, share button, custom share sheet]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-data-io pp.982-986, tech-airdrop pp.1042-1045, tech-airdrop p.1049, design-modality pp.496-497]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# The share sheet

The system share sheet is the control people use every day to send content to other apps and services; extensions made it a widely used control [@design-modality p.496]. The book calls it ubiquitous, understood and trusted, and one of the best ways to export data [@ux-data-io p.983]. It is modal because sharing is one quick task: share the content and you are done [@design-modality p.497].

## Rules

- Export and share through the system share sheet. The author has never found a good reason to recreate or redesign it; a custom sheet adds friction. [@ux-data-io pp.982-983]
- The one exception the book allows: a specialized export to something like a social network, through deep links. [@ux-data-io p.982]
- Open it from the standard share glyph, the box with an up arrow: SF Symbols name `square.and.arrow.up`, or one of its variants. [@ux-data-io pp.983-984]
- In SwiftUI → use `ShareLink`; it brings up the share sheet without wrapped UIKit code. [@ux-data-io p.985]
- In UIKit → present a `UIActivityViewController` with the items you share. [@ux-data-io pp.984-985; @tech-airdrop pp.1043-1044]
- If you want the controller's full power in SwiftUI (excluded activities, a completion handler) → you can wrap `UIActivityViewController` in a representable, as the book's sample does. [@ux-data-io pp.984-985]
- If you share text, images or URLs → AirDrop is offered with no extra work; when it needs more is on [AirDrop](airdrop.md). [@tech-airdrop pp.1043-1045]
- If an activity should not be offered → list it in `excludedActivityTypes`. The book excludes Facebook and Twitter, and sees no reason to exclude AirDrop. [@tech-airdrop pp.1044-1045]
- If you share a custom model with `ShareLink` → make it `Transferable`. The book also passes a `SharePreview` built from the item's name. [@tech-airdrop p.1049]
- For copy and paste, use `UIPasteBoard`, `UIPasteButton` or items in the system's editing menu. The book calls the editing menu a wonderful way to avoid the constant alert iOS shows when an app queries the pasteboard at launch or similar lifecycle points. [@ux-data-io p.983]

## How it works

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Show the sheet | `UIActivityViewController(activityItems:applicationActivities:)`, then `present` | `ShareLink`, with `item`, `subject` and `message` | [@ux-data-io pp.984-986; @tech-airdrop p.1044] |
| Leave activities out | `excludedActivityTypes` | not shown; the book's wrapper passes it on | [@tech-airdrop p.1044; @ux-data-io p.985] |
| Learn what happened | `completionWithItemsHandler` | not shown; the book's wrapper passes it on | [@ux-data-io pp.984-985] |
| Share a custom model | not shown here; see [UIActivityItemSource](uiactivityitemsource.md) | a `Transferable` item with a `SharePreview` | [@tech-airdrop p.1049] |

When someone pushes for a custom share sheet, the book's arguments against it [@ux-data-io pp.982-983]:

- People expect the system sheet when they tap the standard share icon.
- It is wasted effort: the system already shares richly.
- It adds friction: people must learn your sheet instead of the one they know.
- A custom sheet pushed for custom capabilities probably means the task is misunderstood at a technical level; the system sheet has API routes for almost any sharing need.

## Implementation

### SwiftUI

`ShareLink` shares a URL with a title, subject and message [@ux-data-io pp.985-986] ([full listing](../raw/chapters/ux-data-io.md#p985)):

```swift
// Adapted from [@ux-data-io pp.985-986]
let url = URL(string: "https://www.bestinclassiosapp.com")!
// …
ShareLink("Share Book Series" as String,
          item: url,
          subject: Text("View Details"),
          message: Text("A five book series over iOS."))
```

For a `Transferable` model, the AirDrop chapter adds a preview [@tech-airdrop p.1049]: `ShareLink(item: chapter, preview: SharePreview(chapter.rawValue))`.

The book's representable creates the controller from its stored properties [@ux-data-io pp.984-985] ([full listing](../raw/chapters/ux-data-io.md#p984)):

```swift
// Adapted from [@ux-data-io pp.984-985]
struct ShareSheetView: UIViewControllerRepresentable {
    // …
    func makeUIViewController(context: Context) -> UIActivityViewController {
        let controller = UIActivityViewController(activityItems: activityItems, applicationActivities: applicationActivities)
        controller.excludedActivityTypes = excludedActivityTypes
        controller.completionWithItemsHandler = onShare
        return controller
    }
    // …
}
```

### UIKit

Share a label's text; to drop AirDrop as well, add `UIActivity.ActivityType.airDrop` to the array [@tech-airdrop pp.1043-1045] ([full listing](../raw/chapters/tech-airdrop.md#p1043)):

```swift
// Adapted from [@tech-airdrop pp.1043-1044]
private func shareTextViaAirDrop() {
    let activityViewController = UIActivityViewController(activityItems: [textLabel.text!], applicationActivities: nil)
    activityViewController.popoverPresentationController?.sourceItem = navigationItem.rightBarButtonItem
    activityViewController.excludedActivityTypes = [UIActivity.ActivityType.postToFacebook, UIActivity.ActivityType.postToTwitter]
    self.present(activityViewController, animated: true, completion: nil)
}
```

## Pitfalls

- The prose on p.984 calls the controller `UIActivityItemViewController`; the code uses `UIActivityViewController`. [@ux-data-io pp.984-985]
- The wrapper declares `excludedActivityTypes` as a `let` with the value `nil`, and its initializer has no parameter for it, so as printed it probably never excludes anything. Not compiled. [@ux-data-io pp.984-985]
- **Not in the book:** custom activities. The wrapper accepts `applicationActivities`, but no custom `UIActivity` is shown. [@ux-data-io pp.984-985]
- **Not in the book:** the UIKit sample sets `popoverPresentationController?.sourceItem` to a bar button item, but the cited pages do not say why or when that is needed. [@tech-airdrop p.1044]

## Since the book

- **iOS 16:** Reading the pasteboard in code (such as `UIPasteboard.general.string`) asks people to approve before the app gets the contents; since iOS 14 the system already notified them when an app read another app's pasteboard content without their intent. To paste without a prompt, use the system paste button: `UIPasteControl` in UIKit (Apple documents no `UIPasteButton` class) or `PasteButton` in SwiftUI, which delivers a `Transferable` type. ([Apple: UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol), [Apple: PasteButton](https://developer.apple.com/documentation/swiftui/pastebutton), [Apple: UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard), checked 2026-12-01)
- **Book gap:** On iPad, `UIActivityViewController` must be presented in a popover (on iPhone, modally), so anchor its `popoverPresentationController`: `sourceItem` for a bar button item, or `sourceView` and `sourceRect`. ([Apple: UIActivityViewController](https://developer.apple.com/documentation/uikit/uiactivityviewcontroller), [Apple: sourceItem](https://developer.apple.com/documentation/uikit/uipopoverpresentationcontroller/sourceitem), checked 2026-12-01)
- **iOS 26:** A popover anchored with `sourceItem` animates from and replaces the bar button item until it is dismissed; in iOS 18 and earlier its arrow pointed at the item. ([Apple: sourceItem](https://developer.apple.com/documentation/uikit/uipopoverpresentationcontroller/sourceitem), checked 2026-12-01)
- **Book gap:** For a custom activity, subclass `UIActivity` (override `activityType`, `activityTitle`, `activityImage`, `canPerform(withActivityItems:)`, `prepare(withActivityItems:)`, `activityCategory`, then `perform()` or `activityViewController`) and pass instances in `applicationActivities`. The HIG says not to duplicate a system action, and to give a custom one a short verb title. ([Apple: UIActivity](https://developer.apple.com/documentation/uikit/uiactivity), [Apple: Activity views](https://developer.apple.com/design/human-interface-guidelines/activity-views), checked 2026-12-01)

## Related

- [Transferable](transferable.md): making a model shareable through `ShareLink`
- [AirDrop](airdrop.md): what AirDrop needs beyond the share sheet for a custom model
- [Share and action extensions](share-and-action-extensions.md): putting your app into other apps' share sheets
- [System modals](system-modals.md): why the share sheet is presented modally
- [Wrapping UIKit controllers and views for SwiftUI](uiviewcontrollerrepresentable.md): the representable pattern behind the wrapper
- [UIActivityItemSource](uiactivityitemsource.md): sharing a custom model from UIKit
- [Let people share and export content](share-content.md): choosing among the sharing routes
- [Data import and export](data-import-and-export.md): where to put export and how to handle long ones
