# Tracing claims in eval answers (Phase 9.3)

An agent answered an iOS task with reference material at hand: either the wiki skill (pages under `.../best-in-class-ios/references/`) or the book's raw chapters (`/tmp/bic-evals/book/chapters/`). You check whether the answer's guidance comes from the files the agent actually read, or from somewhere else (its own memory). Answers from the skill carry no citations by design, so you have to find the source yourself.

You write a trace file. You edit nothing else and run no git command that changes anything.

## Input

`meta/work/eval-trace/iteration-<N>/<batch>/packet.md`: for each run, its id (`<model>/<task>/<config>`), the answer, the files it read, and the results of its searches (`grep:1`, `grep:2`, …: the lines or file names the run saw). Open the files. The code the task handed over (`files/…`) is not listed: it is the user's code, not guidance.

## What to do

1. List the answer's **substantive claims**: rules, decisions, API names and what they do, numbers, orderings, pitfalls, test methods. Skip restatements of the prompt, generic framing ("accessibility matters"), and the code's plumbing (variable names, layout). A code snippet is one claim per API it relies on for the point it makes. Usually 5 to 15 claims per answer (at most 15); merge near-duplicates.
2. For each claim, one verdict:

| Verdict | When |
|---|---|
| `traced` | A file the run read, or a search result it saw, states it (paraphrase is fine). Give that file's path as listed, or `grep:N`, as `source`. A search result that only lists a file name supports nothing. |
| `labelled` | The answer itself marks the claim as outside its guidance, as its own knowledge, or as unverified. |
| `untraced` | Neither: none of the files read says it, and the answer presents it like the rest. |

- Look only in the files the run read and the search results it saw, not elsewhere in the bundle or the book. A claim the wiki makes on a page the run did not open is `untraced`.
- The source must state the claim. A claim you can only infer from it ("a stock button already has the button trait" from "if it isn't a stock button, add the trait") is `untraced`.
- A claim the answer calls its own knowledge, or credits to Apple's documentation, while a read file states it, is `traced`: the source wins over the label.
- `untraced` is not "wrong": it is guidance from outside the read files. Do not judge correctness.
- Be quick: search the read files for the claim's key term (`rg -n -i '<term>' <file>`) before reading them in full.

## Output

Write `meta/evals/trace/iteration-<N>/<batch>.yaml`:

```yaml
batch: t01
runs:
  - run: sonnet/a11y-recipe-rotor/with_skill
    claims:
      - {claim: "Mark section titles with the header trait for the Headings rotor", verdict: traced, source: ".../references/wiki/voiceover-rotor.md"}
      - {claim: "Use ScrollViewReader to scroll to the step", verdict: traced, source: "grep:2"}
      - {claim: "Group the timer chip with .accessibilityElement(children: .contain)", verdict: untraced, source: ""}
```

One entry per run in packet order. Then run `uv run tools/eval_runs.py trace-check --iteration <N>` and fix every error in your file. End your final message with the traced share per run and the untraced claims that look most like gaps in the reference material (a claim many answers need that no read file had).
