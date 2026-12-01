---
type: source
id: journal-simctl
title: "simctl"
book: journal
pages: [1435, 1440]
frameworks: []
ingested: 2026-11-30
---

# simctl

Raw text: [raw/chapters/journal-simctl.md](../raw/chapters/journal-simctl.md) · Digest: [meta/digests/journal-simctl.json](../meta/digests/journal-simctl.json)

## Summary

`simctl` is a command-line tool, run through `xcrun`, that drives the iOS Simulator from Terminal. The chapter shows how to record video and take screenshots, pick a target device by UDID or `booted`, and produce a diagnostic dump. It also covers opening URLs to test deep links and custom schemes, plus a short list of device housekeeping subcommands (add media, install and launch apps, erase, force an iCloud sync, read environment variables). It assumes the reader has Xcode installed and is comfortable running shell commands.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- `simctl` ships inside Xcode and is invoked as `xcrun simctl <subcommand> <device> ...`; `xcode-select` shows and switches the active Xcode. [@journal-simctl p.1436]
- `simctl io` records the simulator screen to a video file (stop with CTRL+C) and saves screenshots in several image formats. [@journal-simctl pp.1436-1437]
- Every subcommand takes a device argument; `booted` stands for a running device, and `simctl list` shows the UDIDs for explicit targeting. [@journal-simctl pp.1437-1438]
- `simctl diagnose` dumps detailed logs and settings that include personal data, so keep the output local. [@journal-simctl pp.1438-1439]
- `simctl openurl` opens a web URL or custom scheme on the device, which makes deep link testing a one-liner. [@journal-simctl p.1439]

## Section map

| Section | Page |
|---|---|
| [Examples](../raw/chapters/journal-simctl.md#p1436) | 1436 |
| [Device Selection](../raw/chapters/journal-simctl.md#p1437) | 1437 |
| [Diagnosing Issues](../raw/chapters/journal-simctl.md#p1438) | 1438 |
| [URL Schemes](../raw/chapters/journal-simctl.md#p1439) | 1439 |
| [Odds and Ends](../raw/chapters/journal-simctl.md#p1439) | 1439 |

## Notes

- The command presented for checking which `simctl` version is in use prints the path of the selected Xcode developer directory, not a version number. [@journal-simctl p.1436]
- The switch command is printed with a single hyphen (`-switch`) and a parenthesized placeholder for the Xcode path. [@journal-simctl p.1436]

## Derived pages

<!-- generated:derived -->
- [Choose and build a deep-link strategy](../wiki/deep-linking.md) (updated) · playbook · p.1439
- [simctl](../wiki/simctl.md) (updated) · tool · pp.1435-1440
<!-- /generated:derived -->
