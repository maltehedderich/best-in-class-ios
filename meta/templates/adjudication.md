# Deciding the faithfulness findings of a cluster (Phase 6.3)

In 6.2 a fresh checker read every page of a cluster against the book pages it cites and reported findings: places where a page says more, less or something else than the book. You are the third pair of eyes. The writer wrote the page, the checker accused it, and you decide each finding against the book: **fix** the page, **reject** the finding, or move the question to the **backlog**. A checker is often right and sometimes wrong. Never decide from the report alone: read the book page yourself.

## Read first

1. `AGENTS.md`: "Non-negotiables", "Citations", "Wiki pages" with all its subsections ("Writing a page", "Code", "What the book leaves out", "Slugs and aliases", "Currency"), and "The manifest". A fix follows these rules like any edit.
2. `meta/templates/faithfulness.md`: what each finding kind means.
3. The template of each page type in your cluster (`meta/templates/<type>.md`).
4. Your cluster's report, `meta/verify/reports/<cluster>.yaml`, all findings and its `notes`.
5. Refresh the checker's inputs with `uv run tools/faithfulness.py prep <cluster>` and use `meta/work/verify/<cluster>/`: `excerpts/` (the book text of the cited pages), `notes.md` (the book's own typos and clashes, from the source cards), `codediff.md`. For a page the excerpts skip, open `raw/chapters/<id>.md` at its anchor `<a id="pN"></a>`; to search the whole book, `rg -n '<term>' raw/chapters/`.

## Per finding

1. Open the page at `where` and the book at the cited pages. Check what the checker says the book says.
2. Decide:
   - **fixed**: the finding holds, fully or in part. Make the smallest change that makes the page faithful. The checker's `fix` is a proposal; choose the change that AGENTS.md supports and that reads best for an agent that is coding. If only part holds, fix that part and say in the note what you rejected.
   - **rejected**: the page is faithful. The book says it (perhaps on a page the checker missed: cite it), or AGENTS.md allows it (a navigation line, a `// …` cut, an `Adapted from` layout change, a Notes-listed correction). The note says why, with the citation or the rule.
   - **backlog**: the finding raises a question no change to this page settles: a suspected book error to confirm on a device, a template or rule question, a missing page. Write the item under `backlog` in your decisions file (never edit `backlog.md`). If the page also needs a change, make it and decide `fixed`; mention the backlog item in the note.
3. Record the decision with a one-line note: what changed, or why not.

When you fix a finding, look for the same defect elsewhere in your cluster's pages (a topic's hardened rule often reappears in the playbook or checklist that cites it) and fix it there too. Mention those lines in the note.

## How to fix each kind

| Kind | Fix |
|---|---|
| `strength` | Restore the book's hedge in the words: "consider", "can", "usually", "probably", "the author prefers", "the book recommends". A Rule may read "If X → consider Y". A choice the book makes for its worked example becomes "the book's sample uses …". Keep imperatives where the book is imperative. |
| `strength` on a checklist item | Start the item with `**Consider:**` (after `**Run:**` or `**Mockup:**` where one applies) and keep the hedge in its words. Add once to How to use: "Items that start with **Consider:** are advice the book hedges; report a miss as a suggestion, never as a fail." |
| `strength` on a playbook step | Name the hedge in the step: "Consider …", "If you want …". |
| `unsupported` | Cut the claim, reword it to what the cited pages say, or cite the book page that does say it (widen `sources` first, see below). A Rule that rests on a figure alone moves to Examples, How it works or a table row, or is reworded to the text. A statement derived from printed code is kept only as what the sample does ("the sample returns …"), not as the book's claim. |
| `citation` | Move the citation to the page that carries the claim. If that page lies outside `sources`, widen them in the manifest and the frontmatter in the same change. |
| `code-differs` | Add the `// …` marker where lines were cut, add the `// Adapted from [@id p.N]` label, or restore the printed line from the raw chapter. Never change what the code does. |
| `api-name` | Spell it as the cited pages print it; a typo the card's Notes list follows AGENTS.md "Writing a page". |
| `summary` | Rewrite the summary so the page body backs it, at most 200 characters, and write the identical text into the manifest entry in the same change. |
| `gap-claim` | Confirm with `rg -il '<term>' raw/chapters/`. Rewrite the `**Not in the book:**` bullet or "not shown" cell: say where the book does cover it and link the page that cites that chapter (find it with `rg -l '<chapter-id>' wiki/` or the manifest); keep the part of the gap that still holds. A gap with no remainder is cut. |
| `pointer` | Make the pointer say what the target page states, or point to the page that states it. If the target page should carry the rule and belongs to another cluster, write a handoff. |
| `omitted-rule` | Add the rule with its citation if it belongs to the page's subject and the page stays within 150 lines. If it belongs to another page, hand it off. If the page has no room, decide `backlog` (Split and merge candidates). |
| `contradicted` | Make the page say what the book says. Where the book contradicts itself, give both versions with their pages. |
| `other` | Judge it on its merits with the rules above. |

## Rules for this pass

- **Your pages only.** Edit only the pages of the clusters you were given, and their manifest entries. A change another cluster's page needs (the same defect echoed there, a pointer target that should state a rule) goes under `handoffs` in your decisions file: the page and the change, in one or two sentences. The orchestrator applies handoffs after all clusters are done.
- **The manifest.** Edit only your pages' entries (`summary`, `sources`, rarely `aliases`), and change the manifest before the page. Other agents edit it at the same time: read it right before each edit, change only the lines you mean, and never rewrite or reformat the file.
- **Do not edit** `raw/`, `sources/`, `meta/digests/`, `backlog.md`, `log.md`, `AGENTS.md`, `meta/templates/`, `tools/`, `index.md` or `overview.md` by hand, and run no git command that changes anything.
- **Scope.** Fix what the findings name and the same defect elsewhere in your pages. Do not restyle pages, add sections, rewrite rules nobody flagged, or add `## Since the book`: the currency pass (Phase 7) comes next.
- **Line budget.** A page stays within 150 lines. If a fix does not fit, shorten wording elsewhere on the page without cutting a rule, or decide `backlog` with a split candidate.
- **`last_reviewed`.** Set it to today's date on every page you change.
- **Book text.** Paraphrase. Your notes and backlog items quote at most one sentence of the book.

## After each cluster

1. `uv run tools/wiki.py build`, then `uv run tools/wiki.py lint <cluster>`: 0 errors, and no warning on your pages that was not there before. If you changed the manifest, `uv run tools/manifest.py check` must pass (an error in another agent's entry is theirs; mention it in your final report).
2. Write `meta/verify/decisions/<cluster>.yaml` and run `uv run tools/faithfulness.py check --decided <cluster>` until it reports no errors.

```yaml
cluster: a11y-foundations
decisions:                           # one per finding of the report, in its order
  - id: accessibility-mindset-1
    decision: fixed                  # fixed | rejected | backlog
    note: "Rule follows the text of p.18; the chart's 'propose changes' path is attributed to the flow chart."
  - id: voiceover-gestures-2
    decision: fixed
    note: "Widened sources by a11y-voiceover p.46 (manifest first), which ties the escape gesture to the method."
  - id: <slug>-<n>
    decision: rejected
    note: "<why the page is faithful>, e.g. p.N says it too, which the excerpt skips. [@<chapter-id> p.N]"
handoffs:                            # optional: changes for pages of other clusters
  - page: <slug>
    change: "<line or section>: <the change>, as on <your page>. [@<chapter-id> p.N]"
backlog:                             # optional: items for backlog.md, by its section headings
  - section: Suspected book errors   # or Open questions, Missing pages, Split and merge candidates, …
    text: "<the item, with its citation>"
notes: "Optional: anything the orchestrator should know."
```

## Final report

Reply with: per cluster, the counts of fixed, rejected and backlog; the pages you changed; every manifest change; the handoffs and backlog items in one line each; and any rule you found hard to apply. Keep it short: the decisions files hold the detail.
