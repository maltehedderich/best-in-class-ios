---
type: tool
title: "plutil"
summary: "Convert a property list to JSON, XML, binary or a Swift dictionary, edit keys from the command line, and lint the file afterwards."
aliases: ["-convert", "-lint", "-insert", "-replace", "-remove", "-header", "plist to JSON", "validate a plist"]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: ["journal-plutil pp.1445-1448"]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# plutil

`plutil` is a command-line tool from Xcode Tools for `.plist` files: it checks that a file is valid, edits it, and converts it between formats. [@journal-plutil p.1445]

## When to use

- If you want an app's `Info.plist` in code → convert it to a Swift dictionary. [@journal-plutil pp.1445-1446]
- If a third-party tool needs another format → convert to XML, binary or JSON. [@journal-plutil p.1447]
- If you want to edit a plist by hand → the author likes to convert it to JSON for easier editing, then put it back to XML. [@journal-plutil pp.1447-1448]
- If you changed a plist and need to know it is still valid → lint it. [@journal-plutil p.1448]

## Usage

Convert to a Swift dictionary. The book's output is a file of type `[String : Any]` named `Info` that holds the keys of the plist [@journal-plutil pp.1445-1446]:

```bash
$plutil -convert swift info.plist
```

The same for Objective-C, which gives an `NSDictionary` constant. Add `-header` to generate a header file [@journal-plutil pp.1446-1447]:

```bash
$plutil -convert objc info.plist
```

The author's habit: convert to JSON for easier editing [@journal-plutil p.1447]:

```bash
$plutil -convert json info.plist -r
```

Then, after the edits, back to XML [@journal-plutil p.1448]:

```bash
$plutil -convert xm1 info.plist
```

Add, replace or remove keys [@journal-plutil p.1448]:

```bash
$plutil -insert/-replace/-remove
```

Check that the file is still valid after an edit [@journal-plutil p.1448]:

```bash
$plutil -lint info.plist
info.plist OK
```

| Option | What it does | Page |
|---|---|---|
| `-convert swift` | Writes the plist as a Swift dictionary | [@journal-plutil p.1445] |
| `-convert objc` | Writes the plist as an Objective-C dictionary | [@journal-plutil p.1446] |
| `-header` | Generates a header file for the Objective-C output | [@journal-plutil p.1447] |
| `-convert` with XML, binary or JSON | Converts to that format | [@journal-plutil p.1447] |
| `-r` | Used with the JSON conversion; not explained | [@journal-plutil p.1447] |
| `-insert`, `-replace`, `-remove` | Add, replace or remove keys | [@journal-plutil p.1448] |
| `-lint` | Checks the file is valid | [@journal-plutil p.1448] |

## Reading the result

| What you see | What it means | What to do | Page |
|---|---|---|---|
| `info.plist OK` | The file is a valid plist | Continue | [@journal-plutil p.1448] |
| A file such as `Info.swift`, with `let Info : [String : Any]` | The plist as code; the book's sample holds `CFBundleDisplayName`, `UIAppFonts`, orientation keys and more | Use it where code needs the values | [@journal-plutil pp.1445-1446] |
| An Objective-C file importing `Info.h` | The plist as an `NSDictionary` | Use it from Objective-C | [@journal-plutil p.1447] |

## Tips

- The book prints the XML conversion as `xm1`, with the digit one for the letter l. The prose says the format is XML. [@journal-plutil p.1448]
- **Not in the book:** what `-r` does in `plutil -convert json info.plist -r`; the page uses the flag without explaining it. [@journal-plutil p.1447]
- **Not in the book:** the arguments of `-insert`, `-replace` and `-remove`; the page shows only the option names, with no file or key. [@journal-plutil p.1448]
- **Not in the book:** the book's Objective-C screenshot is cut off at its last lines, so the end of that output is not shown. [@journal-plutil p.1447]
- The book prints `$plutil` with the Terminal prompt `$` joined to the command name. [@journal-plutil p.1445]

## Related

- [Info.plist keys](info-plist-keys.md): what the keys in the dictionary mean
- [Developer tooling](developer-tooling.md): the other command-line tools
