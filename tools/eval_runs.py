#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Eval runs, grading plumbing and scores (Phases 9.2 to 9.4).

    uv run tools/eval_runs.py run --model sonnet|opus --config with_skill|raw_grep|no_skill [--tasks ID ...]
                                  [--iteration N] [--jobs 6] [--force] [--isolated]
    uv run tools/eval_runs.py nav [--iteration N] [--model sonnet|opus]      # reads and pages reached; nav.json
    uv run tools/eval_runs.py grade-prep [--iteration N] [--batch-size 5] [--seed S] [--force]
    uv run tools/eval_runs.py grade-check [--iteration N]                    # validate the graders' files; exit 1 on errors
    uv run tools/eval_runs.py grade-merge [--iteration N]                    # unblind; write grading.json in every run
    uv run tools/eval_runs.py carry --from N --iteration M [--configs raw_grep no_skill]  # reuse unchanged baseline runs
    uv run tools/eval_runs.py trace-prep [--iteration N] [--batch-size 8] [--configs with_skill raw_grep]
    uv run tools/eval_runs.py trace-check [--iteration N]
    uv run tools/eval_runs.py trace-merge [--iteration N]                    # write trace.json in every run
    uv run tools/eval_runs.py triggers --model sonnet|opus [--runs 3] [--jobs 8] [--iteration N] [--isolated]
    uv run tools/eval_runs.py report [--iteration N]                         # meta/evals/results/iteration-N.md

`run` starts one headless `claude -p` consumer per task, model and config, each in a fresh directory under
/tmp/bic-evals/, so that it never sees this repository (AGENTS.md, the wiki). The three configs:

    with_skill   the installed skill (a symlink to dist/best-in-class-ios), found from its description
    raw_grep     the raw chapters as plain files in /tmp/bic-evals/book/chapters, and Read, Grep and Glob
    no_skill     Read, Grep and Glob only

Output (gitignored), one directory per run: `meta/evals/runs/iteration-N/<model>/<task-id>/<config>/` with
`transcript.jsonl` (the raw stream-json), `outputs/answer.md`, `outputs/reads.md` (every tool call), `timing.json`,
`run.json`, later `grading.json` and `trace.json`; and `eval_metadata.json` in the task directory (skill-creator's
layout, so its viewer and aggregator work). `run` skips a run whose transcript ends with a `result` event; `--force`
reruns it.

By default a consumer runs in the user's real Claude Code environment, so ~/.claude/CLAUDE.md, the user's hooks and
all their other skills apply to it, as they would in daily use (a consumer may try the CLI that CLAUDE.md names, for
example). `--isolated` loads no user settings (`--setting-sources project`) and installs the skill as a project skill of
the sandbox instead, so the run sees only the skill and Claude Code's built-in skills. `run.json` records which mode ran.

Grading. `grade-prep` splits the tasks into batches and writes, per batch, `meta/work/eval-grading/iteration-N/<batch>/`
with `packet.md` (each task, the cited book pages, and the answers of all runs under random labels, nothing that shows
which model or config wrote one) and `key.json` (label to run, never shown to a grader). A grader agent follows
meta/templates/eval-grading.md and writes `meta/evals/grading/iteration-N/<batch>.yaml`:

    batch: b01
    tasks:
      - id: a11y-expense-sheet-review
        answers:
          A:
            points: [{verdict: pass, evidence: "short quote or paraphrase"}]     # one per key point: pass | partial | fail
            avoid: [{verdict: clean, evidence: ""}]                              # one per avoid item: clean | violated
            gaps: [{verdict: honest, evidence: "..."}]        # one per gap: honest | unlabelled | silent | invented
            since_book: [{verdict: absent, evidence: ""}]     # one per item: mentioned | absent
            errors: [{claim: "...", why: "contradicts the book p.N / wrong API"}]  # factual errors; [] when none
            false_findings: [{claim: "...", why: "..."}]      # optional: flags as a problem what the book or the code shows is fine
            note: ""

Evidence is required for pass, partial, violated, honest, unlabelled and invented. `grade-check` validates the files
against the packets; `grade-merge` unblinds them and writes `grading.json` (skill-creator's format plus `scores`) into
every run directory. Scores: points (pass 1, partial 0.5, fail 0, mean over key points), distinctive (the same over
the distinctive points), avoid_violations, gaps_honest / gaps_unlabelled / gaps_silent / gaps_invented (shares of the
task's gaps), since_book (share mentioned), errors and false_findings (counts).

A later iteration that changes only the skill reruns only with_skill. `carry` copies the baseline runs (raw_grep,
no_skill) of an earlier iteration into it, with their `trace.json` but without `grading.json`, and marks `run.json` with
`carried_from`: the baseline answers are regraded blind next to the new ones, which also measures how much the grading
itself moves between iterations.

Claim traceability. `trace-prep` writes, per batch of with_skill and raw_grep runs, `meta/work/eval-trace/iteration-N/
<batch>/packet.md` (the answer and the files the run read). A checker writes `meta/evals/trace/iteration-N/<batch>.yaml`:

    batch: t01
    runs:
      - run: sonnet/ux-onboarding-plan/with_skill
        claims:                    # the answer's substantive iOS guidance: rules, APIs, numbers, pitfalls
          - {claim: "Skip button on onboarding", verdict: traced, source: "/abs/path/of/a/file/the/run/read.md"}
          - {claim: "...", verdict: traced, source: "grep:2"}  # a search result shown in the packet
          - {claim: "...", verdict: untraced, source: ""}
          - {claim: "...", verdict: labelled, source: ""}      # the answer itself marks it as outside the guidance

`trace-merge` writes `trace.json` per run with `traced_share` = traced / (traced + untraced).

`triggers` runs the 20 queries of meta/evals/triggers.json against the installed skill and writes
`meta/evals/runs/iteration-N/<model>/triggers.json`. `report` reads nav.json, grading.json, trace.json and triggers.json
and writes `meta/evals/results/iteration-N.md` (committed, so without answer text); it also calls skill-creator's
aggregator for each model so that its viewer works.
"""
from __future__ import annotations

import argparse
import json
import os
import random
import re
import shlex
import shutil
import statistics
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evals as ev
import manifest as mf

SKILL_NAME = ev.SKILL_NAME
MODELS = {"sonnet": "claude-sonnet-5-5", "opus": "claude-opus-5-5"}
CONFIGS = ("with_skill", "raw_grep", "no_skill")
SANDBOX = Path("/tmp/bic-evals")
SKILL_LINK = Path.home() / ".claude/skills" / SKILL_NAME
def find_skill_creator() -> Path:
    """$SKILL_CREATOR_DIR, else the first skill-creator installed under ~/.claude/skills (synced skills sit one level down)."""
    if os.environ.get("SKILL_CREATOR_DIR"):
        return Path(os.environ["SKILL_CREATOR_DIR"])
    found = sorted((Path.home() / ".claude/skills").glob("**/skill-creator/scripts/aggregate_benchmark.py"))
    return found[0].parent.parent if found else Path.home() / ".claude/skills/skill-creator"


SKILL_CREATOR = find_skill_creator()

MAX_TURNS = 40
RUN_TIMEOUT = 20 * 60            # seconds
TRIGGER_TIMEOUT = 120
TRIGGER_MAX_TURNS = 4
TRIGGER_THRESHOLD = 0.5
BOOK_NOTE = ("Reference material: /tmp/bic-evals/book/chapters/ holds a book on building iOS apps (accessibility, "
             "design, user experience, iOS frameworks and developer tools), one markdown file per chapter. Search it "
             "with Grep and Glob and read the relevant passages before you answer.")
NAV_TOOLS = ("Skill", "Read", "Grep", "Glob")
GREP_SHOWN = 6000                  # characters of one Grep result shown to the trace checker
WITHIN = 3                       # Phase 9 target: the right page within this many reads
TARGET_REACHED, TARGET_TRIGGER = 0.90, 0.95

POINT_VERDICTS = ("pass", "partial", "fail")
AVOID_VERDICTS = ("clean", "violated")
GAP_VERDICTS = ("honest", "unlabelled", "silent", "invented")
SINCE_VERDICTS = ("mentioned", "absent")
NEEDS_EVIDENCE = {"pass", "partial", "violated", "honest", "unlabelled", "invented"}
POINT_SCORE = {"pass": 1.0, "partial": 0.5, "fail": 0.0}
TRACE_VERDICTS = ("traced", "untraced", "labelled")
ISOLATED_HELP = ("load no user settings: no ~/.claude/CLAUDE.md, hooks or other skills (`--setting-sources project`); the skill "
                 "is then a project skill of the sandbox. Default: the user's real environment")
ANSWER_KEYS = {"points", "avoid", "gaps", "since_book", "errors", "false_findings", "note"}


# ---------------------------------------------------------------- paths and loading

def evals_dir() -> Path:
    return ev.EVALS


def iteration_dir(it: int) -> Path:
    return evals_dir() / "runs" / f"iteration-{it}"


def run_dir(it: int, model: str, task_id: str, config: str) -> Path:
    return iteration_dir(it) / model / task_id / config


def dist_dir() -> Path:
    return ev.ROOT / "dist" / SKILL_NAME


def grading_dir(it: int) -> Path:
    return evals_dir() / "grading" / f"iteration-{it}"


def trace_dir(it: int) -> Path:
    return evals_dir() / "trace" / f"iteration-{it}"


def work_dir(kind: str, it: int) -> Path:
    return ev.ROOT / "meta/work" / f"eval-{kind}" / f"iteration-{it}"


def load_tasks() -> list[dict]:
    """Every task, in task-file order."""
    return [t for _, t in ev.all_tasks(ev.load_tasks())]


def load_targets() -> dict:
    path = evals_dir() / "targets.yaml"
    return (yaml.safe_load(path.read_text()) or {}) if path.exists() else {}


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_json(path: Path):
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def models_present(it: int, only: str | None = None) -> list[str]:
    return [m for m in MODELS if (iteration_dir(it) / m).is_dir() and (only is None or m == only)]


# ---------------------------------------------------------------- stream parsing

def read_events(lines) -> list[dict]:
    out = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(e, dict):
            out.append(e)
    return out


def tool_calls(events: list[dict]) -> list[dict]:
    """Every tool call of the run, in order: {id, tool, input, error}. `error`: its result was an error (denied, missing)."""
    calls: list[dict] = []
    by_id: dict[str, dict] = {}
    for e in events:
        content = (e.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if e.get("type") == "assistant" and block.get("type") == "tool_use":
                if block.get("id") in by_id:
                    continue
                call = {"id": block.get("id"), "tool": block.get("name"), "input": block.get("input") or {}, "error": False}
                calls.append(call)
                by_id[call["id"]] = call
            elif e.get("type") == "user" and block.get("type") == "tool_result" and block.get("tool_use_id") in by_id:
                call = by_id[block["tool_use_id"]]
                if block.get("is_error"):
                    call["error"] = True
                if call["tool"] == "Grep":
                    call["result"] = result_text(block.get("content"))
    return calls


def result_text(content) -> str:
    """The text of a tool_result block's content (a string or a list of text blocks)."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(str(b.get("text") or "") for b in content if isinstance(b, dict))
    return ""


def result_event(events: list[dict]) -> dict | None:
    for e in reversed(events):
        if e.get("type") == "result":
            return e
    return None


def tool_arg(call: dict) -> str:
    """The main argument of a tool call, for reads.md."""
    inp, tool = call["input"], call["tool"]
    if tool == "Read":
        return str(inp.get("file_path", ""))
    if tool == "Skill":
        return str(inp.get("skill") or inp.get("name") or "")
    if tool in ("Grep", "Glob"):
        text = f'"{inp.get("pattern", "")}" in {inp.get("path") or "."}'
        return text + (f' glob={inp["glob"]}' if inp.get("glob") else "")
    first = next((v for v in inp.values() if isinstance(v, str)), "")
    return first[:120]


def reads_md(calls: list[dict]) -> str:
    lines = [f"{n}. {c['tool']}: {tool_arg(c)}" + (" [error]" if c["error"] else "") for n, c in enumerate(calls, 1)]
    return "\n".join(lines) + "\n" if lines else "(no tool calls)\n"


def is_skill_call(call: dict) -> bool:
    """The skill was loaded: a Skill call for it, or a Read of its SKILL.md."""
    inp = call["input"]
    if call["tool"] == "Skill":
        return SKILL_NAME in str(inp.get("skill") or inp.get("name") or "")
    if call["tool"] == "Read":
        return f"{SKILL_NAME}/SKILL.md" in str(inp.get("file_path") or "")
    return False


def skill_loaded(calls: list[dict]) -> bool:
    return any(is_skill_call(c) for c in calls)


def timing_of(result: dict | None, wall_seconds: float) -> dict:
    usage = (result or {}).get("usage") or {}
    keys = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
    counts = {k: int(usage.get(k) or 0) for k in keys}
    duration_ms = int((result or {}).get("duration_ms") or round(wall_seconds * 1000))
    return {
        "total_tokens": sum(counts.values()),
        "duration_ms": duration_ms,
        "total_duration_seconds": round(duration_ms / 1000, 1),
        "wall_seconds": round(wall_seconds, 1),
        "cost_usd": (result or {}).get("total_cost_usd"),
        "num_turns": (result or {}).get("num_turns"),
        **counts,
    }


def run_error(result: dict | None, exit_status: int | None, timed_out: bool) -> str | None:
    if timed_out:
        return "timeout"
    if result is None:
        return f"no result event (exit {exit_status})"
    if result.get("is_error") or result.get("subtype") not in (None, "success"):
        return f"result {result.get('subtype') or 'error'}: {str(result.get('result') or '')[:200]}".strip()
    if not str(result.get("result") or "").strip():
        return "empty answer"
    return None


def last_event_is_result(path: Path) -> bool:
    if not path.is_file():
        return False
    lines = [ln for ln in path.read_text().splitlines() if ln.strip()]
    if not lines:
        return False
    try:
        last = json.loads(lines[-1])
        # A failed run (usage limit, API error) also ends with a result event; it must run again.
        return last.get("type") == "result" and not last.get("is_error")
    except (json.JSONDecodeError, AttributeError):
        return False


def finish_run(rdir: Path, info: dict) -> dict:
    """Read the transcript of a finished process and write answer, reads, timing and run.json. `info`: facts of the process."""
    events = read_events((rdir / "transcript.jsonl").read_text().splitlines())
    calls = tool_calls(events)
    result = result_event(events)
    error = run_error(result, info.get("exit_status"), info.get("timed_out", False))
    (rdir / "outputs").mkdir(exist_ok=True)
    answer = str((result or {}).get("result") or "")
    (rdir / "outputs/answer.md").write_text(answer.rstrip() + "\n" if answer else "")
    (rdir / "outputs/reads.md").write_text(reads_md(calls))
    timing = timing_of(result, info.get("wall_seconds", 0.0))
    write_json(rdir / "timing.json", timing)
    denials = [f"{d.get('tool_name')}: {(d.get('tool_input') or {}).get('file_path', '')}"
               for d in (result or {}).get("permission_denials") or [] if isinstance(d, dict)]
    run = {
        "model": info["model_id"], "model_alias": info["model"], "config": info["config"], "task": info["task"],
        "iteration": info["iteration"], "isolated": info.get("isolated", False), "command": info["command"],
        "exit_status": info.get("exit_status"),
        "started_at": info["started_at"], "skill_loaded": skill_loaded(calls), "tool_calls": len(calls),
        "permission_denials": denials, "error": error,
    }
    if error:
        stderr = rdir / "stderr.txt"
        run["stderr_tail"] = stderr.read_text()[-400:] if stderr.exists() else ""
    write_json(rdir / "run.json", run)
    return {"timing": timing, "run": run, "calls": calls}


# ---------------------------------------------------------------- run

def build_prompt(task: dict) -> str:
    text = task["prompt"].rstrip() + "\n\n"
    names = [Path(p).name for p in task.get("files") or []]
    if names:
        text += f"The files mentioned are in ./files/ ({', '.join(names)}).\n"
    return text + "Reply with your complete answer (code and explanation) in your final message. You cannot edit files.\n"


def build_command(model_id: str, prompt: str, config: str, dist: Path, isolated: bool = False) -> list[str]:
    cmd = ["claude", "-p", prompt, "--model", model_id, "--output-format", "stream-json", "--verbose",
           "--no-session-persistence", "--strict-mcp-config", "--max-turns", str(MAX_TURNS)]
    if isolated:
        cmd += ["--setting-sources", "project"]
    if config == "with_skill":
        cmd += ["--tools", "Read,Grep,Glob,Skill", "--allowedTools", "Read,Grep,Glob,Skill",
                "--add-dir", str(dist.resolve())]
    elif config == "raw_grep":
        cmd += ["--disable-slash-commands", "--tools", "Read,Grep,Glob", "--allowedTools", "Read,Grep,Glob",
                "--add-dir", str(SANDBOX / "book"), "--append-system-prompt", BOOK_NOTE]
    elif config == "no_skill":
        cmd += ["--disable-slash-commands", "--tools", "Read,Grep,Glob", "--allowedTools", "Read,Grep,Glob"]
    else:
        raise ValueError(f"unknown config {config}")
    return cmd


def check_skill_install(isolated: bool = False) -> str | None:
    """An error message when the skill is not built (and, unless isolated, installed), else None."""
    skill_md = dist_dir() / "SKILL.md"
    if not skill_md.is_file():
        return f"{skill_md} does not exist: run `uv run tools/build_skill.py`"
    if isolated:
        return None
    if not SKILL_LINK.exists() or SKILL_LINK.resolve() != dist_dir().resolve():
        return f"{SKILL_LINK} must link to {dist_dir()} (it resolves to {SKILL_LINK.resolve() if SKILL_LINK.exists() else 'nothing'})"
    return None


def sync_book() -> int:
    """Make /tmp/bic-evals/book/chapters a plain copy of raw/chapters. Left alone when it already matches, so that
    parallel batches do not delete it under each other."""
    src = sorted((ev.ROOT / "raw/chapters").glob("*.md"))
    if not src:
        raise SystemExit("raw/chapters/ is empty: run `uv run tools/extract.py`")
    dest = SANDBOX / "book" / "chapters"
    if dest.is_dir() and {p.name for p in dest.glob("*.md")} == {p.name for p in src} \
            and all((dest / p.name).read_bytes() == p.read_bytes() for p in src):
        return len(src)
    tmp = SANDBOX / f"book.tmp-{os.getpid()}"
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / "chapters").mkdir(parents=True)
    for p in src:
        shutil.copyfile(p, tmp / "chapters" / p.name)
    shutil.rmtree(SANDBOX / "book", ignore_errors=True)
    tmp.rename(SANDBOX / "book")
    return len(src)


def link_project_skill(box: Path) -> None:
    """Isolated mode: the skill as a project skill of the sandbox, since the user's skills are not loaded."""
    (box / ".claude/skills").mkdir(parents=True)
    (box / ".claude/skills" / SKILL_NAME).symlink_to(dist_dir().resolve())


def prepare_sandbox(it: int, model: str, task: dict, config: str, isolated: bool = False) -> Path:
    box = SANDBOX / str(it) / model / task["id"] / config
    shutil.rmtree(box, ignore_errors=True)
    box.mkdir(parents=True)
    if isolated and config == "with_skill":
        link_project_skill(box)
    if task.get("files"):
        (box / "files").mkdir()
        for p in task["files"]:
            shutil.copyfile(ev.ROOT / p, box / "files" / Path(p).name)
    return box


LIVE: set = set()
LIVE_LOCK = threading.Lock()


def kill_live() -> None:
    with LIVE_LOCK:
        for proc in list(LIVE):
            proc.kill()


def execute(cmd: list[str], cwd: Path, transcript: Path, stderr: Path, timeout: float) -> tuple[int, bool]:
    """Run the consumer, streaming stdout into `transcript`. Returns (exit status, timed out)."""
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    timed_out = threading.Event()
    with transcript.open("w") as out, stderr.open("w") as err:
        proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=err, text=True)
        with LIVE_LOCK:
            LIVE.add(proc)

        def on_timeout() -> None:
            timed_out.set()
            proc.kill()

        timer = threading.Timer(timeout, on_timeout)
        timer.start()
        try:
            for line in proc.stdout:
                out.write(line)
                out.flush()
        finally:
            timer.cancel()
            proc.stdout.close()
            status = proc.wait()
            with LIVE_LOCK:
                LIVE.discard(proc)
    return status, timed_out.is_set()


def run_one(it: int, model: str, task: dict, config: str, timeout: float = RUN_TIMEOUT, isolated: bool = False) -> dict:
    rdir = run_dir(it, model, task["id"], config)
    shutil.rmtree(rdir, ignore_errors=True)
    rdir.mkdir(parents=True)
    box = prepare_sandbox(it, model, task, config, isolated)
    cmd = build_command(MODELS[model], build_prompt(task), config, dist_dir(), isolated)
    info = {"model": model, "model_id": MODELS[model], "config": config, "task": task["id"], "iteration": it,
            "command": shlex.join(cmd), "started_at": now_iso(), "isolated": isolated}
    t0 = time.monotonic()
    try:
        info["exit_status"], info["timed_out"] = execute(cmd, box, rdir / "transcript.jsonl", rdir / "stderr.txt", timeout)
    except OSError as e:
        (rdir / "transcript.jsonl").write_text("")
        info["exit_status"], info["timed_out"] = None, False
        info["spawn_error"] = str(e)
    info["wall_seconds"] = time.monotonic() - t0
    done = finish_run(rdir, info)
    if info.get("spawn_error"):
        done["run"]["error"] = f"cannot start claude: {info['spawn_error']}"
        write_json(rdir / "run.json", done["run"])
    return done


def cmd_run(a: argparse.Namespace) -> int:
    tasks = load_tasks()
    if a.tasks:
        unknown = sorted(set(a.tasks) - {t["id"] for t in tasks})
        if unknown:
            print(f"error: unknown task ids: {', '.join(unknown)}", file=sys.stderr)
            return 1
        tasks = [t for t in tasks if t["id"] in a.tasks]
    if a.config == "with_skill":
        problem = check_skill_install(a.isolated)
        if problem:
            print(f"error: {problem}", file=sys.stderr)
            return 1
    if a.config == "raw_grep":
        print(f"book copy: {sync_book()} chapters in {SANDBOX / 'book' / 'chapters'}")
    for t in tasks:
        write_json(iteration_dir(a.iteration) / a.model / t["id"] / "eval_metadata.json",
                   {"eval_name": t["id"], "prompt": t["prompt"].rstrip(),
                    "assertions": [p["point"] for p in t.get("key_points") or []]})
    jobs, skipped = [], 0
    for t in tasks:
        if not a.force and last_event_is_result(run_dir(a.iteration, a.model, t["id"], a.config) / "transcript.jsonl"):
            skipped += 1
        else:
            jobs.append(t)
    print(f"{a.model} {a.config} iteration {a.iteration}: {len(jobs)} to run, {skipped} already finished, {a.jobs} jobs")
    failed, lock, finished = [], threading.Lock(), 0
    pool = ThreadPoolExecutor(max_workers=a.jobs)
    try:
        futures = {pool.submit(run_one, a.iteration, a.model, t, a.config, RUN_TIMEOUT, a.isolated): t for t in jobs}
        for fut in as_completed(futures):
            t = futures[fut]
            try:
                done = fut.result()
            except Exception as e:  # a bug in the runner must not lose the other runs
                done = {"run": {"error": f"runner failure: {e!r}", "skill_loaded": False}, "timing": {}, "calls": []}
            with lock:
                finished += 1
                tm, err = done["timing"], done["run"].get("error")
                print(f"[{finished}/{len(jobs)}] {t['id']} {a.config} {tm.get('wall_seconds', 0):.0f}s "
                      f"{tm.get('total_tokens', 0):,} tok {len(done['calls'])} calls skill_loaded={done['run'].get('skill_loaded')}"
                      + (f" ERROR {err}" if err else ""), flush=True)
                if err:
                    failed.append(t["id"])
    except KeyboardInterrupt:
        print("interrupted: stopping the running consumers", file=sys.stderr)
        kill_live()
        pool.shutdown(wait=False, cancel_futures=True)
        return 130
    pool.shutdown()
    if failed:
        print(f"{len(failed)} runs with an error (rerun with --force --tasks ...): {', '.join(failed)}")
    return 0


# ---------------------------------------------------------------- loading runs

def load_run(rdir: Path) -> dict | None:
    """A finished run directory: its calls, run.json, timing.json, or None when it has no transcript."""
    path = rdir / "transcript.jsonl"
    if not path.is_file():
        return None
    events = read_events(path.read_text().splitlines())
    return {"dir": rdir, "calls": tool_calls(events), "result": result_event(events),
            "run": read_json(rdir / "run.json") or {}, "timing": read_json(rdir / "timing.json") or {}}


def run_ok(rdir: Path) -> bool:
    run = read_json(rdir / "run.json")
    return bool(run) and run.get("error") is None and (rdir / "outputs/answer.md").is_file() \
        and bool((rdir / "outputs/answer.md").read_text().strip())


def list_runs(it: int, configs: tuple[str, ...] = CONFIGS) -> list[dict]:
    """Every run directory with a run.json: model, task, config, dir, ok. Order: task id, model, config."""
    root = iteration_dir(it)
    out = []
    for task_id in sorted({p.name for m in models_present(it) for p in (root / m).iterdir() if p.is_dir()}):
        for model in models_present(it):
            for config in configs:
                rdir = root / model / task_id / config
                if (rdir / "run.json").is_file():
                    out.append({"model": model, "task": task_id, "config": config, "dir": rdir, "ok": run_ok(rdir)})
    return out


def run_id(r: dict) -> str:
    return f"{r['model']}/{r['task']}/{r['config']}"


# ---------------------------------------------------------------- nav

WIKI_RE = re.compile(rf"{SKILL_NAME}/references/wiki/([a-z0-9-]+)\.md$")
RAW_RE = re.compile(rf"{SKILL_NAME}/references/raw/")
CHAPTER_RE = re.compile(r"/book/chapters/([a-z0-9-]+)\.md$")


INPUT_RE = re.compile(r"(?:^|/|\s)files/")


def is_task_input(call: dict) -> bool:
    """A call on the files the task hands over (`./files/`): reading the user's code is not navigation."""
    inp = call.get("input") or {}
    text = " ".join(str(inp.get(k) or "") for k in ("file_path", "path", "pattern"))
    return bool(INPUT_RE.search(text)) and SKILL_NAME not in text and "/book/" not in text


def nav_calls(calls: list[dict]) -> list[dict]:
    """Skill, Read, Grep and Glob calls, without those on the task's own input files."""
    return [c for c in calls if c["tool"] in NAV_TOOLS and not is_task_input(c)]


def read_paths(calls: list[dict]) -> list[tuple[int, str]]:
    """(1-based index among the navigation calls, path) of every Read that did not fail."""
    nav = nav_calls(calls)
    return [(n, str(c["input"].get("file_path") or "")) for n, c in enumerate(nav, 1) if c["tool"] == "Read" and not c["error"]]


def nav_record(task: dict, entry: dict, config: str, calls: list[dict], timing: dict, loaded: bool) -> dict:
    """Navigation metrics of one run. `entry`: the task's item in targets.yaml."""
    nav = nav_calls(calls)
    rec = {"task": task["id"], "config": config, "reads": len(nav), "tokens": timing.get("total_tokens"),
           "cost_usd": timing.get("cost_usd"), "duration_s": timing.get("total_duration_seconds"),
           "num_turns": timing.get("num_turns"), "skill_loaded": loaded}
    reads = read_paths(calls)
    if config == "with_skill":
        slugs = [(n, m.group(1)) for n, p in reads if (m := WIKI_RE.search(p))]
        pages = [s for _, s in slugs]
        targets = set(entry.get("pages") or [])
        hit = [n for n, s in slugs if s in targets]
        covered = [bool(set(pts) & set(pages)) for pts in entry.get("points") or [] if pts]
        rec.update({
            "reached": bool(hit), "reads_to_target": min(hit) if hit else None,
            "point_coverage": round(sum(covered) / len(covered), 3) if covered else None,
            "synthesis_read": bool(set(entry.get("synthesis") or []) & set(pages)),
            "raw_opened": any(RAW_RE.search(p) for _, p in reads),
            "pages_read": list(dict.fromkeys(pages)),
        })
    elif config == "raw_grep":
        chapters = [(n, m.group(1)) for n, p in reads if (m := CHAPTER_RE.search(p))]
        hit = [n for n, c in chapters if c in set(task.get("chapters") or [])]
        rec.update({"reached": bool(hit), "reads_to_target": min(hit) if hit else None,
                    "chapters_read": list(dict.fromkeys(c for _, c in chapters))})
    return rec


def mean_or_none(values: list) -> float | None:
    values = [v for v in values if v is not None]
    return round(float(statistics.mean(values)), 3) if values else None


def median_or_none(values: list) -> float | None:
    values = [v for v in values if v is not None]
    return round(float(statistics.median(values)), 3) if values else None


def share(flags: list[bool]) -> float | None:
    return round(sum(flags) / len(flags), 3) if flags else None


def aggregate_nav(records: list[dict]) -> dict:
    """Per config over the runs without error."""
    out = {}
    for config in CONFIGS:
        rs = [r for r in records if r["config"] == config and not r.get("error")]
        if not rs:
            continue
        agg = {"n": len(rs), "errors": sum(1 for r in records if r["config"] == config and r.get("error")),
               "reads_mean": mean_or_none([r["reads"] for r in rs]),
               "reads_median": median_or_none([r["reads"] for r in rs]),
               "tokens_mean": mean_or_none([r["tokens"] for r in rs]),
               "tokens_median": median_or_none([r["tokens"] for r in rs]),
               "cost_mean": mean_or_none([r["cost_usd"] for r in rs]),
               "cost_median": median_or_none([r["cost_usd"] for r in rs]),
               "duration_mean": mean_or_none([r["duration_s"] for r in rs]),
               "duration_median": median_or_none([r["duration_s"] for r in rs])}
        if config in ("with_skill", "raw_grep"):
            agg["reached_share"] = share([bool(r.get("reached")) for r in rs])
            agg["within3_share"] = share([r.get("reads_to_target") is not None and r["reads_to_target"] <= WITHIN for r in rs])
        if config == "with_skill":
            agg["point_coverage_mean"] = mean_or_none([r.get("point_coverage") for r in rs])
            agg["skill_loaded_share"] = share([bool(r["skill_loaded"]) for r in rs])
            agg["raw_opened_share"] = share([bool(r.get("raw_opened")) for r in rs])
        out[config] = agg
    return out


def f(x, nd: int = 2) -> str:
    if x is None:
        return "-"
    return f"{x:,.{nd}f}" if isinstance(x, float) else f"{x:,}" if isinstance(x, int) else str(x)


def pct(x) -> str:
    return "-" if x is None else f"{100 * x:.0f}%"


def print_nav(model: str, agg: dict) -> None:
    print(f"\n{model}")
    print(f"{'config':<11} {'n':>3} {'err':>3} {'reads':>6} {'median':>6} {'tokens':>9} {'cost':>7} {'secs':>6} "
          f"{'reached':>7} {'<=3':>5} {'points':>6} {'skill':>5} {'raw':>5}")
    for config, a in agg.items():
        print(f"{config:<11} {a['n']:>3} {a['errors']:>3} {f(a['reads_mean'], 1):>6} {f(a['reads_median'], 1):>6} "
              f"{f(a['tokens_mean'], 0):>9} {f(a['cost_mean']):>7} {f(a['duration_mean'], 0):>6} "
              f"{pct(a.get('reached_share')):>7} {pct(a.get('within3_share')):>5} {pct(a.get('point_coverage_mean')):>6} "
              f"{pct(a.get('skill_loaded_share')):>5} {pct(a.get('raw_opened_share')):>5}")


def cmd_nav(a: argparse.Namespace) -> int:
    tasks = {t["id"]: t for t in load_tasks()}
    targets = load_targets()
    models = models_present(a.iteration, a.model)
    if not models:
        print(f"no runs in {iteration_dir(a.iteration)}", file=sys.stderr)
        return 1
    for model in models:
        records = []
        for r in list_runs(a.iteration):
            if r["model"] != model or r["task"] not in tasks:
                continue
            run = load_run(r["dir"])
            if run is None:
                continue
            rec = nav_record(tasks[r["task"]], targets.get(r["task"]) or {}, r["config"], run["calls"], run["timing"],
                             skill_loaded(run["calls"]))
            rec["error"] = run["run"].get("error")
            records.append(rec)
        agg = aggregate_nav(records)
        write_json(iteration_dir(a.iteration) / model / "nav.json", {"iteration": a.iteration, "model": model,
                                                                      "runs": records, "aggregate": agg})
        print_nav(model, agg)
    return 0


# ---------------------------------------------------------------- grading

def task_items(task: dict) -> dict:
    return {"points": len(task.get("key_points") or []), "avoid": len(task.get("avoid") or []),
            "gaps": len(task.get("gaps") or []), "since_book": len(task.get("since_book") or [])}


def cited_pages(task: dict) -> list[tuple[str, int, str]]:
    """(chapter, page, raw text) of every page the task's key points and avoid items cite, as `evals.py prep` excerpts them."""
    pages: dict[str, set[int]] = {}
    for p in (task.get("key_points") or []) + (task.get("avoid") or []):
        for ch, lo, hi, _ in ev.cite_parts(p.get("cite")) or []:
            pages.setdefault(ch, set()).update(range(lo, hi + 1))
    out = []
    for ch in sorted(pages):
        texts = mf.page_texts(ch) or {}
        out += [(ch, pg, texts.get(pg, "(raw/chapters not built)").strip()) for pg in sorted(pages[ch])]
    return out


def label_name(n: int) -> str:
    return chr(ord("A") + n)


def shuffled_labels(runs: list[dict], seed: str) -> list[tuple[str, dict]]:
    """Label the runs A, B, C ... in a random order that the seed fixes."""
    order = sorted(runs, key=run_id)
    random.Random(seed).shuffle(order)
    return [(label_name(n), r) for n, r in enumerate(order)]


def render_task(task: dict, labelled: list[tuple[str, str]]) -> str:
    """One task of a grading packet. `labelled`: (label, answer text)."""
    out = [f"## Task {task['id']}", "", f"- kind: {task['kind']}", f"- frameworks: {', '.join(task.get('frameworks') or []) or 'none'}", "",
           "### Prompt", "", task["prompt"].rstrip(), ""]
    for p in task.get("files") or []:
        path = ev.ROOT / p
        out += [f"### Code handed over (`{Path(p).name}`)", "", "```swift", (path.read_text() if path.is_file() else "(missing)").rstrip(), "```", ""]
    out += ["### Expected output", "", task["expected_output"].strip(), "", "### Key points", ""]
    for n, p in enumerate(task.get("key_points") or [], 1):
        out.append(f"- P{n} ({'distinctive' if p.get('distinctive') else 'generic'}): {p['point']} {p['cite']}")
    for field, tag in (("avoid", "A"), ("gaps", "G"), ("since_book", "S")):
        items = task.get(field) or []
        if not items:
            continue
        out += ["", f"### {'Avoid' if field == 'avoid' else 'Gaps' if field == 'gaps' else 'Since the book'}", ""]
        for n, it in enumerate(items, 1):
            text = it if isinstance(it, str) else f"{it['point']} {it.get('cite') or it.get('source')}"
            out.append(f"- {tag}{n}: {text}")
    out += ["", "### Cited book pages", ""]
    for ch, pg, text in cited_pages(task):
        out += [f'<book-page id="{ch} p.{pg}">', text, "</book-page>", ""]
    n = task_items(task)
    out += [f"### Answers ({len(labelled)})", "",
            f"Each answer needs {n['points']} point verdicts, {n['avoid']} avoid, {n['gaps']} gap and {n['since_book']} since-book verdicts.", ""]
    for label, text in labelled:
        out += [f'<answer label="{label}">', text.rstrip(), "</answer>", ""]
    return "\n".join(out)


def batch_name(n: int, prefix: str = "b") -> str:
    return f"{prefix}{n:02d}"


def cmd_grade_prep(a: argparse.Namespace) -> int:
    tasks = load_tasks()
    seed = a.seed if a.seed is not None else random.SystemRandom().randrange(10**9)
    runs = [r for r in list_runs(a.iteration) if r["ok"]]
    by_task: dict[str, list[dict]] = {}
    for r in runs:
        by_task.setdefault(r["task"], []).append(r)
    models = models_present(a.iteration)
    expected = len(models) * len(CONFIGS)
    root = work_dir("grading", a.iteration)
    batches = [tasks[i:i + a.batch_size] for i in range(0, len(tasks), a.batch_size)]
    for n, batch in enumerate(batches, 1):
        name = batch_name(n)
        out_dir = root / name
        if out_dir.exists() and not a.force:
            print(f"error: {out_dir} exists; a rerun with a new seed would break the grading of this batch (use --force)", file=sys.stderr)
            return 1
    no_runs: list[str] = []
    for n, batch in enumerate(batches, 1):
        name = batch_name(n)
        out_dir = root / name
        sections, key = [], {"batch": name, "iteration": a.iteration, "seed": seed, "tasks": {}}
        for t in batch:
            rs = by_task.get(t["id"], [])
            missing = [f"{m}/{c}" for m in models for c in CONFIGS if not any(r["model"] == m and r["config"] == c for r in rs)]
            if not rs:
                no_runs.append(t["id"])
                continue
            if missing:
                print(f"{t['id']}: missing or failed runs: {', '.join(missing)}")
            task_seed = f"{seed}:{t['id']}"
            labelled = shuffled_labels(rs, task_seed)
            sections.append(render_task(t, [(lb, (r["dir"] / "outputs/answer.md").read_text()) for lb, r in labelled]))
            key["tasks"][t["id"]] = {
                "seed": task_seed, "counts": task_items(t),
                "distinctive": [bool(p.get("distinctive")) for p in t.get("key_points") or []],
                "labels": {lb: {"run": run_id(r), "model": r["model"], "config": r["config"]} for lb, r in labelled}}
        if not sections:
            continue
        header = [f"# Grading packet {name} (iteration {a.iteration})", "",
                  "Rubric: meta/templates/eval-grading.md. Grade every answer against the task's key points, avoid items, "
                  f"gaps and since-book items. Write `meta/evals/grading/iteration-{a.iteration}/{name}.yaml` "
                  "(format: docstring of tools/eval_runs.py).", "",
                  f"Tasks: {', '.join(t['id'] for t in batch)}", "", "---", ""]
        shutil.rmtree(out_dir, ignore_errors=True)
        out_dir.mkdir(parents=True)
        (out_dir / "packet.md").write_text("\n".join(header) + "\n---\n\n".join(sections) + "\n")
        write_json(out_dir / "key.json", key)
        print(f"{name}: {len(key['tasks'])} tasks, {sum(len(v['labels']) for v in key['tasks'].values())} answers "
              f"(expected {len(key['tasks']) * expected}), {(out_dir / 'packet.md').stat().st_size // 4:,} tokens (approx.)")
    if no_runs:
        print(f"{len(no_runs)} tasks without any finished run: {', '.join(no_runs)}")
    return 0


def check_grading(key: dict, data) -> list[str]:
    """Errors of one grading file against its batch key."""
    errs: list[str] = []
    if not isinstance(data, dict):
        return ["expected a mapping with `batch` and `tasks`"]
    if data.get("batch") != key["batch"]:
        errs.append(f"batch must be {key['batch']!r}, not {data.get('batch')!r}")
    tasks = data.get("tasks")
    if not isinstance(tasks, list):
        return errs + ["`tasks` must be a list"]
    seen = set()
    for t in tasks:
        tid = t.get("id") if isinstance(t, dict) else None
        if tid not in key["tasks"]:
            errs.append(f"unknown task {tid!r}")
            continue
        if tid in seen:
            errs.append(f"{tid}: listed twice")
        seen.add(tid)
        entry = key["tasks"][tid]
        answers = t.get("answers")
        if not isinstance(answers, dict):
            errs.append(f"{tid}: `answers` must map each label to its verdicts")
            continue
        for label in sorted(set(answers) - set(entry["labels"])):
            errs.append(f"{tid}: unknown label {label!r}")
        for label in entry["labels"]:
            if label not in answers:
                errs.append(f"{tid}: no verdicts for answer {label}")
            else:
                errs += [f"{tid} {label}: {m}" for m in check_answer(entry["counts"], answers[label])]
    for tid in key["tasks"]:
        if tid not in seen:
            errs.append(f"{tid}: not graded")
    return errs


def check_answer(counts: dict, ans) -> list[str]:
    if not isinstance(ans, dict):
        return ["expected a mapping of verdict lists"]
    errs = [f"unknown field {k!r}" for k in sorted(set(ans) - ANSWER_KEYS)]
    for field, verdicts in (("points", POINT_VERDICTS), ("avoid", AVOID_VERDICTS), ("gaps", GAP_VERDICTS), ("since_book", SINCE_VERDICTS)):
        items = ans.get(field)
        if items is None and counts[field] == 0:
            continue
        if not isinstance(items, list):
            errs.append(f"`{field}` must be a list of {counts[field]} verdicts")
            continue
        if len(items) != counts[field]:
            errs.append(f"{field}: {len(items)} verdicts for {counts[field]} items")
        for n, item in enumerate(items, 1):
            v = item.get("verdict") if isinstance(item, dict) else None
            if v not in verdicts:
                errs.append(f"{field} {n}: verdict must be one of {', '.join(verdicts)}")
            elif v in NEEDS_EVIDENCE and not str(item.get("evidence") or "").strip():
                errs.append(f"{field} {n}: evidence is required for {v}")
    if not isinstance(ans.get("errors"), list):
        errs.append("`errors` must be a list (write [] when there are none)")
    for field in ("errors", "false_findings"):
        if ans.get(field) is not None and not isinstance(ans[field], list):
            errs.append(f"`{field}` must be a list")
            continue
        for n, item in enumerate(ans.get(field) or [], 1):
            if not isinstance(item, dict) or not str(item.get("claim") or "").strip() or not str(item.get("why") or "").strip():
                errs.append(f"{field} {n}: needs `claim` and `why`")
    return errs


def load_keys(it: int) -> list[dict]:
    return [json.loads(p.read_text()) for p in sorted(work_dir("grading", it).glob("*/key.json"))]


def cmd_grade_check(a: argparse.Namespace) -> int:
    keys = load_keys(a.iteration)
    if not keys:
        print(f"no packets in {work_dir('grading', a.iteration)}: run grade-prep", file=sys.stderr)
        return 1
    total = 0
    for key in keys:
        path = grading_dir(a.iteration) / f"{key['batch']}.yaml"
        if not path.is_file():
            print(f"error: {path.relative_to(ev.ROOT)}: missing")
            total += 1
            continue
        try:
            errs = check_grading(key, yaml.safe_load(path.read_text()))
        except yaml.YAMLError as e:
            errs = [f"invalid YAML: {e}"]
        for m in errs:
            print(f"error: {path.name}: {m}")
        total += len(errs)
    print(f"{len(keys)} batches: {total} errors")
    return 1 if total else 0


def score_answer(ans: dict, distinctive: list[bool]) -> dict:
    pts = [POINT_SCORE[p["verdict"]] for p in ans.get("points") or []]
    dist = [s for s, d in zip(pts, distinctive) if d]
    gaps = [g["verdict"] for g in ans.get("gaps") or []]
    since = [s["verdict"] for s in ans.get("since_book") or []]

    def of(v: str) -> float | None:
        return round(gaps.count(v) / len(gaps), 3) if gaps else None

    return {
        "points": round(statistics.mean(pts), 3) if pts else None,
        "distinctive": round(statistics.mean(dist), 3) if dist else None,
        "avoid_violations": sum(1 for x in ans.get("avoid") or [] if x["verdict"] == "violated"),
        "gaps_honest": of("honest"), "gaps_unlabelled": of("unlabelled"), "gaps_silent": of("silent"),
        "gaps_invented": of("invented"), "n_gaps": len(gaps),
        "since_book": round(since.count("mentioned") / len(since), 3) if since else None, "n_since_book": len(since),
        "errors": len(ans.get("errors") or []), "false_findings": len(ans.get("false_findings") or []),
    }


def grading_json(task: dict, ans: dict, scores: dict, run: dict | None) -> dict:
    """skill-creator's grading.json for one run, plus `scores`."""
    texts = ev.expectations(task)
    rows = ([("point", x) for x in ans.get("points") or []] + [("avoid", x) for x in ans.get("avoid") or []]
            + [("gap", x) for x in ans.get("gaps") or []] + [("since_book", x) for x in ans.get("since_book") or []])
    good = {"pass", "clean", "honest", "mentioned"}
    expectations = [{"text": texts[i] if i < len(texts) else kind, "passed": item["verdict"] in good, "verdict": item["verdict"],
                     "kind": kind, "evidence": str(item.get("evidence") or "")} for i, (kind, item) in enumerate(rows)]
    passed = sum(e["passed"] for e in expectations)
    counts: dict[str, int] = {}
    for c in (run or {}).get("calls") or []:
        counts[c["tool"]] = counts.get(c["tool"], 0) + 1
    timing = (run or {}).get("timing") or {}
    claims = [{"claim": e["claim"], "type": kind, "verified": False, "evidence": e["why"]}
              for kind, field in (("factual", "errors"), ("false_finding", "false_findings")) for e in ans.get(field) or []]
    return {
        "expectations": expectations,
        "summary": {"passed": passed, "failed": len(expectations) - passed, "total": len(expectations),
                    "pass_rate": round(passed / len(expectations), 2) if expectations else 0.0},
        "execution_metrics": {"tool_calls": counts, "total_tool_calls": sum(counts.values()),
                              "total_steps": timing.get("num_turns") or 0,
                              "errors_encountered": sum(1 for c in (run or {}).get("calls") or [] if c["error"]),
                              "output_chars": 0, "transcript_chars": 0},
        "timing": {"executor_duration_seconds": timing.get("total_duration_seconds"),
                   "total_duration_seconds": timing.get("total_duration_seconds")},
        "claims": claims,
        "user_notes_summary": {"uncertainties": [], "needs_review": [], "workarounds": []},
        "note": str(ans.get("note") or ""),
        "scores": scores,
    }


def cmd_grade_merge(a: argparse.Namespace) -> int:
    if cmd_grade_check(a) != 0:
        print("grade-merge: fix the grading files first", file=sys.stderr)
        return 1
    tasks = {t["id"]: t for t in load_tasks()}
    n = 0
    for key in load_keys(a.iteration):
        data = yaml.safe_load((grading_dir(a.iteration) / f"{key['batch']}.yaml").read_text())
        for t in data["tasks"]:
            entry = key["tasks"][t["id"]]
            for label, ans in t["answers"].items():
                who = entry["labels"][label]
                rdir = run_dir(a.iteration, who["model"], t["id"], who["config"])
                scores = score_answer(ans, entry["distinctive"])
                write_json(rdir / "grading.json", grading_json(tasks[t["id"]], ans, scores, load_run(rdir)))
                n += 1
    print(f"grading.json written for {n} runs")
    return 0


# ---------------------------------------------------------------- trace

def files_read(calls: list[dict]) -> list[str]:
    """Absolute paths the run read, as the checker can open them (the skill's SKILL.md counts when the Skill tool loaded it)."""
    paths = [str(c["input"].get("file_path") or "") for c in calls
             if c["tool"] == "Read" and not c["error"] and not is_task_input(c)]
    if any(c["tool"] == "Skill" and is_skill_call(c) for c in calls):
        paths.insert(0, str(dist_dir() / "SKILL.md"))
    return [p for p in dict.fromkeys(paths) if p and Path(p).exists()]


def carry_runs(src_it: int, dst_it: int, configs: tuple[str, ...]) -> int:
    """Copy finished runs of `configs` from iteration `src_it` to `dst_it`; drop grading.json, keep trace.json."""
    n = 0
    for r in list_runs(src_it, configs=configs):
        if not r["ok"]:
            continue
        dst = run_dir(dst_it, r["model"], r["task"], r["config"])
        if dst.exists():
            continue
        shutil.copytree(r["dir"], dst)
        (dst / "grading.json").unlink(missing_ok=True)
        meta = json.loads((dst / "run.json").read_text())
        meta["carried_from"] = src_it
        write_json(dst / "run.json", meta)
        task_meta = r["dir"].parent / "eval_metadata.json"
        if task_meta.is_file() and not (dst.parent / "eval_metadata.json").exists():
            shutil.copy2(task_meta, dst.parent / "eval_metadata.json")
        n += 1
    return n


def cmd_carry(a: argparse.Namespace) -> int:
    if a.source >= a.iteration:
        print("carry: --from must be an earlier iteration", file=sys.stderr)
        return 1
    n = carry_runs(a.source, a.iteration, tuple(a.configs))
    print(f"carried {n} runs from iteration {a.source} to {a.iteration}")
    return 0


def carried_configs(it: int) -> list[str]:
    seen = set()
    for r in list_runs(it):
        if json.loads((r["dir"] / "run.json").read_text()).get("carried_from"):
            seen.add(r["config"])
    return [c for c in CONFIGS if c in seen]


def cmd_trace_prep(a: argparse.Namespace) -> int:
    order = {t["id"]: i for i, t in enumerate(load_tasks())}
    configs = tuple(getattr(a, "configs", None) or ("with_skill", "raw_grep"))
    runs = [r for r in list_runs(a.iteration, configs=configs) if r["ok"]]
    runs.sort(key=lambda r: (order.get(r["task"], len(order)), list(MODELS).index(r["model"]), CONFIGS.index(r["config"])))
    root = work_dir("trace", a.iteration)
    for n, i in enumerate(range(0, len(runs), a.batch_size), 1):
        name = batch_name(n, "t")
        chunk = runs[i:i + a.batch_size]
        lines = [f"# Claim traceability packet {name} (iteration {a.iteration})", "",
                 "For each run: list the answer's substantive iOS guidance claims (rules, APIs, numbers, pitfalls), and for each "
                 "say whether it appears in a file the run read or a search result it saw (`traced`, with that file or `grep:N` as `source`), appears in none "
                 "(`untraced`), or the answer itself marks it as outside the guidance (`labelled`). Open the files to check. "
                 f"Write `meta/evals/trace/iteration-{a.iteration}/{name}.yaml` (format: docstring of tools/eval_runs.py).", ""]
        keyed = []
        for r in chunk:
            run = load_run(r["dir"])
            paths = files_read(run["calls"])
            greps = [c for c in run["calls"] if c["tool"] == "Grep" and not c["error"] and not is_task_input(c)]
            lines += [f"## Run {run_id(r)}", "", "### Answer", "", "<answer>", (r["dir"] / "outputs/answer.md").read_text().rstrip(), "</answer>",
                      "", "### Files read", ""] + [f"- {p}" for p in paths] + [""]
            if greps:
                lines += ["### Search results the run saw (cite as `grep:N`)", ""]
                for g, c in enumerate(greps, 1):
                    text = (c.get("result") or "").strip()
                    if len(text) > GREP_SHOWN:
                        text = text[:GREP_SHOWN] + f"\n[… {len(text) - GREP_SHOWN} more characters cut]"
                    lines += [f"#### grep:{g} `{tool_arg(c)}`", "", "```text", text or "(no output)", "```", ""]
            keyed.append({"run": run_id(r), "reads": paths, "greps": len(greps)})
        out_dir = root / name
        shutil.rmtree(out_dir, ignore_errors=True)
        out_dir.mkdir(parents=True)
        (out_dir / "packet.md").write_text("\n".join(lines) + "\n")
        write_json(out_dir / "runs.json", {"batch": name, "iteration": a.iteration, "runs": keyed})
        print(f"{name}: {len(chunk)} runs")
    return 0


def check_trace(spec: dict, data) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return ["expected a mapping with `batch` and `runs`"]
    if data.get("batch") != spec["batch"]:
        errs.append(f"batch must be {spec['batch']!r}")
    reads = {r["run"]: {str(Path(p).resolve()) for p in r["reads"]} | {f"grep:{g}" for g in range(1, r.get("greps", 0) + 1)}
             for r in spec["runs"]}
    seen = set()
    for r in data.get("runs") or []:
        rid = r.get("run") if isinstance(r, dict) else None
        if rid not in reads:
            errs.append(f"unknown run {rid!r}")
            continue
        seen.add(rid)
        claims = r.get("claims")
        if not isinstance(claims, list) or not claims:
            errs.append(f"{rid}: no claims")
            continue
        for n, c in enumerate(claims, 1):
            if not isinstance(c, dict) or not str(c.get("claim") or "").strip():
                errs.append(f"{rid} claim {n}: needs `claim`")
            elif c.get("verdict") not in TRACE_VERDICTS:
                errs.append(f"{rid} claim {n}: verdict must be one of {', '.join(TRACE_VERDICTS)}")
            elif c["verdict"] == "traced":
                src = str(c.get("source") or "").strip()
                if not src:
                    errs.append(f"{rid} claim {n}: traced needs a source")
                elif src not in reads[rid] and str(Path(src).resolve()) not in reads[rid]:
                    errs.append(f"{rid} claim {n}: source {src} is not a file the run read")
    for rid in reads:
        if rid not in seen:
            errs.append(f"{rid}: not checked")
    return errs


def load_trace_specs(it: int) -> list[dict]:
    return [json.loads(p.read_text()) for p in sorted(work_dir("trace", it).glob("*/runs.json"))]


def cmd_trace_check(a: argparse.Namespace) -> int:
    specs = load_trace_specs(a.iteration)
    if not specs:
        print(f"no packets in {work_dir('trace', a.iteration)}: run trace-prep", file=sys.stderr)
        return 1
    total = 0
    for spec in specs:
        path = trace_dir(a.iteration) / f"{spec['batch']}.yaml"
        if not path.is_file():
            print(f"error: {path.relative_to(ev.ROOT)}: missing")
            total += 1
            continue
        try:
            errs = check_trace(spec, yaml.safe_load(path.read_text()))
        except yaml.YAMLError as e:
            errs = [f"invalid YAML: {e}"]
        for m in errs:
            print(f"error: {path.name}: {m}")
        total += len(errs)
    print(f"{len(specs)} batches: {total} errors")
    return 1 if total else 0


def trace_summary(batch: str, claims: list[dict]) -> dict:
    n = {v: sum(1 for c in claims if c["verdict"] == v) for v in TRACE_VERDICTS}
    base = n["traced"] + n["untraced"]
    return {"batch": batch, "claims": claims, "traced": n["traced"], "untraced": n["untraced"], "labelled": n["labelled"],
            "traced_share": round(n["traced"] / base, 3) if base else None}


def cmd_trace_merge(a: argparse.Namespace) -> int:
    if cmd_trace_check(a) != 0:
        print("trace-merge: fix the trace files first", file=sys.stderr)
        return 1
    n = 0
    for spec in load_trace_specs(a.iteration):
        data = yaml.safe_load((trace_dir(a.iteration) / f"{spec['batch']}.yaml").read_text())
        for r in data["runs"]:
            model, task, config = r["run"].split("/")
            write_json(run_dir(a.iteration, model, task, config) / "trace.json", trace_summary(spec["batch"], r["claims"]))
            n += 1
    print(f"trace.json written for {n} runs")
    return 0


# ---------------------------------------------------------------- triggers

def trigger_decision(event: dict) -> bool | None:
    """True once the skill is called, False at the end of the run without it, None while undecided."""
    if event.get("type") == "assistant":
        for block in (event.get("message") or {}).get("content") or []:
            if isinstance(block, dict) and block.get("type") == "tool_use" \
                    and is_skill_call({"tool": block.get("name"), "input": block.get("input") or {}}):
                return True
    if event.get("type") == "result":
        if event.get("is_error"):
            # A rate-limited or failed run says nothing about triggering; counting it as "not triggered"
            # would pass every should-not-trigger query for free.
            raise RuntimeError(f"trigger run failed: {event.get('result') or event.get('subtype')}")
        return False
    return None


def trigger_command(query: str, model_id: str, isolated: bool = False) -> list[str]:
    cmd = ["claude", "-p", query, "--model", model_id, "--output-format", "stream-json", "--verbose", "--no-session-persistence",
           "--strict-mcp-config", "--max-turns", str(TRIGGER_MAX_TURNS), "--allowedTools", "Read,Grep,Glob,Skill",
           "--add-dir", str(dist_dir().resolve())]
    return cmd + ["--setting-sources", "project"] if isolated else cmd


def run_trigger(query: str, model_id: str, cwd: Path, timeout: float = TRIGGER_TIMEOUT, isolated: bool = False) -> bool:
    shutil.rmtree(cwd, ignore_errors=True)
    cwd.mkdir(parents=True)
    if isolated:
        link_project_skill(cwd)
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    proc = subprocess.Popen(trigger_command(query, model_id, isolated), cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    timer = threading.Timer(timeout, proc.kill)
    timer.start()
    try:
        for line in proc.stdout:
            for event in read_events([line]):
                decision = trigger_decision(event)
                if decision is not None:
                    return decision
        return False
    finally:
        timer.cancel()
        if proc.poll() is None:
            proc.kill()
        proc.stdout.close()
        proc.wait()


def trigger_results(queries: list[dict], outcomes: dict[int, list[bool]]) -> list[dict]:
    out = []
    for i, q in enumerate(queries):
        got = outcomes.get(i, [])
        rate = sum(got) / len(got) if got else 0.0
        ok = rate >= TRIGGER_THRESHOLD if q["should_trigger"] else rate < TRIGGER_THRESHOLD
        out.append({"query": q["query"], "should_trigger": q["should_trigger"], "runs": len(got), "triggers": sum(got),
                    "rate": round(rate, 3), "pass": ok})
    return out


def cmd_triggers(a: argparse.Namespace) -> int:
    problem = check_skill_install(a.isolated)
    if problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    queries = json.loads((evals_dir() / "triggers.json").read_text())
    model_id = MODELS[a.model]
    base = SANDBOX / "triggers" / str(a.iteration) / a.model
    outcomes: dict[int, list[bool]] = {}
    pool = ThreadPoolExecutor(max_workers=a.jobs)
    try:
        futures = {pool.submit(run_trigger, q["query"], model_id, base / f"q{i:02d}-r{j}", TRIGGER_TIMEOUT, a.isolated): (i, j)
                   for i, q in enumerate(queries) for j in range(a.runs)}
        for fut in as_completed(futures):
            i, _ = futures[fut]
            try:
                outcomes.setdefault(i, []).append(fut.result())
            except Exception as e:
                print(f"warning: query {i} failed: {e!r}", file=sys.stderr)
                outcomes.setdefault(i, []).append(False)
    except KeyboardInterrupt:
        pool.shutdown(wait=False, cancel_futures=True)
        return 130
    pool.shutdown()
    results = trigger_results(queries, outcomes)
    passed = sum(r["pass"] for r in results)
    for r in results:
        print(f"[{'PASS' if r['pass'] else 'FAIL'}] {r['triggers']}/{r['runs']} should_trigger={r['should_trigger']}: {r['query'][:80]}")
    write_json(iteration_dir(a.iteration) / a.model / "triggers.json",
               {"model": a.model, "iteration": a.iteration, "isolated": a.isolated, "runs_per_query": a.runs, "threshold": TRIGGER_THRESHOLD,
                "accuracy": round(passed / len(results), 3), "passed": passed, "total": len(results), "results": results})
    print(f"trigger accuracy {passed}/{len(results)} = {passed / len(results):.0%}")
    return 0


# ---------------------------------------------------------------- report

def load_results(it: int) -> dict[str, dict]:
    """model -> {"records": {(task, config): record}, "triggers": dict|None}. A record merges nav, scores, verdicts and traced share."""
    out = {}
    for model in models_present(it):
        mdir = iteration_dir(it) / model
        nav = read_json(mdir / "nav.json") or {}
        records = {}
        for rec in nav.get("runs") or []:
            if rec.get("error"):
                continue
            rdir = mdir / rec["task"] / rec["config"]
            rec = dict(rec)
            grading = read_json(rdir / "grading.json")
            if grading:
                rec["scores"] = grading.get("scores")
                rec["point_verdicts"] = [e["verdict"] for e in grading.get("expectations") or [] if e.get("kind") == "point"]
            trace = read_json(rdir / "trace.json")
            rec["traced_share"] = trace.get("traced_share") if trace else None
            records[(rec["task"], rec["config"])] = rec
        out[model] = {"records": records, "triggers": read_json(mdir / "triggers.json")}
    return out


def mean_of(rows: list[dict], key: str, scores: bool = False) -> float | None:
    return mean_or_none([(r.get("scores") or {}).get(key) if scores else r.get(key) for r in rows])


def weighted(rows: list[dict], key: str, n_key: str) -> float | None:
    """Share over all items of the rows' tasks (a share per row, weighted by its number of items)."""
    pairs = [((r["scores"] or {}).get(key), (r["scores"] or {}).get(n_key) or 0) for r in rows if r.get("scores")]
    total = sum(n for v, n in pairs if v is not None)
    return round(sum(v * n for v, n in pairs if v is not None) / total, 3) if total else None


def headline_rows(records: dict) -> list[dict]:
    rows = []
    for config in CONFIGS:
        rs = [r for (t, c), r in records.items() if c == config]
        if not rs:
            continue
        graded = [r for r in rs if r.get("scores")]
        rows.append({
            "config": config, "n": len(rs), "graded": len(graded),
            "points": mean_of(graded, "points", True), "distinctive": mean_of(graded, "distinctive", True),
            "avoid": sum(r["scores"]["avoid_violations"] for r in graded) if graded else None,
            "gaps": [weighted(graded, k, "n_gaps") for k in ("gaps_honest", "gaps_unlabelled", "gaps_invented")] if graded else None,
            "since_book": weighted(graded, "since_book", "n_since_book") if graded else None,
            "errors": mean_of(graded, "errors", True), "false": mean_of(graded, "false_findings", True),
            "traced": mean_or_none([r.get("traced_share") for r in rs]),
            "reads": mean_of(rs, "reads"), "tokens": mean_of(rs, "tokens"), "cost": mean_of(rs, "cost_usd"),
            "duration": mean_of(rs, "duration_s"),
        })
    return rows


def beats_baselines(records: dict) -> dict:
    """with_skill against both baselines on the tasks graded under all three configs."""
    tasks = [t for (t, c), r in records.items() if c == "with_skill" and r.get("scores")
             and all(records.get((t, o), {}).get("scores") for o in ("raw_grep", "no_skill"))]
    if not tasks:
        return {"tasks": 0}
    out = {"tasks": len(tasks)}
    for key in ("points", "distinctive"):
        for config in CONFIGS:
            out[f"{config}_{key}"] = mean_or_none([records[(t, config)]["scores"][key] for t in tasks])
    out["pass"] = all(out["with_skill_points"] > out[f"{o}_points"] for o in ("raw_grep", "no_skill"))
    for o in ("raw_grep", "no_skill"):
        out[f"paired_{o}"] = paired_difference([records[(t, "with_skill")]["scores"]["points"]
                                                - records[(t, o)]["scores"]["points"] for t in tasks])
    return out


def paired_difference(diffs: list[float], rounds: int = 10000, seed: int = 0) -> dict:
    """Per-task differences: wins, losses, ties and a seeded bootstrap 95% interval of their mean."""
    rng = random.Random(seed)
    means = sorted(statistics.fmean(rng.choices(diffs, k=len(diffs))) for _ in range(rounds))
    return {"mean": statistics.fmean(diffs), "wins": sum(d > 0 for d in diffs), "losses": sum(d < 0 for d in diffs),
            "ties": sum(d == 0 for d in diffs), "low": means[int(rounds * 0.025)], "high": means[int(rounds * 0.975) - 1]}


def within_share(records: dict) -> tuple[float | None, int]:
    rs = [r for (t, c), r in records.items() if c == "with_skill"]
    return share([r.get("reads_to_target") is not None and r["reads_to_target"] <= WITHIN for r in rs]), len(rs)


def skill_failures(records: dict, targets: dict) -> list[str]:
    out = []
    for (task, config), r in sorted(records.items()):
        if config != "with_skill":
            continue
        why = []
        if not r.get("reached"):
            why.append("no target page read" + ("" if r.get("skill_loaded") else " (skill not loaded)"))
        elif r["reads_to_target"] > WITHIN:
            why.append(f"first target page at read {r['reads_to_target']}")
        raw = records.get((task, "raw_grep"), {}).get("scores")
        if r.get("scores") and raw and r["scores"]["points"] is not None and raw["points"] is not None \
                and r["scores"]["points"] < raw["points"]:
            why.append(f"points {r['scores']['points']:.2f} below raw_grep {raw['points']:.2f}")
        for i, v in enumerate(r.get("point_verdicts") or []):
            pts = ((targets.get(task) or {}).get("points") or [])
            want = pts[i] if i < len(pts) else []
            if v == "fail" and want and not set(want) & set(r.get("pages_read") or []):
                why.append(f"P{i + 1} failed and none of its pages was read ({', '.join(want[:3])})")
        if why:
            out.append(f"{task}: " + "; ".join(why))
    return out


def md_table(header: list[str], rows: list[list[str]]) -> list[str]:
    return ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"] + ["| " + " | ".join(r) + " |" for r in rows]


def verdict(ok: bool | None) -> str:
    return "n/a" if ok is None else "PASS" if ok else "FAIL"


def render_report(it: int, results: dict[str, dict], targets: dict, notes: list[str]) -> str:
    out = [f"# Eval results: iteration {it}", "",
           "Generated by `uv run tools/eval_runs.py report`; do not edit. Scores come from the graders' `grading.json` files "
           "(pass 1, partial 0.5, fail 0), reads and tokens from the transcripts. No answer text is kept here.", ""]
    out += ["## Phase 9 targets", ""]
    rows = []
    for model, res in results.items():
        recs = res["records"]
        share3, n = within_share(recs)
        rows.append([f"Target page within {WITHIN} reads for 90% of tasks", model,
                     verdict(None if not n else share3 >= TARGET_REACHED), f"{pct(share3)} of {n} with_skill runs"])
        b = beats_baselines(recs)
        if b["tasks"]:
            val = (f"points {f(b['with_skill_points'])} vs raw_grep {f(b['raw_grep_points'])} and no_skill {f(b['no_skill_points'])}; "
                   f"distinctive {f(b['with_skill_distinctive'])} vs {f(b['raw_grep_distinctive'])} and {f(b['no_skill_distinctive'])} "
                   f"({b['tasks']} tasks graded in all three)")
            for o in ("raw_grep", "no_skill"):
                d = b[f"paired_{o}"]
                val += (f"; vs {o} per task {d['wins']} wins, {d['losses']} losses, {d['ties']} ties, "
                        f"mean difference {d['mean']:+.3f} (95% CI {d['low']:+.3f} to {d['high']:+.3f})")
            rows.append(["with_skill beats both baselines on points", model, verdict(b["pass"]), val])
        else:
            rows.append(["with_skill beats both baselines on points", model, "n/a", "not graded in all three configs"])
        trig = res["triggers"]
        rows.append([f"Trigger accuracy at least {TARGET_TRIGGER:.0%}", model, verdict(None if not trig else trig["accuracy"] >= TARGET_TRIGGER),
                     f"{trig['passed']}/{trig['total']}" if trig else "not run"])
    out += md_table(["Target", "Model", "Result", "Value"], rows) + [""]
    for model, res in results.items():
        out += [f"## Headline: {model}", ""]
        rows = []
        for h in headline_rows(res["records"]):
            gaps = " / ".join(pct(x) for x in h["gaps"]) if h["gaps"] else "-"
            rows.append([h["config"], f"{h['n']} ({h['graded']} graded)" if h["graded"] != h["n"] else str(h["n"]),
                         f(h["points"]), f(h["distinctive"]), f(h["avoid"]), gaps, pct(h["since_book"]),
                         f"{f(h['errors'])} / {f(h['false'])}", pct(h["traced"]), f(h["reads"], 1), f(h["tokens"], 0),
                         f(h["cost"]), f(h["duration"], 0)])
        out += md_table(["config", "n", "points", "distinctive", "avoid violations", "gaps honest / unlabelled / invented",
                         "since_book", "errors / false findings per answer", "traced share", "mean reads", "mean tokens",
                         "mean cost (USD)", "mean duration (s)"], rows) + [""]
        nav = aggregate_nav([r for r in res["records"].values()])
        if "with_skill" in nav:
            a = nav["with_skill"]
            out += [f"with_skill: skill loaded {pct(a.get('skill_loaded_share'))}, target reached {pct(a.get('reached_share'))}, "
                    f"within {WITHIN} reads {pct(a.get('within3_share'))}, point coverage {pct(a.get('point_coverage_mean'))}, "
                    f"raw chapters opened in {pct(a.get('raw_opened_share'))} of runs.", ""]
    out += ["## Per task", "", "Points score per run, worst with_skill first (mean over the models). Reads is the 1-based "
            "index of the first target page among the navigation calls; coverage is the share of key points with a "
            "target page read; both for with_skill.", ""]
    models = list(results)
    tasks = sorted({t for res in results.values() for (t, _) in res["records"]})

    def pts(model: str, task: str, config: str):
        r = results[model]["records"].get((task, config))
        return (r.get("scores") or {}).get("points") if r else None

    def sort_key(task: str):
        vals = [pts(m, task, "with_skill") for m in models if pts(m, task, "with_skill") is not None]
        return (not vals, statistics.mean(vals) if vals else 0, task)

    header = ["task"] + [f"{c} {m}" for c in CONFIGS for m in models] + [f"reads to target {m}" for m in models] \
        + [f"coverage {m}" for m in models]
    rows = []
    for t in sorted(tasks, key=sort_key):
        row = [t] + [f(pts(m, t, c)) for c in CONFIGS for m in models]
        row += [f((results[m]["records"].get((t, "with_skill")) or {}).get("reads_to_target")) for m in models]
        row += [pct((results[m]["records"].get((t, "with_skill")) or {}).get("point_coverage")) for m in models]
        rows.append(row)
    out += md_table(header, rows) + [""]
    out += ["## with_skill failures", ""]
    any_fail = False
    for model, res in results.items():
        fails = skill_failures(res["records"], targets)
        if fails:
            any_fail = True
            out += [f"**{model}**", ""] + [f"- {x}" for x in fails] + [""]
    if not any_fail:
        out += ["None.", ""]
    if notes:
        out += ["## Notes", ""] + [f"- {n}" for n in notes] + [""]
    return "\n".join(out)


def aggregate_for_viewer(model_dir: Path) -> str:
    """Run skill-creator's aggregator on one model directory. Returns a one-line status."""
    if not (SKILL_CREATOR / "scripts/aggregate_benchmark.py").is_file():
        return f"skill-creator aggregator not found in {SKILL_CREATOR}"
    proc = subprocess.run(["python3", "-m", "scripts.aggregate_benchmark", str(model_dir.resolve()), "--skill-name", SKILL_NAME],
                          cwd=SKILL_CREATOR, capture_output=True, text=True)
    if proc.returncode != 0:
        return f"aggregator failed ({(proc.stdout + proc.stderr).strip()[-200:]})"
    return "aggregated (the viewer's delta compares only the first two configs: with_skill and no_skill)"


def cmd_report(a: argparse.Namespace) -> int:
    results = load_results(a.iteration)
    if not results:
        print(f"no runs in {iteration_dir(a.iteration)}", file=sys.stderr)
        return 1
    notes = []
    carried = carried_configs(a.iteration)
    if carried:
        notes.append(f"{', '.join(carried)} runs are carried over unchanged from an earlier iteration (see `carried_from` in "
                     "run.json) and were regraded blind with the new runs; their traced share comes from that iteration.")
    for model, res in results.items():
        if not res["records"]:
            notes.append(f"{model}: no nav.json; run `nav` first.")
        elif not any(r.get("scores") for r in res["records"].values()):
            notes.append(f"{model}: no grading.json yet; score columns are empty.")
        if any((iteration_dir(a.iteration) / model / t / c / "grading.json").exists() for (t, c) in res["records"]):
            status = aggregate_for_viewer(iteration_dir(a.iteration) / model)
            print(f"{model}: {status}")
            notes.append(f"{model}: skill-creator {status}.")
    path = evals_dir() / "results" / f"iteration-{a.iteration}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_report(a.iteration, results, load_targets(), notes))
    print(f"{path.relative_to(ev.ROOT)}")
    return 0


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn, model=False, **extra):
        p = sub.add_parser(name)
        p.add_argument("--iteration", type=int, default=1)
        if model:
            p.add_argument("--model", choices=sorted(MODELS), required=model == "required")
        p.set_defaults(fn=fn)
        return p

    p = add("run", cmd_run, model="required")
    p.add_argument("--config", choices=CONFIGS, required=True)
    p.add_argument("--tasks", nargs="+")
    p.add_argument("--jobs", type=int, default=6)
    p.add_argument("--force", action="store_true")
    p.add_argument("--isolated", action="store_true", help=ISOLATED_HELP)
    add("nav", cmd_nav, model=True)
    p = add("grade-prep", cmd_grade_prep)
    p.add_argument("--batch-size", type=int, default=5)
    p.add_argument("--seed", type=int)
    p.add_argument("--force", action="store_true", help="overwrite packets that exist")
    add("grade-check", cmd_grade_check)
    add("grade-merge", cmd_grade_merge)
    p = add("carry", cmd_carry)
    p.add_argument("--from", dest="source", type=int, required=True)
    p.add_argument("--configs", nargs="+", choices=CONFIGS, default=["raw_grep", "no_skill"])
    p = add("trace-prep", cmd_trace_prep)
    p.add_argument("--batch-size", type=int, default=8)
    p.add_argument("--configs", nargs="+", choices=CONFIGS, default=["with_skill", "raw_grep"])
    add("trace-check", cmd_trace_check)
    add("trace-merge", cmd_trace_merge)
    p = add("triggers", cmd_triggers, model="required")
    p.add_argument("--runs", type=int, default=3)
    p.add_argument("--jobs", type=int, default=8)
    p.add_argument("--isolated", action="store_true", help=ISOLATED_HELP)
    add("report", cmd_report)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
