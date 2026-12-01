"""Tests of tools/currency.py: the deterministic parts of the Phase 7 currency pass.

Runs on the fixture repository of test_wiki.py, with a digest and a backlog added. Nothing here touches the network.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import currency as cu  # noqa: E402
from test_wiki import edit, root  # noqa: E402,F401  (`root` is the fixture)

DIGEST = {"version_sensitive": [
    {"claim": "VoiceOver gestures as of iOS 15.", "ios": "iOS 15", "why": "Gestures may change.", "risk": "high",
     "pages": [16, 17]},
    {"claim": "Something on a page no wiki page cites.", "ios": None, "why": "-", "risk": "low", "pages": [25, 26]},
]}

BACKLOG = """# Backlog

## Open questions

- **Gesture names.** Which gestures exist now? On `voiceover`.
- **Unrelated.** On `screen-curtain`.

## Unverified currency checks

## Missing pages
"""

SINCE = """
## Since the book

- **iOS 26:** Something changed. ([Apple: VoiceOver](https://developer.apple.com/documentation/accessibility/voiceover), checked 2026-12-01)
"""


@pytest.fixture
def repo(root):  # noqa: F811
    (root / "meta/digests").mkdir()
    (root / "meta/digests/a11y-one.json").write_text(json.dumps(DIGEST))
    (root / "backlog.md").write_text(BACKLOG)
    cu.use_root(root)
    return root


def run(fn, **kw) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = fn(argparse.Namespace(**kw))
    return code, out.getvalue()


def question_id(text: str) -> str:
    return next(qid for qid, q in cu.open_questions() if text in q)


def report(root: Path, pages: list[dict]) -> None:
    (root / "meta/verify/currency").mkdir(parents=True, exist_ok=True)
    (root / "meta/verify/currency/core.yaml").write_text(
        yaml.safe_dump({"cluster": "core", "checked": "2026-12-01", "pages": pages}, sort_keys=False))


def set_currency(root: Path, slug: str, value: str, since: bool = False) -> None:
    edit(root, slug, "currency: unchecked", f"currency: {value}\ncurrency_checked: 2026-12-01")
    if since:
        edit(root, slug, "\n## Related", SINCE + "\n## Related")


def good_pages(root: Path) -> list[dict]:
    src = "https://developer.apple.com/documentation/accessibility/voiceover"
    return [
        {"slug": "accessibility", "currency": "current", "claims": [
            {"id": "a11y-one:V1", "verdict": "not-on-page"}]},
        {"slug": "voiceover", "currency": "updated", "claims": [
            {"id": "a11y-one:V1", "verdict": "changed", "note": "New gestures.", "source": src}],
         "questions": [{"id": question_id("Gesture names"), "verdict": "answered", "note": "See bullet.", "source": src}]},
        {"slug": "uiaccessibilityaction", "currency": "current"},
        {"slug": "screen-curtain", "currency": "current",
         "questions": [{"id": question_id("Unrelated"), "verdict": "not-currency", "note": "About the book."}]},
    ]


def checked_repo(root: Path) -> None:
    set_currency(root, "accessibility", "current")
    set_currency(root, "voiceover", "updated", since=True)
    set_currency(root, "uiaccessibilityaction", "current")
    set_currency(root, "screen-curtain", "current")
    report(root, good_pages(root))


# ---------------------------------------------------------------- lookups

@pytest.mark.parametrize("arg, want", [
    ("swiftui/view", "documentation/swiftui/view"),
    ("https://developer.apple.com/documentation/swiftui/view/accessibilitylabel(_:)",
     "documentation/swiftui/view/accessibilitylabel(_:)"),
    ("https://developer.apple.com/design/human-interface-guidelines/tab-bars", "design/human-interface-guidelines/tab-bars"),
    ("https://developer.apple.com/tutorials/data/documentation/uikit.json", "documentation/uikit"),
])
def test_doc_path(arg, want):
    assert cu.doc_path(arg) == want


def test_render_turns_doc_json_into_text():
    d = {"references": {"r1": {"title": "accessibilityLabel(_:)", "kind": "symbol"}},
         "x": [{"type": "heading", "level": 2, "text": "Overview"},
               {"type": "paragraph", "inlineContent": [{"type": "text", "text": "Use "},
                                                       {"type": "reference", "identifier": "r1"},
                                                       {"type": "text", "text": " instead."}]},
               {"type": "unorderedList", "items": [{"content": [{"type": "paragraph", "inlineContent": [
                   {"type": "codeVoice", "code": "a"}]}]}]},
               {"type": "aside", "name": "Note", "content": [{"type": "paragraph", "inlineContent": [
                   {"type": "text", "text": "Careful."}]}]}]}
    lines = cu.Render(d).blocks(d["x"])
    assert lines == ["", "### Overview", "Use `accessibilityLabel(_:)` instead.", "- `a`", "> Note: Careful."]


# ---------------------------------------------------------------- claims and questions

def test_claims_overlap_the_page_sources_and_skip_playbooks(repo):
    ents = cu.entries()
    assert [c["id"] for c in cu.page_claims(ents["voiceover"], cu.load_claims())] == ["a11y-one:V1"]
    assert cu.page_claims(ents["uiaccessibilityaction"], cu.load_claims()) == []
    assert cu.page_claims(ents["make-a-thing-accessible"], cu.load_claims()) == []   # sources pp.16-30 overlap both


def test_questions_are_matched_by_slug_in_backticks(repo):
    qs = cu.open_questions()
    assert len(qs) == 2 and all(qid.startswith("Q-") for qid, _ in qs)
    assert [q for _, q in cu.page_questions("voiceover", qs)] == ["**Gesture names.** Which gestures exist now? On `voiceover`."]
    assert cu.page_questions("accessibility", qs) == []


def test_prep_writes_one_file_per_cluster(repo):
    code, out = run(cu.cmd_prep, clusters=["core"])
    text = (repo / "meta/work/currency/core/pages.md").read_text()
    assert code == 0 and "`a11y-one:V1` **high** (iOS 15)" in text and "Gesture names" in text
    assert "Playbook or checklist" in text


# ---------------------------------------------------------------- check

def test_good_report_is_clean(repo):
    checked_repo(repo)
    code, out = run(cu.cmd_check, clusters=["core"], complete=False)
    assert code == 0, out


def test_complete_needs_every_page_checked(repo):
    checked_repo(repo)
    code, out = run(cu.cmd_check, clusters=["core"], complete=True)
    assert code == 1
    assert "`make-a-thing-accessible` is missing" in out and "still `unchecked`" in out


@pytest.mark.parametrize("change, needle", [
    (lambda p: p[1]["claims"].clear(), "claim `a11y-one:V1` has no verdict"),
    (lambda p: p[1]["claims"][0].update(verdict="maybe"), "verdict 'maybe'"),
    (lambda p: p[1]["claims"][0].pop("source"), "needs an Apple `source` URL"),
    (lambda p: p[1]["claims"][0].update(source="https://example.com/x"), "needs an Apple `source` URL"),
    (lambda p: p[1]["claims"][0].update(note=""), "needs a `note`"),
    (lambda p: p[1].pop("questions"), "has no verdict"),
    (lambda p: p[1].update(currency="current"), "report says `current`, the page says `updated`"),
    (lambda p: p.pop(2), "`uiaccessibilityaction` is missing"),
    (lambda p: p[0]["claims"].append({"id": "a11y-one:V2", "verdict": "holds"}), "not one of the page's claims"),
])
def test_report_errors(repo, change, needle):
    checked_repo(repo)
    pages = good_pages(repo)
    change(pages)
    report(repo, pages)
    code, out = run(cu.cmd_check, clusters=["core"], complete=False)
    assert code == 1 and needle in out, out


def test_current_with_a_changed_claim_is_an_error(repo):
    checked_repo(repo)
    edit(repo, "voiceover", "currency: updated", "currency: current")
    pages = good_pages(repo)
    pages[1]["currency"] = "current"
    report(repo, pages)
    code, out = run(cu.cmd_check, clusters=["core"], complete=False)
    assert "`current` with a `changed` or `outdated` claim" in out


@pytest.mark.parametrize("bullet, needle", [
    ("- **iOS 26:** No link. (checked 2026-12-01)", "without an Apple link"),
    ("- **iOS 26:** Elsewhere. ([Blog](https://example.com/x), checked 2026-12-01)", "without an Apple link"),
    ("- **iOS 26:** Late. ([Apple: X](https://developer.apple.com/x), checked 2999-01-01)", "lies in the future"),
    ("- iOS 26: no bold label. ([Apple: X](https://developer.apple.com/x), checked 2026-12-01)", "starts with"),
])
def test_since_bullet_errors(repo, bullet, needle):
    checked_repo(repo)
    edit(repo, "voiceover", "- **iOS 26:** Something changed.", bullet + "\n- **iOS 26:** Something changed.")
    code, out = run(cu.cmd_check, clusters=["core"], complete=False)
    assert code == 1 and needle in out, out


def test_since_bullet_with_a_book_citation_warns(repo):
    checked_repo(repo)
    edit(repo, "voiceover", "Something changed.", "Something changed from the book [@a11y-one p.16].")
    code, out = run(cu.cmd_check, clusters=["core"], complete=False)
    assert code == 0 and "book citation inside" in out


# ---------------------------------------------------------------- rollup and merge

def test_rollup_takes_the_worst_linked_page(repo):
    checked_repo(repo)
    roll = cu.rollup_values(cu.wk.Repo(repo))
    assert roll["make-a-thing-accessible"] == ("updated", ["voiceover"])
    set_currency(repo, "make-a-thing-accessible", "current")
    pages = good_pages(repo) + [{"slug": "make-a-thing-accessible", "currency": "current"}]
    report(repo, pages)
    code, out = run(cu.cmd_check, clusters=["core"], complete=False)
    assert "worst currency of its linked pages: `updated` (voiceover)" in out


def test_rollup_is_unchecked_while_a_linked_page_is(repo):
    roll = cu.rollup_values(cu.wk.Repo(repo))
    assert roll["make-a-thing-accessible"] == ("unchecked", ["voiceover"])


def test_merge_writes_the_report_and_the_backlog_block(repo):
    checked_repo(repo)
    pages = good_pages(repo)
    pages[0]["claims"][0] = {"id": "a11y-one:V1", "verdict": "unverified", "note": "No page says."}
    report(repo, pages)
    code, out = run(cu.cmd_merge)
    merged = (repo / "meta/verify/currency.md").read_text()
    backlog = (repo / "backlog.md").read_text()
    assert code == 0 and "| high | 0 | 1 | 0 | 0 | 1 |" in merged
    assert "<!-- generated:currency-unverified -->" in backlog and "`a11y-one:V1` on [accessibility]" in backlog
    assert backlog.index("generated:currency-unverified") < backlog.index("## Missing pages")


def test_since_links_keep_balanced_parentheses():
    text = "- **iOS 27:** X. ([Apple: accessibility(label:)](https://developer.apple.com/documentation/swiftui/view/accessibility(label:)), checked 2026-12-01)"
    assert cu.SINCE_LINK.findall(text) == ["https://developer.apple.com/documentation/swiftui/view/accessibility(label:)"]
