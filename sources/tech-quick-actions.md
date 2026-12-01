---
type: source
id: tech-quick-actions
title: "Quick Actions"
book: tech
pages: [1338, 1356]
frameworks: [swiftui, uikit]
ingested: 2026-11-30
---

# Quick Actions

Raw text: [raw/chapters/tech-quick-actions.md](../raw/chapters/tech-quick-actions.md) · Digest: [meta/digests/tech-quick-actions.json](../meta/digests/tech-quick-actions.json)

## Summary

Home Screen Quick Actions are the shortcuts that appear when a user touches and holds an app icon, and the chapter centers on `UIApplicationShortcutItem`. Static actions are declared in the Info.plist, dynamic ones are created in code at runtime, and together they are capped at four. It shows how to receive an action in a scene delegate, both when the action launches the app and when the app is already running, plus the app delegate adaptor wiring SwiftUI apps need. The tips cover edge cases, titles and subtitles, keeping actions current, and debugging a launch from a quick action in Xcode. It assumes familiarity with UIKit scene delegates and the Info.plist.

## Three Key Takeaways

1. Use Home Screen Quick Actions as shortcuts to the high-value tasks in the app. [@tech-quick-actions p.1356]
2. Keep the actions current as the app's data changes. [@tech-quick-actions p.1356]
3. The limit is four actions in total, so mix static actions with dynamic ones. [@tech-quick-actions p.1356]

## Section map

| Section | Page |
|---|---|
| [How it Works](../raw/chapters/tech-quick-actions.md#p1340) | 1340 |
| › [Using SwiftUI](../raw/chapters/tech-quick-actions.md#p1350) | 1350 |
| [Tips](../raw/chapters/tech-quick-actions.md#p1352) | 1352 |
| › [Don't Worry About Counts with Dynamic Actions](../raw/chapters/tech-quick-actions.md#p1352) | 1352 |
| › [Respond Gracefully to Edge Cases](../raw/chapters/tech-quick-actions.md#p1353) | 1353 |
| › [Copy Matters](../raw/chapters/tech-quick-actions.md#p1353) | 1353 |
| › [Update Items Dynamically](../raw/chapters/tech-quick-actions.md#p1354) | 1354 |
| › [Debugging Quick Actions Which Launch an App](../raw/chapters/tech-quick-actions.md#p1354) | 1354 |
| [Three Key Takeaways](../raw/chapters/tech-quick-actions.md#p1356) | 1356 |

## Notes

- The prose says the built-in icons come from `UIApplicationShortcutItemType`, but the Info.plist key that selects a built-in icon, as used in the sample, is `UIApplicationShortcutItemIconType`. [@tech-quick-actions p.1341]
- The static action's plist title is "View All Code Samples", while the prose calls it "View Code Samples". [@tech-quick-actions p.1343]
- The SwiftUI section says the app delegate must conform to `UIAppDelegateDelegate`; the sample code uses `UIApplicationDelegate`. [@tech-quick-actions p.1350]
- The prose says `handleQuickAction` returns whether the action could be performed, yet the code returns false for the home action after popping the navigation controller. [@tech-quick-actions p.1347]
- The opening presents Messages' "New Message" as always available because an Apple ID is always signed in; the Edge Cases tip then says that is not strictly true. [@tech-quick-actions p.1353]

## Derived pages

<!-- generated:derived -->
- [Home Screen quick actions](../wiki/quick-actions.md) (updated) · topic · pp.1338-1346, pp.1352-1356
- [UIApplicationShortcutItem](../wiki/uiapplicationshortcutitem.md) (updated) · api · pp.1343-1352
- [Where launches and hand-ins arrive](../wiki/scene-entry-points.md) (updated) · api · pp.1348-1352
- [Route every entry point through one function](../wiki/route-user-activities.md) (updated) · playbook · pp.1346-1352
- [Surface app content across the system](../wiki/surface-app-content.md) (updated) · playbook · pp.1338-1340
- [Xcode schemes](../wiki/xcode-schemes.md) (updated) · tool · pp.1354-1355
<!-- /generated:derived -->
