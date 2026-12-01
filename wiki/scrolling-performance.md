---
type: topic
title: Scrolling performance
summary: "Each frame must be ready before the render loop's deadline, 8.33 ms at 120 Hz. When I/O is a proven bottleneck, consider a background queue. Avoid heavy computed properties."
aliases: [hitch, dropped frames, jank, render loop, frame deadline, main queue, DispatchQueue, CFRunLoop, Animation Hitches, text measurement]
domains: [ux]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-scrolling pp.653-660, ux-scrolling pp.664-666, ux-scrolling pp.670-671]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Scrolling performance

Smooth scrolling is central to the iOS experience, and a hitch is jarring enough that people with no technical knowledge notice it [@ux-scrolling p.653]. Scrolling stays smooth while the render loop delivers every frame on time; work that keeps the main thread busy makes a frame late [@ux-scrolling pp.656-658]. Choppy scrolling has many causes [@ux-scrolling p.654]. This page holds the frame deadline, the main thread and the general causes; lists, layout and images have their own pages (see Related).

## Rules

- Get every frame ready before its deadline: 1/120 of a second, about 8.33 ms, on Pro Motion displays. Most iPhones refresh 60 times per second. [@ux-scrolling pp.656-657]
- Create and update SwiftUI and UIKit interface only on the main thread. It is unsafe on a background thread, and the console warns you. [@ux-scrolling p.657]
- If network loads, file I/O or other work that needs no user input slows scrolling → consider moving it to a background queue, then update the interface back on the main queue. [@ux-scrolling pp.658-659]
- Don't offload work by default. Concurrency is easy to get wrong, so use background queues in response to a performance bottleneck, not up front. [@ux-scrolling p.659]
- When you offload, you can also give the work a quality of service that tells the system what kind of work it is (table below). [@ux-scrolling p.659]
- In SwiftUI, avoid computed model properties that do heavy work, such as downloading and decoding images, when `body` reads them. Rethink the architecture instead. [@ux-scrolling pp.664-665]
- The book avoids costly computed properties outside SwiftUI too, because they bite someone sooner or later. [@ux-scrolling p.665]
- Don't put a large amount of text into one view in a scroll view (a whole book in one text view). Split the text into parts as far as the interface allows. [@ux-scrolling p.665]

## How it works

`CFRunLoop`, in Core Foundation, monitors input sources and gets the resulting tasks processed. The book calls this the render loop, the counterpart of a game loop. User actions, external events (a notification) and system events all make the display refresh. [@ux-scrolling pp.656-657]

Each frame goes through three phases, with more in between [@ux-scrolling p.657]:

| Phase | What happens |
|---|---|
| App events | An action or an external event changes what the interface should show |
| Render server | The render server builds what the interface should look like |
| Display | The frame is ready and shown on the device |

A common cause of a hitch is a late frame: when a frame shows up after it was expected, the render server may lack one ready to commit, and the deadline is missed [@ux-scrolling p.657]. On top of the deadline, UI work must run on one thread, and some devices need it twice as fast [@ux-scrolling p.657].

The quality of service classes of Grand Central Dispatch, highest priority first [@ux-scrolling p.659]:

| Class | For |
|---|---|
| `.userInteractive` | Work that is actively updating the interface |
| `.userInitiated` | Critical work the app must finish, not directly updating the interface |
| `.default` | General work; the baseline (the book's sample uses it) |
| `.utility` | Work that may take a while, which the user does not track |
| `.background` | Clean-up and similar work |

Text measures itself hierarchically. The book contrasts a Latin greeting, fairly simple and not dense, with the same phrase in Korean, Tajik and traditional Chinese; a long text tacked into a scroll view can drop frames. An eBook reader in one text view would pay a large cost in memory and layout. [@ux-scrolling p.665]

The other causes have their own pages: prefetching, cell reuse and lazy stacks on [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md); Auto Layout, cached heights and blended layers on [Cell layout cost and blended layers](cell-layout-and-blending.md); decoded images on [Image decoding and downsampling](image-downsampling.md).

## Implementation

Move a load off the main queue and hop back for the interface. The sample is the same for both frameworks [@ux-scrolling p.658] ([full listing](../raw/chapters/ux-scrolling.md#p658)):

```swift
// Instead of...
dataloader.load { data in
    // Operate on data
}

// Consider something like this...
DispatchQueue.global(qos: .default).async {
   dataloader.load { data in
        // Operate on data and then pop back
        // To the main queue
        DispatchQueue.global.main.async {

        }
    }
}
```

The cited pages show no other UIKit code for these rules.

### SwiftUI

What to avoid: a model whose computed property downloads and decodes images [@ux-scrolling p.664]:

```swift
class BlogPost: Identifiable {
    let id: UUID
    let url: URL
    var hasImages: Bool {
        return images.isEmpty == false
    }
    var images: [Data] {
        // Download and decode images
    }
}
```

A `body` that checks `post.hasImages` runs that work on every evaluation; in a long list it can run hundreds of times [@ux-scrolling pp.664-665] ([full listing](../raw/chapters/ux-scrolling.md#p664)).

## Pitfalls

- The sample hops back with `DispatchQueue.global.main.async`, while the prose says the interface must be updated on the main queue. The printed line has not been compiled; check it against the prose before you copy it. [@ux-scrolling pp.658-659]
- "Blocking main" is one of the main reasons scrolling suffers: the main thread has so much work that it lacks the time to update the interface. [@ux-scrolling p.658]
- **Not in the book:** the refactor for the `BlogPost` model. p.665 says to rethink the architecture and shows no fixed version. [@ux-scrolling p.665]
- **Not in the book:** how to split long text: which views, and how large a part should be. [@ux-scrolling p.665]
- **Not in the book:** the cited pages offload work with Grand Central Dispatch only and say nothing about Swift concurrency. [@ux-scrolling pp.658-659]

## How to test

- Profile with the Animation Hitches template in Instruments. Its hitch track shows each hitch's duration, the code that ran before it and the kind of hitch (commit phase, GPU). Select a part of the graph and dig into the call tree. [@ux-scrolling pp.670-671]
- Watch the console: creating interface on a background thread logs a warning. [@ux-scrolling p.657]

For SwiftUI, the SwiftUI template is on [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md#how-to-test); Color Blended Layers is on [Cell layout cost and blended layers](cell-layout-and-blending.md#how-to-test).

## Since the book

- **iPhone 17:** ProMotion displays, which run at up to 120 Hz during interaction, now include iPhone 17 and later and iPhone Air as well as iPhone 13 Pro and later; among iPads, only iPad Pro models have one. Plan for the 8.3 ms frame on current iPhones, not only on Pro models. ([Apple: Optimizing iPhone and iPad apps to support ProMotion displays](https://developer.apple.com/documentation/quartzcore/optimizing-iphone-and-ipad-apps-to-support-promotion-displays), [Apple: Understanding hitches in your app](https://developer.apple.com/documentation/xcode/understanding-hitches-in-your-app), checked 2026-12-01)
- **Book gap:** Hop back to the main thread with `DispatchQueue.main`, the queue associated with the main thread; `global(qos:)` returns a global queue whose tasks run concurrently. ([Apple: main](https://developer.apple.com/documentation/dispatch/dispatchqueue/main), [Apple: global(qos:)](https://developer.apple.com/documentation/dispatch/dispatchqueue/global(qos:)), checked 2026-12-01)
- **Book gap:** Swift concurrency is the language-level alternative to dispatch queues: run asynchronous work in a `Task`, with a `TaskPriority` if needed, and update the interface on the `MainActor`, whose executor is the main dispatch queue. Apple's sample "Updating an app to use Swift concurrency" converts completion handlers and dispatch queues piece by piece. ([Apple: Task](https://developer.apple.com/documentation/swift/task), [Apple: MainActor](https://developer.apple.com/documentation/swift/mainactor), [Apple: Updating an app to use Swift concurrency](https://developer.apple.com/documentation/swift/updating-an-app-to-use-swift-concurrency), checked 2026-12-01)
- **Book gap:** For the `BlogPost` case, Apple's SwiftUI guidance is to move business logic and long-running work out of views into model types, and to perform an expensive calculation asynchronously and cache its result instead of repeating it in `body`. Apple gives no size for splitting long text. ([Apple: Understanding and improving SwiftUI performance](https://developer.apple.com/documentation/xcode/understanding-and-improving-swiftui-performance), checked 2026-12-01)

## Related

- [Prefetching, cell reuse and lazy stacks](list-prefetching-and-lazy-stacks.md): preparing cells before they appear, and lazy stacks in SwiftUI
- [Cell layout cost and blended layers](cell-layout-and-blending.md): Auto Layout versus manual frames, cached heights, opaque backgrounds
- [Image decoding and downsampling](image-downsampling.md): why images cost memory and time, and how to shrink them
- [Launch and scrolling performance checklist](performance-checklist.md): review items for launch and lists
- Playbooks that use this page: [Polish a list screen](polish-a-list-screen.md)
