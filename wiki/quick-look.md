---
type: topic
title: Quick Look
summary: "Open files your app cannot show natively in a Quick Look preview, not an error. It also gives you an image viewer with zoom for free."
aliases: [QuickLook, file preview, Quick Look image viewer, preview unsupported files]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-quick-look pp.675-678, ux-quick-look pp.683-685]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Quick Look

Quick Look is the system framework, around since iOS 4, that presents, opens and can lightly edit files of almost any type, including types your app does not support itself [@ux-quick-look pp.675-676]. Reach for it when a person taps a file your app cannot open, or when you are about to build a photo viewer [@ux-quick-look p.676; @ux-quick-look p.683].

## Rules

- If a person taps a file your app cannot open natively (a Keynote file, a .json file, a custom format) → show it in Quick Look. Doing nothing, or showing an error alert, is the experience Quick Look exists to prevent. [@ux-quick-look pp.676-677]
- Hand Quick Look each file as a URL. In UIKit, a data source protocol supplies them. [@ux-quick-look p.678]
- Prefer `NSURL` instances as preview items. A Swift `URL` bridges to `NSURL` with `as NSURL`. [@ux-quick-look p.684]
- If the title should be readable → return your own preview item that carries a title. By default the preview uses the item's URL as its title. The class is on [QLPreviewController and quickLookPreview](qlpreviewcontroller.md). [@ux-quick-look p.684]
- Use Quick Look's image viewer instead of building your own, unless you have specific requirements. It already does pinch to zoom, double tap to change the scale and the zoom transition that people expect. [@ux-quick-look p.683]
- Keep Quick Look to lightweight viewing and editing. If you need views on top of the preview, or playback controls for video → use the framework built for it (`AVPlayer` for video). [@ux-quick-look pp.683-684]
- To open a preview from a context menu or another system interaction → give the files to a `QLPreviewSceneActivationConfiguration`; the framework does the rest and shows the preview in a prominent window. [@ux-quick-look p.685]

## How it works

The book names three uses of Quick Look and teaches only the first [@ux-quick-look pp.676-677]:

| Use | Taught | Page |
|---|---|---|
| Preview file types the app does not support | yes | [@ux-quick-look pp.676-677] |
| Make your own file format previewable | no | [@ux-quick-look p.677] |
| Draw custom thumbnails for your files | no | [@ux-quick-look p.677] |

| What | UIKit | SwiftUI | Page |
|---|---|---|---|
| Show the preview | `QLPreviewController`, presented like any view controller | `quickLookPreview` modifier on a `URL?` binding | [@ux-quick-look p.678] |
| Supply the files | a data source protocol, with URLs as items | the bound URL | [@ux-quick-look p.678] |
| Open from an interaction | `QLPreviewSceneActivationConfiguration` | not shown | [@ux-quick-look p.685] |

The image viewer shows a Done button, the file name as title, a markup button and a share button, and supports the standard photo gestures out of the box [@ux-quick-look p.677]. The data source, the delegate for the zoom transition, the SwiftUI wrapper and the interaction samples are on [QLPreviewController and quickLookPreview](qlpreviewcontroller.md).

## Implementation

### SwiftUI

In SwiftUI, Quick Look is a presentation modifier; here the button sets the URL it is bound to [@ux-quick-look p.678] ([full listing](../raw/chapters/ux-quick-look.md#p678)):

```swift
// Adapted from [@ux-quick-look p.678]
@State private var url: URL? = nil

Button("Street Corner") {
    url = createURL()
}
.buttonStyle(.borderedProminent)
.quickLookPreview($url)
```

### UIKit

Create the controller and present it; it still needs a data source to have anything to show [@ux-quick-look p.678] ([full listing](../raw/chapters/ux-quick-look.md#p678)). The book also pushes it on a navigation controller; that line is on [QLPreviewController](qlpreviewcontroller.md#gotchas).

```swift
// Adapted from [@ux-quick-look p.678]
let quickLookController = QLPreviewController()
present(quickLookController, animated: true)
// …
```

## Pitfalls

- A title taken from the URL can be unreadable: the book's image viewer shows a generated file name ("FD45008D-4C26-…"). [@ux-quick-look p.677; @ux-quick-look p.684]
- **Not in the book:** how to make your own file format previewable or how to draw custom thumbnails. The chapter names both uses and then leaves them out. [@ux-quick-look pp.676-677]
- **Not in the book:** where the URL comes from. The SwiftUI sample calls `createURL()`, whose body is not printed. [@ux-quick-look p.678]

## Since the book

- **Book gap:** To make your own file type previewable, add a Quick Look preview extension: a view controller that adopts `QLPreviewingController` and prepares its view in `preparePreviewOfFile(at:completionHandler:)`, or a data-based `QLPreviewProvider` subclass that returns a `QLPreviewReply`. List the types in the extension's `QLSupportedContentTypes`. ([Apple: Quick Look](https://developer.apple.com/documentation/quicklook), [Apple: QLPreviewProvider](https://developer.apple.com/documentation/quicklookui/qlpreviewprovider), checked 2026-12-01)
- **Book gap:** For thumbnails of your own file types in Files and other apps, add a Thumbnail Extension with a `QLThumbnailProvider` subclass; its `QLSupportedContentTypes` must name the exact type identifiers, not a parent type. ([Apple: Providing Thumbnails of Your Custom File Types](https://developer.apple.com/documentation/quicklookthumbnailing/providing-thumbnails-of-your-custom-file-types), checked 2026-12-01)

## Related

- [QLPreviewController and quickLookPreview](qlpreviewcontroller.md): the data source, delegate, custom titles, the SwiftUI wrapper and previews from interactions
- [Data import and export](data-import-and-export.md): getting files into and out of the app in the first place
- [Content types and custom UTTypes](uttype.md): the type identifiers that tell the system what a file is
