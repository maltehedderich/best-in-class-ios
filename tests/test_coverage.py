"""Tests of tools/coverage.py: the deterministic parts of the Phase 6.4 coverage check."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import coverage as cv  # noqa: E402

CHAPTER = """---
id: x-ch
title: Chapter
book: x
pages: [10, 14]
---

<a id="p10"></a>
# Chapter

Intro.

<a id="p11"></a>
## Tips

### First tip

Do the first thing.

```swift
// Not a heading
# also not a heading
```

<a id="p12"></a>
### Second tip

Do the second thing with `fooBarBaz`.

<a id="p13"></a>
## Three Key Takeaways

1. One.
2. Two
   continued.
"""

TOC = {"id": "x-ch", "title": "Chapter", "pages": [10, 14], "book": "x", "sections": [
    {"title": "Tips", "page": 11, "level": 1},
    {"title": "First tip", "page": 11, "level": 2},
    {"title": "Second tip", "page": 12, "level": 2},
    {"title": "Three Key Takeaways", "page": 13, "level": 1}]}


def test_tips_and_takeaways_become_units_with_trimmed_page_spans():
    units = cv.chapter_units("x-ch", TOC, CHAPTER)
    assert [(u.id, u.kind, u.pages) for u in units] == [
        ("x-ch:T1", "takeaway", (13, 13)), ("x-ch:T2", "takeaway", (13, 13)),
        ("x-ch:S1", "tip", (11, 11)), ("x-ch:S2", "tip", (12, 12))]
    assert units[1].text == "Two continued."
    assert "# also not a heading" in units[2].text and "fooBarBaz" in units[3].text


def test_a_tips_heading_the_outline_leaves_out_becomes_a_unit_after_the_listed_ones():
    text = CHAPTER.replace("<a id=\"p13\"></a>\n## Three", "<a id=\"p12\"></a>\n### Unlisted tip\n\nDo the unlisted thing.\n\n"
                           "### The TL;DR\n\nShort.\n\n<a id=\"p13\"></a>\n## Three")
    units = cv.chapter_units("x-ch", TOC, text)
    assert [(u.id, u.title) for u in units if u.kind == "tip"] == [
        ("x-ch:S1", "First tip"), ("x-ch:S2", "Second tip"), ("x-ch:S3", "Unlisted tip")]
    assert "unlisted thing" in units[-1].text and "Short" not in units[-1].text
    assert units[3].id == "x-ch:S2" and "unlisted thing" not in units[3].text       # S2 ends at the next sibling


def test_chapter_without_tips_takes_its_level_one_sections_and_card_points(monkeypatch):
    text = ('<a id="p10"></a>\n# Chapter\n\n' + "Long intro. " * 80 + '\n\n<a id="p11"></a>\n## Alpha\n\nA.\n\n'
            '<a id="p12"></a>\n## Beta\n\nB.\n')
    toc = {"id": "x-ch", "title": "Chapter", "pages": [10, 12], "book": "x", "sections": [
        {"title": "Alpha", "page": 11, "level": 1}, {"title": "Beta", "page": 12, "level": 1}]}
    monkeypatch.setattr(cv, "card_points", lambda cid: [("A main point.", (11, 12))])
    units = cv.chapter_units("x-ch", toc, text)
    assert [(u.id, u.kind, u.title) for u in units] == [
        ("x-ch:T1", "point", "Main point 1"), ("x-ch:S1", "section", "Introduction"),
        ("x-ch:S2", "section", "Alpha"), ("x-ch:S3", "section", "Beta")]
    assert units[0].pages == (11, 12)


def test_chapter_without_sections_is_one_unit_and_stops_before_the_takeaways(monkeypatch):
    text = '<a id="p10"></a>\n# Chapter\n\nBody.\n\n<a id="p11"></a>\n## Three Key Takeaways\n\n1. Only.\n'
    toc = {"id": "x-ch", "title": "Chapter", "pages": [10, 11], "book": "x",
           "sections": [{"title": "Three Key Takeaways", "page": 11, "level": 1}]}
    units = cv.chapter_units("x-ch", toc, text)
    assert [u.id for u in units] == ["x-ch:T1", "x-ch:S1"]
    assert "Only" not in units[1].text and units[1].pages == (10, 10)


PAGE = """---
title: t
---

# T

## Rules

> Source: [@x-ch pp.11-12]

- A rule that wraps
  onto a second line. [@x-ch p.11]
- A rule under the scope line.

Table intro sentence. [@x-ch p.12]

| Name | Value |
|---|---|
| a | b |

```swift
let x = 1 // [@x-ch p.11]
```
"""


def test_items_join_continuations_and_inherit_scope_and_table_citations():
    items = cv.parse_items("t", PAGE)
    by = {i.text.split(" ")[0] + str(i.line): i for i in items}
    wrapped = next(i for i in items if i.text.startswith("- A rule that wraps"))
    assert wrapped.text.endswith("[@x-ch p.11]") and wrapped.cites == [("x-ch", 11, 11)] and not wrapped.inherited
    scoped = next(i for i in items if i.text.startswith("- A rule under"))
    assert scoped.cites == [("x-ch", 11, 12)] and scoped.inherited      # the `> Source:` line above Rules is in scope
    row = next(i for i in items if i.text.startswith("| a |"))
    assert row.kind == "row" and row.cites == [("x-ch", 12, 12)] and row.inherited
    assert not any("let x" in i.text for i in items)
    assert by


def test_touches_returns_the_narrowest_overlapping_citation():
    it = cv.Item("t", 1, None, "bullet", "x", [("x-ch", 5, 9), ("x-ch", 11, 11), ("y-ch", 11, 11)])
    assert cv.touches(it, "x-ch", (11, 12)) == 0
    assert cv.touches(it, "x-ch", (6, 7)) == 4
    assert cv.touches(it, "x-ch", (12, 13)) is None
    assert cv.touches(it, "z-ch", (11, 11)) is None


def test_api_names_find_camel_case_and_ignore_plain_words():
    names = cv.api_names("Call accessibilityHint, then UIAccessibility.post and NSUserActivity; the word Dynamic stays.")
    assert {"accessibilityHint", "NSUserActivity"} <= names and "Dynamic" not in names


# ---- reports

U1 = cv.Unit("x-ch:T1", "x-ch", "takeaway", "Takeaway 1", (13, 13), "One.")
U2 = cv.Unit("x-ch:S1", "x-ch", "tip", "First tip", (11, 11), "Do the first thing.")
UNITS = {"x-ch": [U1, U2]}


def check(rep, resolved=False, monkeypatch=None):
    items = {"t": cv.parse_items("t", PAGE)}
    texts = {"t": PAGE}
    return cv.check_report("b-01", ["x-ch"], rep, UNITS, {"t", "u"}, items, texts, resolved)


def ok_report(**kw):
    rep = {"batch": "b-01", "units": [
        {"id": "x-ch:T1", "verdict": "covered", "evidence": [{"page": "t", "quote": "A rule that wraps onto a second line."}]},
        {"id": "x-ch:S1", "verdict": "no-rule", "reason": "Only an anecdote about the author."}]}
    rep.update(kw)
    return rep


def test_a_valid_report_has_no_errors(monkeypatch):
    monkeypatch.setattr(cv.mf, "load_toc", lambda: {"x-ch": {"book": "x", "title": "C", "pages": (10, 14)}})
    assert check(ok_report()) == ([], [])


def test_every_unit_needs_exactly_one_record(monkeypatch):
    monkeypatch.setattr(cv.mf, "load_toc", lambda: {"x-ch": {"book": "x", "title": "C", "pages": (10, 14)}})
    rep = ok_report()
    errs, _ = check({**rep, "units": rep["units"][:1]})
    assert errs == ["x-ch:S1: no record"]
    errs, _ = check({**rep, "units": rep["units"] + [rep["units"][0]]})
    assert any("more than one record" in e for e in errs)


def test_a_quote_must_be_on_the_page_it_names(monkeypatch):
    monkeypatch.setattr(cv.mf, "load_toc", lambda: {"x-ch": {"book": "x", "title": "C", "pages": (10, 14)}})
    rep = ok_report()
    rep["units"][0]["evidence"] = [{"page": "t", "quote": "A rule that the page does not contain."}]
    errs, _ = check(rep)
    assert len(errs) == 1 and "not on wiki/t.md" in errs[0]
    rep["units"][0]["evidence"] = [{"page": "nope", "quote": "A rule that wraps onto a second line."}]
    assert "not a wiki page" in check(rep)[0][0]


def test_a_quote_whose_citation_misses_the_unit_is_a_warning(monkeypatch):
    monkeypatch.setattr(cv.mf, "load_toc", lambda: {"x-ch": {"book": "x", "title": "C", "pages": (10, 14)}})
    rep = ok_report()
    rep["units"][1] = {"id": "x-ch:S1", "verdict": "covered",
                       "evidence": [{"page": "t", "quote": "Table intro sentence. [@x-ch p.12]"}]}     # cites p.12; the unit is p.11
    errs, warns = check(rep)
    assert errs == [] and len(warns) == 1 and "cites no page" in warns[0]


def test_verdicts_and_their_fields_must_agree(monkeypatch):
    monkeypatch.setattr(cv.mf, "load_toc", lambda: {"x-ch": {"book": "x", "title": "C", "pages": (10, 14)}})
    rep = ok_report()
    rep["units"][1] = {"id": "x-ch:S1", "verdict": "missing"}
    assert "missing needs gaps" in check(rep)[0][0]
    rep["units"][1] = {"id": "x-ch:S1", "verdict": "no-rule", "reason": "short"}
    assert "no-rule needs a reason" in check(rep)[0][0]
    rep["units"][1] = {"id": "x-ch:S1", "verdict": "covered"}
    assert "covered needs evidence" in check(rep)[0][0]


GAP = {"what": "An agent needs to know the second thing.", "importance": "rule", "cite": "[@x-ch p.11]",
       "action": "add", "page": "u"}


def test_a_gap_needs_what_cite_and_a_page_to_add_to(monkeypatch):
    monkeypatch.setattr(cv.mf, "load_toc", lambda: {"x-ch": {"book": "x", "title": "C", "pages": (10, 14)}})
    rep = ok_report()
    rep["units"][1] = {"id": "x-ch:S1", "verdict": "missing", "gaps": [GAP]}
    assert check(rep) == ([], [])
    for bad, msg in [({"cite": "p.11"}, "cite must be one citation"), ({"cite": "[@x-ch p.99]"}, "outside the chapter"),
                     ({"action": "add", "page": "zzz"}, "needs page"), ({"importance": "high"}, "importance"),
                     ({"action": "backlog"}, "needs reason")]:
        rep["units"][1] = {"id": "x-ch:S1", "verdict": "missing", "gaps": [{**GAP, **bad}]}
        assert any(msg in e for e in check(rep)[0]), msg


def test_the_resolved_gate_wants_a_resolution_and_a_quote_for_a_fix(monkeypatch):
    monkeypatch.setattr(cv.mf, "load_toc", lambda: {"x-ch": {"book": "x", "title": "C", "pages": (10, 14)}})
    rep = ok_report()
    rep["units"][1] = {"id": "x-ch:S1", "verdict": "missing", "gaps": [dict(GAP)]}
    assert check(rep)[0] == [] and "no resolution" in check(rep, resolved=True)[0][0]
    fixed = {"kind": "fixed", "page": "t", "quote": "A rule under the scope line.", "note": "added"}
    rep["units"][1]["gaps"][0]["resolution"] = fixed
    assert check(rep, resolved=True)[0] == []
    rep["units"][1]["gaps"][0]["resolution"] = {**fixed, "quote": "Text that is not there."}
    assert "fix quote is not on" in check(rep, resolved=True)[0][0]
    rep["units"][1]["gaps"][0]["resolution"] = {"kind": "rejected", "note": "an aside"}
    assert check(rep, resolved=True)[0] == []
