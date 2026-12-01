---
type: api
title: Scenes in SwiftUI
summary: "An App is made of scenes. A WindowGroup can open many windows, a Window only one, and openWindow opens the group whose value type matches."
aliases: [WindowGroup, Window, openWindow, DocumentGroup, SwiftUI scene, App struct]
domains: [technologies]
frameworks: [swiftui]
platforms: [ipad]
sources: [tech-scenes pp.1214-1216, tech-scenes pp.1219-1220]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Scenes in SwiftUI

A SwiftUI app (on the SwiftUI lifecycle) has three parts: the `App` as entry point, a `Scene` for each kind of window, and the `View`s inside a scene. A new Xcode SwiftUI app already supports multiple windows [@tech-scenes pp.1214-1215]. The rules for windows are on [Multiple windows](multiple-windows.md).

## When to use

- If the app supports several windows of the same kind → start with a `WindowGroup`; it fits most apps. [@tech-scenes p.1216]
- If the app has one window that should exist once, such as a game → use `Window`. [@tech-scenes p.1216]
- If the app is document-based → use `DocumentGroup`. [@tech-scenes p.1215]
- If the user should open a detail in its own window → call `openWindow` with the model's identifier and give a `WindowGroup` the same value type. [@tech-scenes pp.1219-1220]
- If the app is UIKit → use [Scenes in UIKit](multiple-windows-uikit.md); SwiftUI needs much less setup for the same result. [@tech-scenes p.1214]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `App` | protocol | The entry point; its `body` returns scenes | [@tech-scenes p.1215] |
| `Scene` | protocol | Represents a window of the app | [@tech-scenes p.1214] |
| `WindowGroup` | scene | Supports multiple windows; `WindowGroup(_:for:)` opens one window per unique value | [@tech-scenes p.1215; @tech-scenes pp.1219-1220] |
| `Window(_:id:)` | scene | A one-off window | [@tech-scenes pp.1215-1216] |
| `DocumentGroup` | scene | Scene for document-based apps | [@tech-scenes p.1215] |
| `Settings` | scene | Scene for settings | [@tech-scenes p.1215] |
| `MenuBarExtra` | scene | Shows views in the macOS menu bar | [@tech-scenes p.1215] |
| `\.openWindow` | environment value | Opens a window group or a single window by value | [@tech-scenes p.1219] |
| `\.supportsMultipleWindows` | environment value | Whether multiple windows are supported; sample on [Multiple windows](multiple-windows.md) | [@tech-scenes p.1216] |
| `\.newDocument`, `\.openDocument` | environment values | Open documents; macOS only | [@tech-scenes p.1220] |

## Example

Scene types compose: a window group for the multi-window case, and a single window for something like global app state [@tech-scenes p.1215]; [full listing](../raw/chapters/tech-scenes.md#p1215).

```swift
struct SwiftUIApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
        Window("Editing", id: "editingWindow") {
            EditingView()
        }
    }
}
```

A button opens a window for a recipe, passing the model's identifier [@tech-scenes p.1219]; [full listing](../raw/chapters/tech-scenes.md#p1219).

```swift
struct OpenRecipeWindowButton: View {
    let recipe: Recipe
    @Environment(\.openWindow) private var openWindow

    var body: some View {
        Button("Open \(recipe.name) in New Window") {
            openWindow(value: recipe.identifier)
        }
    }
}
```

The `WindowGroup` that receives the value uses an initializer with the same identifier type. Each unique value gets its own window [@tech-scenes pp.1219-1220].

```swift
WindowGroup("Recipe Detail", for: Recipe.ID.self) { $recipeID in
    RecipeView(id: $recipeID)
}
```

## Gotchas

- The value type of `openWindow(value:)` must match the type in the `WindowGroup` initializer, or nothing is hooked up. [@tech-scenes p.1220]
- Pass the identifier, not the model. Apple discourages sending the model; the book guesses performance as the reason. The window's consumer fetches the model. [@tech-scenes p.1219]
- Make the model `Hashable` and `Codable` for state restoration; `Hashable` is also how the framework tells a new value from an existing window. [@tech-scenes pp.1219-1220]
- The identifier you open must be declared in the `App`. [@tech-scenes p.1219]
- `newDocument` and `openDocument` work only on macOS. The sample declares both properties under the name `newDocument`; the second is probably a typo for `openDocument`. [@tech-scenes p.1220]
- The book prints `.\supportsMultipleWindows` for the key path; it means `\.supportsMultipleWindows`. The author could not confirm the value on visionOS. [@tech-scenes p.1216]
- **Not in the book:** a sample of `openWindow(id:)` for a `Window`; p.1219 says `openWindow` can open a single window, and the only call printed passes a value. [@tech-scenes p.1219]
- **Not in the book:** how the opened window's state is restored, beyond the `Hashable` and `Codable` requirement. [@tech-scenes pp.1219-1220]

## Since the book

- **Apple docs:** Apple documents `Window` for macOS and, since visionOS 26, visionOS only; it is not available on iOS or iPadOS. On iPad, use a `WindowGroup` with an `id` and open it with `openWindow(id:)`. ([Apple: Window](https://developer.apple.com/documentation/swiftui/window), checked 2026-12-01)
- **Book gap:** `openWindow(id:)` opens the scene declared with the same `id`, and brings an open `Window` to the front. For a value-based `WindowGroup`, SwiftUI brings an existing window for the same value to the front, persists the binding's value for state restoration, and passes `nil` (or a default value you give the initializer) when it has no value. ([Apple: WindowGroup](https://developer.apple.com/documentation/swiftui/windowgroup), [Apple: openWindow](https://developer.apple.com/documentation/swiftui/environmentvalues/openwindow), checked 2026-12-01)

## Related

- [Multiple windows](multiple-windows.md): the rules, the window roles and the `supportsMultipleWindows` check
- [Scenes in UIKit](multiple-windows-uikit.md): the UIKit side of the same feature
- [State restoration](state-restoration.md): restoring state per scene; the SwiftUI route is on [State restoration in SwiftUI](state-restoration-swiftui.md)
- [Where launches and hand-ins arrive](scene-entry-points.md): how a scene starts, and every other way into the app
- [Polish an app for iPad](polish-for-ipad.md): the whole iPad pass, of which windows are one step
