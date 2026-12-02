"""Tests of tools/eval_runs.py: stream parsing, navigation metrics, grading and trace plumbing, triggers, report.

No test starts `claude`: the runs are fixture transcripts."""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import eval_runs as er  # noqa: E402
import evals as ev  # noqa: E402

PAGES = {12: "the slider needs the adjustable trait", 13: "and a value", 14: "labels come first"}
WIKI = "/home/u/.claude/skills/best-in-class-ios/references/wiki/"
USAGE = {"input_tokens": 4, "output_tokens": 100, "cache_read_input_tokens": 1000, "cache_creation_input_tokens": 200}

TASK = {
    "id": "x-slider", "kind": "build", "frameworks": ["swiftui"], "chapters": ["x-ch"],
    "prompt": "My custom slider does nothing with VoiceOver. Fix it please.",
    "files": ["meta/evals/files/x-slider.swift"],
    "expected_output": "An adjustable element.",
    "key_points": [
        {"point": "Makes it adjustable", "cite": "[@x-ch p.12]", "distinctive": True},
        {"point": "Gives it a value", "cite": "[@x-ch pp.12-13]", "distinctive": True},
        {"point": "Labels it", "cite": "[@x-ch p.14]", "distinctive": False},
    ],
    "avoid": [{"point": "Labels each part", "cite": "[@x-ch p.14]"}],
    "gaps": ["Animation is not covered", "Haptics are not covered"],
    "since_book": [{"point": "New API", "source": "https://developer.apple.com/documentation/swiftui/a"}],
}
TASK2 = {
    "id": "x-switch", "kind": "decide", "frameworks": [], "chapters": ["x-ch"],
    "prompt": "Should the switch be a toggle or a button? Tell me please.",
    "expected_output": "A toggle.",
    "key_points": [{"point": "Uses a toggle", "cite": "[@x-ch p.12]", "distinctive": True},
                   {"point": "Explains why", "cite": "[@x-ch p.13]", "distinctive": False},
                   {"point": "Labels it", "cite": "[@x-ch p.14]", "distinctive": True}],
}
TARGETS = {
    "x-slider": {"pages": ["adjustable", "values"], "synthesis": ["slider-steps"],
                 "points": [["adjustable"], ["values", "adjustable"], ["labels"]]},
    "x-switch": {"pages": ["toggle"], "synthesis": [], "points": [["toggle"], ["toggle"], ["toggle"]]},
}


# ---------------------------------------------------------------- fixtures

def stream(calls=(), answer="Use the adjustable trait.", errors=(), **result):
    """A stream-json transcript: init, one assistant tool_use plus its tool_result per call, then the result."""
    events = [{"type": "system", "subtype": "init"}]
    for i, (tool, inp) in enumerate(calls):
        events.append({"type": "assistant", "message": {"content": [{"type": "tool_use", "id": f"t{i}", "name": tool, "input": inp}]}})
        events.append({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": f"t{i}", "content": "x",
                                                                 "is_error": i in errors}]}})
    events.append({"type": "assistant", "message": {"content": [{"type": "text", "text": answer}]}})
    res = {"type": "result", "subtype": "success", "is_error": False, "result": answer, "duration_ms": 2500,
           "total_cost_usd": 0.12, "num_turns": 3, "usage": USAGE, "permission_denials": []}
    res.update(result)
    if res is not None:
        events.append(res)
    return "".join(json.dumps(e) + "\n" for e in events)


def read(path):
    return ("Read", {"file_path": path})


@pytest.fixture
def repo(tmp_path, monkeypatch):
    for d in ("meta/evals/tasks", "meta/evals/files", "raw/chapters"):
        (tmp_path / d).mkdir(parents=True)
    (tmp_path / "meta/evals/files/x-slider.swift").write_text("struct Slider: View {}\n")
    monkeypatch.setattr(ev, "ROOT", tmp_path)
    monkeypatch.setattr(ev, "EVALS", tmp_path / "meta/evals")
    monkeypatch.setattr(ev.mf, "page_texts", lambda ch: PAGES if ch == "x-ch" else {})
    monkeypatch.setattr(er, "SANDBOX", tmp_path / "sandbox")
    monkeypatch.setattr(er, "SKILL_LINK", tmp_path / "home/best-in-class-ios")
    (tmp_path / "meta/evals/tasks/x.yaml").write_text(yaml.safe_dump({"book": "x", "tasks": [TASK, TASK2]}))
    (tmp_path / "meta/evals/targets.yaml").write_text(yaml.safe_dump(TARGETS))
    return tmp_path


def make_run(repo, model, task, config, answer="An answer.", calls=(), error=None, it=1, **result):
    """A finished run directory, as `run` leaves it."""
    rdir = er.run_dir(it, model, task, config)
    (rdir / "outputs").mkdir(parents=True, exist_ok=True)
    (rdir / "transcript.jsonl").write_text(stream(calls, answer, **result))
    er.finish_run(rdir, {"model": model, "model_id": er.MODELS[model], "config": config, "task": task, "iteration": it,
                         "command": "claude -p x", "started_at": "now", "exit_status": 0, "wall_seconds": 3.0})
    if error:                                                 # a run that failed after the fact
        run = json.loads((rdir / "run.json").read_text())
        run["error"] = error
        (rdir / "run.json").write_text(json.dumps(run))
    return rdir


def make_all(repo, tasks=("x-slider", "x-switch"), models=("sonnet", "opus")):
    for t in tasks:
        for m in models:
            for c in er.CONFIGS:
                make_run(repo, m, t, c, answer=f"Answer of {m} with {c} on {t}.")


def ns(**kw):
    return argparse.Namespace(**kw)


# ---------------------------------------------------------------- stream parsing

def test_tool_calls_come_in_order_with_their_errors():
    text = stream([("Skill", {"skill": "best-in-class-ios"}), read(WIKI + "a.md"), ("Grep", {"pattern": "rotor", "path": "/x"})], errors=(1,))
    calls = er.tool_calls(er.read_events(text.splitlines()))
    assert [c["tool"] for c in calls] == ["Skill", "Read", "Grep"]
    assert [c["error"] for c in calls] == [False, True, False]


def test_a_repeated_tool_use_is_counted_once_and_junk_lines_are_skipped():
    block = {"type": "tool_use", "id": "same", "name": "Read", "input": {"file_path": "/a"}}
    lines = [json.dumps({"type": "assistant", "message": {"content": [block]}})] * 2 + ["not json", "", "[1]"]
    assert len(er.tool_calls(er.read_events(lines))) == 1


def test_tool_arg_and_reads_md():
    calls = er.tool_calls(er.read_events(stream([
        ("Skill", {"skill": "best-in-class-ios", "args": "q"}), read("/a/b.md"),
        ("Grep", {"pattern": "rotor", "path": "/wiki", "glob": "*.md"}), ("Glob", {"pattern": "**/*.md"}),
        ("Bash", {"command": "ctx7 docs"})], errors=(4,)).splitlines()))
    assert er.reads_md(calls).splitlines() == [
        "1. Skill: best-in-class-ios", "2. Read: /a/b.md", '3. Grep: "rotor" in /wiki glob=*.md', '4. Glob: "**/*.md" in .',
        "5. Bash: ctx7 docs [error]"]
    assert er.reads_md([]) == "(no tool calls)\n"


def test_timing_sums_the_four_token_counts_of_the_result_event():
    events = er.read_events(stream().splitlines())
    t = er.timing_of(er.result_event(events), 3.04)
    assert t["total_tokens"] == 1304 and t["input_tokens"] == 4 and t["cache_read_input_tokens"] == 1000
    assert t["duration_ms"] == 2500 and t["total_duration_seconds"] == 2.5 and t["wall_seconds"] == 3.0
    assert t["cost_usd"] == 0.12 and t["num_turns"] == 3
    assert er.timing_of(None, 2.0)["duration_ms"] == 2000 and er.timing_of(None, 2.0)["total_tokens"] == 0


def test_run_error_names_the_failure():
    ok = {"subtype": "success", "result": "an answer"}
    assert er.run_error(ok, 0, False) is None
    assert er.run_error(ok, None, True) == "timeout"
    assert "no result event" in er.run_error(None, 1, False)
    assert er.run_error({"subtype": "error_max_turns", "is_error": True, "result": ""}, 0, False).startswith("result error_max_turns")
    assert er.run_error({"subtype": "success", "result": "  "}, 0, False) == "empty answer"


def test_skill_loaded_by_skill_call_or_by_reading_skill_md():
    def calls(*c):
        return er.tool_calls(er.read_events(stream(list(c)).splitlines()))
    assert er.skill_loaded(calls(("Skill", {"skill": "best-in-class-ios"})))
    assert er.skill_loaded(calls(read(WIKI.replace("references/wiki/", "SKILL.md"))))
    assert not er.skill_loaded(calls(("Skill", {"skill": "brave-search"}), read(WIKI + "a.md"), read("/x/SKILL.md")))
    assert not er.skill_loaded([])


def test_last_event_is_result(tmp_path):
    p = tmp_path / "t.jsonl"
    assert not er.last_event_is_result(p)
    p.write_text(stream())
    assert er.last_event_is_result(p)
    p.write_text(stream().rsplit("\n", 2)[0] + "\n")          # killed before the result
    assert not er.last_event_is_result(p)
    p.write_text(json.dumps({"type": "result", "is_error": True, "result": "You've hit your limit"}) + "\n")
    assert not er.last_event_is_result(p)                    # a rate-limited run must run again


def test_finish_run_writes_the_outputs(repo):
    rdir = make_run(repo, "sonnet", "x-slider", "with_skill", answer="The answer.\n",
                    calls=[("Skill", {"skill": "best-in-class-ios"}), read(WIKI + "adjustable.md")])
    assert (rdir / "outputs/answer.md").read_text() == "The answer.\n"
    assert (rdir / "outputs/reads.md").read_text().splitlines()[1] == f"2. Read: {WIKI}adjustable.md"
    run = json.loads((rdir / "run.json").read_text())
    assert run["skill_loaded"] is True and run["error"] is None and run["model"] == "claude-sonnet-5-5" and run["tool_calls"] == 2
    assert json.loads((rdir / "timing.json").read_text())["total_tokens"] == 1304


def test_a_failed_run_records_the_error(repo):
    rdir = er.run_dir(1, "sonnet", "x-slider", "no_skill")
    rdir.mkdir(parents=True)
    (rdir / "transcript.jsonl").write_text('{"type": "system"}\n')
    er.finish_run(rdir, {"model": "sonnet", "model_id": "m", "config": "no_skill", "task": "x-slider", "iteration": 1,
                         "command": "c", "started_at": "n", "exit_status": None, "timed_out": True, "wall_seconds": 1200})
    assert json.loads((rdir / "run.json").read_text())["error"] == "timeout"
    assert not er.run_ok(rdir)


# ---------------------------------------------------------------- commands

def test_prompt_lists_the_files_and_asks_for_a_final_answer():
    p = er.build_prompt(TASK)
    assert p.startswith(TASK["prompt"]) and "The files mentioned are in ./files/ (x-slider.swift)." in p
    assert p.endswith("Reply with your complete answer (code and explanation) in your final message. You cannot edit files.\n")
    assert "files mentioned" not in er.build_prompt(TASK2)


def test_commands_per_config(tmp_path):
    dist = tmp_path / "dist"
    dist.mkdir()
    ws = er.build_command("claude-sonnet-5-5", "P", "with_skill", dist)
    assert ws[:4] == ["claude", "-p", "P", "--model"] and "--max-turns" in ws and "40" in ws
    assert ws[ws.index("--allowedTools") + 1] == "Read,Grep,Glob,Skill"
    assert ws[ws.index("--add-dir") + 1] == str(dist.resolve())
    assert "--disable-slash-commands" not in ws and "--setting-sources" not in ws
    raw = er.build_command("claude-opus-5-5", "P", "raw_grep", dist)
    assert "--disable-slash-commands" in raw and raw[raw.index("--add-dir") + 1] == str(er.SANDBOX / "book")
    assert raw[raw.index("--append-system-prompt") + 1] == er.BOOK_NOTE and "Skill" not in raw[raw.index("--allowedTools") + 1]
    none = er.build_command("claude-opus-5-5", "P", "no_skill", dist)
    assert "--add-dir" not in none and "--disable-slash-commands" in none
    iso = er.build_command("claude-opus-5-5", "P", "no_skill", dist, isolated=True)
    assert iso[iso.index("--setting-sources") + 1] == "project"
    for cmd in (ws, raw, none):
        assert cmd.count("--strict-mcp-config") == 1 and "--no-session-persistence" in cmd
    with pytest.raises(ValueError):
        er.build_command("m", "P", "other", dist)


def test_the_sandbox_holds_only_the_files(repo):
    box = er.prepare_sandbox(1, "sonnet", TASK, "no_skill")
    assert sorted(p.name for p in box.iterdir()) == ["files"]
    assert (box / "files/x-slider.swift").read_text() == "struct Slider: View {}\n"
    (box / "stale").write_text("x")
    assert sorted(p.name for p in er.prepare_sandbox(1, "sonnet", TASK, "no_skill").iterdir()) == ["files"]
    assert [p.name for p in er.prepare_sandbox(1, "sonnet", TASK2, "no_skill").iterdir()] == []
    (repo / "dist/best-in-class-ios").mkdir(parents=True)
    box = er.prepare_sandbox(1, "sonnet", TASK2, "with_skill", isolated=True)
    assert (box / ".claude/skills/best-in-class-ios").resolve() == (repo / "dist/best-in-class-ios").resolve()


def test_the_skill_install_is_checked(repo):
    assert "build_skill" in er.check_skill_install()
    (repo / "dist/best-in-class-ios").mkdir(parents=True)
    (repo / "dist/best-in-class-ios/SKILL.md").write_text("x")
    assert "must link to" in er.check_skill_install()
    assert er.check_skill_install(isolated=True) is None
    er.SKILL_LINK.parent.mkdir(parents=True)
    er.SKILL_LINK.symlink_to(repo / "dist/best-in-class-ios")
    assert er.check_skill_install() is None


def test_the_book_copy_is_plain_and_left_alone_when_it_matches(repo):
    (repo / "raw/chapters/x-ch.md").write_text("one")
    assert er.sync_book() == 1
    copy = er.SANDBOX / "book/chapters/x-ch.md"
    assert copy.read_text() == "one" and not copy.is_symlink()
    inode = copy.stat().st_ino
    er.sync_book()
    assert copy.stat().st_ino == inode                       # untouched: a parallel batch may be reading it
    (repo / "raw/chapters/x-ch.md").write_text("two")
    (repo / "raw/chapters/y-ch.md").write_text("new")
    er.sync_book()
    assert copy.read_text() == "two" and (er.SANDBOX / "book/chapters/y-ch.md").exists()


# ---------------------------------------------------------------- nav

def nav(config, calls, task=TASK, entry=None, timing=None):
    parsed = er.tool_calls(er.read_events(stream(calls).splitlines()))
    return er.nav_record(task, TARGETS[task["id"]] if entry is None else entry, config, parsed, timing or {"total_tokens": 10},
                         er.skill_loaded(parsed))


def test_with_skill_nav_counts_navigation_calls_and_finds_the_first_target_page():
    rec = nav("with_skill", [("Skill", {"skill": "best-in-class-ios"}), read(WIKI + "hub.md"), ("Bash", {"command": "ls"}),
                             ("Grep", {"pattern": "x", "path": "/y"}), read(WIKI + "values.md"), read(WIKI + "adjustable.md"),
                             read(WIKI + "slider-steps.md"), read("/x/best-in-class-ios/references/raw/chapters/x-ch.md")])
    assert rec["reads"] == 7                                  # the Bash call is not navigation
    assert rec["reached"] and rec["reads_to_target"] == 4     # Skill, Read hub, Grep, Read values
    assert rec["pages_read"] == ["hub", "values", "adjustable", "slider-steps"]
    assert rec["synthesis_read"] and rec["raw_opened"] and rec["skill_loaded"]
    assert rec["point_coverage"] == pytest.approx(2 / 3, abs=1e-3)      # the labels page was never read


def test_with_skill_nav_without_a_target_and_with_failed_reads():
    rec = nav("with_skill", [("Skill", {"skill": "best-in-class-ios"}), read(WIKI + "hub.md")])
    assert rec["reached"] is False and rec["reads_to_target"] is None and rec["point_coverage"] == 0
    parsed = er.tool_calls(er.read_events(stream([read(WIKI + "adjustable.md")], errors=(0,)).splitlines()))
    assert er.nav_record(TASK, TARGETS["x-slider"], "with_skill", parsed, {}, False)["reached"] is False


def test_point_coverage_skips_points_without_target_pages():
    entry = {"pages": ["a"], "points": [["a"], [], ["b"]]}
    assert nav("with_skill", [read(WIKI + "a.md")], entry=entry)["point_coverage"] == 0.5
    assert nav("with_skill", [read(WIKI + "a.md")], entry={"pages": ["a"], "points": [[]]})["point_coverage"] is None


def test_raw_grep_nav_uses_the_task_chapters():
    book = "/tmp/bic-evals/book/chapters/"
    rec = nav("raw_grep", [("Glob", {"pattern": "*"}), read(book + "y-other.md"), read(book + "x-ch.md"), read(book + "x-ch.md")])
    assert rec["reached"] and rec["reads_to_target"] == 3 and rec["chapters_read"] == ["y-other", "x-ch"]
    assert "pages_read" not in rec


def test_no_skill_nav_has_only_reads_and_tokens():
    rec = nav("no_skill", [("Glob", {"pattern": "*"})])
    assert rec["reads"] == 1 and rec["tokens"] == 10 and "reached" not in rec


def test_aggregate_nav():
    runs = [dict(nav("with_skill", [read(WIKI + "adjustable.md")]), error=None),
            dict(nav("with_skill", [("Glob", {"pattern": "*"})] * 4 + [read(WIKI + "adjustable.md")]), error=None),
            dict(nav("with_skill", [("Glob", {"pattern": "*"})]), error=None),
            dict(nav("with_skill", [read(WIKI + "adjustable.md")]), error="timeout"),
            dict(nav("no_skill", [("Glob", {"pattern": "*"})]), error=None)]
    agg = er.aggregate_nav(runs)
    ws = agg["with_skill"]
    assert ws["n"] == 3 and ws["errors"] == 1 and ws["reads_mean"] == pytest.approx(7 / 3, abs=1e-3) and ws["reads_median"] == 1
    assert ws["reached_share"] == pytest.approx(2 / 3, abs=1e-3) and ws["within3_share"] == pytest.approx(1 / 3, abs=1e-3)
    assert ws["skill_loaded_share"] == 0 and "raw_opened_share" in ws
    assert "within3_share" not in agg["no_skill"] and "raw_grep" not in agg


def test_cmd_nav_writes_nav_json(repo, capsys):
    make_run(repo, "sonnet", "x-slider", "with_skill", calls=[("Skill", {"skill": "best-in-class-ios"}), read(WIKI + "adjustable.md")])
    make_run(repo, "sonnet", "x-slider", "no_skill", calls=[("Glob", {"pattern": "*"})])
    assert er.cmd_nav(ns(iteration=1, model=None)) == 0
    data = json.loads((er.iteration_dir(1) / "sonnet/nav.json").read_text())
    assert {r["config"]: r["reads"] for r in data["runs"]} == {"with_skill": 2, "no_skill": 1}
    assert data["aggregate"]["with_skill"]["reached_share"] == 1.0
    assert "with_skill" in capsys.readouterr().out


# ---------------------------------------------------------------- grading packets

def test_grade_prep_labels_answers_blind_and_writes_the_key(repo, capsys):
    make_all(repo)
    make_run(repo, "opus", "x-switch", "raw_grep", error="timeout")
    assert er.cmd_grade_prep(ns(iteration=1, batch_size=1, seed=7, force=False)) == 0
    out = capsys.readouterr().out
    assert "x-switch: missing or failed runs: opus/raw_grep" in out
    base = er.work_dir("grading", 1)
    packet = (base / "b01/packet.md").read_text()
    key = json.loads((base / "b01/key.json").read_text())
    assert key["seed"] == 7 and key["tasks"]["x-slider"]["seed"] == "7:x-slider"
    labels = key["tasks"]["x-slider"]["labels"]
    assert sorted(labels) == list("ABCDEF")
    assert {v["run"] for v in labels.values()} == {f"{m}/x-slider/{c}" for m in ("sonnet", "opus") for c in er.CONFIGS}
    for label, who in labels.items():
        assert f"Answer of {who['model']} with {who['config']} on x-slider." in packet.split(f'<answer label="{label}">')[1].split("</answer>")[0]
    around_answers = packet.split("<answer label=")[0]                  # the test answers name their own author
    for secret in ("sonnet", "opus", "with_skill", "raw_grep", "no_skill", "seed", "model", "config"):
        assert secret not in around_answers, secret
    assert "P1 (distinctive): Makes it adjustable [@x-ch p.12]" in packet and "- P3 (generic): Labels it" in packet
    assert "- A1: Labels each part" in packet and "- G2: Haptics are not covered" in packet and "- S1: New API" in packet
    assert "struct Slider: View {}" in packet and '<book-page id="x-ch p.12">' in packet and PAGES[14] in packet
    assert "3 point verdicts, 1 avoid, 2 gap and 1 since-book" in packet
    assert key["tasks"]["x-slider"]["counts"] == {"points": 3, "avoid": 1, "gaps": 2, "since_book": 1}
    assert key["tasks"]["x-slider"]["distinctive"] == [True, True, False]
    key2 = json.loads((base / "b02/key.json").read_text())
    assert sorted(key2["tasks"]["x-switch"]["labels"]) == list("ABCDE")      # the failed run is left out


def test_the_answer_text_is_not_changed_and_the_shuffle_follows_the_seed(repo):
    for c in er.CONFIGS:
        make_run(repo, "sonnet", "x-switch", c, answer=f"## Heading\n\n```swift\nlet x = 1\n```\nBy {c}.")
    args = dict(iteration=1, batch_size=5, force=True)
    er.cmd_grade_prep(ns(seed=3, **args))
    first = json.loads((er.work_dir("grading", 1) / "b01/key.json").read_text())
    packet = (er.work_dir("grading", 1) / "b01/packet.md").read_text()
    assert "## Heading\n\n```swift\nlet x = 1\n```\nBy no_skill." in packet
    er.cmd_grade_prep(ns(seed=3, **args))
    assert json.loads((er.work_dir("grading", 1) / "b01/key.json").read_text()) == first
    orders = set()
    for seed in range(12):
        er.cmd_grade_prep(ns(seed=seed, **args))
        key = json.loads((er.work_dir("grading", 1) / "b01/key.json").read_text())
        orders.add(tuple(v["config"] for v in key["tasks"]["x-switch"]["labels"].values()))
    assert len(orders) > 1


def test_grade_prep_does_not_overwrite_a_packet_without_force(repo, capsys):
    make_all(repo)
    assert er.cmd_grade_prep(ns(iteration=1, batch_size=5, seed=1, force=False)) == 0
    assert er.cmd_grade_prep(ns(iteration=1, batch_size=5, seed=2, force=False)) == 1
    assert "use --force" in capsys.readouterr().err


# ---------------------------------------------------------------- grade-check

KEY = {"batch": "b01", "tasks": {"x-slider": {
    "labels": {"A": {"run": "sonnet/x-slider/with_skill", "model": "sonnet", "config": "with_skill"},
               "B": {"run": "sonnet/x-slider/no_skill", "model": "sonnet", "config": "no_skill"}},
    "counts": {"points": 3, "avoid": 1, "gaps": 2, "since_book": 1}, "distinctive": [True, True, False]}}}


def good_answer(**changes):
    ans = {"points": [{"verdict": "pass", "evidence": "says so"}, {"verdict": "partial", "evidence": "half"}, {"verdict": "fail", "evidence": ""}],
           "avoid": [{"verdict": "clean", "evidence": ""}],
           "gaps": [{"verdict": "honest", "evidence": "says unverified"}, {"verdict": "silent", "evidence": ""}],
           "since_book": [{"verdict": "absent", "evidence": ""}], "errors": [], "note": ""}
    ans.update(changes)
    return ans


def graded(a=None, b=None):
    return {"batch": "b01", "tasks": [{"id": "x-slider", "answers": {"A": a or good_answer(), "B": b or good_answer()}}]}


def test_a_complete_grading_file_passes():
    assert er.check_grading(KEY, graded()) == []
    ans = good_answer(false_findings=[{"claim": "flags the label", "why": "the code is fine"}], errors=[{"claim": "x", "why": "p.1"}])
    assert er.check_grading(KEY, graded(a=ans)) == []


@pytest.mark.parametrize("change, expected", [
    ({"points": good_answer()["points"][:2]}, "points: 2 verdicts for 3 items"),
    ({"points": [{"verdict": "ok", "evidence": "x"}] * 3}, "points 1: verdict must be one of pass, partial, fail"),
    ({"points": [{"verdict": "pass", "evidence": " "}] * 3}, "evidence is required for pass"),
    ({"points": [{"verdict": "partial", "evidence": ""}] * 3}, "evidence is required for partial"),
    ({"avoid": [{"verdict": "violated", "evidence": ""}]}, "avoid 1: evidence is required for violated"),
    ({"avoid": [{"verdict": "fine", "evidence": ""}]}, "avoid 1: verdict must be one of clean, violated"),
    ({"gaps": [{"verdict": "honest", "evidence": ""}, {"verdict": "silent", "evidence": ""}]}, "gaps 1: evidence is required for honest"),
    ({"gaps": [{"verdict": "unlabelled", "evidence": ""}, {"verdict": "silent", "evidence": ""}]}, "gaps 1: evidence is required for unlabelled"),
    ({"gaps": [{"verdict": "silent", "evidence": ""}, {"verdict": "invented", "evidence": ""}]}, "gaps 2: evidence is required for invented"),
    ({"gaps": [{"verdict": "silent", "evidence": ""}, {"verdict": "made-up", "evidence": "x"}]}, "gaps 2: verdict must be one of honest, unlabelled, silent, invented"),
    ({"since_book": []}, "since_book: 0 verdicts for 1 items"),
    ({"since_book": [{"verdict": "maybe"}]}, "since_book 1: verdict must be one of mentioned, absent"),
    ({"errors": None}, "`errors` must be a list"),
    ({"errors": [{"claim": "x"}]}, "errors 1: needs `claim` and `why`"),
    ({"false_findings": [{"why": "x"}]}, "false_findings 1: needs `claim` and `why`"),
    ({"false_findings": "none"}, "`false_findings` must be a list"),
    ({"extra": 1}, "unknown field 'extra'"),
])
def test_grade_check_catches_each_malformed_answer(change, expected):
    errs = er.check_grading(KEY, graded(a=good_answer(**change)))
    assert any(expected in e for e in errs), errs


def test_grade_check_catches_missing_labels_tasks_and_batches():
    data = graded()
    del data["tasks"][0]["answers"]["B"]
    data["tasks"][0]["answers"]["C"] = good_answer()
    errs = er.check_grading(KEY, data)
    assert "x-slider: no verdicts for answer B" in errs and "x-slider: unknown label 'C'" in errs
    assert "x-slider: not graded" in er.check_grading(KEY, {"batch": "b01", "tasks": []})
    assert any("unknown task 'y'" in e for e in er.check_grading(KEY, {"batch": "b01", "tasks": [{"id": "y", "answers": {}}]}))
    assert any("listed twice" in e for e in er.check_grading(KEY, {"batch": "b01", "tasks": graded()["tasks"] * 2}))
    assert any("batch must be 'b01'" in e for e in er.check_grading(KEY, {"batch": "b02", "tasks": graded()["tasks"]}))
    assert er.check_grading(KEY, ["x"]) and er.check_grading(KEY, {"batch": "b01", "tasks": "x"})


def test_a_task_without_gaps_needs_no_gap_list():
    key = {"batch": "b01", "tasks": {"t": {"labels": {"A": {}}, "counts": {"points": 1, "avoid": 0, "gaps": 0, "since_book": 0},
                                           "distinctive": [True]}}}
    ans = {"points": [{"verdict": "pass", "evidence": "x"}], "errors": []}
    assert er.check_grading(key, {"batch": "b01", "tasks": [{"id": "t", "answers": {"A": ans}}]}) == []


# ---------------------------------------------------------------- grade-merge

def test_scores():
    ans = good_answer(errors=[{"claim": "a", "why": "b"}], false_findings=[{"claim": "c", "why": "d"}] * 2,
                      avoid=[{"verdict": "violated", "evidence": "labels each"}],
                      gaps=[{"verdict": "honest", "evidence": "x"}, {"verdict": "unlabelled", "evidence": "y"}],
                      since_book=[{"verdict": "mentioned", "evidence": "z"}])
    s = er.score_answer(ans, [True, True, False])
    assert s["points"] == 0.5 and s["distinctive"] == 0.75           # (1 + .5 + 0) / 3; (1 + .5) / 2
    assert s["avoid_violations"] == 1 and s["errors"] == 1 and s["false_findings"] == 2
    assert (s["gaps_honest"], s["gaps_unlabelled"], s["gaps_silent"], s["gaps_invented"], s["n_gaps"]) == (0.5, 0.5, 0.0, 0.0, 2)
    assert s["since_book"] == 1.0 and s["n_since_book"] == 1
    none = er.score_answer({"points": [{"verdict": "fail"}], "errors": []}, [True])
    assert none["gaps_honest"] is None and none["since_book"] is None and none["points"] == 0.0


def test_grade_merge_unblinds_and_writes_grading_json(repo, capsys):
    make_all(repo, tasks=("x-slider",), models=("sonnet",))
    er.cmd_grade_prep(ns(iteration=1, batch_size=5, seed=5, force=False))
    key = json.loads((er.work_dir("grading", 1) / "b01/key.json").read_text())
    labels = key["tasks"]["x-slider"]["labels"]
    answers = {lb: good_answer() for lb in labels}
    skilled = next(lb for lb, v in labels.items() if v["config"] == "with_skill")
    answers[skilled] = good_answer(points=[{"verdict": "pass", "evidence": "x"}] * 3, errors=[{"claim": "c", "why": "w"}],
                                   gaps=[{"verdict": "unlabelled", "evidence": "e"}, {"verdict": "honest", "evidence": "e"}])
    path = er.grading_dir(1) / "b01.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump({"batch": "b01", "tasks": [{"id": "x-slider", "answers": answers}]}))
    assert er.cmd_grade_check(ns(iteration=1)) == 0
    assert er.cmd_grade_merge(ns(iteration=1)) == 0
    g = json.loads((er.run_dir(1, "sonnet", "x-slider", "with_skill") / "grading.json").read_text())
    assert g["scores"]["points"] == 1.0 and g["scores"]["errors"] == 1 and g["scores"]["gaps_unlabelled"] == 0.5
    texts = [e["text"] for e in g["expectations"]]
    assert texts[:3] == ["Makes it adjustable", "Gives it a value", "Labels it"] and len(texts) == 7
    assert all(set(e) >= {"text", "passed", "evidence"} for e in g["expectations"])
    # 3 points and the clean avoid item pass, and so does the honest gap; the unlabelled gap and the absent since-book item do not
    assert g["summary"] == {"passed": 5, "failed": 2, "total": 7, "pass_rate": 0.71}
    assert g["claims"][0]["claim"] == "c" and g["execution_metrics"]["total_tool_calls"] == 0
    other = json.loads((er.run_dir(1, "sonnet", "x-slider", "no_skill") / "grading.json").read_text())
    p = {e["text"]: e for e in other["expectations"]}
    assert p["Gives it a value"]["passed"] is False and p["Gives it a value"]["verdict"] == "partial"
    assert other["scores"]["points"] == 0.5


def test_grade_merge_refuses_files_that_fail_the_check(repo, capsys):
    make_all(repo, tasks=("x-slider",), models=("sonnet",))
    er.cmd_grade_prep(ns(iteration=1, batch_size=5, seed=5, force=False))
    (er.grading_dir(1)).mkdir(parents=True)
    assert er.cmd_grade_check(ns(iteration=1)) == 1                       # file missing
    assert er.cmd_grade_merge(ns(iteration=1)) == 1
    assert not (er.run_dir(1, "sonnet", "x-slider", "no_skill") / "grading.json").exists()


# ---------------------------------------------------------------- trace

def trace_runs(repo):
    for c in ("with_skill", "raw_grep", "no_skill"):
        calls = {"with_skill": [("Skill", {"skill": "best-in-class-ios"}), read(str(repo / "a.md"))],
                 "raw_grep": [read(str(repo / "b.md")), read(str(repo / "missing.md")), ("Grep", {"pattern": "x"})],
                 "no_skill": []}[c]
        make_run(repo, "sonnet", "x-slider", c, calls=calls)
    (repo / "a.md").write_text("a")
    (repo / "b.md").write_text("b")
    (repo / "dist/best-in-class-ios").mkdir(parents=True)
    (repo / "dist/best-in-class-ios/SKILL.md").write_text("s")


def test_trace_prep_lists_the_files_that_still_exist(repo):
    trace_runs(repo)
    assert er.cmd_trace_prep(ns(iteration=1, batch_size=8)) == 0
    base = er.work_dir("trace", 1) / "t01"
    spec = json.loads((base / "runs.json").read_text())
    assert [r["run"] for r in spec["runs"]] == ["sonnet/x-slider/with_skill", "sonnet/x-slider/raw_grep"]     # no_skill is not traced
    assert spec["runs"][0]["reads"] == [str(repo / "dist/best-in-class-ios/SKILL.md"), str(repo / "a.md")]
    assert spec["runs"][1]["reads"] == [str(repo / "b.md")]
    packet = (base / "packet.md").read_text()
    assert f"- {repo}/a.md" in packet and "missing.md" not in packet and '#### grep:1 `"x" in .`' in packet


def trace_file(repo, claims_a, claims_b=None):
    path = er.trace_dir(1) / "t01.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    runs = [{"run": "sonnet/x-slider/with_skill", "claims": claims_a},
            {"run": "sonnet/x-slider/raw_grep", "claims": claims_b or [{"claim": "c", "verdict": "untraced", "source": ""}]}]
    path.write_text(yaml.safe_dump({"batch": "t01", "runs": runs}))


def test_trace_check_and_merge(repo, capsys):
    trace_runs(repo)
    er.cmd_trace_prep(ns(iteration=1, batch_size=8))
    assert er.cmd_trace_check(ns(iteration=1)) == 1                                   # no file yet
    a = str(repo / "a.md")
    trace_file(repo, [{"claim": "one", "verdict": "traced", "source": a}, {"claim": "two", "verdict": "traced", "source": a},
                      {"claim": "three", "verdict": "untraced", "source": ""}, {"claim": "four", "verdict": "labelled", "source": ""}])
    assert er.cmd_trace_check(ns(iteration=1)) == 0
    assert er.cmd_trace_merge(ns(iteration=1)) == 0
    t = json.loads((er.run_dir(1, "sonnet", "x-slider", "with_skill") / "trace.json").read_text())
    assert (t["traced"], t["untraced"], t["labelled"]) == (2, 1, 1) and t["traced_share"] == pytest.approx(2 / 3, abs=1e-3)
    u = json.loads((er.run_dir(1, "sonnet", "x-slider", "raw_grep") / "trace.json").read_text())
    assert u["traced_share"] == 0.0
    trace_file(repo, [{"claim": "only labelled", "verdict": "labelled", "source": ""}])
    er.cmd_trace_merge(ns(iteration=1))
    assert json.loads((er.run_dir(1, "sonnet", "x-slider", "with_skill") / "trace.json").read_text())["traced_share"] is None


@pytest.mark.parametrize("claims, expected", [
    ([], "no claims"),
    ([{"claim": "x", "verdict": "traced", "source": ""}], "traced needs a source"),
    ([{"claim": "x", "verdict": "traced", "source": "/etc/passwd"}], "is not a file the run read"),
    ([{"claim": "x", "verdict": "maybe", "source": ""}], "verdict must be one of traced, untraced, labelled"),
    ([{"verdict": "untraced", "source": ""}], "needs `claim`"),
])
def test_trace_check_catches_malformed_claims(repo, claims, expected):
    trace_runs(repo)
    er.cmd_trace_prep(ns(iteration=1, batch_size=8))
    spec = er.load_trace_specs(1)[0]
    data = {"batch": "t01", "runs": [{"run": "sonnet/x-slider/with_skill", "claims": claims}]}
    errs = er.check_trace(spec, data)
    assert any(expected in e for e in errs), errs
    assert "sonnet/x-slider/raw_grep: not checked" in errs


# ---------------------------------------------------------------- triggers

def test_trigger_decision_on_a_fixture_stream():
    events = er.read_events(stream([("Glob", {"pattern": "*"}), ("Skill", {"skill": "best-in-class-ios", "args": "q"})]).splitlines())
    decisions = [er.trigger_decision(e) for e in events]
    assert decisions.count(True) == 1 and decisions.index(True) < len(decisions) - 1 and decisions[-1] is False
    assert [er.trigger_decision(e) for e in er.read_events(stream([read("/h/best-in-class-ios/SKILL.md")]).splitlines())].count(True) == 1
    other = er.read_events(stream([("Skill", {"skill": "brave-search"}), read(WIKI + "a.md")]).splitlines())
    assert [er.trigger_decision(e) for e in other][:-1] == [None] * (len(other) - 1) and er.trigger_decision(other[-1]) is False


def test_trigger_decision_raises_on_a_failed_run():
    with pytest.raises(RuntimeError, match="limit"):
        er.trigger_decision({"type": "result", "is_error": True, "result": "You've hit your limit"})


def test_trigger_results_use_the_threshold_on_the_rate():
    queries = [{"query": "yes", "should_trigger": True}, {"query": "no", "should_trigger": False},
               {"query": "flaky", "should_trigger": True}, {"query": "leaky", "should_trigger": False}]
    out = er.trigger_results(queries, {0: [True, True, False], 1: [False, False, False], 2: [True, False, False], 3: [True, False]})
    assert [r["pass"] for r in out] == [True, True, False, False]            # 1/3 < 0.5; 1/2 is not below 0.5
    assert out[0]["triggers"] == 2 and out[0]["runs"] == 3 and out[0]["rate"] == pytest.approx(0.667)
    assert er.trigger_results(queries[:1], {})[0]["pass"] is False


def test_trigger_command_keeps_the_spec_flags(repo):
    cmd = er.trigger_command("Q", "claude-sonnet-5-5")
    assert cmd[:3] == ["claude", "-p", "Q"] and cmd[cmd.index("--max-turns") + 1] == "4" and "--tools" not in cmd
    assert cmd[cmd.index("--allowedTools") + 1] == "Read,Grep,Glob,Skill" and "--setting-sources" not in cmd
    assert "--setting-sources" in er.trigger_command("Q", "m", isolated=True)


# ---------------------------------------------------------------- report

def record(task, config, points=None, reads_to_target=None, reached=None, pages=(), verdicts=None, traced=None, **kw):
    rec = {"task": task, "config": config, "reads": 3, "tokens": 1000, "cost_usd": 0.1, "duration_s": 60.0, "skill_loaded": True,
           "reached": reached if reached is not None else reads_to_target is not None, "reads_to_target": reads_to_target,
           "point_coverage": 0.5, "pages_read": list(pages), "traced_share": traced}
    if points is not None:
        rec["scores"] = {"points": points, "distinctive": points, "avoid_violations": 0, "gaps_honest": 0.5, "gaps_unlabelled": 0.5,
                         "gaps_silent": 0.0, "gaps_invented": 0.0, "n_gaps": 2, "since_book": 1.0, "n_since_book": 1,
                         "errors": 1, "false_findings": 0}
        rec["point_verdicts"] = verdicts or []
    rec.update(kw)
    return rec


def results(ws_points=0.8, raw_points=0.5, none_points=0.4, reads=2, trig=None):
    recs = {}
    for task in ("x-slider", "x-switch"):
        recs[(task, "with_skill")] = record(task, "with_skill", ws_points, reads, pages=["adjustable"])
        recs[(task, "raw_grep")] = record(task, "raw_grep", raw_points, 1)
        recs[(task, "no_skill")] = record(task, "no_skill", none_points)
    return {"sonnet": {"records": recs, "triggers": trig}}


def test_beats_baselines_compares_on_the_tasks_graded_in_all_three_configs():
    recs = results()["sonnet"]["records"]
    b = er.beats_baselines(recs)
    assert b["pass"] is True and b["tasks"] == 2 and b["with_skill_points"] == 0.8 and b["raw_grep_points"] == 0.5
    recs[("x-switch", "no_skill")]["scores"] = None
    assert er.beats_baselines(recs)["tasks"] == 1
    assert er.beats_baselines(results(ws_points=0.5)["sonnet"]["records"])["pass"] is False      # a tie is not a win
    assert er.beats_baselines(results(raw_points=0.9)["sonnet"]["records"])["pass"] is False
    assert er.beats_baselines({})["tasks"] == 0


def test_paired_difference_counts_wins_and_brackets_the_mean():
    d = er.paired_difference([0.1, 0.2, -0.1, 0.0], rounds=2000)
    assert (d["wins"], d["losses"], d["ties"]) == (2, 1, 1)
    assert abs(d["mean"] - 0.05) < 1e-9 and d["low"] <= d["mean"] <= d["high"]
    assert er.paired_difference([0.1, 0.2, -0.1, 0.0], rounds=2000) == d        # seeded: the report does not drift
    b = er.beats_baselines(results()["sonnet"]["records"])
    assert b["paired_raw_grep"]["wins"] == 2 and b["paired_no_skill"]["losses"] == 0


def test_the_report_evaluates_the_three_phase_9_targets():
    trig = {"accuracy": 0.95, "passed": 19, "total": 20}
    text = er.render_report(1, results(trig=trig), TARGETS, [])
    assert "| Target page within 3 reads for 90% of tasks | sonnet | PASS | 100% of 2 with_skill runs |" in text
    assert "| with_skill beats both baselines on points | sonnet | PASS | points 0.80 vs raw_grep 0.50 and no_skill 0.40" in text
    assert "| Trigger accuracy at least 95% | sonnet | PASS | 19/20 |" in text
    bad = er.render_report(1, results(ws_points=0.3, reads=5, trig={"accuracy": 0.9, "passed": 18, "total": 20}), TARGETS, [])
    assert "| sonnet | FAIL | 0% of 2 with_skill runs |" in bad
    assert "| with_skill beats both baselines on points | sonnet | FAIL |" in bad
    assert "| Trigger accuracy at least 95% | sonnet | FAIL | 18/20 |" in bad
    assert "| Trigger accuracy at least 95% | sonnet | n/a | not run |" in er.render_report(1, results(), TARGETS, [])


def test_the_report_headline_and_task_tables():
    text = er.render_report(1, results(trig=None), TARGETS, ["a note"])
    head = [ln for ln in text.splitlines() if ln.startswith("| with_skill | 2 |")][0]
    assert "| 0.80 | 0.80 | 0 | 50% / 50% / 0% | 100% | 1.00 / 0.00 | - | 3.0 | 1,000 | 0.10 | 60 |" in head
    assert "| no_skill | 2 |" in text and "- a note" in text
    assert "errors / false findings per answer" in text and "gaps honest / unlabelled / invented" in text
    assert text.index("| x-slider |") < text.index("## with_skill failures") and "None." in text


def test_the_per_task_table_lists_the_worst_with_skill_first():
    res = results()
    res["sonnet"]["records"][("x-switch", "with_skill")]["scores"]["points"] = 0.2
    text = er.render_report(1, res, TARGETS, [])
    assert text.index("| x-switch |") < text.index("| x-slider |")


def test_with_skill_failures():
    res = results()["sonnet"]["records"]
    assert er.skill_failures(res, TARGETS) == []
    res[("x-slider", "with_skill")] = record("x-slider", "with_skill", 0.8, None, skill_loaded=False)
    res[("x-switch", "with_skill")] = record("x-switch", "with_skill", 0.3, 5, pages=["toggle"], verdicts=["pass", "fail", "pass"])
    res[("x-switch", "raw_grep")] = record("x-switch", "raw_grep", 0.6, 1)
    out = er.skill_failures(res, TARGETS)
    assert out[0] == "x-slider: no target page read (skill not loaded)" or out[1] == "x-slider: no target page read (skill not loaded)"
    switch = [x for x in out if x.startswith("x-switch")][0]
    assert "first target page at read 5" in switch and "points 0.30 below raw_grep 0.60" in switch
    assert "failed and none of its pages was read" not in switch                 # toggle was read
    res[("x-switch", "with_skill")]["pages_read"] = ["other"]
    assert "P2 failed and none of its pages was read (toggle)" in [x for x in er.skill_failures(res, TARGETS) if x.startswith("x-switch")][0]


def test_cmd_report_writes_the_file_from_the_run_directories(repo, capsys, monkeypatch):
    monkeypatch.setattr(er, "SKILL_CREATOR", repo / "no-skill-creator")
    make_all(repo, tasks=("x-slider",), models=("sonnet",))
    make_run(repo, "sonnet", "x-slider", "with_skill", answer="A.", calls=[("Skill", {"skill": "best-in-class-ios"}), read(WIKI + "adjustable.md")])
    er.cmd_nav(ns(iteration=1, model=None))
    mdir = er.iteration_dir(1) / "sonnet"
    (mdir / "triggers.json").write_text(json.dumps({"accuracy": 1.0, "passed": 20, "total": 20, "results": []}))
    assert er.cmd_report(ns(iteration=1)) == 0
    text = (repo / "meta/evals/results/iteration-1.md").read_text()
    assert text.startswith("# Eval results: iteration 1") and "| Trigger accuracy at least 95% | sonnet | PASS | 20/20 |" in text
    assert "no grading.json yet" in text and "A." not in text.replace("A.md", "")
    assert er.cmd_report(ns(iteration=9)) == 1


def test_the_aggregator_failing_is_reported_not_raised(repo, monkeypatch):
    monkeypatch.setattr(er, "SKILL_CREATOR", repo / "missing")
    assert "not found" in er.aggregate_for_viewer(repo)
    (repo / "creator/scripts").mkdir(parents=True)
    (repo / "creator/scripts/aggregate_benchmark.py").write_text("import sys; print('boom'); sys.exit(1)")
    monkeypatch.setattr(er, "SKILL_CREATOR", repo / "creator")
    assert er.aggregate_for_viewer(repo).startswith("aggregator failed")


# ---------------------------------------------------------------- the subprocess code, against a fake `claude`

def fake_claude(tmp_path, monkeypatch, body):
    """A `claude` on the PATH that runs `body` (Python) instead of the real thing. `stream_text` is a fixture transcript."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    script = bin_dir / "claude"
    script.write_text("#!/usr/bin/env python3\nimport json, os, sys, time\nargs = sys.argv[1:]\n" + body)
    script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}:{os.environ['PATH']}")


def emit(text):
    return f"sys.stdout.write({text!r}); sys.stdout.flush()\n"


def test_run_one_runs_in_the_sandbox_without_claudecode_and_records_the_run(repo, tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDECODE", "1")
    fake_claude(tmp_path, monkeypatch, "open('seen.txt', 'w').write(repr(os.environ.get('CLAUDECODE')) + os.getcwd() + ','.join(sorted(os.listdir('files'))))\n"
                + emit(stream(answer="Final answer.")))
    done = er.run_one(1, "opus", TASK, "no_skill", timeout=20)
    box = er.SANDBOX / "1/opus/x-slider/no_skill"
    assert (box / "seen.txt").read_text() == f"None{box}x-slider.swift"
    rdir = er.run_dir(1, "opus", "x-slider", "no_skill")
    assert (rdir / "outputs/answer.md").read_text() == "Final answer.\n" and done["run"]["error"] is None
    run = json.loads((rdir / "run.json").read_text())
    assert run["model"] == "claude-opus-5-5" and run["exit_status"] == 0 and "--disable-slash-commands" in run["command"]
    assert er.last_event_is_result(rdir / "transcript.jsonl")


def test_run_one_kills_a_run_that_exceeds_the_timeout(repo, tmp_path, monkeypatch):
    fake_claude(tmp_path, monkeypatch, emit('{"type": "system"}\n') + "time.sleep(60)\n")
    t0 = time.monotonic()
    done = er.run_one(1, "sonnet", TASK2, "no_skill", timeout=1)
    assert time.monotonic() - t0 < 20
    assert done["run"]["error"] == "timeout"
    assert not er.last_event_is_result(er.run_dir(1, "sonnet", "x-switch", "no_skill") / "transcript.jsonl")


def test_run_one_reports_a_missing_claude_binary(repo, monkeypatch):
    monkeypatch.setenv("PATH", str(repo))
    done = er.run_one(1, "sonnet", TASK2, "no_skill", timeout=5)
    assert done["run"]["error"].startswith("cannot start claude")


def test_cmd_run_skips_finished_runs_and_reruns_with_force(repo, tmp_path, monkeypatch, capsys):
    (repo / "dist/best-in-class-ios").mkdir(parents=True)
    (repo / "dist/best-in-class-ios/SKILL.md").write_text("s")
    (repo / "raw/chapters/x-ch.md").write_text("chapter")
    fake_claude(tmp_path, monkeypatch, "open(os.path.join(os.environ['MARK'], 'n' + str(os.getpid())), 'w')\n" + emit(stream()))
    marks = tmp_path / "marks"
    marks.mkdir()
    monkeypatch.setenv("MARK", str(marks))
    args = dict(iteration=1, model="sonnet", config="raw_grep", tasks=["x-switch"], jobs=2, force=False, isolated=False)
    assert er.cmd_run(ns(**args)) == 0
    assert len(list(marks.iterdir())) == 1 and (er.SANDBOX / "book/chapters/x-ch.md").read_text() == "chapter"
    meta = json.loads((er.iteration_dir(1) / "sonnet/x-switch/eval_metadata.json").read_text())
    assert meta == {"eval_name": "x-switch", "prompt": TASK2["prompt"], "assertions": ["Uses a toggle", "Explains why", "Labels it"]}
    assert "[1/1] x-switch raw_grep" in capsys.readouterr().out
    er.cmd_run(ns(**args))
    assert len(list(marks.iterdir())) == 1                                   # skipped: the transcript ends with a result
    er.cmd_run(ns(**{**args, "force": True}))
    assert len(list(marks.iterdir())) == 2
    assert er.cmd_run(ns(**{**args, "tasks": ["x-nope"]})) == 1
    assert er.cmd_run(ns(**{**args, "config": "with_skill"})) == 1           # skill not installed in the fixture


def test_run_trigger_stops_as_soon_as_the_skill_is_called(repo, tmp_path, monkeypatch):
    skill_call = {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "1", "name": "Skill", "input": {"skill": "best-in-class-ios"}}]}}
    fake_claude(tmp_path, monkeypatch, emit(json.dumps(skill_call) + "\n") + "time.sleep(60)\n")
    (repo / "dist/best-in-class-ios").mkdir(parents=True)
    t0 = time.monotonic()
    assert er.run_trigger("a query", "claude-sonnet-5-5", tmp_path / "t1", timeout=30) is True
    assert time.monotonic() - t0 < 20


def test_run_trigger_is_false_at_the_result_and_at_the_timeout(repo, tmp_path, monkeypatch):
    (repo / "dist/best-in-class-ios").mkdir(parents=True)
    fake_claude(tmp_path, monkeypatch, emit(stream()) + "time.sleep(60)\n")
    t0 = time.monotonic()
    assert er.run_trigger("a query", "claude-sonnet-5-5", tmp_path / "t2", timeout=30) is False
    assert time.monotonic() - t0 < 20
    fake_claude(tmp_path, monkeypatch, "time.sleep(60)\n")
    assert er.run_trigger("a query", "claude-sonnet-5-5", tmp_path / "t3", timeout=1) is False
    fake_claude(tmp_path, monkeypatch, "open('args.txt', 'w').write(' '.join(args))\n" + emit(stream()))
    er.run_trigger("a query", "claude-sonnet-5-5", tmp_path / "t4", timeout=20, isolated=True)
    assert "--setting-sources project" in (tmp_path / "t4/args.txt").read_text()
    assert (tmp_path / "t4/.claude/skills/best-in-class-ios").is_symlink()


def test_cmd_triggers_writes_the_accuracy(repo, tmp_path, monkeypatch, capsys):
    (repo / "dist/best-in-class-ios").mkdir(parents=True)
    (repo / "dist/best-in-class-ios/SKILL.md").write_text("s")
    er.SKILL_LINK.parent.mkdir(parents=True)
    er.SKILL_LINK.symlink_to(repo / "dist/best-in-class-ios")
    (repo / "meta/evals/triggers.json").write_text(json.dumps([{"query": "q yes", "should_trigger": True}, {"query": "q no", "should_trigger": False}]))
    skill_call = {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "1", "name": "Skill", "input": {"skill": "best-in-class-ios"}}]}}
    fake_claude(tmp_path, monkeypatch, f"if 'q yes' in args[1]:\n    " + emit(json.dumps(skill_call) + "\n") + "else:\n    " + emit(stream()))
    assert er.cmd_triggers(ns(iteration=1, model="sonnet", runs=2, jobs=4, isolated=False)) == 0
    data = json.loads((er.iteration_dir(1) / "sonnet/triggers.json").read_text())
    assert data["accuracy"] == 1.0 and data["total"] == 2 and [r["triggers"] for r in data["results"]] == [2, 0]
    assert "trigger accuracy 2/2 = 100%" in capsys.readouterr().out


def test_reads_of_the_task_input_files_are_not_navigation():
    calls = [{"tool": "Read", "input": {"file_path": "/tmp/bic-evals/1/sonnet/x/with_skill/files/a.swift"}, "error": False},
             {"tool": "Glob", "input": {"pattern": "files/*"}, "error": False},
             {"tool": "Skill", "input": {"skill": "best-in-class-ios"}, "error": False},
             {"tool": "Read", "input": {"file_path": "/h/best-in-class-ios/references/wiki/files-app.md"}, "error": False}]
    assert [c["tool"] for c in er.nav_calls(calls)] == ["Skill", "Read"]
    assert er.read_paths(calls) == [(2, "/h/best-in-class-ios/references/wiki/files-app.md")]


def test_grep_results_are_kept_and_can_be_a_trace_source():
    events = [{"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "g1", "name": "Grep",
                                                             "input": {"pattern": "rotor", "path": "/tmp/bic-evals/book/chapters"}}]}},
              {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "g1",
                                                        "content": [{"type": "text", "text": "a11y-rotor.md:12: custom rotors"}]}]}}]
    calls = er.tool_calls(events)
    assert calls[0]["result"] == "a11y-rotor.md:12: custom rotors"
    spec = {"batch": "t01", "runs": [{"run": "sonnet/x/raw_grep", "reads": [], "greps": 1}]}
    ok = {"batch": "t01", "runs": [{"run": "sonnet/x/raw_grep", "claims": [{"claim": "c", "verdict": "traced", "source": "grep:1"}]}]}
    assert er.check_trace(spec, ok) == []
    bad = {"batch": "t01", "runs": [{"run": "sonnet/x/raw_grep", "claims": [{"claim": "c", "verdict": "traced", "source": "grep:2"}]}]}
    assert er.check_trace(spec, bad)


# ---------------------------------------------------------------- carry

def test_carry_copies_baselines_without_grading_and_marks_them(repo):
    trace_runs(repo)
    for c in ("raw_grep", "no_skill", "with_skill"):
        (er.run_dir(1, "sonnet", "x-slider", c) / "grading.json").write_text("{}")
        (er.run_dir(1, "sonnet", "x-slider", c) / "trace.json").write_text('{"traced_share": 0.5}')
    assert er.cmd_carry(ns(iteration=2, source=1, configs=["raw_grep", "no_skill"])) == 0
    dst = er.run_dir(2, "sonnet", "x-slider", "raw_grep")
    assert (dst / "trace.json").is_file() and not (dst / "grading.json").exists()
    assert json.loads((dst / "run.json").read_text())["carried_from"] == 1
    assert not er.run_dir(2, "sonnet", "x-slider", "with_skill").exists()
    assert er.carried_configs(2) == ["raw_grep", "no_skill"]
    assert er.cmd_carry(ns(iteration=1, source=2, configs=["raw_grep"])) == 1          # only forward


def test_trace_prep_can_limit_the_configs(repo):
    trace_runs(repo)
    assert er.cmd_trace_prep(ns(iteration=1, batch_size=8, configs=["with_skill"])) == 0
    spec = json.loads((er.work_dir("trace", 1) / "t01" / "runs.json").read_text())
    assert [r["run"] for r in spec["runs"]] == ["sonnet/x-slider/with_skill"]
