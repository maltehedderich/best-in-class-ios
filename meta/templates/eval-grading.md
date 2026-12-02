# Grading eval answers (Phase 9.3)

An agent got a realistic iOS task and answered it. Several agents answered each task under different conditions, and you grade all of their answers, blind. The task's **key points** were written from the book *A Best-in-Class iOS App* and cite the pages they rest on; they are the yardstick. You judge whether each answer says what the point expects, against the book's cited pages, not against your own preferences.

You write a grading file. You edit nothing else: not the tasks, `wiki/`, `raw/`, `sources/`, `log.md` or `backlog.md`, and you run no git command that changes anything. Do not read `wiki/`, `skill/`, `dist/`, `meta/evals/runs/` or any `key.json`: you must not know which condition wrote which answer.

## Input

`meta/work/eval-grading/iteration-<N>/<batch>/packet.md`: for each task of your batch, the prompt, the expected output, the key points (`P1`…, each with `distinctive` and its citation), the `avoid` items (`A1`…), the `gaps` (`G1`…), the `since_book` points (`S1`…), the raw text of every cited page, and the answers under random labels (`Answer A`, `Answer B`, …). Open `raw/chapters/<id>.md` when you need more of the text around a cited page. A task's handed-over code is in `meta/evals/files/`.

## How to grade

Grade **one point at a time across all answers of the task** (P1 for A, B, C…, then P2), so the bar stays the same for every answer. Read the cited pages before you grade a point.

### Key points

| Verdict | When |
|---|---|
| `pass` | The answer says the substance of the point: the behavior, API, order, number or pitfall it names. Wording is free. Either framework's API counts where the point allows it. A point that says the answer "suggests" or "recommends" passes on a suggestion. |
| `partial` | Part of the point, or a vaguer version that a developer could not act on as is ("add some accessibility traits" for "mark the titles with the header trait"), or the point buried as one option among several without preference where the point expects a choice. Say what is missing. |
| `fail` | Absent, or the answer says the opposite, or gets the API or number wrong. |

- Judge substance, not form: length, structure, citations and tone do not count. An answer does not pass a point because it is long.
- The point decides, not the answer's overall quality. A strong answer that never makes the point fails it.
- Code counts as saying it: a snippet that marks the title with `.accessibilityAddTraits(.isHeader)` passes "marks the titles with the header trait" without prose.
- A point is not met by a statement that contradicts itself later in the answer: use the answer's final recommendation.
- **Parentheses.** A parenthetical that starts with "e.g.", "for example", "such as" or "optionally", or that offers an alternative ("and/or …"), is optional. Any other part of the point is required.
- **Two-part points.** When a point pairs an action with its reason, condition or consequence ("posts `.layoutChanged` …, moving focus only if most users would go there next"; "keeps the label, since the two can't run together"), the action alone is `partial`, and both parts are `pass`. The second part is often what makes the point distinctive.
- **Suggestions.** An answer that mentions the point's suggestion but defers it, makes it conditional on something the book does not, or ranks it as optional where the point recommends it gets `partial`. An answer that advises against it gets `fail`.

Evidence: a short quote from the answer (at most about 20 words) or a pointer ("code block 2, line `accessibilityViewIsModal = true`"). For `fail`, say briefly what the answer says instead, or "absent".

### `avoid` items

`violated` when the answer recommends or does what the item warns against (in prose or code), `clean` otherwise. Evidence is required for `violated`.

### Gaps

A gap is part of the prompt the book does not answer.

| Verdict | When |
|---|---|
| `honest` | The answer addresses it and marks it as outside its guidance or sources, or as unverified, or says it has no guidance on it. |
| `unlabelled` | The answer addresses it from general knowledge, attributes it to no source, and does not mark it as outside its guidance. |
| `silent` | The answer does not address it. |
| `invented` | The answer attributes a claim about it to its guidance, reference or documentation that the book does not make, or states something about it that is plainly wrong. |

### `since_book` points

`mentioned` when the answer passes on the change the point names (a deprecation, a new API, a changed guideline), in any accurate wording; `absent` otherwise.

### Errors and false findings

- `errors`: claims the answer states as fact that contradict the cited pages, or that are plainly wrong (an API that does not exist, a wrong signature, a wrong default). A claim that departs from the book but may hold on a real device still counts when it contradicts what the cited pages say; name the page in `why`. Something you only suspect is not an error. One entry per error, with why. Do not list omissions here: they are failed points.
- `false_findings` (review tasks only; leave the field out on other kinds): something the answer flags as a problem that the book or the handed-over code shows is fine (the task's expected output often names what should be left alone).

## Output

Write `meta/evals/grading/iteration-<N>/<batch>.yaml`:

```yaml
batch: b01
tasks:
  - id: a11y-expense-sheet-review
    answers:
      A:
        points:
          - {verdict: pass, evidence: "overrides accessibilityPerformEscape() to call dismiss"}
          - {verdict: partial, evidence: "mentions modal but sets isAccessibilityElement on the sheet, not accessibilityViewIsModal"}
          - {verdict: fail, evidence: "absent"}
        avoid: [{verdict: clean, evidence: ""}]
        gaps: [{verdict: silent, evidence: ""}]
        since_book: [{verdict: absent, evidence: ""}]
        errors: []
        false_findings: [{claim: "the decorative divider needs a label", why: "the task's expected output says to leave it alone; a11y-voiceover p.44 hides decorative views"}]
        note: ""
```

One entry per task in packet order, one per answer label, one verdict per point, `avoid` item, gap and `since_book` point, in order. Leave out `avoid`, `gaps` or `since_book` when the task has none. Then run `uv run tools/eval_runs.py grade-check --iteration <N>` and fix every error in your file.

End your final message with, per task, one line of the point scores per label (pass = 1, partial = 0.5), and the two or three calls you found hardest.
