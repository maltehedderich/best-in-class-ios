# Checking a cluster of wiki pages against the book (Phase 6.2)

Writers compiled the wiki from the book, and nobody has checked their work against it. You are the checker for one manifest cluster: a fresh pair of eyes that compares each page with the raw book pages it may cite and reports where the page says something the book does not. Wiki pages tell coding agents what to build. A wrong rule, API name or snippet gets built as written. The same goes for a rule the page leaves out.

You write a report. You edit nothing: not `wiki/`, `raw/`, `sources/`, the manifest, `log.md` or `backlog.md`, and you run no git command that changes anything. Phase 6.3 decides every fix.

## Read first

1. `AGENTS.md`: "Non-negotiables", "Citations", "Wiki pages" with its subsections "Writing a page", "Code" and "What the book leaves out". They say what a faithful page is. Anything they allow is not a finding: paraphrase, `**Not in the book:**` bullets, `// …` cut markers, an `Adapted from` label on a layout change, a correct spelling where the card's Notes list the typo.
2. The template of each page type in your cluster (`meta/templates/<type>.md`), to see what each section is for.
3. Your cluster's folder, `meta/work/verify/<cluster>/`:
   - `pages.md`: each page, its summary, and the book pages it may cite, with the excerpt file for each chapter.
   - `excerpts/<chapter-id>.md`: the raw book text of those pages, anchors `<a id="pN"></a>` kept. This is the ground truth. Read all of it.
   - `notes.md`: the book's own typos and clashes, from the source cards. A page that follows the book where the book is wrong is faithful.
   - `codediff.md`: every code line of your pages that the cited pages do not print (whitespace ignored). Judge each line.
4. Each page in the cluster, `wiki/<slug>.md`, in full.

Open the raw chapter itself (`raw/chapters/<id>.md`) only when an excerpt is not enough: a claim cites a page the excerpt skips, or you need to search the whole book (`rg -il '<term>' raw/chapters/`).

## What to check, page by page

Work claim by claim. For each citation, find the page in the excerpt and ask whether the page makes that claim. Judge meaning, not wording.

1. **Claims.** Rules, numbers, names, conditions and scope (which control, which iOS version, which framework). Look for: a claim the cited pages do not make (`unsupported`); the opposite or a changed number, condition or scope (`contradicted`); a claim that sits on another page of the page's sources (`citation`).
2. **API names.** Every API name, signature, argument label, type, property, key, flag and command, in prose, tables and code, must be printed by the cited pages and spelled as they spell it (`api-name`). Search the excerpt for each one. A typo the card's Notes list is corrected on purpose.
3. **Code.** Compare each snippet with the book's code on its cited page, line by line. `codediff.md` finds changed or invented lines. You also find what it cannot: lines in a different order, two samples joined without saying so, dropped lines with no `// …` marker, a changed `if`, argument or return value. A change of behavior is `code-differs`, labeled or not. A layout change under an `Adapted from` label is fine. A dropped line needs a `// …` marker, except the enclosing declaration (`struct … : View`, `var body`, `viewDidLoad()`), the book's comments and blank lines. A dropped property declaration or helper is `code-differs`, low, when no marker or sentence says it was cut.
4. **Strength.** "Consider" must not become "must", "usually" must not become "always", and a choice the book made for its worked example (MiniStocks, Spend Stack) is not a rule for every app (`strength`).
5. **Figures.** A figure's transcription may support an Example, How it works or a table row. A Rule that rests on a figure alone, or that adds a detail only the figure holds to a rule the text makes, is `unsupported`.
   **Derived facts.** A statement that follows from printed code but that the book never states (what a sample returns in an edge case) is faithful if it is true of that code and the page presents it as what the sample does. It is `unsupported`, low, if the page presents it as the book's statement.
   **Footnotes.** A footnote is printed on the page its label names: `[^58-6]` is note 6 of p.58, wherever it stands in the excerpt.
6. **Summaries and tables.** The `summary` in the frontmatter and every table row must be backed by the page body and its sources (`summary`). A summary that promises what another page owns is a finding.
7. **Gaps.** A `**Not in the book:**` bullet or a "not shown" cell says the cited pages leave something out. Check that this is true: search the excerpt, and for each gap also `rg -il '<term>' raw/chapters/` (`gap-claim` where the book does print it, with the page).
8. **Pointers.** In 6.1, a rule that two pages stated was cut from one page and replaced by a line with a link to the other. For each such line (a bullet that names a rule and links a wiki page), open the linked page and confirm that it states that rule. If not, or if the pointer says something different, the finding is `pointer`.
9. **Playbook steps and checklist items.** They hold no knowledge of their own: check each against the pages it cites like any claim, and check that the `**Run:**`, `**Mockup:**`, `**Consider:**` and framework markers are right.
10. **Omissions** (`omitted-rule`). Read the excerpts again, section by section, for explicit rules the page leaves out: do and don't, "always", "never", "make sure", "avoid", a Tip, a Takeaway, a number or a condition that changes what code you write. Before you flag one, `rg -i '<key term>' wiki/`: if any wiki page carries the rule, it is not an omission, since a rule lives on one page. Flag only rules that belong to the page's own subject (title, summary, aliases) and that a reader implementing, designing or reviewing would need. Do not flag anecdotes, motivation, marketing, examples or rules of another topic.

## What is not a finding

- Style, length, structure, section order, template or lint matters, paraphrase, ordering of rules, links, or aliases.
- The book's own errors. Where the book is wrong or contradicts itself and the page follows it or gives both sides, the page is faithful. A page that silently corrects the book is a finding.
- Anything you cannot trace to a page. Quote what you checked, or do not report it.
- Newer iOS behavior. The wiki is the book's as of May 2025; the currency pass (Phase 7) handles the rest.

## Severity

| Severity | Meaning | Examples |
|---|---|---|
| `high` | An agent that follows the page does the wrong thing or calls something that does not exist | A contradicted rule; a wrong number, API name, argument label or signature; a snippet that behaves differently from the book; a rule the book never makes; a pointer to a rule the target does not state; an omitted "always" or "never" that causes an accessibility or data bug |
| `medium` | The page cannot be verified or is skewed, but is probably not harmful | A claim that none of the sources supports but that is plausible; a citation that sits on the wrong page; "consider" written as "must"; a summary promising what the page lacks; an omitted rule an implementer needs |
| `low` | Wording drift or a small loss | A softened or hardened word with no effect on behavior; a minor omitted tip; an imprecise table cell |

A `strength` finding is `low` unless the hardened wording makes an agent do something that can break the app or the experience (an optional step written as required, a "consider" that skips a check), which is `medium`. When unsure between two levels, take the lower. When unsure whether the book supports a claim, search the whole book before you flag it. If another chapter supports it, the finding is `citation` or `unsupported` (outside the page's sources), not `contradicted`.

## Report

Write `meta/verify/reports/<cluster-id>.yaml`:

```yaml
cluster: a11y-rotor-actions
pages_checked: [voiceover-rotor, uiaccessibilitycustomrotor]   # every page of the cluster, from pages.md
checked:                                                       # what you verified, per page
  voiceover-rotor: {claims: 14, snippets: 1}
  uiaccessibilitycustomrotor: {claims: 18, snippets: 3}
verdicts:                                                      # clean: no finding · minor: findings, none high · major: at least one high
  voiceover-rotor: minor
  uiaccessibilitycustomrotor: clean
findings:
  - id: voiceover-rotor-1             # <slug>-<n>, unique
    page: voiceover-rotor
    kind: contradicted                # contradicted | unsupported | api-name | code-differs | citation | strength | omitted-rule | summary | pointer | gap-claim | other
    severity: high                    # high | medium | low
    where: "wiki/voiceover-rotor.md:31, Rules, third bullet"
    page_says: "System rotors list every element of their kind."
    book_says: "Only elements with the matching trait are listed. [@a11y-rotor p.51]"
    fix: "Add the trait condition; cite p.51."
notes: "Optional: anything the next phase should know, in a few lines."
```

- `where`: the file and line, the section and the bullet.
- `page_says`: the page's claim, as a short paraphrase or a quote under a sentence.
- `book_says`: what the cited pages say, with a citation `[@chapter-id p.N]`. Paraphrase. Quote at most one sentence: the book's text stays out of git. For `unsupported` and `gap-claim`, say what you searched and found instead.
- `fix`: one line: what the page should say, or what to cut or move. You propose; 6.3 decides.
- One finding per defect. The same defect on several lines is one finding with the lines in `where`.
- `checked`: `claims` is the number of distinct assertions of the page (a rule, number, API name, condition, table row, pointer) that you traced to the book, roughly; `snippets` is the number of code blocks you compared. A page with 0 claims checked is not checked.
- Before you finish, run `uv run tools/faithfulness.py check <cluster-id>` and fix what it reports. The report is done when it is valid and every page has been read against its excerpts, not when you have found a round number of defects. An honest `clean` is a good result.
