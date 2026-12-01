# Checking that the wiki carries the book's takeaways and tips (Phase 6.4)

The wiki was compiled page by page from a manifest. Phase 6.2 checked each page against the book pages it cites; nobody has yet asked the question from the book's side: does every takeaway and every Tips section end up on a wiki page? You are the checker for one batch of chapters, a fresh pair of eyes. For each *unit* (a takeaway, or a Tips section) you decide whether the guidance in it is on some wiki page, and you report what is not. A coding agent builds from the wiki and never sees the book, so a rule that is not on a page does not exist for it.

You write a report. You edit nothing: not `wiki/`, `raw/`, `sources/`, the manifest, `log.md` or `backlog.md`, and you run no git command that changes anything. A later step decides what to add.

## Read first

1. `AGENTS.md`: the "Page types" table and "Writing a page". They say where a rule lives: one rule on the page that owns it, a pointer line elsewhere. Playbooks and checklists hold no knowledge of their own, but a step or item that states the rule counts as carrying it.
2. Your batch file, `meta/work/coverage/<batch>/units.md`. For each chapter it lists the wiki pages that cite it, then each unit:
   - a **takeaway** (`:T1`…): the book's closing takeaway, or for a chapter without that section a main point from the source card. Judge whether the idea is on a page. A takeaway lists no candidate items, because it sits on the chapter's last page, which hardly any wiki line cites: search with `rg`.
   - a **tip** or **section** (`:S1`…): the raw text of one Tips subsection, that is, one `###` heading of the Tips section (or, in chapters without Tips, of one content section). `raw/toc.yaml` lists not every `###` heading, so the ones it leaves out come last in the chapter, after the listed ones, though their pages lie earlier. Then the wiki items whose citations touch its pages (`slug:line`, the section of the page, the start of the item), then the API-like names the unit prints that no wiki page mentions at all (`none` when there are none).
3. The wiki page behind each candidate, `wiki/<slug>.md`, when the one-line excerpt does not settle it. For a unit whose list is empty or thin, search before you decide: `rg -i '<key term>' wiki/` and `rg -i '^aliases:.*<term>' wiki/`. A page may carry the rule under a citation that is a page off.

Open the raw chapter (`raw/chapters/<id>.md`) only when the unit's text is not enough, for example to read the paragraph before a unit.

## What to do, unit by unit

1. **List what the unit teaches.** Read the unit and write down (in your head) its pieces of guidance: each rule or recommendation, each condition ("if X, do Y"), each number or limit, each API, modifier, setting or command with its role, each pitfall, each way to test or verify. A unit usually has one to five.
2. **Look for each piece on the wiki.** Start with the listed items, then their pages, then `rg`. A piece is carried when a page states it as a rule, a step, a check, a table row or a `**Not in the book:**` bullet that says what the book prints and leaves out. Wording may differ. The strength must not: a page that turns "consider" into "must" is a 6.2 matter, but a page that states the opposite is not coverage, so report it as a gap and say so.
3. **Give the unit a verdict.**

| Verdict | Meaning |
|---|---|
| `covered` | Every piece of guidance is on a page. Cite one to three lines as evidence: the line that carries the unit's main point first. |
| `partial` | At least one piece is on a page and at least one is not. Evidence for the first, a gap for each of the others. |
| `missing` | No piece is on any page. One or more gaps, no evidence. |
| `no-rule` | The unit holds nothing a coding, designing or reviewing agent could act on: an anecdote, motivation, a transition, the author's story, a promotion of another chapter. Give the reason. A unit with a rule you could not find is `missing`, not `no-rule`. |

4. **For a takeaway,** the question is whether an agent that reads the wiki would find that advice. A takeaway that repeats the chapter's advice is covered when the rule it names is on a page (usually the topic page's Rules, a hub's Principles, a playbook step or a checklist item). A takeaway that only motivates ("accessibility is a journey") is `covered` when a page states it (a Principles or Rules line counts), and `no-rule` when no page does and no agent would act differently without it. Do not mark it `covered` on a line that only shares a word with it.

## Evidence

Every `covered` and `partial` unit names its evidence: `page` (a wiki slug) and `quote`, **copied exactly from that page** (markdown included), 4 to 35 words (the script enforces the minimum only), from one bullet, sentence or table row. The script checks that the quote is on the page and that its citation touches the unit's pages; a quote it cannot find is an error, so copy, do not paraphrase.

- Quote the line that carries the guidance, not a line that only mentions the topic, a hub's listing, a Related entry or a bare pointer ("see X"). A pointer is not coverage; follow it and quote the target.
- The quote may be a stretch of a bullet or one cell of a table row, and leaves out the trailing citation. It must still be one continuous run of the page's text. Where a cell has fewer than four words, quote two adjacent cells of the row (without the outer pipes), or the row's label together with its description.
- A text with a double quote inside goes into the YAML in single quotes (a single quote inside is doubled). Where a line has both, take another stretch of the same bullet.
- Quote a line of a different page for each piece it carries if they sit on different pages. At most three entries. The same line may serve several units: in a chapter without sections the whole-chapter unit repeats what its takeaways say, so repeat the evidence.
- A quote from a bullet whose citation names a different page of the chapter is accepted but flagged; prefer a line whose citation touches the unit. A numbered or bulleted item under a lead-in sentence has no citation of its own (the citation sits in the lead-in), so it is flagged too: keep the quote if it is the right line, and say so in `notes`.
- For a takeaway, the script only requires that the quoted item cites the chapter, not the takeaway's page.
- A takeaway that names what another chapter teaches (a protocol, a setting) is carried by the page that teaches it. The script flags a quote from an item that cites another chapter; keep it.

## What counts as a gap

A gap is a *piece of guidance* that is on no page, stated as an agent would need it. Report it when an agent that lacks it would write wrong code, skip a required step, miss a check, or choose against the book's advice.

Not a gap: the author's story or joke; motivation; an example's incidental detail (the name of the sample app, the colors of a screenshot); UI chrome in a screenshot transcription; a repetition of a rule already carried; an API that the unit only name-drops and that another page teaches; a detail of the screenshot that the text does not rely on. When a rule is on a page but the page softens it (the book says "always", the page says "usually"), do not report it: that is 6.2's field.

The listed API-like names are a hint, not a verdict. Many are variables of a sample, file names, screenshot text, or a name the wiki abbreviates. Report one when the unit teaches it (it is the point of a rule, a step or a table) and no page prints it.

Per gap:

| Field | Value |
|---|---|
| `what` | The missing guidance in one sentence, in your own words, as an agent would use it ("A disabled UIKit control still needs the `.notEnabled` trait so VoiceOver says 'dimmed'"). Quote nothing from the book. |
| `importance` | `rule`: an agent without it errs or skips something the book requires. `detail`: useful, not decisive (a second example, a side remark, an alternative the book mentions in passing). When unsure, take `detail`. |
| `cite` | One citation, `[@chapter-id p.N]` or `pp.N-M`, to where the book says it; inside the unit's pages. |
| `action` | `add` with `page`: the wiki slug where it belongs, the page whose title, summary or aliases match the topic (look at its length with `wc -l wiki/<slug>.md`: if it is at 146 lines or more, still name it, and say so in `reason`). `backlog` with `reason`: no planned page fits, or it belongs to a topic the book covers elsewhere. |

At most four gaps per unit. If a unit has more, report the four that matter most and name the rest in `notes`.

## What is not your job

- Wrong claims, API names, hardened hedges and code that changed: Phase 6.2 did that. If you see a page that contradicts the unit, put one line in `notes`.
- Style, structure, template or lint matters, links, or aliases.
- Newer iOS behavior: the wiki is the book's as of May 2025.
- Rules in "How it Works" sections, which this check leaves out unless the chapter has no Tips section.
- Re-deciding the page types: where a rule is on a page by the "one rule on one page" convention, it is carried.

## Report

Write `meta/verify/coverage/<batch>.yaml`:

```yaml
batch: a11y-06
units:
  - id: a11y-shortcuts:T1             # every unit of your batch, once, in the order of units.md
    verdict: covered
    evidence:
      - page: accessibility-shortcuts
        quote: "iOS can switch accessibility technologies on and off without a trip to Settings"
  - id: a11y-shortcuts:S2
    verdict: partial
    evidence:
      - page: accessibility-shortcuts
        quote: "Triple-press shortcut: Settings -> Accessibility -> Accessibility, then the Accessibility Shortcut row."
    gaps:
      - what: "The triple press opens a menu of the ticked features, so a tester can switch Dynamic Type or VoiceOver in two taps."
        importance: detail
        cite: "[@a11y-shortcuts p.380]"
        action: add
        page: accessibility-shortcuts
  - id: a11y-shortcuts:S5
    verdict: no-rule
    reason: "The author's recollection of how he came to test with the shortcuts; no rule or step."
notes: "Judgment calls, the units with more than four gaps, anything odd. Empty string if none."
```

Run `uv run tools/coverage.py check <batch>` before you finish. It lists every error (a unit without a record, a quote that is not on its page, a gap without a cite or an action). Fix them and rerun until it reports no error. Warnings (a quote whose citation sits on another page) are for the next step; read them and swap the quote where a better line exists.

## Calibration

- Too lenient: marking a unit `covered` because a page mentions the topic. Test it: could an agent that reads only the quoted line, and the page around it, do what the unit says?
- Too strict: a gap for every sentence. A unit is `covered` when each rule-level point is carried, however it is worded.
- `no-rule` is for units with nothing to act on. Most Tips sections hold at least one rule.
- Work from the unit text, not from your memory of iOS. If a page says something you know to be outdated, that is the currency pass's concern.
