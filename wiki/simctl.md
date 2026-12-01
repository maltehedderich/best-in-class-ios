---
type: tool
title: "simctl"
summary: "Drive the Simulator from Terminal: record video, take screenshots, open URLs to test deep links, send push payloads, install and launch apps."
aliases: ["xcrun simctl", "simctl io", "simctl openurl", "xcrun simctl push", "booted", "simctl diagnose", "simctl addmedia", "simctl getenv", "simctl icloudsync", "simctl erase", "simctl install", "simctl launch", "record Simulator video", "Simulator screenshot"]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: ["journal-simctl pp.1435-1440", "tech-notifications pp.1237-1238"]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-11-30
---

# simctl

`simctl` is a command-line utility inside `xcrun` that controls the iOS Simulator from Terminal, from device bookkeeping to recording video. It shipped with Xcode 6 and comes with Xcode today. [@journal-simctl pp.1435-1436] Mac apps that extend the Simulator call it too. [@journal-simctl p.1436]

## When to use

- If you need a video of the Simulator → use `simctl io` with `recordVideo`. [@journal-simctl pp.1436-1437]
- If you need a screenshot with a chosen file type → use `simctl io` with `screenshot`. [@journal-simctl p.1437]
- If you need to test a deep link or a custom URL scheme → use `simctl openurl`. [@journal-simctl p.1439]
- If you need to test a push notification without a server → use `simctl push` with a JSON payload. [@tech-notifications p.1237]
- If you need a log of everything in a Simulator session → use `simctl diagnose`, and keep the result private. [@journal-simctl pp.1438-1439]

## Setup

1. `simctl` is part of the Xcode install; there is nothing else to download. [@journal-simctl p.1436]
2. Check which Xcode the tools point to with `xcode-select --print-path`. The book calls this the way to see which `simctl` you use. [@journal-simctl p.1436]
3. To switch, run the command below with the path to the Xcode you want. [@journal-simctl p.1436]

```bash
xcode-select -switch (the path to Xcode)/Xcode.app
```

## Usage

Every subcommand takes a device. `booted` stands for the running device. If several run, `simctl` picks one, and the book uses `booted` throughout. [@journal-simctl pp.1437-1438] To name a device, take its UDID from `xcrun simctl list`. [@journal-simctl p.1437]

Record video, stopping with CTRL+C [@journal-simctl pp.1436-1437]:

```bash
xcrun simctl io booted recordVideo (filename).(extension)
```

Send a push payload to the app with the given bundle identifier, from the folder that holds the file [@tech-notifications p.1237]:

```bash
$ cd desktop
$ xcrun simctl push booted com.bicBookSeries2023.A-Best-in-Class-Tour test_payload.json
```

The other commands the book prints:

| Command | What it does | Page |
|---|---|---|
| `xcrun simctl io booted screenshot myScreenShot.png` | Screenshot; .png, .tiff, .bmp, .gif and .jpeg are supported | [@journal-simctl p.1437] |
| `xcrun simctl list` | Lists device pairs, types, availability and runtimes, with UDIDs | [@journal-simctl p.1437] |
| `xcrun simctl io D1F67F00-FA3D-42B7-9E2F-FEF23809D4A0 screenshot screen.png` | Same screenshot, with a UDID for the device | [@journal-simctl pp.1437-1438] |
| `xcrun simctl diagnose` | Dumps system and Simulator logs and `.plist` settings | [@journal-simctl p.1438] |
| `xcrun simctl openurl booted https://www.bestinclassiosapp.com/` | Opens the URL on the device, in Safari for a web URL | [@journal-simctl p.1439] |
| `xcrun simctl openurl booted sms:1-417-323-2345` | Opens a custom scheme with parameters; plain `sms:` opens Messages | [@journal-simctl p.1439] |
| `xcrun simctl addmedia booted (path to file, or files)` | Adds media | [@journal-simctl p.1439] |
| `xcrun simctl getenv booted (variable name)` | Prints an environment variable | [@journal-simctl p.1439] |
| `xcrun simctl icloudsync booted` | Forces an iCloud sync | [@journal-simctl p.1440] |
| `xcrun simctl erase booted` | Resets device content and settings | [@journal-simctl p.1440] |
| `xcrun simctl install booted (The path to the app)` | Installs an app | [@journal-simctl p.1440] |
| `xcrun simctl launch booted (ID)` | Launches an app by bundle ID | [@journal-simctl p.1440] |

Video files can be .mov, .h264, .mp4 or .fmp4. Screenshots also work with CMD+S in the Simulator, as .png by default. [@journal-simctl p.1437]

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| `/Applications/Xcode.app/Contents/Developer` | The selected Xcode; a beta shows `Xcode-Beta` | Switch with `xcode-select -switch` if wrong | [@journal-simctl p.1436] |
| `iPhone 14 Pro Max (D1F67F00-FA3D-42B7-9E2F-FEF23809D4A0) (Booted)` | A running device and its UDID | Use the UDID, or `booted` | [@journal-simctl p.1437] |
| A warning before `diagnose` runs | The dump holds personal information, accounts, file paths, IP addresses and installed apps | Keep the file local | [@journal-simctl pp.1438-1439] |
| The notification banner on the device | The payload arrived | Drop a `.apns` file on the Simulator as an alternative; see [UNUserNotificationCenter and its delegate](unusernotificationcenter.md) | [@tech-notifications pp.1237-1238] |

## Tips

- The record destination can be a URL that sets up a server socket to pipe video over. [@journal-simctl p.1437]
- Copy payloads to the desktop so the `push` command stays short. [@tech-notifications p.1237]
- A `.apns` file is the same JSON with one more key, `Simulator Target Bundle`, set to the bundle identifier; drag it onto the Simulator instead of running a command. [@tech-notifications pp.1237-1238]
- **Not in the book:** what the book's `xcode-select --print-path` check reports is the path of the Xcode, not a `simctl` version number. The book prints no command that shows the `simctl` version itself. [@journal-simctl p.1436]
- **Not in the book:** the book prints no output for `diagnose`, `addmedia`, `getenv`, `icloudsync`, `erase`, `install` or `launch`, and does not say where `diagnose` writes its file. [@journal-simctl pp.1438-1440]
- **Not in the book:** whether the single-hyphen `-switch` is the exact spelling `xcode-select` accepts; the book prints it so, with a parenthesized path placeholder. [@journal-simctl p.1436]

## Since the book

- **Xcode 27:** Simulated devices run in Device Hub. Take a screenshot with the Screenshot button below the device and record video with the Record button or Controls > Record Screen; both land on the Desktop. Start simulators with `simctl` or from Device Hub, and run `xcrun simctl help` for the subcommands; `simctl` and `devicectl` can now reboot a simulator. ([Apple: Device Hub](https://developer.apple.com/documentation/xcode/device-hub), [Apple: Capturing screenshots and videos from devices](https://developer.apple.com/documentation/xcode/capturing-screenshots-and-videos-from-devices), [Apple: Interacting with devices using the command line](https://developer.apple.com/documentation/xcode/interacting-with-devices-using-the-command-line), [Apple: Xcode 27 Release Notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes), checked 2026-12-01)
- **Book gap:** `xcode-select --print-path` prints the active developer directory; Xcode > Settings > Locations shows the Xcode version number for the command-line tools. Apple spells the switch `sudo xcode-select --switch <path>`, with two hyphens and superuser rights. ([Apple: Configuring command-line tools settings](https://developer.apple.com/documentation/xcode/configuring-command-line-tools-settings), checked 2026-12-01)

## Related

- [Handling incoming URLs](url-scheme-handling.md): the code that receives what `openurl` opens
- [UNUserNotificationCenter and its delegate](unusernotificationcenter.md): the notification code and the payload shape
- [Choose and build a deep-link strategy](deep-linking.md): where `openurl` fits in link testing
- [Developer tooling](developer-tooling.md): the other command-line tools
- [Custom URL schemes](custom-url-schemes.md): registering a scheme, opening other apps and validating incoming URLs
- [Notifications](notifications.md): earning trust for notifications, the permission prompt and interruption levels
- [Universal Links and the site association file](universal-links.md): the site association file, and when Universal Links beat schemes
- Checklists that use this page: [Notification checklist](notification-checklist.md)
