---
type: hub
title: Developer tooling
summary: "Map of the tool pages: launch arguments, environment variables, schemes, simctl, vmmap, plutil, and the testing and profiling tools from the other books."
aliases: [The Journal, quick tips, debugging tools, testing tools, Xcode tips]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: [journal-intro pp.1421-1422]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# Developer tooling

The Journal, the book's closing part, is a set of short entries, each one tip the author wants every developer to know, told in 1,000 words or less [@journal-intro p.1421]. The pages drawn from it cover Xcode schemes, launch arguments and environment variables, `Info.plist` keys, development assets and three command-line tools. This hub maps them together with the testing and profiling tools that the other books teach inside their own chapters.

## Start here

| If you need to… | Read |
|---|---|
| test a screen with VoiceOver, Voice Control and the Inspector | [Test a screen with assistive technologies](test-accessibility.md) |
| run the app in another language or region | [Testing other languages and regions](testing-localization.md) · [Launch arguments](launch-arguments.md) |
| measure how fast the app launches | [Measuring launch time](measuring-launch-time.md) |
| send a push, open a deep link, or record a video of the Simulator | [simctl](simctl.md) |
| check a screen at the smallest and largest text sizes | [Testing Dynamic Type](dynamic-type-testing.md) |
| see where the app's memory goes, or chase a leak from a memory graph | [vmmap](vmmap.md) |
| unlock paid features or load demo data in a debug run | [Environment variables](environment-variables.md) |
| debug code that runs while the app launches, such as a quick action | [Xcode schemes](xcode-schemes.md) |
| give previews mock images and JSON that never ship | [Development assets](development-assets.md) |
| convert, edit or validate a property list | [plutil](plutil.md) · [Info.plist keys](info-plist-keys.md) |
| find missing labels, low contrast and text that does not scale | [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md) |
| launch an App Clip with a test URL, or check its size | [Testing App Clips and their size](app-clip-testing-and-size.md) |

## Pages

### Schemes and run-time switches

- [Xcode schemes](xcode-schemes.md): settings per action, and extra schemes for a language, a store or a team's setup
- [Launch arguments](launch-arguments.md): dash-prefixed arguments that override user defaults for one run
- [Environment variables](environment-variables.md): Apple's diagnostic variables and your own developer flags

### Project files and preview content

- [Info.plist keys](info-plist-keys.md): the lesser-known keys, their types and purpose · [plutil](plutil.md): convert, edit and lint property lists
- [Development assets](development-assets.md): preview images, mock JSON and test files that stay out of the archive

### Command line

- [simctl](simctl.md): drive the Simulator from Terminal, from video to push payloads
- [vmmap](vmmap.md): memory by region, dirty and swapped sizes, from a process or a memory graph

### Testing accessibility

- [Accessibility Inspector](accessibility-inspector.md): read and perform an element's accessibility from the Mac · [Auditing a screen with Accessibility Inspector](accessibility-inspector-audit.md) · [Toggling accessibility settings from the Mac](accessibility-inspector-settings.md)
- [Accessibility shortcuts for testing](accessibility-shortcuts.md): the triple press, Control Center and Shortcuts for quick toggles
- [Testing Dynamic Type](dynamic-type-testing.md): the smallest and largest text sizes, from Environment Overrides, Control Center and previews

### Testing and profiling other features

- [Testing other languages and regions](testing-localization.md): layout direction previews, language arguments, a scheme per region
- [Measuring launch time](measuring-launch-time.md): the devices, conditions and tools for timing a launch
- [Testing App Clips and their size](app-clip-testing-and-size.md): test URLs, the association file and the size report

### Working habits

- [Focus for side projects](focus-for-side-projects.md): mindset, self-set deadlines, and the worst task first

## Principles

- Small workflow tricks pay off for years: the Journal opens with the author learning custom Xcode schemes from an experienced colleague at his first job, a skill he still relies on more than ten years later. [@journal-intro p.1421]
- Developers, new and experienced, pick up these tricks from each other constantly; a new workflow can save a great deal of time. [@journal-intro p.1421]
- Each Journal entry is one simple, actionable tip, with hardly any pictures and no large code samples, so expect a quick reference rather than a tutorial. [@journal-intro p.1421]
- The entries are written to be read in a spare five minutes: short and digestible, the opposite of dense technical reading. [@journal-intro pp.1421-1422]

## Related

- [What the book covers and what it leaves out](book-scope.md): the five parts, and the frameworks no page here can help with
- [Accessibility](accessibility.md): the assistive technologies the Inspector and the shortcuts test, and [Screen Curtain](screen-curtain.md) for VoiceOver with the display off
- [User experience](user-experience.md): [Launch time](launch-time.md) and localization, which the launch and language tools measure
- [iOS technologies and frameworks](technologies.md): App Clips, notifications and [ProcessInfo](processinfo.md), which the tools above exercise
- [Design](design.md): the design process, outside the toolbelt
- [Image decoding and downsampling](image-downsampling.md): the fix behind the book's vmmap example
