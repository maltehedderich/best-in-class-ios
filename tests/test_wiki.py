"""Tests for tools/wiki.py: a tiny valid repository, then one change per lint rule.

    uv run --with pytest --with pyyaml pytest tests/

`good_repo` writes a two-chapter book, a six-page manifest and six pages that lint clean. Each test
changes one thing and checks the finding it should cause.
"""
from __future__ import annotations

import contextlib
import io
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import wiki

TOC = """\
pdf: x.pdf
pages: 50
books:
- key: a11y
  title: "Book One: Accessibility"
  pages: [1, 50]
  chapters:
  - {id: a11y-one, title: One, pages: [1, 30]}
  - {id: a11y-two, title: Two, pages: [30, 50]}
"""

MANIFEST = """\
version: 1
book: x.pdf
pilot: [accessibility]
clusters:
- id: core
  title: Core
  domains: [accessibility]
  pages:
  - slug: accessibility
    type: hub
    title: Accessibility
    summary: "Map of the accessibility pages."
    aliases: [a11y]
    sources: [a11y-one pp.16-18]
    links: [voiceover, uiaccessibilityaction, make-a-thing-accessible, accessibility-audit-checklist, screen-curtain]
  - slug: voiceover
    type: topic
    title: VoiceOver
    summary: "Turn on VoiceOver to test every screen."
    aliases: [Screen reader]
    frameworks: [swiftui]
    sources: [a11y-one pp.16-20, a11y-two p.35]
    links: [uiaccessibilityaction]
  - slug: uiaccessibilityaction
    type: api
    title: UIAccessibilityAction
    summary: "Attach a custom action to an element."
    aliases: [UIAccessibilityAction]
    frameworks: [uikit]
    sources: [a11y-two pp.35-40]
    links: [voiceover]
  - slug: make-a-thing-accessible
    type: playbook
    title: Make a thing accessible
    summary: "Label it, then test it with VoiceOver."
    aliases: [accessible thing, thing accessibility]
    sources: [a11y-one pp.16-30]
    links: [voiceover]
  - slug: accessibility-audit-checklist
    type: checklist
    title: Accessibility audit checklist
    summary: "Checks for labels and traits."
    aliases: [audit, accessibility review]
    sources: [a11y-one pp.16-30]
    links: [voiceover]
  - slug: screen-curtain
    type: tool
    title: Screen Curtain
    summary: "Blank the screen to test by ear."
    aliases: [screen curtain]
    sources: [a11y-two pp.35-40]
    links: [voiceover]
"""

FM = """\
---
type: {type}
title: {title}
summary: {summary}
aliases: [{aliases}]
domains: [accessibility]
frameworks: [{frameworks}]
platforms: [iphone, ipad]
sources: [{sources}]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---
"""


def fm(slug: str, typ: str, title: str, summary: str, aliases: str, sources: str, frameworks: str = "") -> str:
    return FM.format(type=typ, title=title, summary=summary, aliases=aliases, sources=sources, frameworks=frameworks)


PAGES = {
    "accessibility": fm("accessibility", "hub", "Accessibility", "Map of the accessibility pages.", "a11y",
                        "a11y-one pp.16-18") + """
# Accessibility

The book treats accessibility as part of every feature. [@a11y-one p.16]

## Start here

| If you need to… | Read |
|---|---|
| test with VoiceOver | [VoiceOver](voiceover.md) |

## Pages

- [VoiceOver](voiceover.md) · [UIAccessibilityAction](uiaccessibilityaction.md)
- [Make a thing accessible](make-a-thing-accessible.md)
- [Audit checklist](accessibility-audit-checklist.md)
- [Screen Curtain](screen-curtain.md)

## Principles

- Test with the real tools. [@a11y-one p.17]

## Related

- [VoiceOver](voiceover.md): the screen reader
""",
    "voiceover": fm("voiceover", "topic", "VoiceOver", "Turn on VoiceOver to test every screen.", "Screen reader",
                    "a11y-one pp.16-20, a11y-two p.35", "swiftui") + """
# VoiceOver

VoiceOver reads the screen aloud. [@a11y-one p.16]

## Rules

- Turn it on for every screen you build. [@a11y-one p.17]
- If an element has no label → add one. [@a11y-one pp.18-19]

## Implementation

### SwiftUI

Label the image. [@a11y-two p.35]

```swift
// Adapted from [@a11y-two p.35]
Image("star").accessibilityLabel("Favorite")
```

## Related

- [UIAccessibilityAction](uiaccessibilityaction.md): custom actions
""",
    "uiaccessibilityaction": fm("uiaccessibilityaction", "api", "UIAccessibilityAction",
                                "Attach a custom action to an element.", "UIAccessibilityAction",
                                "a11y-two pp.35-40", "uikit") + """
# UIAccessibilityAction

An action shows up in the VoiceOver actions menu. [@a11y-two p.35]

## When to use

- If a control needs a second gesture → add an action. [@a11y-two p.36]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `UIAccessibilityAction` | class | Names an action | [@a11y-two p.36] |

## Example

```swift
let action = UIAccessibilityCustomAction(name: "Archive") { _ in true }
```

## Related

- [VoiceOver](voiceover.md): when to add one
""",
    "make-a-thing-accessible": fm("make-a-thing-accessible", "playbook", "Make a thing accessible",
                                  "Label it, then test it with VoiceOver.", "accessible thing, thing accessibility",
                                  "a11y-one pp.16-30") + """
# Make a thing accessible

Label it, then test it. [@a11y-one p.16]

## Steps

1. **Add a label.** Every control needs one. [@a11y-one p.18] See [VoiceOver](voiceover.md).
2. **Test it.** Swipe through the screen. [@a11y-one p.19] See [VoiceOver](voiceover.md).

## Done when

- VoiceOver reads every element.

## Related

- [VoiceOver](voiceover.md): the screen reader
""",
    "accessibility-audit-checklist": fm("accessibility-audit-checklist", "checklist", "Accessibility audit checklist",
                                        "Checks for labels and traits.", "audit, accessibility review",
                                        "a11y-one pp.16-30") + """
# Accessibility audit checklist

Run it against a screen. [@a11y-one p.16]

## How to use

Go through the items in order.

## Checks

### Labels

- [ ] Every image-only button has a label. [@a11y-one p.18] → [VoiceOver](voiceover.md)

## Related

- [VoiceOver](voiceover.md): the screen reader
""",
    "screen-curtain": fm("screen-curtain", "tool", "Screen Curtain", "Blank the screen to test by ear.",
                         "screen curtain", "a11y-two pp.35-40") + """
# Screen Curtain

Screen Curtain blanks the display. [@a11y-two p.35]

## When to use

- If you want to test by ear → turn it on. [@a11y-two p.36]

## Usage

```bash
# Toggle with three fingers
xcrun simctl ui booted appearance dark
```

| Gesture | What it does | Page |
|---|---|---|
| Triple tap with three fingers | Toggles it | [@a11y-two p.37] |

## Related

- [VoiceOver](voiceover.md): the screen reader
""",
}

COPIED = ("when voiceover is running every swipe moves to the next element and the screen reader announces its "
          "label then its value then its traits and finally its hint before the user lifts a finger again")

# what chapter two prints: the API and the command the pages' snippets use
TWO_CODE = """\
```swift
Image("star").accessibilityLabel("Favorite")
let action = UIAccessibilityCustomAction(name: "Archive") { _ in true }
```

```bash
xcrun simctl ui booted appearance dark
```
"""


def raw_chapter(cid: str, lo: int, hi: int, extra: str = "", at: int = 20) -> str:
    out = [f"---\nid: {cid}\n---\n"]
    for n in range(lo, hi + 1):
        out.append(f'<a id="p{n}"></a>\nFiller text for page {n} about UIAccessibilityAction.\n')
        if n == at:
            out.append(extra)
    return "\n".join(out)


@pytest.fixture
def root(tmp_path: Path) -> Path:
    (tmp_path / "raw/chapters").mkdir(parents=True)
    (tmp_path / "meta").mkdir()
    (tmp_path / "sources").mkdir()
    (tmp_path / "wiki").mkdir()
    (tmp_path / "raw/toc.yaml").write_text(TOC)
    (tmp_path / "meta/manifest.yaml").write_text(MANIFEST)
    (tmp_path / "raw/chapters/a11y-one.md").write_text(raw_chapter("a11y-one", 1, 30, COPIED + ".\n"))
    (tmp_path / "raw/chapters/a11y-two.md").write_text(raw_chapter("a11y-two", 30, 50, TWO_CODE, at=35))
    for cid, title in (("a11y-one", "One"), ("a11y-two", "Two")):
        (tmp_path / "sources" / f"{cid}.md").write_text(
            f"# {title}\n\n## Derived pages\n\n<!-- generated:derived -->\n<!-- /generated:derived -->\n")
    for slug, text in PAGES.items():
        (tmp_path / "wiki" / f"{slug}.md").write_text(text)
    return tmp_path


def run(root: Path, *, complete: bool = False, only: set[str] | None = None) -> list[tuple[str, str, int, str]]:
    repo = wiki.Repo(root)
    with contextlib.redirect_stdout(io.StringIO()):
        repo.build()
        repo.lint(complete, only)
    return repo.f.items


def edit(root: Path, slug: str, old: str, new: str) -> None:
    path = root / "wiki" / f"{slug}.md"
    text = path.read_text()
    assert old in text, f"{old!r} not in {slug}"
    path.write_text(text.replace(old, new, 1))


def hits(items, level: str, needle: str, rel: str | None = None) -> list[tuple[str, str, int, str]]:
    return [it for it in items if it[0] == level and needle in it[3] and (rel is None or it[1] == rel)]


def errors(items) -> list[str]:
    return [f"{it[1]}:{it[2]}: {it[3]}" for it in items if it[0] == "error"]


# ---------------------------------------------------------------- the baseline

def test_good_repo_is_clean(root):
    items = run(root, complete=True)
    assert [it for it in items] == []


def test_empty_wiki_runs(root):
    for p in (root / "wiki").glob("*.md"):
        p.unlink()
    items = run(root)
    assert errors(items) == []
    assert hits(items, "warning", "6 of 6 manifest pages are not written yet")


def test_complete_makes_missing_pages_errors(root):
    (root / "wiki/screen-curtain.md").unlink()
    items = run(root, complete=True)
    assert hits(items, "error", "manifest page is not written", "wiki/screen-curtain.md")
    assert not hits(run(root), "error", "manifest page is not written")


# ---------------------------------------------------------------- frontmatter

@pytest.mark.parametrize("old,new,needle", [
    ("summary: Turn on VoiceOver to test every screen.\n", "", "missing frontmatter field `summary`"),
    ("currency: unchecked\n", "currency: unchecked\nrelated: [x]\n", "unknown frontmatter field `related`"),
    ("type: topic", "type: api", "`type` is `api`, the manifest says `topic`"),
    ("title: VoiceOver", "title: Voice Over", "`title` is `Voice Over`"),
    ("aliases: [Screen reader]", "aliases: [Screen reader, Narrator]", "`aliases` differs from the manifest (extra Narrator)"),
    ("sources: [a11y-one pp.16-20, a11y-two p.35]", "sources: [a11y-one pp.16-20]", "`sources` differs from the manifest (missing a11y-two p.35)"),
    ("last_reviewed: 2026-11-30", "last_reviewed: YYYY-MM-DD", "`last_reviewed` must be a date"),
    ("status: draft", "status: done", "`status` is `done`"),
    ("currency: unchecked", "currency: fresh", "`currency` is `fresh`"),
    ("domains: [accessibility]", "domains: [accessibility, cooking]", "unknown value `cooking`"),
    ("currency: unchecked", "currency: current", "`currency: current` needs `currency_checked"),
    ("summary: Turn on VoiceOver to test every screen.", "summary: Turn on VoiceOver to test each screen.",
     "`summary` differs from the manifest; when you sharpen it, change the manifest entry to the same text"),
])
def test_frontmatter_errors(root, old, new, needle):
    edit(root, "voiceover", old, new)
    assert hits(run(root), "error", needle, "wiki/voiceover.md"), errors(run(root))


def test_summary_is_compared_after_collapsing_whitespace(root):
    edit(root, "voiceover", "summary: Turn on VoiceOver to test every screen.",
         'summary: "Turn on  VoiceOver to\\ttest every screen. "')
    assert errors(run(root)) == []


def test_long_summary_and_describing_summary(root):
    edit(root, "voiceover", "summary: Turn on VoiceOver to test every screen.", "summary: " + "x" * 201)
    assert hits(run(root), "error", "`summary` has 201 characters")
    edit(root, "voiceover", "summary: " + "x" * 201, "summary: This page covers VoiceOver.")
    assert hits(run(root), "warning", "describes the page")


def test_currency_rules(root):
    edit(root, "voiceover", "currency: unchecked", "currency: updated\ncurrency_checked: 2026-11-30")
    assert hits(run(root), "error", "needs a `## Since the book` section")
    edit(root, "voiceover", "## Related", "## Since the book\n\n- **iOS 26:** New. ([Apple: x](https://developer.apple.com/x), checked 2026-11-30)\n\n## Related")
    assert errors(run(root)) == []
    edit(root, "voiceover", "currency: updated", "currency: superseded")
    assert hits(run(root), "error", "needs the callout")
    edit(root, "voiceover", "# VoiceOver\n", "# VoiceOver\n\n> **Superseded.** Gone. See [Since the book](#since-the-book).\n")
    assert errors(run(root)) == []


def test_current_page_may_carry_only_book_gap_bullets(root):
    since = "## Since the book\n\n- **Book gap:** The API is `x`. ([Apple: x](https://developer.apple.com/x), checked 2026-11-30)\n\n## Related"
    edit(root, "voiceover", "currency: unchecked", "currency: current\ncurrency_checked: 2026-11-30")
    edit(root, "voiceover", "## Related", since)
    assert errors(run(root)) == [] and not hits(run(root), "warning", "Since the book")
    edit(root, "voiceover", "- **Book gap:**", "- **iOS 26:** Changed.\n- **Book gap:**")
    assert hits(run(root), "error", "with a `## Since the book` bullet that reports a change")


def test_since_bullets_need_source_and_date(root):
    edit(root, "voiceover", "## Related", "## Since the book\n\n- **iOS 26:** New, no source.\n\n## Related")
    items = run(root)
    assert hits(items, "error", "need an Apple source link and `checked YYYY-MM-DD`")
    assert hits(items, "warning", "set `currency` after a check")


# ---------------------------------------------------------------- structure

def test_template_comment_left_in(root):
    edit(root, "voiceover", "## Rules\n", "## Rules\n<!-- Rules go here. -->\n")
    assert hits(run(root), "error", "template comment left in")


def test_sections(root):
    edit(root, "voiceover", "## Implementation", "## Notes")
    assert hits(run(root), "error", "`## Notes` is not a section of a topic page")
    edit(root, "voiceover", "## Notes", "## Implementation")
    edit(root, "voiceover", "## Rules", "## Pitfalls\n\n- Never skip it. [@a11y-one p.16]\n\n## Rules")
    assert hits(run(root), "error", "`## Rules` is out of order")


def test_missing_required_section_and_related_last(root):
    edit(root, "uiaccessibilityaction", "## Example", "## Gotchas")
    items = run(root)
    assert hits(items, "error", "missing section `## Example`")
    edit(root, "uiaccessibilityaction", "## Gotchas", "## Example")
    edit(root, "voiceover", "## Related", "## How to test\n\n- Use it. [@a11y-one p.16]\n\n## Related")
    assert errors(run(root)) == []
    edit(root, "voiceover", "## How to test", "## Related\n\n- [UIAccessibilityAction](uiaccessibilityaction.md): x\n\n## How to test")
    assert hits(run(root), "error", "appears twice")


def test_related_must_be_last(root):
    edit(root, "voiceover", "## Related\n\n- [UIAccessibilityAction](uiaccessibilityaction.md): custom actions\n",
         "## Related\n\n- [UIAccessibilityAction](uiaccessibilityaction.md): custom actions\n\n## Pitfalls\n\n- Do not. [@a11y-one p.16]\n")
    assert hits(run(root), "error", "`## Related` must be the last section")


def test_empty_section_warns(root):
    edit(root, "voiceover", "## Implementation", "## How it works\n\n## Implementation")
    assert hits(run(root), "warning", "`## How it works` is empty")


def test_line_limit(root):
    edit(root, "voiceover", "## Related", "\n".join(f"- Rule {i}. [@a11y-one p.16]" for i in range(150)) + "\n\n## Related")
    assert hits(run(root), "error", "limit 150")


def test_since_section_does_not_count_toward_the_line_limit(root):
    filler = "\n".join(f"- Rule {i}. [@a11y-one p.16]" for i in range(140 - len((root / "wiki/voiceover.md").read_text().splitlines())))
    since = "\n".join(f"- **iOS 26:** Change {i}. ([Apple: X](https://developer.apple.com/x), checked 2026-12-01)" for i in range(15))
    edit(root, "voiceover", "## Related", filler + "\n\n## Since the book\n\n" + since + "\n\n## Related")
    out = run(root)
    assert not hits(out, "error", "limit 150") and not hits(out, "error", "limit 20")


def test_since_section_limit(root):
    since = "\n".join(f"- **iOS 26:** Change {i}. ([Apple: X](https://developer.apple.com/x), checked 2026-12-01)" for i in range(25))
    edit(root, "voiceover", "## Related", "## Since the book\n\n" + since + "\n\n## Related")
    assert hits(run(root), "error", "limit 20")


def test_unclosed_fence(root):
    edit(root, "voiceover", 'accessibilityLabel("Favorite")\n```\n', 'accessibilityLabel("Favorite")\n')
    assert hits(run(root), "error", "code fence is never closed")


def test_info_string_line_inside_a_fence_is_content(root):
    edit(root, "voiceover", "```swift\n// Adapted", "```swift\n```swift\n// Adapted")
    assert not hits(run(root), "error", "code fence")


def test_heading_inside_a_fence_is_not_a_section(root):
    # screen-curtain's bash fence holds `# Toggle with three fingers`: a comment, not a heading
    assert errors(run(root)) == []


def test_h1_must_repeat_the_title(root):
    edit(root, "voiceover", "# VoiceOver\n\nVoiceOver reads", "# Something else\n\nVoiceOver reads")
    assert hits(run(root), "error", "must repeat the title")


# ---------------------------------------------------------------- citations

@pytest.mark.parametrize("cite,needle", [
    ("[@a11y-one p.17 x]", "malformed citation"),
    ("[@a11y-one 17]", "malformed citation"),
    ("[@a11y-nine p.17]", "unknown chapter id `a11y-nine`"),
    ("[@a11y-one p.40]", "pages leave the chapter"),
    ("[@a11y-one pp.19-17]", "range runs backwards"),
    ("[@a11y-one pp.17-17]", "write a single page as `p.17`"),
    ("[@a11y-one p.25]", "p.25 is not in the page's `sources`"),
    ("[@a11y-one pp.19-22]", "pp.21-22 is not in the page's `sources`"),
])
def test_citation_errors(root, cite, needle):
    edit(root, "voiceover", "[@a11y-one p.17]", cite)
    assert hits(run(root), "error", needle, "wiki/voiceover.md"), errors(run(root))


def test_citation_in_code_comment_counts(root):
    edit(root, "voiceover", "// Adapted from [@a11y-two p.35]", "// Adapted from [@a11y-two p.50]")
    assert hits(run(root), "error", "p.50 is not in the page's `sources`")


def test_multi_chapter_citation(root):
    edit(root, "voiceover", "[@a11y-one p.17]", "[@a11y-one p.17; @a11y-two p.35]")
    assert errors(run(root)) == []
    edit(root, "voiceover", "[@a11y-one p.17; @a11y-two p.35]", "[@a11y-one p.17; @a11y-two p.36]")
    assert hits(run(root), "error", "p.36 is not in the page's `sources`")


def test_page_without_citations(root):
    path = root / "wiki/voiceover.md"
    import re
    path.write_text(re.sub(r" \[@[^\]]*\]", "", path.read_text()))
    assert hits(run(root), "error", "the page cites nothing")


def test_unused_source_warns(root):
    edit(root, "voiceover", "[@a11y-two p.35]", "[@a11y-one p.18]")
    edit(root, "voiceover", "[@a11y-two p.35]", "[@a11y-one p.18]")
    assert hits(run(root), "warning", "source `a11y-two p.35` is cited nowhere")


def test_uncited_items_warn(root):
    edit(root, "voiceover", "- Turn it on for every screen you build. [@a11y-one p.17]", "- Turn it on for every screen you build.")
    items = run(root)
    assert hits(items, "warning", "1 item(s) without a citation", "wiki/voiceover.md")
    edit(root, "voiceover", "## Rules\n", "## Rules\n\n> Source: [@a11y-one pp.16-20]\n")
    assert not hits(run(root), "warning", "without a citation")


def test_uncited_items_under_how_to_test_and_examples_warn(root):
    edit(root, "voiceover", "## Related", "## How to test\n\n- Turn the screen off and use the app.\n\n## Related")
    assert hits(run(root), "warning", "1 item(s) without a citation", "wiki/voiceover.md")
    edit(root, "voiceover", "- Turn the screen off and use the app.", "- Turn the screen off and use the app. [@a11y-one p.17]")
    assert not hits(run(root), "warning", "without a citation")


def test_uncited_table_row_warns(root):
    edit(root, "uiaccessibilityaction", " [@a11y-two p.36] |\n\n## Example", " nothing |\n\n## Example")
    assert hits(run(root), "warning", "without a citation", "wiki/uiaccessibilityaction.md")


TABLE = "| Setting | Effect |\n|---|---|\n| Speaking rate | Slower speech |\n| Pitch | Lower voice{cite} |\n"


def add_how_it_works(root: Path, body: str) -> None:
    edit(root, "voiceover", "## Implementation", f"## How it works\n\n{body}\n## Implementation")


def test_uncited_row_under_how_it_works_warns(root):
    add_how_it_works(root, "VoiceOver has settings.\n\n" + TABLE.format(cite=" [@a11y-one p.17]"))
    found = hits(run(root), "warning", "1 item(s) without a citation, at line", "wiki/voiceover.md")
    assert found and found[0][2] == line_of(root, "voiceover", "| Speaking rate")


def test_rows_with_their_own_citation_pass(root):
    add_how_it_works(root, TABLE.format(cite=" [@a11y-one p.17]").replace("Slower speech", "Slower speech [@a11y-one p.17]"))
    assert not hits(run(root), "warning", "without a citation")


@pytest.mark.parametrize("intro", [
    "The settings, as the book lists them [@a11y-one p.17]:\n\n",
    "The settings, as the book lists them [@a11y-one p.17]:\n",                 # no blank line before the table
    "The settings [@a11y-one p.17]:\n<!-- note -->\n\n",                         # a comment is not a line of text
])
def test_rows_rest_on_the_cited_sentence_that_introduces_the_table(root, intro):
    add_how_it_works(root, intro + TABLE.format(cite=""))
    assert not hits(run(root), "warning", "without a citation")


@pytest.mark.parametrize("intro", [
    "The settings [@a11y-one p.17]:\n\nThey change speech.\n\n",                 # the nearest line has no citation
    "The settings [@a11y-one p.17]:\n\n### Speech\n\n",                          # a heading in between
    "The settings [@a11y-one p.17]:\n\n```text\nrate\n```\n\n",                  # a code block in between
    "- Settings change speech. [@a11y-one p.17]\n\n",                            # a list item is no lead
    "Two tables [@a11y-one p.17]:\n\n| A |\n|---|\n| a [@a11y-one p.17] |\n\n",   # the lead of the first table only
])
def test_rows_do_not_rest_on_other_lines(root, intro):
    add_how_it_works(root, intro + TABLE.format(cite=""))
    assert hits(run(root), "warning", "2 item(s) without a citation", "wiki/voiceover.md")


def test_lead_sentence_covers_symbols_and_reading_the_result(root):
    edit(root, "uiaccessibilityaction", "## Symbols\n\n", "## Symbols\n\nThe class, as printed [@a11y-two p.36]:\n\n")
    edit(root, "uiaccessibilityaction", " [@a11y-two p.36] |\n\n## Example", " nothing |\n\n## Example")
    edit(root, "screen-curtain", "## Related", "## Reading the result\n\n| You see | Meaning |\n|---|---|\n| Black | On |\n\n## Related")
    items = run(root)
    assert not hits(items, "warning", "without a citation", "wiki/uiaccessibilityaction.md")
    assert hits(items, "warning", "1 item(s) without a citation", "wiki/screen-curtain.md")
    edit(root, "screen-curtain", "## Reading the result\n\n", "## Reading the result\n\nWhat the screen shows [@a11y-two p.37]:\n\n")
    assert not hits(run(root), "warning", "without a citation")


# ---------------------------------------------------------------- links

def test_broken_links(root):
    edit(root, "voiceover", "custom actions", "custom actions, see [x](nowhere.md) and [y](../AGENTS.md)")
    items = run(root)
    assert hits(items, "error", "`nowhere` is not a page in the manifest")
    assert hits(items, "error", "broken link `../AGENTS.md`: file does not exist")


def test_broken_anchor(root):
    edit(root, "voiceover", "custom actions", "custom actions, see [x](voiceover.md#nope) and [y](#also-nope)")
    items = run(root)
    assert hits(items, "error", "`voiceover` has no such heading")
    assert hits(items, "error", "no such heading on this page")
    edit(root, "voiceover", "[x](voiceover.md#nope) and [y](#also-nope)", "[x](voiceover.md#rules) and [y](#related)")
    assert errors(run(root)) == []


def test_raw_chapter_links(root):
    edit(root, "voiceover", "custom actions", "custom actions, [full](../raw/chapters/a11y-one.md#p18)")
    assert errors(run(root)) == []
    edit(root, "voiceover", "#p18)", "#p40)")
    assert hits(run(root), "error", "`a11y-one` is pp.1-30")
    edit(root, "voiceover", "a11y-one.md#p40", "a11y-nine.md#p18")
    assert hits(run(root), "error", "unknown chapter `a11y-nine`")


def test_raw_links_are_fine_where_raw_is_not_built(root):
    for p in (root / "raw/chapters").glob("*.md"):
        p.unlink()
    edit(root, "voiceover", "custom actions", "custom actions, [full](../raw/chapters/a11y-one.md#p18)")
    assert errors(run(root)) == []


def test_link_to_unwritten_planned_page_is_a_warning(root):
    (root / "wiki/screen-curtain.md").unlink()
    items = run(root)
    assert errors(items) == []
    assert hits(items, "warning", "links to 1 planned page(s) not written yet: screen-curtain", "wiki/accessibility.md")


def test_planned_link_missing(root):
    edit(root, "voiceover", "- [UIAccessibilityAction](uiaccessibilityaction.md): custom actions", "- Nothing here.")
    assert hits(run(root), "error", "the manifest plans a link to `uiaccessibilityaction`")


def test_hub_must_list_its_domain(root):
    edit(root, "accessibility", "- [Screen Curtain](screen-curtain.md)\n", "")
    assert hits(run(root), "error", "the hub misses 1 page(s) of its domain: screen-curtain")


def test_orphan_warns_but_not_for_hubs(root):
    edit(root, "accessibility", "- [Screen Curtain](screen-curtain.md)\n", "")
    items = run(root)
    assert hits(items, "warning", "orphan", "wiki/screen-curtain.md")
    assert not hits(items, "warning", "orphan", "wiki/accessibility.md")


def test_external_link_outside_since_warns(root):
    edit(root, "voiceover", "custom actions", "custom actions, see [Apple](https://developer.apple.com/x)")
    assert hits(run(root), "warning", "external link")


def test_related_without_links_warns(root):
    edit(root, "make-a-thing-accessible", "- [VoiceOver](voiceover.md): the screen reader\n", "- Nothing.\n")
    assert hits(run(root), "warning", "`## Related` has no links")


# ---------------------------------------------------------------- the manifest and wiki/

def test_page_not_in_manifest(root):
    (root / "wiki/extra.md").write_text(PAGES["screen-curtain"])
    assert hits(run(root), "error", "not a page of meta/manifest.yaml", "wiki/extra.md")


def test_manifest_errors_show_up_in_lint(root):
    (root / "meta/manifest.yaml").write_text(MANIFEST.replace("links: [voiceover]\n  - slug: make", "links: [nope]\n  - slug: make"))
    assert hits(run(root), "error", "link `nope` is not a page in the manifest", "meta/manifest.yaml")


@pytest.mark.parametrize("old,new,needle", [
    ("aliases: [accessible thing, thing accessibility]", "aliases: [accessible thing]",
     "make-a-thing-accessible: a playbook needs at least 2 aliases"),
    ("    aliases: [audit, accessibility review]\n", "", "accessibility-audit-checklist: a checklist needs at least 2 aliases"),
])
def test_playbooks_and_checklists_need_two_aliases(root, old, new, needle):
    (root / "meta/manifest.yaml").write_text(MANIFEST.replace(old, new))
    items = run(root)
    assert hits(items, "error", needle, "meta/manifest.yaml")
    assert not hits(items, "error", "voiceover: a ")        # a topic with one alias is fine


# ---------------------------------------------------------------- the book's text

def test_copied_text_is_an_error(root):
    edit(root, "voiceover", "VoiceOver reads the screen aloud.", f"VoiceOver reads the screen aloud: {COPIED}.")
    assert hits(run(root), "error", "words in a row are copied")


def test_quoted_text_is_allowed(root):
    edit(root, "voiceover", "VoiceOver reads the screen aloud.", f'VoiceOver reads the screen aloud: "{COPIED}".')
    assert not hits(run(root), "error", "copied") and not hits(run(root), "warning", "copied")


def test_copy_check_is_skipped_without_raw(root):
    for p in (root / "raw/chapters").glob("*.md"):
        p.unlink()
    edit(root, "voiceover", "VoiceOver reads the screen aloud.", f"VoiceOver reads the screen aloud: {COPIED}.")
    assert errors(run(root)) == []


def test_copy_in_code_is_allowed(root):
    # code fences are not prose: a snippet may match the book
    edit(root, "voiceover", 'Image("star")', f'Image("{COPIED}")')
    assert errors(run(root)) == []


def line_of(root: Path, slug: str, needle: str) -> int:
    lines = (root / "wiki" / f"{slug}.md").read_text().split("\n")
    return next(i + 1 for i, text in enumerate(lines) if needle in text)


def test_snippet_uses_api_the_book_does_not_print(root):
    edit(root, "voiceover", 'Image("star").accessibilityLabel("Favorite")', 'Picture("star").accessibilityHint("Favorite")')
    found = hits(run(root), "warning", "code uses `Picture`, `.accessibilityHint(` that the cited chapters do not print",
                 "wiki/voiceover.md")
    assert found and found[0][2] == line_of(root, "voiceover", "Picture(")
    assert errors(run(root)) == []


def test_snippet_tokens_are_whole_words_of_any_cited_chapter(root):
    # `UIAccessibilityAction` stands in chapter one, which the page cites too; `UIAccessibility` is only part of it
    edit(root, "voiceover", 'Image("star")', 'UIAccessibilityAction.self\nImage("star")')
    assert not hits(run(root), "warning", "code uses")
    edit(root, "voiceover", "UIAccessibilityAction.self", "UIAccessibility.self")
    assert hits(run(root), "warning", "code uses `UIAccessibility` that", "wiki/voiceover.md")


def test_snippet_check_ignores_comments_strings_and_other_languages(root):
    edit(root, "voiceover", 'Image("star").accessibilityLabel("Favorite")',
         'Image("star").accessibilityLabel("Favorite \\(Made.up()) .fake( Fake")  // .madeUp( Invented\n/* Ghost */')
    edit(root, "voiceover", "## Related", "```text\nInvented.output(Fake)\n```\n\n## Related")
    assert not hits(run(root), "warning", "code uses")


def test_snippet_check_reads_shell_commands(root):
    edit(root, "screen-curtain", "appearance dark", 'appearance dark --fake-flag "Quoted Words" # comment words')
    assert hits(run(root), "warning", "code uses `--fake-flag` that the cited chapters do not print", "wiki/screen-curtain.md")


def test_snippet_check_skips_stubs_and_unbuilt_raw(root):
    edit(root, "voiceover", "accessibilityLabel(", "accessibilityHint(")
    assert hits(run(root), "warning", "code uses")
    edit(root, "voiceover", "status: draft", "status: stub")
    assert not hits(run(root), "warning", "code uses")
    edit(root, "voiceover", "status: stub", "status: draft")
    for p in (root / "raw/chapters").glob("*.md"):
        p.unlink()
    assert not hits(run(root), "warning", "code uses")


# ---------------------------------------------------------------- long code blocks

def long_block(n: int, blank: int = 0) -> str:
    """A text block of `n` lines inside its fences, the last `blank` of them empty."""
    return "```text\n" + "".join(f"line {i}\n" for i in range(n - blank)) + "\n" * blank + "```\n"


def test_long_code_block_warns(root):
    edit(root, "voiceover", "## Related", long_block(21, blank=2) + "\n## Related")     # blank lines count
    found = hits(run(root), "warning", "code block has 21 lines; keep a snippet to about 15 and link the full listing",
                 "wiki/voiceover.md")
    assert found and found[0][2] == line_of(root, "voiceover", "```text")
    assert errors(run(root)) == []


def test_code_block_of_twenty_lines_is_fine(root):
    edit(root, "voiceover", "## Related", long_block(20, blank=2) + "\n## Related")
    assert not hits(run(root), "warning", "code block has")


def test_long_code_block_on_a_stub_is_skipped(root):
    edit(root, "voiceover", "## Related", long_block(30) + "\n## Related")
    edit(root, "voiceover", "status: draft", "status: stub")
    assert not hits(run(root), "warning", "code block has")


def test_unclosed_long_fence_is_only_the_fence_error(root):
    edit(root, "voiceover", "## Related", "```text\n" + "x\n" * 25 + "## Related")
    items = run(root)
    assert hits(items, "error", "code fence is never closed")
    assert not hits(items, "warning", "code block has")


# ---------------------------------------------------------------- the same code on two pages

BLOCK = "let a = 1\nlet b = 2\nlet c = 3\n"


def add_code(root: Path, slug: str, code: str) -> None:
    edit(root, slug, "## Related", f"```swift\n{code}```\n\n## Related")


def test_same_code_block_on_two_pages(root):
    add_code(root, "voiceover", BLOCK)
    add_code(root, "uiaccessibilityaction", "// Adapted\n" + BLOCK.replace("let b = 2", "let  b = 2   // two"))
    items = run(root)
    lv, lu = line_of(root, "voiceover", "let a = 1"), line_of(root, "uiaccessibilityaction", "let a = 1")
    assert hits(items, "warning", f"code at line {lv} repeats `uiaccessibilityaction` line {lu}", "wiki/voiceover.md")
    assert hits(items, "warning", f"code at line {lu} repeats `voiceover` line {lv}", "wiki/uiaccessibilityaction.md")
    assert errors(items) == []


def test_short_shared_block_is_fine(root):
    add_code(root, "voiceover", "let a = 1\nlet b = 2\n")
    add_code(root, "uiaccessibilityaction", "let a = 1\nlet b = 2\n")
    assert not hits(run(root), "warning", "repeats")


def test_shared_run_of_four_lines(root):
    # one modifier per line or chained: the same code; the blocks around the run differ
    add_code(root, "voiceover", 'let x = 1\nVStack {\nText("a").font(.title)\nText("b")\n}\n.padding()\n')
    add_code(root, "uiaccessibilityaction", 'VStack {\n    Text("a")\n        .font(.title)\n    Text("b")\n}\n.bold()\n')
    assert hits(run(root), "warning", "repeats `uiaccessibilityaction`", "wiki/voiceover.md")


def test_closing_brackets_do_not_count_toward_a_run(root):
    add_code(root, "voiceover", 'let x = 1\nVStack {\nText("a")\n}\n.padding()\n')
    add_code(root, "uiaccessibilityaction", 'let y = 2\nVStack {\nText("a")\n}\n.padding()\nlet z = 3\n')
    assert not hits(run(root), "warning", "repeats")


def test_duplicate_code_scoped_lint_compares_all_pages(root, capsys):
    add_code(root, "voiceover", BLOCK)
    add_code(root, "uiaccessibilityaction", BLOCK)
    wiki.Repo(root).lint(False, {"voiceover"})
    out = capsys.readouterr().out
    assert "wiki/voiceover.md" in out and "repeats `uiaccessibilityaction`" in out
    assert "wiki/uiaccessibilityaction.md" not in out


# ---------------------------------------------------------------- checklist items and playbook steps link the right page

def test_checklist_item_links_a_page_that_does_not_cite_it(root):
    edit(root, "accessibility-audit-checklist", "[@a11y-one p.18] → [VoiceOver]", "[@a11y-one p.25] → [VoiceOver]")
    found = hits(run(root), "warning", "the linked page(s) do not cite [@a11y-one p.25]; link the page whose sources hold it",
                 "wiki/accessibility-audit-checklist.md")
    assert found and found[0][2] == line_of(root, "accessibility-audit-checklist", "p.25")


def test_playbook_step_suggests_the_page_that_holds_the_citation(root):
    # the hub also holds p.18, but a step links the page that explains it
    edit(root, "make-a-thing-accessible", "[@a11y-one p.18] See [VoiceOver](voiceover.md)",
         "[@a11y-one p.18] See [Screen Curtain](screen-curtain.md)")
    assert hits(run(root), "warning", "do not cite [@a11y-one p.18]; link the page whose sources hold it (such as `voiceover`)",
                "wiki/make-a-thing-accessible.md")


def test_item_links_pass_on_overlap_and_skip_items_without_a_citation(root):
    edit(root, "accessibility-audit-checklist", "[@a11y-one p.18] → [VoiceOver]", "[@a11y-one pp.20-25] → [VoiceOver]")
    edit(root, "accessibility-audit-checklist", "## Related\n",
         "- [ ] Nothing cited → [VoiceOver](voiceover.md)\n- [ ] Nothing cited, nothing linked.\n\n## Related\n")
    edit(root, "accessibility-audit-checklist", "the screen reader", "the screen reader [@a11y-one p.25]")
    items = run(root)
    assert not hits(items, "warning", "linked page(s)")
    assert not hits(items, "warning", "links no topic, api or tool page")


def test_item_with_a_citation_and_no_page_link_warns(root):
    edit(root, "accessibility-audit-checklist", "## Related\n", "- [ ] Nothing linked. [@a11y-one p.18]\n\n## Related\n")
    found = hits(run(root), "warning", "the item links no topic, api or tool page; link the page that explains it "
                                       "(such as `voiceover`)", "wiki/accessibility-audit-checklist.md")
    assert found and found[0][2] == line_of(root, "accessibility-audit-checklist", "Nothing linked")


@pytest.mark.parametrize("slug,target,what", [
    ("accessibility-audit-checklist", "make-a-thing-accessible", "item"),
    ("make-a-thing-accessible", "accessibility-audit-checklist", "step"),
    ("make-a-thing-accessible", "accessibility", "step"),
])
def test_linked_playbook_checklist_or_hub_does_not_explain(root, slug, target, what):
    # the playbook, the checklist and the hub all hold p.18 in their sources, but none of them explains it
    edit(root, slug, "[VoiceOver](voiceover.md)", f"[Other]({target}.md)")
    found = hits(run(root), "warning", f"the {what} links no topic, api or tool page", f"wiki/{slug}.md")
    assert found and found[0][2] == line_of(root, slug, "[@a11y-one p.18]") and "(such as `voiceover`)" in found[0][3]
    edit(root, slug, f"[Other]({target}.md)", f"[Other]({target}.md) and [VoiceOver](voiceover.md)")
    assert not hits(run(root), "warning", "links no topic, api or tool page")


def test_item_links_use_the_manifest_for_unwritten_pages(root):
    (root / "wiki/voiceover.md").unlink()
    assert not hits(run(root), "warning", "linked page(s)")
    edit(root, "accessibility-audit-checklist", "[@a11y-one p.18] → [VoiceOver]", "[@a11y-one p.25] → [VoiceOver]")
    assert hits(run(root), "warning", "the linked page(s) do not cite [@a11y-one p.25]")


# ---------------------------------------------------------------- build

def test_build_fills_derived_pages_and_index(root):
    run(root)
    card = (root / "sources/a11y-two.md").read_text()
    assert "[VoiceOver](../wiki/voiceover.md) · topic · p.35" in card
    assert "[Screen Curtain](../wiki/screen-curtain.md) · tool · pp.35-40" in card
    assert card.index("topic") < card.index("tool")           # ordered by page type
    index = (root / "index.md").read_text()
    assert "6 of 6 planned pages are written." in index
    assert "- [VoiceOver](wiki/voiceover.md): Turn on VoiceOver to test every screen." in index
    assert "#### Hubs" in index and "- [a11y-one](sources/a11y-one.md): One · pp.1-30" in index


def test_build_is_idempotent_and_stays_inside_the_markers(root):
    (root / "backlog.md").write_text("# Backlog\n\nMine.\n\n<!-- generated:backlog -->\n<!-- /generated:backlog -->\n\nKeep this.\n")
    wiki.Repo(root).build()
    assert wiki.Repo(root).build() == []
    text = (root / "backlog.md").read_text()
    assert text.startswith("# Backlog\n\nMine.\n") and text.endswith("Keep this.\n")
    assert "6 of 6 planned pages written" in text


def test_build_adds_missing_blocks(root):
    assert not (root / "index.md").exists()
    wiki.Repo(root).build()
    assert "<!-- generated:index -->" in (root / "index.md").read_text()


def test_build_flags_stubs_and_currency(root):
    edit(root, "screen-curtain", "status: draft", "status: stub")
    edit(root, "voiceover", "currency: unchecked", "currency: updated\ncurrency_checked: 2026-11-30")
    wiki.Repo(root).build()
    index = (root / "index.md").read_text()
    assert "- [Screen Curtain](wiki/screen-curtain.md) (stub):" in index
    assert "- [VoiceOver](wiki/voiceover.md) (updated):" in index
    backlog = (root / "backlog.md").read_text()
    assert "### Stub pages\n\n- [Screen Curtain](wiki/screen-curtain.md)" in backlog
    assert "unchecked 5 · current 0 · updated 1" in backlog


def test_stale_generated_content_warns(root):
    repo = wiki.Repo(root)
    with contextlib.redirect_stdout(io.StringIO()):
        repo.lint(False, None)
    assert hits(repo.f.items, "warning", "generated content is out of date")


def test_stub_pages_skip_content_rules(root):
    (root / "wiki/screen-curtain.md").write_text(
        PAGES["screen-curtain"].split("# Screen Curtain")[0].replace("status: draft", "status: stub")
        + "# Screen Curtain\n\n## Related\n\n- [VoiceOver](voiceover.md): x\n")
    assert errors(run(root)) == []


# ---------------------------------------------------------------- the command line

def test_lint_only_reports_the_named_pages(root, capsys):
    edit(root, "voiceover", "currency: unchecked", "currency: fresh")
    edit(root, "screen-curtain", "status: draft", "status: done")
    repo = wiki.Repo(root)
    code = repo.lint(False, {"voiceover"})
    out = capsys.readouterr().out
    assert code == 1
    assert "wiki/voiceover.md" in out and "wiki/screen-curtain.md" not in out
    assert "1 errors" in out


# ---------------------------------------------------------------- bad input and the other markdown files

def test_garbage_frontmatter_does_not_crash(root):
    (root / "wiki/voiceover.md").write_text(
        "---\ntype: [a]\ntitle: [x]\nsummary: 7\naliases:\ndomains: 5\nframeworks: {a: b}\nplatforms: yes\n"
        "sources: {a: b}\ncurrency: [1]\nstatus: [2]\nlast_reviewed: 5\n---\n\n# VoiceOver\n\n## Rules\n\n- x [@a11y-one p.16]\n")
    items = run(root)                               # lint and build both run inside
    assert hits(items, "error", "`type` is `['a']`", "wiki/voiceover.md")
    assert hits(items, "error", "`domains` must be a list of strings")
    assert "voiceover" in (root / "index.md").read_text()


def test_missing_and_invalid_frontmatter(root):
    (root / "wiki/voiceover.md").write_text("# VoiceOver\n\nNo frontmatter.\n")
    (root / "wiki/screen-curtain.md").write_text("---\ntype: [oops\n---\n\n# Screen Curtain\n")
    items = run(root)
    assert hits(items, "error", "missing YAML frontmatter", "wiki/voiceover.md")
    assert hits(items, "error", "invalid frontmatter", "wiki/screen-curtain.md")


def test_navigation_files_are_link_checked(root):
    (root / "overview.md").write_text("# Overview\n\n[ok](wiki/voiceover.md) [planned](wiki/nope.md) [gone](wiki/uiaccessibilityaction.md#nope)\n")
    items = run(root)
    assert hits(items, "error", "`nope` is not a page in the manifest", "overview.md")
    assert hits(items, "error", "`uiaccessibilityaction` has no such heading", "overview.md")
    assert not hits(items, "error", "voiceover", "overview.md")
    assert not hits(items, "warning", "external", "overview.md")


def test_files_that_are_not_pages(root):
    (root / "wiki/notes.txt").write_text("x")
    (root / "wiki/.gitkeep").write_text("")
    items = run(root)
    assert hits(items, "warning", "not a markdown page", "wiki/notes.txt")
    assert not [it for it in items if it[1] == "wiki/.gitkeep"]


def test_page_cannot_have_two_titles(root):
    edit(root, "voiceover", "## Rules", "# Second title\n\n## Rules")
    assert hits(run(root), "error", "exactly one `# Title` heading, found 2")
