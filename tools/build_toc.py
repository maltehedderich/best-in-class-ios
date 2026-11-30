#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf", "pyyaml"]
# ///
"""Rebuild raw/toc.yaml from the PDF outline (repaired) and check its invariants.

Chapters come from the printed contents (pp. 1-5); sections come from the PDF
outline, re-levelled relative to their chapter. Ids are the fixed IDS table below.
Usage: uv run tools/build_toc.py [--check]
"""
import re, sys, pathlib
import pymupdf, yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = ROOT / "raw/best-in-class-ios-58.pdf"
OUT = ROOT / "raw/toc.yaml"
LAST = 1461

BOOKS = {  # key: (title, first page)
    "intro": ("Introduction", 1),
    "a11y": ("Book One: Accessibility", 16),
    "design": ("Book Two: Design", 387),
    "ux": ("Book Three: User Experience", 606),
    "tech": ("Book Four: iOS Technologies and Frameworks", 1012),
    "journal": ("The Journal: Quick Tips from over a Decade of iOS Development", 1421),
}

# chapter title (as in the outline) -> id
IDS = {
 "Welcome": "intro-welcome", "How to Use These Books": "intro-how-to-use",
 "What’s Not in this Book Series": "intro-scope",
 "Developing an Accessibility Mindset": "a11y-mindset",
 "The 10,000 Foot View: Basics": "a11y-basics", "VoiceOver": "a11y-voiceover",
 "The Rotor Control": "a11y-rotor", "Custom and System Actions": "a11y-actions",
 "The Switch Control": "a11y-switch-control", "Voice Control": "a11y-voice-control",
 "Customized Accessibility Content": "a11y-custom-content",
 "Behaviors Overview": "a11y-behaviors", "Focus": "a11y-focus",
 "Reading Content": "a11y-reading", "Image Adjustments": "a11y-images",
 "Textual Context": "a11y-textual-context",
 "Navigation and Interactions": "a11y-navigation",
 "Dynamic Type": "a11y-dynamic-type", "Adaptable Interfaces": "a11y-adaptable",
 "Posting and Consuming Accessibility Notifications": "a11y-notifications",
 "User Preferences in SwiftUI": "a11y-preferences",
 "Convenience Functions": "a11y-convenience",
 "Contextual Scenarios": "a11y-scenarios", "SwiftUI Techniques": "a11y-swiftui",
 "Accessibility Settings": "a11y-settings", "Assistive Access": "a11y-assistive-access",
 "Accessibility Inspector": "a11y-inspector",
 "Accessibility Shortcuts": "a11y-shortcuts", "Epilogue: Are You Done?": "a11y-epilogue",
 "Can You Learn Design?": "design-learning", "What, Exactly, Is Your App?": "design-your-app",
 "Embracing Scattering Thoughts": "design-scattering", "The Fidelity Problem": "design-fidelity",
 "Finding Your App’s Voice": "design-voice", "Navigation": "design-navigation",
 "Bars": "design-bars", "Modality": "design-modality",
 "Feedback and Reinforcement": "design-feedback", "Color": "design-color",
 "Copy": "design-copy", "Playfulness": "design-playfulness", "Gestures": "design-gestures",
 "Device Considerations": "design-devices", "Feeling at Home": "design-home",
 "Keep or Cut": "design-keep-or-cut",
 "Epilogue: An Endless Cycle of Tiny Improvements": "design-epilogue",
 "Easy Flying": "ux-easy-flying", "Onboarding": "ux-onboarding", "Launch Time": "ux-launch-time",
 "On-Demand Resources": "ux-on-demand-resources",
 "Scrolling Performance": "ux-scrolling", "Quick Look Preview": "ux-quick-look",
 "In-App Purchases and Subscriptions": "ux-purchases", "Search": "ux-search",
 "Loading States": "ux-loading-states", "State Restoration": "ux-state-restoration",
 "Custom View Controller Transitions": "ux-transitions",
 "Localization and Internationalizations": "ux-localization",
 "Micro Animations": "ux-micro-animations", "Haptics": "ux-haptics",
 "Undo and Redo": "ux-undo", "Context Menus": "ux-context-menus",
 "Reloading Data": "ux-reloading-data", "Leveraging Hardware Keyboards": "ux-keyboards",
 "The Pointer on iPadOS": "ux-pointer", "Handoff": "ux-handoff",
 "Text that Works": "ux-text", "SF Symbols": "ux-sf-symbols",
 "Getting Data In and Out": "ux-data-io", "Controller Considerations": "ux-controllers",
 "Your App’s Website": "ux-website",
 "Epilogue: The Feeling of Feeling Right": "ux-epilogue",
 "The Heart of iOS": "tech-heart", "App Clips": "tech-app-clips", "AirPrint": "tech-airprint",
 "AirDrop": "tech-airdrop", "CloudKit": "tech-cloudkit", "CKSyncEngine": "tech-cksyncengine",
 "Dark Mode": "tech-dark-mode", "Drag and Drop": "tech-drag-and-drop",
 "Reacting to Low Power Mode": "tech-low-power", "Live Photos": "tech-live-photos",
 "Machine Learning": "tech-machine-learning", "Maps": "tech-maps",
 "Multiple Windows and Scenes": "tech-scenes", "Notifications": "tech-notifications",
 "PencilKit": "tech-pencilkit", "Security and Privacy": "tech-security",
 "Safari Services": "tech-safari", "Siri Shortcuts": "tech-siri-shortcuts",
 "Share and Action Extensions": "tech-extensions", "Spotlight Search": "tech-spotlight",
 "Quick Actions": "tech-quick-actions", "VisionKit": "tech-visionkit",
 "WidgetKit": "tech-widgetkit", "URL Schemes": "tech-url-schemes",
 "Always Onward": "tech-epilogue",
 "Environment Variables and Launch Arguments": "journal-environment",
 "Property List Keys": "journal-plist-keys", "simctl": "journal-simctl",
 "vmmap": "journal-vmmap", "plutil": "journal-plutil",
 "Leveraging Schemes": "journal-schemes", "Development Assets": "journal-assets",
 "How to Focus": "journal-focus",
}
# chapters that have no outline entry of their own


def norm(s):
    return s.replace("­", "").replace("’", "'").strip()


def printed_toc(doc):
    """(title, page) pairs from the printed contents on pp. 1-5."""
    entries = []
    for i in range(5):
        lines = [norm(x) for x in doc[i].get_text().split("\n")]
        k = 0
        while k < len(lines):
            m = re.match(r"^(.*?)\s*(?:\. ){3,}\.?\s*(\d*)$", lines[k])
            if m:
                title, page = m.group(1).strip(), m.group(2)
                if not page:
                    k += 1
                    while not lines[k]:
                        k += 1
                    page = lines[k]
                entries.append((title, int(page)))
            k += 1
    return entries


def build():
    doc = pymupdf.open(PDF)
    outline = [(lv, pg, norm(t)) for lv, t, pg in doc.get_toc()]
    printed = {(norm(t), p) for t, p in printed_toc(doc)}
    book_titles = {norm(t) for t, _ in BOOKS.values()}
    chapters = []  # dict(id,title,book,start,outline_level,sections)
    book = "intro"
    cur = None
    for lv, pg, t in outline:
        key = next((k for k, (bt, bp) in BOOKS.items() if norm(bt) == t and bp == pg), None)
        if key:
            book, cur = key, None
            if key == "intro":  # printed contents, pp. 1-5
                cur = dict(id="intro-contents", title="Contents", book="intro", start=pg, olv=lv, sections=[])
                chapters.append(cur)
            if key == "journal":  # preface pp. 1421-1422 precedes the first chapter
                cur = dict(id="journal-intro", title="Preface", book="journal", start=pg, olv=lv, sections=[])
                chapters.append(cur)
            continue
        if (t, pg) in printed:
            cid = next((v for k, v in IDS.items() if norm(k) == t), None)
            assert cid, f"no id for chapter {t!r}"
            cur = dict(id=cid, title=t, book=book, start=pg, olv=lv, sections=[])
            chapters.append(cur)
        else:
            assert cur, f"section before chapter: {t}"
            cur["sections"].append([lv, pg, t])
    for c in chapters:
        secs, out, in_tips = [], [], False
        for lv, pg, t in c["sections"]:
            rel = lv - c["olv"]
            if t == "Three Key Takeaways":
                level = 1
            elif rel <= 0:
                level = 1   # outline put a section at its chapter's level
            else:
                level = min(rel, 2)
            out.append([t, pg, level])
        # Quick Look: entries after a flat "Tips" belong under it
        for i, s in enumerate(out):
            if s[0] == "Tips":
                j = i + 1
                if j < len(out) and out[j][2] == 1 and out[j][0] != "Three Key Takeaways" and not any(
                        x[2] == 2 for x in out[i + 1:i + 3]):
                    while j < len(out) and out[j][0] != "Three Key Takeaways" and out[j][2] == 1:
                        out[j][2] = 2
                        j += 1
        c["sections"] = out
    # page ranges: a chapter ends where the next starts (shared boundary page)
    # A chapter whose heading is the first text on its page does not share that page.
    def at_top(c):
        if c["id"] == "journal-intro":
            return True
        lines = [norm(x) for x in doc[c["start"] - 1].get_text().split("\n")]
        lines = [x for x in lines if x and not x.isdigit()]
        bt = norm(BOOKS[c["book"]][0]).replace(" ", "")
        while lines and (bt.startswith(lines[0].replace(" ", "")) or bt.endswith(lines[0].replace(" ", ""))):
            lines.pop(0)  # book heading above the first chapter
        return bool(lines) and norm(c["title"]).replace(" ", "") .startswith(lines[0].replace(" ", "")[:12]) \
            or (bool(lines) and lines[0].replace(" ", "") in norm(c["title"]).replace(" ", ""))
    for i, c in enumerate(chapters):
        if i + 1 < len(chapters):
            n = chapters[i + 1]
            c["end"] = n["start"] - 1 if at_top(n) and n["start"] - 1 >= c["start"] else n["start"]
        else:
            c["end"] = LAST
    return chapters


def dump(chapters):
    books = []
    for key, (title, first) in BOOKS.items():
        cs = [c for c in chapters if c["book"] == key]
        books.append({
            "key": key, "title": title, "pages": [cs[0]["start"], cs[-1]["end"]],
            "chapters": [{
                "id": c["id"], "title": c["title"], "pages": [c["start"], c["end"]],
                **({"sections": [{"title": t, "page": p, "level": l} for t, p, l in c["sections"]]} if c["sections"] else {}),
            } for c in cs]})
    doc = {"pdf": "best-in-class-ios-58.pdf", "pages": LAST, "books": books}
    class D(yaml.SafeDumper):
        pass
    def flow_list(d, v): return d.represent_sequence("tag:yaml.org,2002:seq", v, flow_style=True)
    def flow_map(d, v): return d.represent_mapping("tag:yaml.org,2002:map", v, flow_style=True)
    # emit pages and sections in flow style
    for b in books:
        b["pages"] = _L(b["pages"])
        for c in b["chapters"]:
            c["pages"] = _L(c["pages"])
            if "sections" in c:
                c["sections"] = [_F(s) for s in c["sections"]]
    D.add_representer(_L, flow_list)
    D.add_representer(_F, flow_map)
    D.ignore_aliases = lambda *a: True
    return yaml.dump(doc, Dumper=D, sort_keys=False, allow_unicode=True, width=200)


class _L(list): pass
class _F(dict): pass


def check(path=OUT):
    toc = yaml.safe_load(open(path))
    errs, ids = [], set()
    chs = [c for b in toc["books"] for c in b["chapters"]]
    if chs[0]["pages"][0] != 1: errs.append("first chapter must start on p.1")
    if chs[-1]["pages"][1] != toc["pages"]: errs.append("last chapter must end on last page")
    for i, c in enumerate(chs):
        s, e = c["pages"]
        if c["id"] in ids: errs.append(f"duplicate id {c['id']}")
        ids.add(c["id"])
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+", c["id"]): errs.append(f"bad id {c['id']}")
        if s > e: errs.append(f"{c['id']}: start > end")
        if i + 1 < len(chs):
            n = chs[i + 1]["pages"][0]
            if n not in (e, e + 1): errs.append(f"{c['id']} ends {e}, next starts {n}")
        prev = s
        for sec in c.get("sections", []):
            if not s <= sec["page"] <= e: errs.append(f"{c['id']}: section {sec['title']!r} p.{sec['page']} outside {s}-{e}")
            if sec["page"] < prev: errs.append(f"{c['id']}: section {sec['title']!r} goes backwards")
            if sec["level"] not in (1, 2): errs.append(f"{c['id']}: bad level {sec['title']!r}")
            prev = sec["page"]
    for b in toc["books"]:
        if b["pages"] != [b["chapters"][0]["pages"][0], b["chapters"][-1]["pages"][1]]: errs.append(f"book {b['key']} range")
        if not b["key"] in [x for x in BOOKS]: errs.append("book key")
    # only neighbours may share a page: a page in >2 chapters' ranges is wrong
    from collections import Counter
    cnt = Counter(p for c in chs for p in range(c["pages"][0], c["pages"][1] + 1))
    for p, n in cnt.items():
        if n > 2: errs.append(f"p.{p} lies in {n} chapters")
    covered = set(cnt)
    for p in range(1, toc["pages"] + 1):
        if p not in covered: errs.append(f"p.{p} uncovered")
    print(f"{len(chs)} chapters, {sum(len(c.get('sections', [])) for c in chs)} sections, {len(errs)} errors")
    for e in errs: print("  ERROR", e)
    return not errs


if __name__ == "__main__":
    if "--check" not in sys.argv:
        OUT.write_text("# Repaired outline. Generated by tools/build_toc.py; see AGENTS.md for the format.\n" + dump(build()))
    sys.exit(0 if check() else 1)
