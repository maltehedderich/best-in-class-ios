---
type: source
id: journal-environment
title: "Environment Variables and Launch Arguments"
book: journal
pages: [1422, 1430]
frameworks: []
ingested: 2026-11-30
---

# Environment Variables and Launch Arguments

Raw text: [raw/chapters/journal-environment.md](../raw/chapters/journal-environment.md) · Digest: [meta/digests/journal-environment.json](../meta/digests/journal-environment.json)

## Summary

Launch arguments and environment variables in an Xcode scheme change how the app runs without any code change: doubling localized strings, switching language, turning on debug overlays, forcing paid features or demo data. The chapter explains how the two differ, where to set them (Edit Scheme, Run, Arguments) and how to read them at runtime, through `UserDefaults` for launch arguments and `ProcessInfo` for environment variables. It lists several Apple-provided launch arguments and environment variables and shows a small struct that wraps custom environment flags. It assumes basic familiarity with Xcode schemes and `UserDefaults`.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- Per-scheme launch arguments and environment variables change app behavior for one run without code changes; set them in Edit Scheme, Run, Arguments. [@journal-environment pp.1422-1423]
- Launch arguments start with a dash, land in `UserDefaults` for the process, and include Apple ones such as `-NSDoubleLocalizedString YES` for long-string layout tests. [@journal-environment pp.1423-1426]
- Environment variables are string key-value pairs read from `ProcessInfo`; the book prefers them for developer toggles such as forcing Pro status. [@journal-environment pp.1427-1428]
- Wrapping environment checks in one small config struct keeps the flags in one place. [@journal-environment pp.1428-1429]
- Apple has more undocumented launch arguments and environment variables (`NSZombieEnabled`, `CI_PRINT_TREE` and others) worth looking for in API docs. [@journal-environment p.1429]

## Section map

| Section | Page |
|---|---|
| [Launch Arguments](../raw/chapters/journal-environment.md#p1424) | 1424 |
| [Environment Variables](../raw/chapters/journal-environment.md#p1427) | 1427 |

## Notes

- `UserDefaults.standard["EnablePro"]` and `@Environment("the_var")` are illustrative sketches, not API calls that compile as printed. [@journal-environment p.1424]
- The chapter first demonstrates `-EnablePro YES` as a launch argument, then says the same Pro toggle is better as an environment variable. [@journal-environment pp.1424-1427]
- The prose names the Pro flag `ForcePro` with value `true`, while the shown struct reads `SHOULD_FORCE_PLUS` with value `1`. [@journal-environment pp.1427-1428]
- The struct's demo-data key is printed as `SHOLD_CREATE_DEMO_DATA`, a typo next to `SHOULD_CREATE_DEMO_TEAM`; the name in code must match the one set in the scheme. [@journal-environment p.1428]

## Derived pages

<!-- generated:derived -->
- [ProcessInfo](../wiki/processinfo.md) (updated) · api · pp.1427-1428
- [Environment variables](../wiki/environment-variables.md) · tool · pp.1422-1430
- [Launch arguments](../wiki/launch-arguments.md) (updated) · tool · pp.1422-1427
<!-- /generated:derived -->
