---
type: topic
title: Image decoding and downsampling
summary: "A decoded image costs memory by pixel dimensions, not by file or view size. Downsample to the displayed size and cache the result."
aliases: [preparingThumbnail, CGImageSourceCreateThumbnailAtIndex, image decoding, downsample, thumbnail, decoded image memory]
domains: [ux]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [ux-scrolling pp.671-675, journal-vmmap pp.1442-1444, tech-extensions pp.1322-1323]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Image decoding and downsampling

Images in scrolling data can cause hitches fast, and the problem starts with an innocent line: put an image into an image view [@ux-scrolling p.671]. To display an image, iOS decodes it into a buffer whose size follows the image's pixel dimensions, whatever the file size or the size of the view [@ux-scrolling pp.672-673]. Downsampling makes that buffer match the view. The same fix keeps share extensions under their tight memory limit [@tech-extensions pp.1322-1323].

## Rules

- Estimate an image's decoded memory from its pixel dimensions at four bytes per pixel, not from its file size or its view's size. [@ux-scrolling p.672]
- Downsample: create a smaller image buffer that matches the size of the image view showing it. [@ux-scrolling p.673]
- For a plain thumbnail, call `preparingThumbnail(of:)` on the `UIImage`, with the view's size. [@ux-scrolling p.673]
- If you need more control over the options → use the `CGImageSource` thumbnail functions, ending in `CGImageSourceCreateThumbnailAtIndex`. [@ux-scrolling pp.673-674]
- Cache the images, the way you cache calculated cell heights. [@ux-scrolling p.674]
- Take extra care with images from the app bundle or the network. Images in asset catalogs are generally optimized for you. [@ux-scrolling p.674]
- Share extensions need the same fix for large assets; see [Share and action extensions](share-and-action-extensions.md). [@tech-extensions p.1323]
- Confirm a saving by measuring memory before and after, for example with `vmmap` on two memory graphs. [@journal-vmmap p.1444]

## How it works

An image goes through three phases [@ux-scrolling p.672]:

| Phase | What iOS does | Memory in the book's example |
|---|---|---|
| Load | Loads the compressed image into memory | The 266 KB file |
| Decode | Converts it into an uncompressed form the GPU can read | About 14 MB |
| Render | Draws the decoded data, even into a 200 × 200 point view | not shown |

Decoding is where it goes wrong: the in-memory image is tied to the image's dimensions, not to its size on disk. Since decoding is expensive, iOS also keeps the buffer instead of decoding again, so memory grows fast [@ux-scrolling pp.672-673].

The book's example, followed through two chapters:

| Step | Value | Page |
|---|---|---|
| Image view | 200 × 200 points | [@ux-scrolling p.672] |
| Image | 1718 × 2048 pixels, a file of about 266 KB | [@ux-scrolling p.672] |
| Decoded size | 1718 × 2048 × 4 / 1024 / 1024 ≈ 13.42 MB, per image; hundreds in a list add up | [@ux-scrolling p.672] |
| `vmmap`, before | Image IO holds 13.4M of dirty memory; physical footprint 69.5M | [@journal-vmmap pp.1443-1444] |
| `vmmap`, after downsampling | Physical footprint 56.3M | [@journal-vmmap p.1444] |

Share extensions: their memory limit is not documented. The author has seen 10 to 15 MB quoted, and crashes anywhere around that range. A 20 MB photo crashed an extension once the author commented out its optimization code [@tech-extensions pp.1322-1323].

## Implementation

The cited pages show no SwiftUI code for downsampling.

### UIKit

The line that causes the problem: the full-size image goes straight into the view [@ux-scrolling p.671]:

```swift
let image = UIImage(named: "MyImage")
imageView.image = image
```

A thumbnail at the view's size, as printed [@ux-scrolling p.673]:

```swift
let image = UIImage(named: "MyImage")?.preparingThumbnail(of: CGSize(width: 200, height: 200)
```

The granular version with `CGImageSource`, as printed apart from the layout [@ux-scrolling pp.673-674] ([full listing](../raw/chapters/ux-scrolling.md#p673)):

```swift
// Adapted from [@ux-scrolling pp.673-674]
func downsampleImage(at URL:NSURL, maxSize:Float) -> UIImage {
    let sourceOptions = [kCGImageSourceShouldCache:false] as CFDictionary
    let source = CGImageSourceCreateWithURL(URL as CFURL, sourceOptions)!
    let downsampleOptions = [kCGImageSourceCreateThumbnailFromImageAlways:true,
                             kCGImageSourceThumbnailMaxPixelSize:maxSize
                             kCGImageSourceShouldCacheImmediately:true,
                             kCGImageSourceCreateThumbnailWithTransform:true,
                             ] as CFDictionary
    let downsampledImage = CGImageSourceCreateThumbnailAtIndex(source, 0, downsampleOptions)!
    return UIImage(cgImage: downsampledImage)
}
```

## Pitfalls

- As printed, the `preparingThumbnail(of:)` line lacks a closing parenthesis, and the options dictionary lacks a comma after `maxSize`. Neither has been compiled. [@ux-scrolling pp.673-674]
- The prose calls the granular functions "Core Image APIs"; the sample calls `CGImageSource…` functions. [@ux-scrolling p.673]
- The prose gives the decoded size as about 14 MB, the calculation as 13.42 MB. [@ux-scrolling p.672]
- A small image view does not mean a small image in memory: the 200-point view still holds a buffer sized for 1718 × 2048 pixels. [@ux-scrolling pp.672-673]
- **Not in the book:** whether the size passed to `preparingThumbnail(of:)` is in points or pixels, and how screen scale enters it. The sample passes the view's 200 × 200. [@ux-scrolling p.673]
- **Not in the book:** which thread to downsample on, and how to build the image cache. [@ux-scrolling pp.673-674]
- **Not in the book:** the extension's optimization code. p.1323 says to downsample and prints none. [@tech-extensions p.1323]

## How to test

- Make a memory graph of the app, run `vmmap --summary` on it and look at the `Image IO` row and the physical footprint. Downsample, make a second graph and compare. Commands and output are on [vmmap](vmmap.md). [@journal-vmmap pp.1443-1444]
- For a share extension that accepts images, share the largest photo in the camera roll to it. Too large an allocation crashes the extension immediately. [@tech-extensions pp.1322-1323]

## Since the book

- **Book gap:** To keep decoding off the main thread, `prepareThumbnail(of:completionHandler:)` (or `byPreparingThumbnail(ofSize:)` with `await`) makes the thumbnail on a background thread and calls back on that thread, so update the image view on the main thread. `preparingForDisplay()` decodes an image synchronously ahead of display; for many images, as in a collection view, Apple suggests a serial queue rather than a concurrent one. ([Apple: prepareThumbnail(of:completionHandler:)](https://developer.apple.com/documentation/uikit/uiimage/preparethumbnail(of:completionhandler:)), [Apple: preparingForDisplay()](https://developer.apple.com/documentation/uikit/uiimage/preparingfordisplay()), checked 2026-12-01)
- **Book gap:** Apple's page for `preparingThumbnail(of:)` does not say whether the size is in points or pixels. `kCGImageSourceThumbnailMaxPixelSize` is in pixels, and so is `preferredThumbnailSize` of `UIImageReader.Configuration` (iOS 17), a reader that loads an image at a thumbnail size. ([Apple: preparingThumbnail(of:)](https://developer.apple.com/documentation/uikit/uiimage/preparingthumbnail(of:)), [Apple: kCGImageSourceThumbnailMaxPixelSize](https://developer.apple.com/documentation/imageio/kcgimagesourcethumbnailmaxpixelsize), [Apple: preferredThumbnailSize](https://developer.apple.com/documentation/uikit/uiimagereader-swift.struct/configuration-swift.struct/preferredthumbnailsize), checked 2026-12-01)
- **Book gap:** Apple's memory guide says large images, especially at high color depths, use a lot of memory. It asks you to size the assets bundled with the app for the size at which they are displayed, and to scale images from the network or the photo library with Image I/O. ([Apple: Making changes to reduce memory use](https://developer.apple.com/documentation/xcode/making-changes-to-reduce-memory-use), checked 2026-12-01)

## Related

- [vmmap](vmmap.md): finding the undownsampled image in a memory graph, step by step
- [Scrolling performance](scrolling-performance.md): the frame deadline that decoding work can miss
- [Share and action extensions](share-and-action-extensions.md): the extension process and its tight memory limit
- [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md): loading images before their cells appear
- Checklists that use this page: [Launch and scrolling performance checklist](performance-checklist.md)
