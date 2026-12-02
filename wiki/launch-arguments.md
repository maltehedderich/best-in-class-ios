---
type: tool
title: "Launch arguments"
summary: "Dash-prefixed arguments in a scheme override user defaults for one run. The book's list covers localization, focus debugging and trait logging."
aliases: ["-NSDoubleLocalizedString", "-NSShowNonLocalizedStrings", "-AppleLanguages", "-AppleLocale", "-NSForceRightToLeftWritingDirection", "-UIFocusLoopDebuggerEnabled", "-UIFocusLookDebuggerEnabled", "-UITraitCollectionChangeLoggingEnabled", "scheme arguments", "Arguments Passed On Launch"]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: ["journal-environment pp.1422-1427", "ux-localization pp.780-783", "ux-keyboards pp.894-895"]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Launch arguments

A launch argument is a dash-prefixed name, usually followed by a value, that you add to an Xcode scheme. It adds or overrides a `UserDefaults` value for that one process, and Apple's own arguments change runtime behavior without any code from you [@journal-environment pp.1423-1425]. The book uses them to test localization, long strings, right-to-left text and focus [@ux-localization pp.781-782; @journal-environment pp.1425-1426].

## When to use

- If you need to test another language without opening Settings → pass `-AppleLanguages (code)`. [@journal-environment p.1426; @ux-localization pp.781-782]
- If you need to test long strings → pass `-NSDoubleLocalizedString YES`. [@journal-environment pp.1425-1426; @ux-localization p.782]
- If you need to see which view has focus → pass the focus debugger argument for an overlay while the app runs; the Journal spells it `-UIFocusLoopDebuggerEnabled YES` (Usage has the other spelling). [@journal-environment p.1426]
- If you need to see exactly when a trait collection changes, and the details of the change → pass `-UITraitCollectionChangeLoggingEnabled YES`. [@journal-environment p.1426]
- If you need a developer toggle your own code reads at launch (a debug flag, a profiling switch, a flag that jumps to a new screen) → add your own argument. [@journal-environment pp.1426-1427]
- If a toggle such as forcing Pro should be readable at any point while the app runs → in the author's opinion an [environment variable](environment-variables.md) serves it better; he thinks of launch arguments as things to check at launch. [@journal-environment p.1427]

## Setup

1. Choose Edit Scheme from the target in Xcode, then Run → Arguments. [@journal-environment pp.1422-1423]
2. Add the argument under Arguments Passed On Launch. The book's screenshot shows the list with a checkbox per entry. [@ux-localization p.781]
3. Type it as a dash, the name, a space and the value: `-NSDoubleLocalizedString YES`. Some arguments take no value. [@journal-environment pp.1423-1424]

The setting belongs to that scheme only, which makes it easy to try one scenario [@journal-environment p.1424]. For the scheme side, see [Xcode schemes](xcode-schemes.md).

## Usage

The arguments the book lists, with their effect:

| Argument | What it does | Page |
|---|---|---|
| `-NSDoubleLocalizedString YES` | Repeats every localized string, to test layouts with long text | [@journal-environment pp.1425-1426; @ux-localization p.782] |
| `-NSShowNonLocalizedStrings YES` | Capitalizes any string that is not localized, so missing ones stand out | [@journal-environment p.1426; @ux-localization p.782] |
| `-AppleLanguages (es)` | Changes the language on the fly; give the language code | [@journal-environment p.1426; @ux-localization pp.781-782] |
| `-AppleLocale (en-AU)` | Sets the locale; give the code, not the name | [@ux-localization p.781] |
| `-NSForceRightToLeftWritingDirection` | Forces right-to-left text whatever the locale; value not shown | [@ux-localization p.782] |
| `-UIFocusLoopDebuggerEnabled YES` | Overlay while the app runs that shows which view has focus (Journal spelling) | [@journal-environment p.1426] |
| `-UIFocusLookDebuggerEnabled YES` | Overlay of the tab ordering, shown while you hold the option key (spelling in the text of p.895) | [@ux-keyboards p.895] |
| `-UITraitCollectionChangeLoggingEnabled YES` | Logs when a trait collection changes, with the details of the change | [@journal-environment p.1426] |

The book spells the focus argument two ways. The text on p.895 says `-UIFocusLookDebuggerEnabled`, while the screenshot on p.895 and the Journal on p.1426 print `-UIFocusLoopDebuggerEnabled`. The Journal's spelling is Loop. [@ux-keyboards p.895; @journal-environment p.1426]

Your own arguments show up in `UserDefaults` as well. This prints every default, including the ones Apple sets (see the book's listing for sample output). [@journal-environment pp.1424-1425]

```swift
// Adapted from [@journal-environment p.1425]
let defaults = UserDefaults.standard.dictionaryRepresentation()

for key in defaults.keys {
    print("-- \(key): \(String(describing: defaults[key]))")
}
```

[Full listing](../raw/chapters/journal-environment.md#p1425)

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| Each localized string appears twice, labels wrap and buttons crowd | The layout does not cope with text twice as long | Fix the layout; German is the book's example of a longer language | [@journal-environment p.1426; @ux-localization p.782] |
| A string in capitals | It is not localized | Add it to the strings files | [@journal-environment p.1426] |
| Your key is in the `UserDefaults` dump | The argument reached the process | Read it by name, without the dash | [@journal-environment pp.1424-1425] |
| An overlay shows tab order (option key held), or all focus groups (option and control) | The focus debugger is on | Compare the order with what you expect | [@ux-keyboards p.895] |

## Tips

- Provide the language code, not the language name; for the Australia example the book writes `-AppleLocale (en-AU)`. [@ux-localization p.781]
- Use `-AppleLocale` to test right-to-left languages, and `-AppleLanguages` when you only need localized strings. [@ux-localization pp.781-782]
- For a region you test often, make a dedicated scheme with Application Region set instead of passing arguments; this also avoids changing the device region in Settings and the reboot that needs. [@ux-localization pp.782-783]
- Apple has more arguments than it documents. [@journal-environment p.1426]
- **Not in the book:** which Apple arguments need no value; pp.1423-1424 say some exist and name none. [@journal-environment p.1424]
- **Not in the book:** the book's `UserDefaults.standard["EnablePro"]` line on p.1424 is a sketch; the page prints no working lookup for a single key. [@journal-environment p.1424]
- **Not in the book:** whether `-NSForceRightToLeftWritingDirection` takes a value; the book prints it with none. [@ux-localization p.782]
- The book prints the long-string argument in the singular, `-NSDoubleLocalizedString`, in both chapters; this page keeps that form. The spelling is unverified here: it is listed as a suspected book error until a checked source settles it. [@ux-localization p.782; @journal-environment pp.1423-1426]

## Since the book

- **Apple docs:** In the Run action's Options tab the two menus are named App Language and App Region (the book's text says Application Region); System Language and System Region use the device's settings. Changing Language & Region on a simulated or physical device applies to the whole system, not just your app. ([Apple: Testing localizations when running your app](https://developer.apple.com/documentation/xcode/testing-localizations-when-running-your-app), checked 2026-12-01)
- **Book gap:** The scheme covers two of these tests without an argument: Run → Options → Localization Debugging → "Show non-localized strings" shows nonlocalized strings in all caps, and the bottom of the App Language menu offers pseudolanguages, among them Double-Length and Right-to-Left. ([Apple: Preparing your interface for localization](https://developer.apple.com/documentation/xcode/preparing-your-interface-for-localization), checked 2026-12-01)
- **Apple docs:** For focus, Apple documents `-UIFocusLoggingEnabled YES` under Arguments Passed On Launch, which logs every focus event to the Xcode console and the Console app, and `UIFocusDebugger`, whose methods you call from LLDB (`po UIFocusDebugger.status()`). Neither of the book's spellings of the focus overlay argument appears in Apple's documentation. ([Apple: Debugging focus issues in your app](https://developer.apple.com/documentation/uikit/debugging-focus-issues-in-your-app), [Apple: UIFocusDebugger](https://developer.apple.com/documentation/uikit/uifocusdebugger), checked 2026-12-01)

## Related

- [Environment variables](environment-variables.md): the other half of the scheme's Arguments tab, read through `ProcessInfo`
- [Xcode schemes](xcode-schemes.md): where the Arguments tab lives and how to keep one scheme per scenario
- [Testing other languages and regions](testing-localization.md): the localization test routine these arguments belong to
- [Keyboard focus and selection](keyboard-focus-navigation.md): reading focus problems that the overlay shows
- Playbooks and checklists that use this page: [Localization checklist](localization-checklist.md), [Localize an app](localize-an-app.md)
