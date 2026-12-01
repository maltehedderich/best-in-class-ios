---
type: tool
title: Testing App Clips and their size
summary: Run the clip target with a test URL in an environment variable or a Local Experience, check the association file with SWCutil, and export a size report.
aliases: [_XCAppClipURL, Local Experiences, SWCutil, APPCLIP, app thinning size report, App Clip size]
domains: [technologies, tooling]
frameworks: []
platforms: [iphone, ipad]
sources: [tech-app-clips pp.1025-1030]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# Testing App Clips and their size

The App Clips chapter's Tips cover four checks: launching the clip with a test URL (a scheme environment variable and a Settings switch on the device), reading the association file with `SWCutil`, measuring the clip's size from an exported archive, and an `APPCLIP` compiler flag for code that must not run in a clip [@tech-app-clips pp.1025-1030]. What a clip is and how it reads its URL is on [App Clips](app-clips.md).

## When to use

- If you want to try the clip locally → run its target straight from Xcode. [@tech-app-clips p.1025]
- If you want to try other URLs than the one you have → set `_XCAppClipURL` in the clip's scheme. [@tech-app-clips pp.1025-1026]
- If you want the full launch experience (Messages, Safari, NFC, App Clip Codes, QR codes) → enable Local Experiences on the device. [@tech-app-clips p.1026]
- If a link does not open the clip or app → check the deployed association file with `SWCutil`. [@tech-app-clips p.1027]
- If the clip grew larger than you want → export a size report, then trim with the list under Tips. [@tech-app-clips pp.1027-1029]
- If shared code must skip something in a clip → guard it with an `APPCLIP` compiler flag. [@tech-app-clips pp.1029-1030]

## Setup

1. In the clip's scheme, add the `_XCAppClipURL` environment variable with the URL to test. Other environment variables are on [Environment variables](environment-variables.md). [@tech-app-clips pp.1025-1026]
2. On the device, turn on `Local Experiences` under `Developer Settings` in the Settings app. [@tech-app-clips p.1026]
3. For the flag, open the clip's target, go to `build settings -> Swift Compiler`, click `Define New Condition` and add `APPCLIP` for both schemes. [@tech-app-clips p.1029]

## Usage

Check the association file of a domain with `SWCutil`. The book runs it on `checkcoverage.apple.com` and gets the clip's bundle identifier and the app links [@tech-app-clips p.1027]; [full listing](../raw/chapters/tech-app-clips.md#p1027).

```bash
# Adapted from [@tech-app-clips p.1027]
$ SWCutil dl -d checkcoverage.apple.com
{
    appclips =     {
        apps =         (
            "47Z27PHCDE.com.apple.supportapp.Clip"
        );
    };
    applinks =     {
        apps =         (
        );
        details =         (
            # …
        );
    };
}
```

Export a size report from an archive of the containing app [@tech-app-clips pp.1027-1028]:

1. Choose the app's primary scheme, not the clip's. [@tech-app-clips p.1027]
2. Go to `Product -> Archive`. [@tech-app-clips p.1028]
3. In Organizer, select `Distribute App` and choose `Development`. [@tech-app-clips p.1028]
4. Choose the App Clip. [@tech-app-clips p.1028]
5. In the App Thinning dropdown, choose the device variants to test. [@tech-app-clips p.1028]
6. Prepare the archive and export it. [@tech-app-clips p.1028]
7. Open `App Thinning Size Report.txt` in the result; it holds the sizes per device. [@tech-app-clips p.1028]

Skip code in the clip with the flag. The book's sample, as printed [@tech-app-clips pp.1029-1030]:

```swift
#if !APPCLIP
// Access HealthKit, or similar.
#end
```

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| `appclips` with an `apps` array in the `SWCutil` output | The domain's file lists the clip's bundle identifier | Compare it with the clip's real identifier | [@tech-app-clips p.1027] |
| `applinks` with `details` holding an `appID` and `paths` | The app and the paths it handles | Compare with the app's identifier; a wrong or missing bundle identifier is the case the book names | [@tech-app-clips p.1027] |
| A size per device in `App Thinning Size Report.txt` | What the clip weighs for each variant you chose | Trim if it is bigger than you prefer | [@tech-app-clips pp.1027-1028] |

## Tips

- The test URL ends up as the user activity's `webpageURL`, so the clip's launch code sees it as it would see a real invocation. [@tech-app-clips p.1026]
- Local Experiences supports nearly all the ways a clip can show. [@tech-app-clips p.1026]
- Clips take part in app thinning, yet can still balloon. [@tech-app-clips p.1028]
- Use SVGs for iconography and SF Symbols where you can; they scale and the system bundles the symbols. Image and icon packs are a common source of size inflation. [@tech-app-clips pp.1028-1029]
- Compress audio. The book's research found no audio optimization in asset catalogs, so it suggests MP3 or AAC, and a lower bit rate if the quality holds. [@tech-app-clips p.1028]
- Check the dependencies. Reusing code from the main target makes it easy to drag in third-party libraries the clip does not need. [@tech-app-clips p.1028]
- Prefer Apple's frameworks, which ship with iOS and cost no size; the book's example is replacing a JSON decoding library with your own `Codable` code. [@tech-app-clips p.1029]
- Use asset catalogs, and ship only the files the clip needs: a stray README counts. [@tech-app-clips p.1029]
- The `#if !APPCLIP` sample closes with `#end`; Swift's closing directive is `#endif`. The sample above keeps the printed form and is not compiled. [@tech-app-clips p.1030]
- The scheme-editor screenshot also shows an "App Clip Invocation URL" field. The text sets the test URL only through `_XCAppClipURL`. [@tech-app-clips p.1026]
- **Not in the book:** the exact name of the Settings switch beyond `Local Experiences` under `Developer Settings`, and how to register a Local Experience's URL on the device. [@tech-app-clips p.1026]
- **Not in the book:** what the size report's numbers mean, or a size limit for a clip. [@tech-app-clips pp.1027-1028]

## Since the book

- **Apple docs:** Apple's path to the switch is Settings > Developer > Local Experiences > Register Local Experience. There you enter the invocation URL, the clip's bundle ID, a card title and subtitle, a call-to-action and a header image. Local experiences only launch clips signed for Development, Ad Hoc or TestFlight, and they take precedence over the experiences in App Store Connect. With `_XCAppClipURL` the clip launches straight away and the App Clip card does not appear. ([Apple: Testing the launch experience of your App Clip](https://developer.apple.com/documentation/appclip/testing-the-launch-experience-of-your-app-clip), checked 2026-12-01)
- **Book gap:** Settings > Developer also has Clear Experience Cache, for new advanced experiences that do not launch yet, and Diagnostics under App Clips Testing, which checks a released clip's website association, App Store Connect experiences, App Clip Code fit and Smart App Banner. TestFlight takes up to three App Clip experiences for testers. ([Apple: Testing the launch experience of your App Clip](https://developer.apple.com/documentation/appclip/testing-the-launch-experience-of-your-app-clip), checked 2026-12-01)
- **iOS 17; iOS 27.3 (beta):** Apple's limits for the uncompressed clip binary, as read from the size report: 10 MB for iOS 15 and earlier and 15 MB for iOS 16. Since iOS 17 a clip may reach 100 MB if it supports only digital invocations and not iOS 16, or uses the App Clip demo link. The documentation lists 25 MB for iOS 27.3 and later, a release in beta on the check date. ([Apple: Choosing the right functionality for your App Clip](https://developer.apple.com/documentation/appclip/choosing-the-right-functionality-for-your-app-clip), [Apple: Creating an App Clip with Xcode](https://developer.apple.com/documentation/appclip/creating-an-app-clip-with-xcode), checked 2026-12-01)
- **iOS 26:** A clip can download extra assets with Background Assets; Apple reserves that for demo clips and tells in-the-moment clips to stay small and avoid it. On-Demand Resources, linked below as another way to keep a download small, are deprecated in iOS 27 in favor of Background Assets. ([Apple: App Clips updates](https://developer.apple.com/documentation/updates/appclips), [Apple: Creating an App Clip with Xcode](https://developer.apple.com/documentation/appclip/creating-an-app-clip-with-xcode), [Apple: NSBundleResourceRequest](https://developer.apple.com/documentation/foundation/nsbundleresourcerequest), checked 2026-12-01)
- **Apple docs:** Apple spells the Mac tool `swcutil` and runs it with `sudo`: `sudo swcutil dl -d <domain>` downloads the association file, and `swcutil verify` checks a downloaded file against a domain and a URL. ([Apple: TN3155: Debugging universal links](https://developer.apple.com/documentation/technotes/tn3155-debugging-universal-links), checked 2026-12-01)

## Related

- [App Clips](app-clips.md): what a clip is and how its launch URL arrives
- [Environment variables](environment-variables.md): `_XCAppClipURL` next to the other scheme variables
- [Universal Links and the site association file](universal-links.md): the file `SWCutil` reads
- [On-demand resources](on-demand-resources.md): the other way to keep a download small
