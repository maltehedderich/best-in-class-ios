# Verifying eval tasks (Phase 9.1)

An eval task gives a coding agent a realistic prompt, and a grader later scores the agent's answer against the task's **key points**. Each point was written from the book and cites the pages it rests on. You are a fresh checker: you did not write these tasks. A wrong key point punishes a correct answer and rewards a wrong one, so every point must hold against the book. The authoring rubric is `meta/templates/eval-task.md`; read its "Key points" section first.

You write a report. You edit nothing: not the task files, `wiki/`, `raw/`, `sources/`, `log.md` or `backlog.md`, and you run no git command that changes anything. Do not read `wiki/`, `skill/` or `dist/`: the tasks must be judged against the book, not against the wiki.

## Input

`meta/work/evals/<book>.md` (written by `uv run tools/evals.py prep <book>`): every task of one file with its prompt, the files it hands over, its key points, `avoid` items, `gaps` and `since_book` points, then the raw text of every page the task cites. Open `raw/chapters/<id>.md` when you need the text around a cited page.

## What to check

For each **key point** and each **`avoid` item**, one verdict:

| Verdict | Meaning |
|---|---|
| `supported` | The cited pages say it, at the strength the point gives it. |
| `partial` | Part of the point is on the cited pages and part is not, or the point is firmer than the book ("requires" where the book says "consider", "always" where the book says "usually"), or it adds a detail (an API, a number) the pages do not give. Say which part. |
| `unsupported` | The cited pages do not say it, and you did not find it elsewhere in the chapter. Or the book says the opposite. |
| `wrong-page` | The chapter says it, but on other pages. Give the right ones. |
| `not-distinctive` | The point is supported but marked `distinctive: true`, and any capable iOS developer would say it unprompted. Use it sparingly, only where it is plain. |

For each **gap**: `confirmed` when the book does not cover it (search: `rg -il '<term>' raw/chapters/`, two or three terms), `covered` when a chapter does, with the chapter and page.

For each **task's prompt**: `ok`, `leak` (the prompt names the API, number or rule a key point expects, which a real user would not know), or `unrealistic` (no developer would write it; it reads like a quiz question about the book). For a `review` task, also check that the handed-over code really contains the flaws the points expect the reviewer to find.

`since_book` points come from Apple's documentation, not the book. Do not judge them; skip them.

Be exact and terse. A note says what is wrong and, where you can, what the point should say instead. Do not rewrite tasks you have no finding on.

## Output

Write `meta/evals/review/<book>.yaml`, one entry per task in file order, one verdict per key point, `avoid` item and gap in order:

```yaml
book: a11y
tasks:
  - id: a11y-star-rating
    prompt: ok
    points:
      - {verdict: supported}
      - {verdict: partial, note: "p.81 says 'consider'; the point says the answer must"}
      - {verdict: wrong-page, note: "said on p.83, not p.80"}
    avoid:
      - {verdict: supported}
    gaps:
      - {verdict: confirmed}
```

Leave out `avoid` or `gaps` when the task has none. A `prompt` other than `ok` takes a `prompt_note`. Never write a `resolution`: the next step adds it. `uv run tools/evals.py check <book>` must report no error for your file. End with a count of verdicts per kind and the three findings that matter most.
