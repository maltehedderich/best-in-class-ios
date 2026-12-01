---
type: source
id: journal-schemes
title: "Leveraging Schemes"
book: journal
pages: [1448, 1453]
frameworks: []
ingested: 2026-11-30
---

# Leveraging Schemes

Raw text: [raw/chapters/journal-schemes.md](../raw/chapters/journal-schemes.md) · Digest: [meta/digests/journal-schemes.json](../meta/digests/journal-schemes.json)

## Summary

Xcode build schemes bundle per-task settings for building, running, testing, profiling, analyzing and archiving a target. The chapter tours the six tabs of the scheme editor (Build, Run, Test, Profile, Analyze, Archive) and says what each one controls, including launch arguments, environment variables, build configurations, diagnostics, test plans and the default Instruments template. It assumes the reader knows Xcode targets, build configurations (Debug and Release) and launch arguments, which an earlier Journal entry covers. Typical uses are a scheme per store or platform, or one that sets a launch argument to change the simulator language.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its most useful ideas.

- A scheme with a language launch argument tests another locale without touching the device's Settings app. [@journal-schemes p.1448]
- Run holds launch arguments, environment variables, pre- and post-build tasks, the build configuration and diagnostics. Turn diagnostics off when done, since they slow builds and LLDB. [@journal-schemes p.1451]
- Profile sets the default Instruments template (for example Time Profiler) used by Product > Profile. [@journal-schemes pp.1451-1452]
- Build in parallel; manual build order can slow builds and is deprecated. [@journal-schemes p.1450]
- Switching the Run action to the Release configuration lets push notification testing receive pushes from APNS. [@journal-schemes p.1451]

## Section map

The chapter has no sections in `raw/toc.yaml`.

## Derived pages

<!-- generated:derived -->
- [Xcode schemes](../wiki/xcode-schemes.md) (updated) · tool · pp.1448-1453
<!-- /generated:derived -->
