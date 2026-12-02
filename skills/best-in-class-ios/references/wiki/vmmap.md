---
type: tool
title: "vmmap"
summary: "Run vmmap --summary on a memory graph to see memory by region, and look at dirty and swapped sizes. The book uses it to find an image that was not downsampled."
aliases: ["--summary", ".memgraph", "-sortBySize", "-wide", "-verbose", "-pages", "-allSplitLibs", "-noCoalesce", "-stacks", "-fullStacks", "-forkCorpse", "-interleaved", "-submaps", "dirty memory", "memory graph", "virtual memory regions", "memory footprint", "memory from Terminal"]
domains: [tooling]
frameworks: []
platforms: [iphone, ipad]
sources: ["journal-vmmap pp.1440-1444"]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# vmmap

`vmmap` is a command-line tool that comes with Xcode's tools. It shows how the virtual memory of a process is created and used: where the memory goes and what kind it is. [@journal-vmmap p.1440] It takes one argument, and that is all it needs. [@journal-vmmap p.1440]

## When to use

- If you need to know where an app's memory goes → run `vmmap --summary` and read the regions. [@journal-vmmap pp.1441-1442]
- If you suspect an image was not downsampled → look at the `Image IO` row and the physical footprint, fix it, and measure again. [@journal-vmmap pp.1443-1444]
- If you want a graphical view of the same data → use Instruments, with the Allocations or VM Tracker template. [@journal-vmmap p.1444]
- If the question is why an image costs so much → see [Image decoding and downsampling](image-downsampling.md). [@journal-vmmap p.1443]

## Setup

1. Pick the argument: a process identifier, a process name or the name of a `.memgraph` file. [@journal-vmmap pp.1440-1441]
2. For a process name, open `Debug -> Attach to Process` in Xcode; it lists your app, its extensions and other running processes. [@journal-vmmap p.1441]
3. A memory graph file is the book's preferred argument, and it helps to diagnose memory leaks, among other issues. [@journal-vmmap p.1441]

## Usage

Summarize a running process by its name [@journal-vmmap p.1441]:

```bash
vmmap --summary Best-in-Class-App
```

Summarize a memory graph. The summary coalesces regions, so you see where things stand instead of every region [@journal-vmmap pp.1441-1442]:

```bash
vmmap --summary demo.memgraph
```

The options the book lists [@journal-vmmap pp.1441-1442]:

| Argument | Purpose |
|---|---|
| `-s` / `-sortBySize` | Sort regions by size (dirty and swapped) |
| `-w` / `-wide` | Print wide output |
| `-v` / `-verbose` | Same as `-w -submap -allSplitLibs -noCoalesce` |
| `-pages` | Region sizes in page counts, not kilobytes |
| `-interleaved` | All regions in order, rather than non-writable then writable |
| `-submaps` | Info about submaps |
| `-allSplitLibs` | Info about all system split libraries, even ones this process did not load |
| `-noCoalesce` | Do not merge adjacent identical regions |
| `-summary` | Only the overall summary, not individual regions |
| `-stacks` | Allocation backtraces if the process uses MallocStackLogging; implies `-interleaved -noCoalesce` |
| `-fullStacks` | Backtraces with one line per frame |
| `-forkCorpse` | Make a corpse fork of the process and run `vmmap` on it |

## Reading the result

The book's three kinds of memory, in its words: clean is allocated memory, dirty is memory you now use, and compressed is memory untouched for a while that iOS compresses (since iOS 7). A page is about 16 KB. [@journal-vmmap pp.1442-1443]

The summary shows, per region, the size in memory and how much is dirty, swapped or compressed. The book says dirty and swapped memory is what you probably need to address. [@journal-vmmap p.1442]

| What you see | What it means | What to do | Page |
|---|---|---|---|
| `Physical footprint: 69.5M` | The app's footprint, about 70 MB in the book's example with a full-size image | Treat it as the baseline | [@journal-vmmap p.1444] |
| `Image IO  13.4M   13.4M   13.4M    0K  0K  0K   0K  2` | Virtual, resident and dirty size are all 13.4M for ImageIO | Find the image behind it and downsample | [@journal-vmmap p.1444] |
| `Physical footprint: 56.3M` after the fix | The saving, confirmed by a second memory graph | Compare to the first number | [@journal-vmmap p.1444] |

To pull one framework out of the long output, pipe through `grep` [@journal-vmmap p.1444]:

```bash
vmmap --summary test.memgraph | grep "Image IO"
```

## Tips

- Run the command on the optimized build's memory graph after downsampling, with the same flags, to compare. [@journal-vmmap p.1444]
- The book says that in some cases the memory cost of an image comes from its dimensions, not its file size. [@journal-vmmap p.1443]
- The book writes `--summary` in its text and first example but `-summary` in the option table and the second measurement. Both appear; the table's `-verbose` row also says `-submap` while the list has `-submaps`. [@journal-vmmap pp.1441-1444]
- The book says dirty and swapped memory needs attention, then calls dirty and compressed memory the two footprints to track. [@journal-vmmap pp.1442-1443]
- The text says about 14 megabytes of dirty memory; the screenshot shows 13.4M. [@journal-vmmap p.1444]
- **Not in the book:** how to export a `.memgraph` file; the book does not print the Xcode steps. [@journal-vmmap p.1441]
- **Not in the book:** the columns of the summary beyond what the screenshot shows (virtual, resident, dirty, swapped, volatile, nonvolatile, empty, region count); the book does not define each one. [@journal-vmmap p.1444]

## Since the book

- **Book gap:** To get a memory graph, click Debug Memory Graph in Xcode's debug area, then choose File > Export Memory Graph; Apple names `vmmap` and `leaks` for exploring the file. Check Malloc Stack in the scheme's Run diagnostics to record allocation stack traces. ([Apple: Gathering information about memory use](https://developer.apple.com/documentation/xcode/gathering-information-about-memory-use), checked 2026-12-01)

## Related

- [Image decoding and downsampling](image-downsampling.md): the fix for the image in the example
- [Developer tooling](developer-tooling.md): the other command-line tools
