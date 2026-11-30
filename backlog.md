# Backlog

What the wiki is missing, open questions, and claims nobody has verified yet. `uv run tools/wiki.py build` regenerates the **Gaps** block. The sections after it are curated by hand.

## Gaps

<!-- generated:backlog -->
<!-- /generated:backlog -->

## Open questions

- **Hyperlink targets.** The PDF has 11 external link annotations on 7 pages (for example p. 1058: "here" links to the Spend-Stack sample repository on GitHub). `tools/extract.py` keeps the link text and drops the target. Decide before the 1.5 freeze whether to emit `[text](url)`. Raised in the 1.3 visual QA.
- **Should `raw/image-alt.yaml` be committed?** `tools/extract.py` was written to read it as a committed file, so alt text survives a rebuild. Phase 1.4 produced 362 KB, of which about 196 KB are transcriptions: the text of 472 slides and screenshots, written out. That is the book's content, which AGENTS.md rule 4 keeps out of git. Options: (a) commit it as designed; (b) gitignore it and keep a local copy, like `raw/chapters/`; (c) split it: commit class and alt text (our own words), keep the transcriptions local. Recommended: (c), which needs a small change in `describe_images.py merge` and `extract.py`. Until decided, do not `git add` the file. Raised in 1.4.
- **293 ui-screenshots were not re-checked.** The 1.4 verification pass re-read all 140 diagrams and code screenshots (7 had a defect) and a random 15% of the 345 ui-screenshots (3 of 52 had one). Expect about 15 small slips in the other 293 (a dropped row, a misread word, an arrow pointing at the wrong element). `uv run tools/describe_images.py verify-prep` can be pointed at them if it matters; a wiki page that quotes an image should still cite the page, so the 6.2 faithfulness check will catch the rest.

- **Phase 3 reading budget.** The plan assumed Fable could hold the book's inventory in about 150k tokens. The 106 cards and digests come to about 258k (cards 72k, digests 185k). Decide in Phase 3 whether to read digests first and open cards on demand, or to read in batches by book.
- **`a11y-assistive-access` is empty.** The book's chapter on Assistive Access has no text about it (p. 355 is a bare heading, p. 356 holds the SwiftUI and UIKit takeaways). Phase 3 should not plan a page for it; check whether the manifest should cover Assistive Access from Apple's documentation in a `## Since the book` section instead.
- **Book defects live in the cards.** 86 of 106 source cards have a Notes section listing clashes between the book's text, code and images, and printed typos. They are not copied here. Phase 6.2 should read them before it judges a page unfaithful.
- **Digests are only checked for form.** `ingest.py check` verifies pages, API names, copying and size. It does not check that a rule means what the book says. Phase 6.2 covers that; sample the 56 `high`-risk version-sensitive items first.
- **Digests trimmed to fit.** `design-bars` dropped three minor rules to stay under its limit (drop a redundant title, a segmented control in the toolbar, the search bar placeholder; chapter pp. 469-492). Other agents report only warnings, so treat the digest as a selection and read the raw chapter when a page needs more.

## Where the book's images contradict its text

Found while describing the images in 1.4. Descriptions follow the image; wiki pages should follow the book's text and mention the clash only when it changes the advice.

| Page | Text says | Image shows |
|---|---|---|
| 54 | Navigating top to bottom takes 16 swipes | 12 squares in 3 rows of 4 |
| 141 | The text view has six lines | The labels run 2–8, seven numbers |
| 226 | The stack turns horizontal at accessibility sizes | The preview and code show a vertical stack |
| 311 | The arrow runs left to right through time | Status bar times read 10:52 on the left, 10:51 on the right |
| 569 | Three fingers | Title, caption and circles say two |
| 824 | "Undo Add Pizza" | "Undo Add Fries" |
| 859, 865 | A sequence meant to show the best experience; the selected segment matches the numbers | Bad is selected in phones 2 and 3; the selected segment and numbers do not match |
| 895 | `-UIFocusLookDebuggerEnabled` | `-UIFocusLoopDebuggerEnabled` (the page also has a leftover "NEXT: make images, do the rest.") |
| 914 | A Messages example | A Safari handoff prompt |
| 1241 | Force, Orientation | The picture labels them Pressure, Azimuth |

Printed typos inside images stay as printed: "assisstive" (p. 20), "Frame Buffeers" (p. 654), "Cupterino" (p. 713), "anove" (p. 837), "Gauthier" against "Gauithier" in the text (p. 447).

## Unverified currency checks

<!-- Version-sensitive claims that couldn't be checked against current Apple documentation. -->

Phase 2 collected 400 version-sensitive claims (56 high, 212 medium, 132 low) in the `version_sensitive` field of `meta/digests/*.json`. Phase 7 reads them from there; they are not copied into this file.

## Missing pages

<!-- Pages that writers noticed are missing from the manifest. Don't create them; list them here with the citing chapter. -->
