---
type: source
id: journal-vmmap
title: "vmmap"
book: journal
pages: [1440, 1444]
frameworks: []
ingested: 2026-11-30
---

# vmmap

Raw text: [raw/chapters/journal-vmmap.md](../raw/chapters/journal-vmmap.md) · Digest: [meta/digests/journal-vmmap.json](../meta/digests/journal-vmmap.json)

## Summary

vmmap is a command line tool shipped with Xcode that reports how an app process uses virtual memory, split by region type and by clean, dirty, swapped and compressed memory. It takes one argument (process id, process name or a .memgraph file), and the chapter prefers a memory graph file together with the --summary flag. It lists all vmmap options and explains the memory terms needed to read the output. A worked example uses vmmap to find large dirty memory in the Image IO region of an app that does not downsample an image, and to confirm the saving afterwards. It assumes the reader can use Terminal and capture a memory graph in Xcode.

## Three Key Takeaways

The chapter has no takeaways section; the points below are its main ideas.

- Run vmmap with one argument (process id, process name or .memgraph file), preferably a memory graph file. [@journal-vmmap pp.1440-1441]
- Use --summary for a coalesced overview and concentrate on dirty and swapped memory. [@journal-vmmap pp.1441-1442]
- Read Physical footprint and grep for a suspect region such as Image IO to locate large memory use. [@journal-vmmap p.1444]
- Capture a second memory graph after a fix, such as downsampling an image, and compare footprints to confirm the saving. [@journal-vmmap p.1444]
- Instruments with the Allocations and VM Tracker templates shows similar data graphically. [@journal-vmmap p.1444]

## Section map

The chapter has no sections in `raw/toc.yaml`.

## Notes

- The code fences on pp.1443-1444 are tagged swift, but they hold Objective-C, an object description and Terminal output. [@journal-vmmap pp.1443-1444]
- The prose and example use `--summary`, while the option table and the second measurement use `-summary`. [@journal-vmmap pp.1442-1444]
- The text says dirty and swapped memory needs attention, then names dirty and compressed memory as the two footprints to track. [@journal-vmmap pp.1442-1443]
- The text says about 14 megabytes of dirty memory; the screenshot shows 13.4M for Image IO. [@journal-vmmap p.1444]
- The -verbose entry says -submap while the table lists -submaps. [@journal-vmmap p.1441]

## Derived pages

<!-- generated:derived -->
- [Image decoding and downsampling](../wiki/image-downsampling.md) · topic · pp.1442-1444
- [vmmap](../wiki/vmmap.md) · tool · pp.1440-1444
<!-- /generated:derived -->
