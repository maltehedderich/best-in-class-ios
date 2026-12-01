---
type: source
id: journal-plutil
title: "plutil"
book: journal
pages: [1445, 1448]
frameworks: []
ingested: 2026-11-30
---

# plutil

Raw text: [raw/chapters/journal-plutil.md](../raw/chapters/journal-plutil.md) · Digest: [meta/digests/journal-plutil.json](../meta/digests/journal-plutil.json)

## Summary

plutil is a command line tool in Xcode Tools for working with .plist files. It converts a property list into a Swift or Objective-C dictionary, XML, binary or JSON, inserts, replaces and removes keys, and lints a file to check that it is still valid. The chapter centers on the `-convert` and `-lint` commands, using an app's Info.plist as the example. It assumes the reader knows what property list files are and can use Terminal.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- `plutil -convert` exports a plist as a Swift or Objective-C dictionary (`-header` adds a header file) or as XML, binary or JSON. [@journal-plutil p.1445]
- Converting to JSON makes hand edits easier; convert back to XML afterwards. [@journal-plutil p.1447]
- `-insert`, `-replace` and `-remove` change keys, and `-lint` confirms the file is still valid. [@journal-plutil p.1448]

## Section map

The chapter has no sections in `raw/toc.yaml`.

## Notes

- The command to convert back to XML is printed as `xm1` (digit one instead of the letter l); the intended format is XML, as the prose says. [@journal-plutil p.1448]
- The `-r` flag is used on the JSON conversion without explanation. [@journal-plutil p.1447]
- The `-insert/-replace/-remove` line is a syntax sketch with no file or key arguments. [@journal-plutil p.1448]
- The Objective-C output image is cut off at its last lines. [@journal-plutil p.1447]

## Derived pages

<!-- generated:derived -->
- [plutil](../wiki/plutil.md) · tool · pp.1445-1448
<!-- /generated:derived -->
