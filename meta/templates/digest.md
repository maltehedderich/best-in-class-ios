# Rubric: ingest one chapter

You turn one chapter of Jordan Morgan's *A Best-in-Class iOS App* into a source card and a digest. Phase 3 reads the cards and digests of all 106 chapters and designs the wiki from them, so the digest is the only view of your chapter that the designer gets. Missing items cannot be recovered later, and invented ones mislead everyone downstream.

Work from your chapter only. Do not read other chapters, cards or digests. Do not use outside knowledge to add, correct or extend what the book says. The book predates iOS 26; record what it says and flag what may have aged, but do not fix it.

## Steps

1. `uv run tools/ingest.py prep <id>` writes the card skeleton `sources/<id>.md` (skip it if the file exists). It prints the digest size target and whether the chapter has takeaways.
2. Read all of `raw/chapters/<id>.md`, in parts if it is long. The text is the book's own, one `<a id="pN"></a>` anchor per page. Images appear as `![alt](…)` followed by a `> Transcription:` block; that text is part of the chapter and you may use it.
3. Edit the skeleton: `frameworks`, Summary, Three Key Takeaways, and Notes if needed. Leave everything else as generated.
4. Write `meta/digests/<id>.json`, valid against `meta/digests/schema.json`.
5. Run `uv run tools/ingest.py check <id>` and fix every error until it prints `0 errors`. Fix warnings if it is cheap. The check is strict on purpose: it finds wrong page numbers, API names that are not in the chapter, copied text and size overruns.
6. Reply with one line: `<id>: ok, digest <bytes> bytes`, or the errors you could not fix. Do not paste the card or digest into the reply.

Do not edit any other file, run git, or touch `raw/`.

## Rules for everything you write

- **Paraphrase.** The book's text is copyrighted and stays out of git. No run of 12 or more words may match the chapter (the check measures it). Identifiers, API names and short terms are fine.
- **Cite pages.** A page is the one whose anchor `<a id="pN">` precedes the text. For something that spans pages, give `[first, last]`. Page numbers must lie inside the chapter's range.
- **Stay inside the chapter.** If the chapter does not say it, it is not in the card or the digest. When the book contradicts itself or the code differs from the prose, keep the book's version and put the clash in the card's Notes.
- **Write for an agent that is coding.** Plain, impersonal and specific. Not "the author explains how…", but the rule itself. No praise, no filler, no first person.
- **Be selective.** The digest has a size target. Keep what a coding agent would act on, and drop anecdotes, motivation and repeated points. When the chapter teaches many things, `major` items come first and `minor` ones fill what is left.

## The card

`frameworks`: `[swiftui]`, `[uikit]`, `[swiftui, uikit]` or `[]`. List a framework if the chapter shows its code or discusses its API names. Product tours, process chapters and narrative chapters usually have `[]`.

**Summary:** one paragraph, 3 to 5 sentences. Say what the chapter teaches, which APIs or features it centers on, and what it assumes the reader knows. No citations. Not "this chapter covers"; start with the subject.

**Three Key Takeaways:**

- The chapter has takeaways (the skeleton shows three numbered placeholders): paraphrase the book's three takeaways in the book's order, one line each. Replace the placeholder text, keep the citation at the end, and point it at the page where that item appears in the chapter (never earlier than the page shown in the skeleton).
- The chapter has none (skeleton starts with "The chapter has no takeaways section."): finish that sentence, either `…; the points below come from its TL;DR.` (Design chapters end with a section "The TL;DR") or `…; the points below are its main ideas.` Then list 1 to 5 points, one line each, each ending with one citation. For Journal chapters, make them the chapter's most useful points.

**Notes** (optional section, add it between the section map and "Derived pages" only if something belongs there): clashes between text and images, content that only works with an image, places where the chapter contradicts itself or another chapter you happen to know it contradicts, printed typos that change meaning. Bullets, each with a citation. Delete the section if you have nothing.

## The digest

One JSON file. Field details are in the schema; this is what goes in and how much.

| Field | What belongs in it | Typical size |
|---|---|---|
| `shape` | The one value that fits the whole chapter best (see schema). | 1 |
| `frameworks` | Same list as the card. | 0–2 |
| `concepts` | Features, techniques, design ideas and tasks the chapter teaches, named the way an agent would search for them ("Dynamic Type", "Context menu previews", "Loading states"). `major` if it has its own section or fills most of the chapter, else `minor`. `gist` is one sentence that says what the thing is or does. | 3–15 |
| `apis` | Identifiers the chapter really teaches: what they are for and what to do with them. A type that the chapter builds on, a modifier it demonstrates, a notification it handles, a launch argument or command. Spell the name as the chapter does, without arguments. If only a typo or truncated spelling occurs in the text, use it as printed and say so in `note`. In a Journal or other tips chapter, every command, subcommand, flag and key the chapter shows is an entry (`minor` if it gets one line); the wiki will turn them into tip pages. | 0–25 |
| `mentions` | Names that appear only in passing: a framework in a list, a product, a related API. No page needed. | 0–25 |
| `rules` | What a coding agent should do, avoid or check, one rule each, specific enough to act on. `do`/`dont` for plain directives, `if-then` for `If X, do Y.`, `fact` for numbers, limits and constraints, `test` for how to verify (tools, settings, checks). Include every item in a Tips section; the three takeaways alone are not enough. | about one per 1–2 pages |
| `code_patterns` | Samples worth reusing: what each one shows (not the code), the framework, the pages. Merge near-identical samples. A SwiftUI sample and its UIKit twin are one pattern with `both`. | 0–15 |
| `references` | Other chapters the text itself points to: "covered in the chapter on…", "as we saw earlier", "in Book Three", a named API or feature the book says it covers elsewhere. Map the pointer to an id with `uv run tools/ingest.py ids`. Never guess from a chapter title; you have not read the other chapters. `pages` is where the pointer appears, `why` says what it points to. If the text points nowhere, leave the list empty. | 0–8 |
| `synonyms` | Other words an agent might search for: informal names, older names, abbreviations, accessibility settings written differently in the UI and in code. | 0–10 |
| `version_sensitive` | See below. | 0–10 |

### Version-sensitive claims

The book is from May 2025 (iOS 18). Phase 7 checks each item against current Apple documentation, so record what the book claims, not whether it is true now. Include:

- anything the book ties to an iOS version ("iOS 17 added…", "available since iOS 16", "works on iOS 15 and later");
- deprecation or replacement advice, and APIs the book calls old or new;
- the appearance and behavior of navigation bars, tab bars, toolbars, sheets, materials, blur, transparency, large titles and other system chrome (iOS 26 redesigned these as Liquid Glass; use `high`);
- Siri, Shortcuts and App Intents (`high`);
- numbers that Apple may change: limits, sizes, quotas, counts, timeouts;
- Xcode, Simulator and Settings paths and menu names;
- App Store, TestFlight and review rules.

`risk`: `high` = likely changed by iOS 26; `medium` = tied to an older iOS version and may have changed; `low` = version-specific but probably stable. `ios` is the version the book names, or `null`. Do not guess a risk to look careful: a chapter on pure design principles may have none.

### Page ranges in the digest

Every `pages` array is `[page]` or `[first, last]` and lies inside the chapter. Use the narrowest range that covers the item. Tip: when a section has no better locator, give the page of its heading.

## Size

`prep` prints a target for the digest in bytes (the check measures the canonical layout, not your whitespace). The limit is 30% above it. If you are over, drop the least useful items (passing mentions, minor concepts, redundant rules) rather than shortening every field. Never drop a `version_sensitive` item to save space: Phase 7 relies on that list and each entry is small. Going over the target by up to 30% is fine when the chapter teaches that much; the warning is not an error.

## Self-check before you finish

- Could an agent that reads only your digest tell which topics the chapter owns, which APIs it teaches, and what to do or avoid? If a rule needs the chapter to be understood, rewrite it.
- Did you cover every section listed in the card's section map? A section with nothing in `concepts`, `rules` or `apis` should be a section that has nothing actionable.
- Is every API name spelled as in the chapter, and every page inside the chapter?
- Did you copy sentences? Paraphrase them.
