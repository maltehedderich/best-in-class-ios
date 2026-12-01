"""Tests of tools/faithfulness.py: the deterministic parts of the Phase 6.2 faithfulness check."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import faithfulness as fa  # noqa: E402

CHAPTER = {
    10: '<a id="p10"></a>\n# Title\n```swift\nfunc doThing(\n    with value: Int\n) -> Bool { true }\n```',
    11: '<a id="p11"></a>\nlet x = 1; let y = 2\nfoo.bar(baz: 3)',
    12: '<a id="p12"></a>\nlet z = 3',
}


def page(wiki: Path, slug: str, code: str) -> dict:
    (wiki / f"{slug}.md").write_text(f"---\ntitle: t\n---\n\n# T\n\nText.\n\n```swift\n{code}\n```\n")
    return {"slug": slug, "sources": ["ch-one pp.10-11"]}


def setup(monkeypatch, tmp_path):
    monkeypatch.setattr(fa, "WIKI", tmp_path)
    monkeypatch.setattr(fa.mf, "page_texts", lambda cid: CHAPTER if cid == "ch-one" else None)
    return {}


def test_merge_ranges_joins_touching_and_overlapping():
    assert fa.merge_ranges([(5, 6), (1, 2), (3, 4), (6, 8), (12, 12)]) == [(1, 8), (12, 12)]


def test_ranges_by_chapter_reads_page_and_range_forms():
    r = fa.ranges_by_chapter(["a-b p.3", "a-b pp.5-7", "c-d p.1"])
    assert r == {"a-b": [(3, 3), (5, 7)], "c-d": [(1, 1)]}


def test_code_blocks_numbers_lines_and_ignores_fence_info():
    text = "intro\n```swift\nlet a = 1\n```\ntext\n~~~\nplain\n~~~\n"
    blocks = fa.code_blocks(text)
    assert [(b["start"], b["lang"], [t for _, t in b["lines"]]) for b in blocks] == [
        (2, "swift", ["let a = 1"]), (6, "", ["plain"])]


def test_codediff_ignores_whitespace_wraps_and_split_statements(monkeypatch, tmp_path):
    setup(monkeypatch, tmp_path)
    p = page(tmp_path, "ok", "func doThing(with value: Int) -> Bool { true }\nlet x = 1\nlet y = 2\nfoo.bar(baz: 3)")
    assert fa.codediff(p, {})[0]["missing"] == []


def test_codediff_reports_a_changed_line_and_the_unlabeled_state(monkeypatch, tmp_path):
    setup(monkeypatch, tmp_path)
    p = page(tmp_path, "bad", "let x = 1\nfoo.bar(baz: 4)")
    b = fa.codediff(p, {})[0]
    assert b["adapted"] is False
    assert [t.strip() for _, t in b["missing"]] == ["foo.bar(baz: 4)"]


def test_codediff_skips_cut_markers_and_the_adapted_line_and_sees_the_label(monkeypatch, tmp_path):
    setup(monkeypatch, tmp_path)
    p = page(tmp_path, "adapted", "// Adapted from [@ch-one p.11]\nlet x = 1\n// …\nlet y = 2")
    b = fa.codediff(p, {})[0]
    assert b["adapted"] is True and b["missing"] == []


def test_codediff_only_looks_inside_the_pages_sources(monkeypatch, tmp_path):
    setup(monkeypatch, tmp_path)
    p = page(tmp_path, "outside", "let z = 3")      # p.12 is in the chapter but not in the page's sources
    assert [t.strip() for _, t in fa.codediff(p, {})[0]["missing"]] == ["let z = 3"]


def finding(**kw) -> dict:
    f = {"id": "a-1", "page": "a", "kind": "contradicted", "severity": "high", "where": "wiki/a.md:3",
         "page_says": "x", "book_says": "y [@ch-one p.10]", "fix": "z"}
    f.update(kw)
    return f


def report(**kw) -> dict:
    r = {"cluster": "c", "pages_checked": ["a"], "checked": {"a": {"claims": 4, "snippets": 1}},
         "verdicts": {"a": "major"}, "findings": [finding()]}
    r.update(kw)
    return r


def test_a_valid_report_passes():
    assert fa.check_report("c", report(), ["a"]) == []


def test_a_clean_page_must_have_no_findings_and_a_major_one_a_high_finding():
    assert any("clean but" in e for e in fa.check_report("c", report(verdicts={"a": "clean"}), ["a"]))
    r = report(findings=[finding(severity="medium")])
    assert any("major but no high" in e for e in fa.check_report("c", r, ["a"]))
    r = report(verdicts={"a": "minor"})
    assert any("minor but a high" in e for e in fa.check_report("c", r, ["a"]))


def test_a_report_must_cover_every_page_and_count_what_it_checked():
    assert any("pages_checked" in e for e in fa.check_report("c", report(pages_checked=[]), ["a"]))
    assert any("0 claims" in e for e in fa.check_report("c", report(checked={"a": {"claims": 0, "snippets": 0}}), ["a"]))


def test_a_finding_needs_a_known_kind_a_page_of_the_cluster_and_a_citation():
    errs = fa.check_report("c", report(findings=[finding(kind="vibes", page="zz", book_says="no cite")]), ["a"])
    text = "\n".join(errs)
    assert "kind 'vibes'" in text and "not in the cluster" in text and "citation" in text


def test_unsupported_findings_need_no_citation_in_book_says():
    r = report(findings=[finding(kind="unsupported", book_says="searched the excerpt, nothing")])
    assert fa.check_report("c", r, ["a"]) == []


def test_finding_ids_are_unique():
    r = report(findings=[finding(), finding()])
    assert any("repeated" in e for e in fa.check_report("c", r, ["a"]))


def decisions(**kw) -> dict:
    d = {"cluster": "c", "decisions": [{"id": "a-1", "decision": "fixed", "note": "Cut the clause."}]}
    d.update(kw)
    return d


def test_valid_decisions_pass_and_cover_the_report():
    assert fa.check_decisions("c", decisions(), ["a-1"], {"a"}, complete=True) == []


def test_a_decision_names_a_finding_of_the_report_once_with_a_known_kind_and_a_note():
    d = decisions(decisions=[{"id": "zz-9", "decision": "maybe", "note": ""},
                             {"id": "a-1", "decision": "fixed", "note": "x"},
                             {"id": "a-1", "decision": "rejected", "note": "y"}])
    text = "\n".join(fa.check_decisions("c", d, ["a-1"], {"a"}))
    assert "not a finding of the report" in text and "decision must be one of" in text
    assert "note is required" in text and "decided twice" in text


def test_an_open_finding_is_an_error_only_when_complete():
    d = decisions(decisions=[])
    assert fa.check_decisions("c", d, ["a-1"], {"a"}) == []
    assert any("without a decision" in e for e in fa.check_decisions("c", d, ["a-1"], {"a"}, complete=True))


def test_a_backlog_decision_needs_a_backlog_item_and_handoffs_name_manifest_pages():
    d = decisions(decisions=[{"id": "a-1", "decision": "backlog", "note": "Open question."}],
                  handoffs=[{"page": "nowhere", "change": "x"}])
    text = "\n".join(fa.check_decisions("c", d, ["a-1"], {"a"}))
    assert "backlog list is empty" in text and "not a manifest page" in text
    d = decisions(decisions=[{"id": "a-1", "decision": "backlog", "note": "Open question."}],
                  backlog=[{"section": "Open questions", "text": "Does X hold?"}],
                  handoffs=[{"page": "a", "change": "Cut the duplicate line."}])
    assert fa.check_decisions("c", d, ["a-1"], {"a"}) == []


def test_digest_pages_are_a_range_not_a_list():
    assert fa.digest_range([340, 342]) == (340, 342)
    assert fa.digest_range([1293]) == (1293, 1293)
    assert fa.span(*fa.digest_range([340, 342])) == "pp.340-342"
