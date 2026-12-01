---
type: api
title: NSUserActivity
summary: "One object behind state restoration, Handoff, Spotlight and new windows. Declare its types in Info.plist, keep the payload to identifiers, and consider a version number."
aliases: [NSUserActivity, NSUserActivityTypes, userActivity, addUserInfoEntries, becomeCurrent, user activity, activity type, userInfo payload, payload versioning]
domains: [ux, technologies]
frameworks: [swiftui, uikit]
platforms: [iphone, ipad]
sources: [ux-state-restoration pp.737-740, ux-state-restoration p.748, ux-handoff pp.916-918, ux-handoff pp.922-923, tech-spotlight pp.1329-1331, tech-scenes pp.1213-1214]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# NSUserActivity

`NSUserActivity` describes what the user is doing. The system hands it back to the app for state restoration, Handoff, Spotlight results, Siri Shortcuts, Universal Links, Quick Notes and scene targeting, so one well-formed activity serves several features [@ux-state-restoration p.737; @ux-handoff p.916]. Both UIKit and SwiftUI use it [@ux-state-restoration p.737].

## When to use

- If the app must reopen where the user left off → set an activity as the user moves, and read it back at launch. See [State restoration](state-restoration.md). [@ux-state-restoration p.737]
- If the user should continue a main flow on another device → give that flow an activity. See [Handoff](handoff.md). [@ux-handoff pp.916-917]
- If content should show up in Spotlight once the user has viewed it, or publicly on Apple's servers → use an activity; Core Spotlight alone indexes locally. See [Spotlight search](spotlight.md). [@tech-spotlight p.1331]
- If you open a new window → pass an activity that says what the window shows. See [Scenes in UIKit](multiple-windows-uikit.md). [@tech-scenes p.1213]

## Setup

- Add an `NSUserActivityTypes` array to Info.plist, with one string per activity type. Use a reverse-DNS string such as `com.yourDomain.appName.activity`, and use the same string as the activity's `activityType`. [@ux-state-restoration pp.738-739; @ux-handoff p.917]
- Windows need their activity type registered in the same array, in the sample project's Info.plist. [@tech-scenes p.1214]
- The activity type may be shared: the Handoff sample reuses the state restoration type. [@ux-handoff p.917]
- Other Info.plist keys: [Info.plist keys](info-plist-keys.md).

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `NSUserActivity(activityType:)` | initializer | Creates the activity; the string must match an `NSUserActivityTypes` entry | [@ux-state-restoration p.740; @tech-spotlight p.1329] |
| `activityType` | property | Compared with the expected type when an activity arrives, as with `CSSearchableItemActionType` | [@tech-spotlight p.1329] |
| `title` | property | Set to the chapter's raw value in the samples | [@ux-state-restoration p.740; @tech-spotlight p.1329] |
| `userInfo` | property | Dictionary payload; the Spotlight sample assigns it directly | [@tech-spotlight p.1329] |
| `addUserInfoEntries(from:)` | method | Adds entries to the payload | [@ux-state-restoration p.740; @ux-handoff p.923] |
| `windowScene?.userActivity` | property of the window scene | The scene's activity, set as the user navigates | [@ux-state-restoration p.740] |
| `userActivity` | property of `UIViewController` | Assigning an activity there makes it available in Spotlight search | [@tech-spotlight p.1330] |
| `becomeCurrent()` | method | Makes the activity current where there is no view controller, as in SwiftUI | [@tech-spotlight p.1330] |
| `isEligibleForSearch`, `isEligibleForPrediction`, `persistentIdentifier`, `keywords`, `attributeSet` | properties | Set in the book's Spotlight sample; `attributeSet` takes the same `CSSearchableItemAttributeSet` as a Core Spotlight item. The book does not explain the others | [@tech-spotlight pp.1329-1330] |
| `UISceneSessionActivationRequest(role:userActivity:options:)` | initializer | Asks UIKit for a new scene that shows what the activity describes | [@tech-scenes pp.1213-1214] |
| `UIApplication.shared.activateSceneSession(for:)` | method | Runs that request | [@tech-scenes p.1214] |

## Example

Create the activity once per scene, then update it each time the user opens an item. This helper from the sample app reuses the scene's activity when it exists [@ux-state-restoration pp.739-740]; the same listing is printed on [@ux-handoff pp.917-918]. [full listing](../raw/chapters/ux-state-restoration.md#p739)

```swift
let BookChapterActivityPListString : String = "com.bestinclasstour.openSampleActivity"

enum MainActivityKeys : String {
    case SelectedChapter = "SelectedChapter"
    case SelectedInterface = "SelectedInterface"
}

extension UIViewController {
    func setSceneUserActivityFor(bookChapter: BookChapter, interface: InterfaceFramework) {
        var sceneActivity = view.window?.windowScene?.userActivity
        if sceneActivity == nil {
            sceneActivity = NSUserActivity(activityType: BookChapterActivityPListString)
        }
        sceneActivity?.title = bookChapter.rawValue
        sceneActivity?.addUserInfoEntries(from: [MainActivityKeys.SelectedChapter.rawValue: bookChapter.rawValue])
        sceneActivity?.addUserInfoEntries(from: [MainActivityKeys.SelectedInterface.rawValue: interface.rawValue])
        view.window?.windowScene?.userActivity = sceneActivity
    }
}
```

The book calls this from the row selection handler, `setSceneUserActivityFor(bookChapter: chapter, interface: interfaceChoice)` [@ux-state-restoration p.740]. For Handoff that alone is enough to make the prompt appear on other devices [@ux-handoff p.918].

The book suggests you consider versioning the payload, so an older or newer build can handle the activity [@ux-handoff pp.922-923]:

```swift
let data: [AnyHashable:Any] = ["myID":UUID().uuidString,
                               "myActivityVersion":2]

myActivity.addUserInfoEntries(from: data)
```

## Gotchas

- Put only primitive types in `userInfo`, such as numbers, strings, Booleans, arrays, data, dictionaries, sets or a URL. A model object crashes the app; store an identifier or raw value instead. [@ux-state-restoration p.748]
- A payload that crosses devices may not exceed 3 KB before other APIs are needed. Send the identifier, not the data. [@ux-handoff p.916; @ux-handoff p.923]
- A version number in the payload protects against crashes and odd behavior when an activity reaches a build with different functionality. [@ux-handoff p.923]
- A file URL in the payload needs `startAccessingSecurityScopedResource()` to return `true` before you use it, and a matching `stopAccessingSecurityScopedResource()` afterwards. [@ux-handoff p.923]
- Spotlight: an activity usually needs the user to view something before it is indexed, and it suits navigating back to content; Core Spotlight can index at any time. [@tech-spotlight p.1331]
- Using both Spotlight APIs for the same data boosts the search weight; the system shows Core Spotlight's entry in results and uses the activity for Siri Suggestions. [@tech-spotlight p.1331]
- **Not in the book:** pp.922-923 print only the line that writes the version. The code that reads it and decides what an older or newer build does is not shown. [@ux-handoff p.923]
- **Not in the book:** p.916 says an activity above 3 KB needs "other APIs" and names none. [@ux-handoff p.916]
- **Not in the book:** the sample types `BookChapter` and `InterfaceFramework` are not printed. [@ux-state-restoration pp.739-740]
- **Not in the book:** the activity's `keywords` line (p.1330) uses a cast with no type argument as printed; the sample is not compiled here. [@tech-spotlight p.1330]
- The prose on p.748 calls the enum `Book`; the samples use `BookChapter`. [@ux-state-restoration p.748]

## Since the book

- **iOS 18.2:** Set `appEntityIdentifier` to the app entity an activity shows to make it available to Siri and Apple Intelligence. Apple's reference now describes `isEligibleForSearch` and `isEligibleForPrediction` as the route for apps not yet using App Intents, and says to set them to `false` when the app already indexes `AppEntity` types or donates App Intents. ([Apple: isEligibleForPrediction](https://developer.apple.com/documentation/foundation/nsuseractivity/iseligibleforprediction), [Apple: isEligibleForSearch](https://developer.apple.com/documentation/foundation/nsuseractivity/iseligibleforsearch), [Apple: appEntityIdentifier](https://developer.apple.com/documentation/foundation/nsuseractivity/appentityidentifier), checked 2026-12-01)
- **Book gap:** Apple keeps the Handoff payload under 3 KB and names continuation streams as the API for more data: set `supportsContinuationStreams` and open them with `getContinuationStreams(completionHandler:)`. Apple also suggests a key that versions the `userInfo` dictionary, and `requiredUserInfoKeys` for the minimal keys that make the activity restorable. ([Apple: Implementing Handoff in Your App](https://developer.apple.com/documentation/foundation/implementing-handoff-in-your-app), [Apple: supportsContinuationStreams](https://developer.apple.com/documentation/foundation/nsuseractivity/supportscontinuationstreams), [Apple: getContinuationStreams(completionHandler:)](https://developer.apple.com/documentation/foundation/nsuseractivity/getcontinuationstreams(completionhandler:)), checked 2026-12-01)
- **Book gap:** Apple documents the activity's Spotlight metadata property as `contentAttributeSet`; it lists no `attributeSet` on `NSUserActivity`. When an activity and a Core Spotlight item describe the same content, set `relatedUniqueIdentifier` in the activity's attribute set to the item's identifier to avoid duplicate results; the activity is not indexed until that item is. ([Apple: contentAttributeSet](https://developer.apple.com/documentation/foundation/nsuseractivity/contentattributeset), [Apple: relatedUniqueIdentifier](https://developer.apple.com/documentation/corespotlight/cssearchableitemattributeset/relateduniqueidentifier), checked 2026-12-01)

## Related

- [State restoration](state-restoration.md): the topic that says when and why to record an activity
- [State restoration in UIKit](state-restoration-uikit.md): opting in and reading the activity back at connect time
- [State restoration in SwiftUI](state-restoration-swiftui.md): `.userActivity`, `.onContinueUserActivity` and typed payloads
- [Handoff](handoff.md): continuing the activity on another device
- [Spotlight search](spotlight.md): the activity as a search result
- [Where launches and hand-ins arrive](scene-entry-points.md): each callback that receives an activity
- [Scenes in UIKit](multiple-windows-uikit.md): activating a new scene with an activity
- [App Clips](app-clips.md): the same object carries the invocation URL
- [Route every entry point through one function](route-user-activities.md): validate an activity once, then navigate
- [Info.plist keys](info-plist-keys.md): the other keys the app declares
- [Core Spotlight indexing](cssearchableindex.md): indexing items in Core Spotlight and keeping the index current
- Playbooks that use this page: [Surface app content across the system](surface-app-content.md)
