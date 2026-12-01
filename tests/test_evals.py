"""Tests of tools/evals.py: validation, targets and export of the Phase 9.1 eval set."""
import copy
import json
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import evals as ev  # noqa: E402

TOC = {
    "x-ch": {"book": "x", "title": "C", "pages": (10, 20)},
    "x-other": {"book": "x", "title": "O", "pages": (20, 30)},
    "y-ch": {"book": "y", "title": "Y", "pages": (40, 50)},
}
FACTS = "| A fact | [Apple](https://developer.apple.com/documentation/swiftui/a) |\n"
PAGES = {12: "the slider needs the adjustable trait so a swipe up or down changes its value right away"}

TASK = {
    "id": "x-slider",
    "kind": "build",
    "frameworks": ["swiftui"],
    "chapters": ["x-ch"],
    "prompt": "My custom slider does nothing with VoiceOver. Fix it please.",
    "expected_output": "An adjustable element.",
    "key_points": [
        {"point": "Makes it adjustable", "cite": "[@x-ch p.12]", "distinctive": True},
        {"point": "Gives it a value", "cite": "[@x-ch pp.12-13]", "distinctive": True},
        {"point": "Labels it", "cite": "[@x-ch p.14]", "distinctive": False},
    ],
}


@pytest.fixture
def repo(tmp_path, monkeypatch):
    (tmp_path / "meta/evals/tasks").mkdir(parents=True)
    (tmp_path / "meta/evals/files").mkdir(parents=True)
    (tmp_path / "facts.md").write_text(FACTS)
    monkeypatch.setattr(ev, "ROOT", tmp_path)
    monkeypatch.setattr(ev, "EVALS", tmp_path / "meta/evals")
    monkeypatch.setattr(ev, "FACTS", tmp_path / "facts.md")
    monkeypatch.setattr(ev, "WORK", tmp_path / "meta/work/evals")
    monkeypatch.setattr(ev.mf, "load_toc", lambda: TOC)
    monkeypatch.setattr(ev.mf, "page_texts", lambda ch: PAGES if ch == "x-ch" else {})
    return tmp_path


def write(repo, tasks, book="x"):
    (repo / f"meta/evals/tasks/{book}.yaml").write_text(yaml.safe_dump({"book": book, "tasks": tasks}))


def run_check(repo, reviewed=False):
    files = ev.load_tasks()
    rep = ev.Report()
    ev.check_tasks(files, rep)
    ev.check_reviews(files, rep, reviewed)
    return rep


def messages(rep, sev="error"):
    return [m for s, _, m in rep.items if s == sev]


def task(**changes):
    t = copy.deepcopy(TASK)
    t.update(changes)
    return t


def test_a_valid_task_has_no_findings(repo):
    write(repo, [task()])
    assert run_check(repo).items == []


def test_unknown_fields_kinds_and_frameworks_are_errors(repo):
    write(repo, [task(kind="quiz", frameworks=["appkit"], extra=1)])
    errs = messages(run_check(repo))
    assert any("unknown field 'extra'" in m for m in errs)
    assert any("kind must be" in m for m in errs)
    assert any("frameworks must be" in m for m in errs)


def test_id_must_start_with_the_book_and_be_unique(repo):
    write(repo, [task(id="slider"), task(), task()])
    errs = messages(run_check(repo))
    assert any("id must be `x-<slug>`" in m for m in errs)
    assert any("duplicate id" in m for m in errs)


def test_the_file_name_must_match_book(repo):
    (repo / "meta/evals/tasks/x.yaml").write_text(yaml.safe_dump({"book": "y", "tasks": [task()]}))
    assert any("must equal the file name" in m for m in messages(run_check(repo)))


def test_citations_are_parsed_and_must_lie_in_the_chapter_and_the_task(repo):
    t = task()
    t["key_points"][0]["cite"] = "[@x-ch p12]"
    t["key_points"][1]["cite"] = "[@x-ch pp.19-21]"
    t["key_points"][2]["cite"] = "[@x-other p.22]"
    write(repo, [t])
    errs = messages(run_check(repo))
    assert any("malformed citation" in m for m in errs)
    assert any("outside the chapter" in m for m in errs)
    assert any("x-other is cited but missing" in m for m in errs)


def test_a_long_citation_is_a_warning(repo):
    t = task()
    t["key_points"][1]["cite"] = "[@x-ch pp.12-17]"
    write(repo, [t])
    rep = run_check(repo)
    assert rep.errors == 0
    assert any("spans 6 pages" in m for m in messages(rep, "warning"))


def test_a_chapter_of_another_book_belongs_in_cross(repo):
    t = task(chapters=["x-ch", "y-ch"])
    t["key_points"][2]["cite"] = "[@y-ch p.41]"
    write(repo, [t])
    assert any("put a task that spans books in cross.yaml" in m for m in messages(run_check(repo)))
    (repo / "meta/evals/tasks/x.yaml").unlink()
    write(repo, [task(id="cross-slider", chapters=["x-ch", "y-ch"], key_points=t["key_points"])], book="cross")
    assert run_check(repo).errors == 0


def test_a_listed_chapter_that_no_point_cites_is_a_warning(repo):
    write(repo, [task(chapters=["x-ch", "x-other"])])
    rep = run_check(repo)
    assert rep.errors == 0
    assert any("x-other is listed" in m for m in messages(rep, "warning"))


def test_point_count_and_distinctive_share(repo):
    t = task(key_points=TASK["key_points"][:2])
    u = task(id="x-other-task")
    for p in u["key_points"]:
        p["distinctive"] = False
    u["key_points"][0]["distinctive"] = "yes"
    write(repo, [t, u])
    errs = messages(run_check(repo))
    assert any("3 to 6 points" in m for m in errs)
    assert any("distinctive must be true or false" in m for m in errs)
    assert any("0 of 3 key points are distinctive" in m for m in errs)


def test_the_prompt_must_not_name_the_book_or_the_wiki(repo):
    write(repo, [task(prompt="What does the book say about sliders in my app?"),
                 task(id="x-two", prompt="Check the wiki for how my slider should work [@x-ch p.12]")])
    errs = messages(run_check(repo))
    assert sum("the prompt names" in m for m in errs) == 2


def test_files_must_exist_under_meta_evals_files(repo):
    (repo / "meta/evals/files/x-slider.swift").write_text("struct S {}")
    write(repo, [task(files=["meta/evals/files/x-slider.swift"])])
    assert run_check(repo).items == []
    write(repo, [task(files=["meta/evals/files/missing.swift", "src/S.swift"])])
    errs = messages(run_check(repo))
    assert any("does not exist" in m for m in errs)
    assert any("live in meta/evals/files/" in m for m in errs)


def test_optional_fields(repo):
    ok = task(avoid=[{"point": "Labels each part", "cite": "[@x-ch p.12]"}],
              gaps=["Animation: not in the book"],
              since_book=[{"point": "New API", "source": "https://developer.apple.com/documentation/swiftui/a"}])
    write(repo, [ok])
    assert run_check(repo).items == []
    bad = task(avoid=[{"point": "x", "cite": "[@x-ch p.99]"}], gaps=["a", "b", "c"],
               since_book=[{"point": "y", "source": "https://developer.apple.com/documentation/swiftui/b"}])
    write(repo, [bad])
    errs = messages(run_check(repo))
    assert any("outside the chapter" in m for m in errs)
    assert any("gaps must be a list of at most 2" in m for m in errs)
    assert any("copy the URL from there" in m for m in errs)


def test_a_point_copied_from_the_book_is_a_warning(repo):
    t = task()
    t["key_points"][0]["point"] = "The slider needs the adjustable trait so a swipe up or down changes its value"
    write(repo, [t])
    rep = run_check(repo)
    assert rep.errors == 0
    assert any("copies 12 words" in m for m in messages(rep, "warning"))


def test_triggers(repo):
    path = repo / "meta/evals/triggers.json"
    rep = ev.Report()
    ev.check_triggers(rep)
    assert any("no trigger eval set" in m for m in messages(rep, "warning"))
    path.write_text(json.dumps([{"query": "a", "should_trigger": True}, {"query": "A ", "should_trigger": False},
                                {"query": "b", "should_trigger": "yes"}]))
    rep = ev.Report()
    ev.check_triggers(rep)
    errs = messages(rep)
    assert any("duplicate query" in m for m in errs)
    assert any("expected exactly" in m for m in errs)
    path.write_text(json.dumps([{"query": f"q{i}", "should_trigger": i < 8} for i in range(10)]))
    rep = ev.Report()
    ev.check_triggers(rep)
    assert any("8 should trigger, 2 should not" in m for m in messages(rep, "warning"))


def review(repo, entry):
    (repo / "meta/evals/review").mkdir(exist_ok=True)
    (repo / "meta/evals/review/x.yaml").write_text(yaml.safe_dump({"book": "x", "tasks": [entry]}))


def test_a_review_needs_one_verdict_per_point_and_resolutions_at_the_gate(repo):
    write(repo, [task()])
    assert any("has no review" in m for m in messages(run_check(repo, reviewed=True)))
    review(repo, {"id": "x-slider", "prompt": "ok", "points": [{"verdict": "supported"}, {"verdict": "fine"}]})
    errs = messages(run_check(repo))
    assert any("2 verdicts for 3 items" in m for m in errs)
    assert any("verdict must be one of" in m for m in errs)
    review(repo, {"id": "x-slider", "prompt": "leak", "prompt_note": "names the trait",
                  "points": [{"verdict": "supported"}, {"verdict": "partial", "note": "firmer"},
                             {"verdict": "supported"}]})
    assert run_check(repo).errors == 0
    errs = messages(run_check(repo, reviewed=True))
    assert sum("finding without a resolution" in m for m in errs) == 2
    review(repo, {"id": "x-slider", "prompt": "leak", "prompt_note": "names the trait",
                  "prompt_resolution": {"kind": "fixed", "note": "reworded"},
                  "points": [{"verdict": "supported"},
                             {"verdict": "partial", "resolution": {"kind": "rejected", "note": "p.12 says it"}},
                             {"verdict": "supported"}]})
    assert run_check(repo, reviewed=True).errors == 0


def test_a_review_of_an_unknown_task_is_an_error(repo):
    write(repo, [task()])
    review(repo, {"id": "x-nope", "prompt": "ok", "points": []})
    assert any("no such task" in m for m in messages(run_check(repo)))


def test_a_review_without_task_file_is_an_error_unless_other_books_were_selected(repo):
    (repo / "meta/evals/review").mkdir()
    (repo / "meta/evals/review/z.yaml").write_text(yaml.safe_dump({"book": "z", "tasks": []}))
    write(repo, [task()])
    rep = ev.Report()
    ev.check_reviews(ev.load_tasks(), rep, False)
    assert any("no task file" in m for m in messages(rep))
    rep = ev.Report()
    ev.check_reviews(ev.load_tasks(["x"]), rep, False, selected=True)
    assert rep.items == []


PAGES_MANIFEST = [
    {"slug": "hub-x", "type": "hub", "sources": ["x-ch pp.10-20"]},
    {"slug": "broad", "type": "topic", "sources": ["x-ch pp.10-20"]},
    {"slug": "narrow", "type": "api", "sources": ["x-ch pp.12-13"]},
    {"slug": "steps", "type": "playbook", "sources": ["x-ch p.12"]},
    {"slug": "elsewhere", "type": "topic", "sources": ["x-other pp.20-30"]},
]


def test_targets_leave_out_hubs_and_rank_narrow_sources_first(repo):
    write(repo, [task()])
    out, missing = ev.compute_targets(ev.load_tasks(), PAGES_MANIFEST)
    t = out["x-slider"]
    assert t["points"][0] == ["narrow", "broad"]
    assert t["points"][2] == ["broad"]
    assert t["pages"] == ["broad", "narrow"]          # broad serves all three points
    assert t["synthesis"] == ["steps"]
    assert missing == []


def test_a_point_no_page_cites_is_reported(repo):
    write(repo, [task()])
    out, missing = ev.compute_targets(ev.load_tasks(), [p for p in PAGES_MANIFEST if p["slug"] == "elsewhere"])
    assert len(missing) == 3 and out["x-slider"]["pages"] == []


def test_export_writes_skill_creator_evals(repo):
    write(repo, [task(avoid=[{"point": "Labels each part", "cite": "[@x-ch p.12]"}], gaps=["Animation"])])
    ev.cmd_export(None)
    data = json.loads((repo / "meta/evals/evals.json").read_text())
    assert data["skill_name"] == "best-in-class-ios"
    e = data["evals"][0]
    assert e["id"] == 1 and e["name"] == "x-slider" and e["files"] == []
    assert e["expectations"][:3] == ["Makes it adjustable", "Gives it a value", "Labels it"]
    assert "warns against: Labels each part" in e["expectations"][3]
    assert e["expectations"][4].endswith("unverified: Animation")


def test_prep_writes_the_cited_pages(repo):
    write(repo, [task()])
    ev.cmd_prep(type("A", (), {"books": []})())
    text = (repo / "meta/work/evals/x.md").read_text()
    assert "## x-slider (build)" in text
    assert "#### x-ch p.12" in text and PAGES[12] in text
    assert "#### x-ch p.14" in text
