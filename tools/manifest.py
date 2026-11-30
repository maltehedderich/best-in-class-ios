#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""The page manifest (Phase 3): validate it and measure it against the book.

    uv run tools/manifest.py check              # structure, ids, page ranges, links, aliases; exit 1 on errors
    uv run tools/manifest.py coverage           # what the digests teach that no planned page covers
    uv run tools/manifest.py coverage --minor   # same, including minor concepts and APIs
    uv run tools/manifest.py coverage --all     # count playbooks and checklists as covering pages too
    uv run tools/manifest.py risk               # pages whose cited pages hold high-risk version-sensitive claims
    uv run tools/manifest.py stats              # pages by type, domain, cluster and book
    uv run tools/manifest.py show SLUG|CLUSTER  # one page or one cluster, with the raw files a writer needs
    uv run tools/manifest.py inventory [BOOK ...]  # condensed view of cards and digests, to design from

meta/manifest.yaml lists every wiki page before it is written: slug, type, title, summary, aliases,
the book pages it draws on and the pages it links to. Pages are grouped into clusters, the batches
that Phase 5 hands to one writer each. Format and rules: AGENTS.md, "The manifest".

`check` compares the manifest with raw/toc.yaml and, when raw/chapters/ has been built, looks for
every identifier-like alias in the text of the cited chapters. A playbook or checklist needs at least
two aliases: the task or the review as an agent would phrase it. `coverage` compares it with the
digests: a concept or API counts as covered when a hub, topic, api or tool page cites pages that
overlap it, and an API counts as findable when it is some page's alias, title or slug.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TOC = ROOT / "raw/toc.yaml"
CHAPTERS = ROOT / "raw/chapters"
DIGESTS = ROOT / "meta/digests"
MANIFEST = ROOT / "meta/manifest.yaml"

TYPES = ["hub", "topic", "api", "playbook", "checklist", "tool"]
DOMAINS = ["accessibility", "design", "ux", "technologies", "tooling", "general"]
FRAMEWORKS = ["swiftui", "uikit"]
PLATFORMS = ["iphone", "ipad"]
SYNTHESIS_TYPES = {"playbook", "checklist"}     # pages that combine other pages and own no book content
SKIP_CHAPTERS = {"intro-contents"}              # the printed contents: nothing to cite

SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SOURCE = re.compile(r"^([a-z0-9]+(?:-[a-z0-9]+)+) (?:p\.(\d+)|pp\.(\d+)-(\d+))$")
ANCHOR = re.compile(r'<a id="p(\d+)"></a>')

SUMMARY_MAX = 200
CLUSTER_MAX = 12                                 # pages per cluster; more than one writer can keep consistent
SYNTHESIS_MIN_ALIASES = 2                        # a playbook or checklist is found by the task, not by an API name
PAGE_KEYS = {"slug", "type", "title", "summary", "aliases", "domains", "frameworks", "platforms",
             "sources", "links", "notes"}
CLUSTER_KEYS = {"id", "title", "domains", "pages"}
TOP_KEYS = {"version", "book", "pilot", "clusters"}


# ---------------------------------------------------------------- inputs

def load_toc() -> dict[str, dict]:
    toc = yaml.safe_load(TOC.read_text())
    out = {}
    for book in toc["books"]:
        for ch in book["chapters"]:
            out[ch["id"]] = {"book": book["key"], "title": ch["title"], "pages": tuple(ch["pages"])}
    return out


def load_manifest() -> dict:
    if not MANIFEST.exists():
        sys.exit(f"{MANIFEST.relative_to(ROOT)} does not exist")
    return yaml.safe_load(MANIFEST.read_text())


def pages_of(m: dict) -> list[dict]:
    """Every page, with its cluster id and the cluster's default domains filled in."""
    out = []
    for cl in m.get("clusters") or []:
        for p in cl.get("pages") or []:
            q = dict(p)
            q["cluster"] = cl.get("id")
            q.setdefault("domains", cl.get("domains") or [])
            q.setdefault("platforms", list(PLATFORMS))
            for k in ("aliases", "frameworks", "sources", "links"):
                q.setdefault(k, [])
            out.append(q)
    return out


def parse_source(s: str) -> tuple[str, int, int] | None:
    m = SOURCE.match(s) if isinstance(s, str) else None
    if not m:
        return None
    if m.group(2):
        return m.group(1), int(m.group(2)), int(m.group(2))
    return m.group(1), int(m.group(3)), int(m.group(4))


def page_texts(chapter_id: str) -> dict[int, str] | None:
    """Text of a raw chapter by page, or None when raw/ has not been built."""
    path = CHAPTERS / f"{chapter_id}.md"
    if not path.exists():
        return None
    out: dict[int, list[str]] = defaultdict(list)
    page = 0
    for line in path.read_text().splitlines():
        m = ANCHOR.search(line)
        if m:
            page = int(m.group(1))
        out[page].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def norm_api(name: str) -> str:
    """`accessibilityElement(children:)`, `.contextMenu`, `@SceneStorage` -> one comparable key."""
    name = name.strip().split("(")[0]
    return name.lstrip(".@").lower()


def identifier_like(alias: str) -> bool:
    """An API name, flag or key, as opposed to a search phrase such as "pull to refresh"."""
    if " " in alias.strip():
        return False
    core = alias.split("(")[0].lstrip(".@-_")
    return bool(re.search(r"[a-z][A-Z]|[A-Z]{2}[a-z]|_|\.", core)) or alias.startswith(("-", "@", "."))


# ---------------------------------------------------------------- check

class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def check(m: dict, toc: dict[str, dict]) -> Report:
    rep = Report()
    for k in set(m) - TOP_KEYS:
        rep.err(f"top level: unknown key `{k}`")
    clusters = m.get("clusters") or []
    if not clusters:
        rep.err("no clusters")
        return rep

    seen_cluster: set[str] = set()
    for cl in clusters:
        cid = cl.get("id")
        if not cid or not SLUG.match(str(cid)):
            rep.err(f"cluster id `{cid}` is not kebab-case")
        if cid in seen_cluster:
            rep.err(f"cluster `{cid}` is defined twice")
        seen_cluster.add(cid)
        for k in set(cl) - CLUSTER_KEYS:
            rep.err(f"cluster {cid}: unknown key `{k}`")
        if not cl.get("title"):
            rep.err(f"cluster {cid}: no title")
        for d in cl.get("domains") or []:
            if d not in DOMAINS:
                rep.err(f"cluster {cid}: unknown domain `{d}`")
        n = len(cl.get("pages") or [])
        if n == 0:
            rep.err(f"cluster {cid}: no pages")
        elif n > CLUSTER_MAX:
            rep.warn(f"cluster {cid}: {n} pages, more than {CLUSTER_MAX}")
        for p in cl.get("pages") or []:
            for k in set(p) - PAGE_KEYS:
                rep.err(f"{p.get('slug')}: unknown key `{k}`")

    pages = pages_of(m)
    slugs = Counter(p.get("slug") for p in pages)
    for s, n in slugs.items():
        if n > 1:
            rep.err(f"slug `{s}` is used {n} times")
    known = set(slugs)
    alias_owner: dict[str, str] = {}
    cited_chapters: set[str] = set()
    inbound: dict[str, set[str]] = defaultdict(set)
    raw_cache: dict[str, dict[int, str] | None] = {}

    for p in pages:
        s = p.get("slug")
        where = f"{s}"
        if not s or not SLUG.match(str(s)):
            rep.err(f"{where}: slug is not lowercase kebab-case")
        if s in toc:
            rep.err(f"{where}: slug equals a chapter id; pick another name")
        if p.get("type") not in TYPES:
            rep.err(f"{where}: type `{p.get('type')}` is not one of {', '.join(TYPES)}")
        if not p.get("title"):
            rep.err(f"{where}: no title")
        summary = p.get("summary") or ""
        if not summary:
            rep.err(f"{where}: no summary")
        elif len(summary) > SUMMARY_MAX:
            rep.err(f"{where}: summary has {len(summary)} characters, limit {SUMMARY_MAX}")
        elif "\n" in summary:
            rep.err(f"{where}: summary spans several lines")
        if not p["domains"]:
            rep.err(f"{where}: no domain (set it on the page or the cluster)")
        for key, allowed in (("domains", DOMAINS), ("frameworks", FRAMEWORKS), ("platforms", PLATFORMS)):
            vals = p.get(key) or []
            if not isinstance(vals, list):
                rep.err(f"{where}: `{key}` is not a list")
                continue
            for v in vals:
                if v not in allowed:
                    rep.err(f"{where}: `{key}` has unknown value `{v}`")
            if len(set(vals)) != len(vals):
                rep.err(f"{where}: `{key}` repeats a value")
        if not p["platforms"]:
            rep.err(f"{where}: `platforms` is empty")

        # sources
        if not p["sources"]:
            rep.err(f"{where}: no sources")
        ranges: list[tuple[str, int, int]] = []
        for src in p["sources"]:
            parsed = parse_source(src)
            if not parsed:
                rep.err(f"{where}: source `{src}` is not `<chapter-id> p.N` or `<chapter-id> pp.N-M`")
                continue
            ch, a, b = parsed
            if ch not in toc:
                rep.err(f"{where}: source `{src}`: unknown chapter")
                continue
            lo, hi = toc[ch]["pages"]
            if a > b:
                rep.err(f"{where}: source `{src}`: range runs backwards")
            elif a == b and "pp." in src:
                rep.err(f"{where}: source `{src}`: write a single page as `p.{a}`")
            elif a < lo or b > hi:
                rep.err(f"{where}: source `{src}` leaves the chapter (pp.{lo}-{hi})")
            else:
                ranges.append(parsed)
                cited_chapters.add(ch)
        if len(set(p["sources"])) != len(p["sources"]):
            rep.err(f"{where}: a source is listed twice")

        # links
        for target in p["links"]:
            if target == s:
                rep.err(f"{where}: links to itself")
            elif target not in known:
                rep.err(f"{where}: link `{target}` is not a page in the manifest")
            else:
                inbound[target].add(s)
        if len(set(p["links"])) != len(p["links"]):
            rep.err(f"{where}: a link is listed twice")
        if p.get("type") != "hub" and not p["links"]:
            rep.warn(f"{where}: no planned links")

        # aliases
        if p.get("type") in SYNTHESIS_TYPES and len(p["aliases"]) < SYNTHESIS_MIN_ALIASES:
            rep.err(f"{where}: a {p['type']} needs at least {SYNTHESIS_MIN_ALIASES} aliases: "
                    f"the task or the review as an agent would phrase it")
        for alias in p["aliases"]:
            if not isinstance(alias, str) or not alias.strip():
                rep.err(f"{where}: empty alias")
                continue
            key = alias.strip().lower()     # a search is case-insensitive, so ownership is too
            if key in alias_owner and alias_owner[key] != s:
                rep.err(f"{where}: alias `{alias}` also belongs to `{alias_owner[key]}`")
            alias_owner[key] = s
            if p["aliases"].count(alias) > 1:
                rep.err(f"{where}: alias `{alias}` is listed twice")
            if identifier_like(alias) and ranges:
                needle = alias.strip().split("(")[0]
                found = False
                unknown = False
                for ch, _, _ in ranges:
                    if ch not in raw_cache:
                        raw_cache[ch] = page_texts(ch)
                    texts = raw_cache[ch]
                    if texts is None:
                        unknown = True
                        continue
                    if any(needle.lower() in t.lower() for t in texts.values()):
                        found = True
                        break
                if not found and not unknown:
                    rep.warn(f"{where}: alias `{alias}` does not occur in the cited chapters")

    # hubs and domains
    hubs = [p for p in pages if p.get("type") == "hub"]
    hub_domains = Counter(d for h in hubs for d in h["domains"] if len(h["domains"]) == 1)
    for d in DOMAINS:
        used = any(d in p["domains"] for p in pages)
        if used and d != "general" and hub_domains[d] == 0:
            rep.err(f"domain `{d}` has pages but no hub of its own")
        if hub_domains[d] > 1:
            rep.err(f"domain `{d}` has {hub_domains[d]} single-domain hubs")

    # every page is reachable from a page that is not a hub
    for p in pages:
        if p.get("type") != "hub" and not inbound[p["slug"]]:
            rep.warn(f"{p['slug']}: no page links to it")

    # every chapter is used
    for ch in toc:
        if ch not in SKIP_CHAPTERS and ch not in cited_chapters:
            rep.err(f"chapter `{ch}` is cited by no page")

    for s in m.get("pilot") or []:
        if s not in known:
            rep.err(f"pilot: `{s}` is not a page in the manifest")
    return rep


def cmd_check(_: argparse.Namespace) -> int:
    rep = check(load_manifest(), load_toc())
    for w in rep.warnings:
        print(f"warning: {w}")
    for e in rep.errors:
        print(f"error: {e}")
    print(f"{len(rep.errors)} errors, {len(rep.warnings)} warnings")
    return 1 if rep.errors else 0


# ---------------------------------------------------------------- coverage

def source_index(pages: list[dict]) -> dict[str, list[tuple[int, int, str]]]:
    idx: dict[str, list[tuple[int, int, str]]] = defaultdict(list)
    for p in pages:
        for src in p["sources"]:
            parsed = parse_source(src)
            if parsed:
                idx[parsed[0]].append((parsed[1], parsed[2], p["slug"]))
    return idx


def cmd_coverage(a: argparse.Namespace) -> int:
    toc = load_toc()
    pages = pages_of(load_manifest())
    # Playbooks and checklists cite whole chapters to tie pages together. They own no content, so
    # they do not count here unless --all is given.
    owners = pages if a.all else [p for p in pages if p["type"] not in SYNTHESIS_TYPES]
    idx = source_index(owners)
    aliases = {norm_api(term) for p in pages for term in [*p["aliases"], p["title"], p["slug"]]}
    weights = ("major", "minor") if a.minor else ("major",)

    missing_concepts: list[str] = []
    missing_apis: list[str] = []
    unaliased: dict[str, list[str]] = defaultdict(list)
    totals = Counter()
    for ch in toc:
        dp = DIGESTS / f"{ch}.json"
        if not dp.exists():
            continue
        d = json.loads(dp.read_text())
        for kind, items, sink in (("concept", d["concepts"], missing_concepts), ("api", d["apis"], missing_apis)):
            for it in items:
                if it["weight"] not in weights:
                    continue
                lo, hi = it["pages"][0], it["pages"][-1]
                totals[kind] += 1
                if not any(s <= hi and e >= lo for s, e, _ in idx.get(ch, [])):
                    span = f"p.{lo}" if lo == hi else f"pp.{lo}-{hi}"
                    sink.append(f"{ch} {span}: {it['name']} ({it['weight']})")
                if kind == "api" and norm_api(it["name"]) not in aliases:
                    unaliased[it["name"]].append(ch)

    # book pages no planned page cites
    cited: set[int] = set()
    for ranges in idx.values():
        for s, e, _ in ranges:
            cited.update(range(s, e + 1))
    last = max(hi for _, hi in (c["pages"] for c in toc.values()))
    first = toc["intro-contents"]["pages"][1] if "intro-contents" in toc else 1
    gaps: list[str] = []
    run: list[int] = []
    for n in range(first, last + 2):
        if n <= last and n not in cited:
            run.append(n)
        elif run:
            gaps.append(f"p.{run[0]}" if len(run) == 1 else f"pp.{run[0]}-{run[-1]}")
            run = []

    print(f"concepts not covered by any page's sources: {len(missing_concepts)} of {totals['concept']}")
    for line in missing_concepts:
        print(f"  {line}")
    print(f"APIs not covered by any page's sources: {len(missing_apis)} of {totals['api']}")
    for line in missing_apis:
        print(f"  {line}")
    print(f"APIs that are no page's alias, title or slug: {len(unaliased)}")
    for name, chs in sorted(unaliased.items(), key=lambda kv: (kv[1][0], kv[0])):
        print(f"  {name}  ({', '.join(sorted(set(chs)))})")
    uncited = sum(1 for n in range(first, last + 1) if n not in cited)
    print(f"book pages cited by no page: {uncited} of {last - first + 1}")
    if gaps:
        print("  " + ", ".join(gaps))
    return 0


# ---------------------------------------------------------------- inventory

def span(pages: list[int]) -> str:
    return str(pages[0]) if pages[0] == pages[-1] else f"{pages[0]}-{pages[-1]}"


def cmd_inventory(a: argparse.Namespace) -> int:
    """What the manifest was designed from: per chapter the card summary, sections, concepts, API names,
    code patterns, references and synonyms. About 75k tokens for the whole book; rules are left out."""
    toc = yaml.safe_load(TOC.read_text())
    for book in toc["books"]:
        if a.books and book["key"] not in a.books:
            continue
        print(f"\n######## {book['key']} · {book['title']} · pp.{span(book['pages'])}")
        for ch in book["chapters"]:
            dp = DIGESTS / f"{ch['id']}.json"
            if not dp.exists():
                continue
            d = json.loads(dp.read_text())
            card = (ROOT / "sources" / f"{ch['id']}.md").read_text()
            m = re.search(r"## Summary\n\n(.*?)\n\n## ", card, re.DOTALL)
            vs = d["version_sensitive"]
            high = sum(1 for v in vs if v["risk"] == "high")
            print(f"\n## {ch['id']} · {ch['title']} · pp.{span(ch['pages'])} · {d['shape']} · "
                  f"{','.join(d['frameworks']) or '-'} · rules {len(d['rules'])} · version-sensitive {len(vs)} ({high} high)")
            if m:
                print("SUM " + m.group(1).strip())
            secs = [("› " if s["level"] > 1 else "") + f"{s['title']} {s['page']}" for s in ch.get("sections", [])
                    if s["title"] not in ("Three Key Takeaways", "How it Works")]
            if secs:
                print("SEC " + " | ".join(secs))
            for c in d["concepts"]:
                print(f"{'C+' if c['weight'] == 'major' else 'c '} {c['name']} [{span(c['pages'])}]: {c['gist']}")
            for mark, weight in (("A+", "major"), ("a ", "minor")):
                names = [f"{x['name']} [{span(x['pages'])}]" for x in d["apis"] if x["weight"] == weight]
                if names:
                    print(f"{mark} " + "; ".join(names))
            for cp in d["code_patterns"]:
                print(f"P  {cp['framework']} [{span(cp['pages'])}]: {cp['shows']}")
            for r in d["references"]:
                print(f"→  {r['to']} [{span(r['pages'])}]: {r['why']}")
            if d["synonyms"]:
                print("S  " + " | ".join(f"{s['term']} = {', '.join(s['also'])}" for s in d["synonyms"]))
    return 0


# ---------------------------------------------------------------- risk

def cmd_risk(a: argparse.Namespace) -> int:
    """Version-sensitive claims (from the digests) that fall inside each page's cited pages."""
    toc = load_toc()
    pages = [p for p in pages_of(load_manifest()) if p["type"] not in SYNTHESIS_TYPES]
    claims: dict[str, list[dict]] = {}
    for ch in toc:
        dp = DIGESTS / f"{ch}.json"
        if dp.exists():
            claims[ch] = json.loads(dp.read_text())["version_sensitive"]
    rows = []
    unplaced = Counter()
    placed: set[tuple[str, int]] = set()
    for p in pages:
        n = Counter()
        for src in p["sources"]:
            parsed = parse_source(src)
            if not parsed:
                continue
            ch, s, e = parsed
            for i, c in enumerate(claims.get(ch, [])):
                if c["pages"][0] <= e and c["pages"][-1] >= s and (p["slug"], ch, i) not in placed:
                    placed.add((p["slug"], ch, i))
                    placed.add((ch, i))
                    n[c["risk"]] += 1
        rows.append((n["high"], n["medium"], n["low"], p["slug"], p["type"]))
    for ch, items in claims.items():
        for i, c in enumerate(items):
            if (ch, i) not in placed:
                unplaced[c["risk"]] += 1
    rows.sort(key=lambda r: (-r[0], -r[1], -r[2], r[3]))
    shown = [r for r in rows if r[0] or (a.all and (r[1] or r[2]))]
    print(f"{'page':<44} {'type':<6} high medium low")
    for h, m, l, slug, typ in shown:
        print(f"{slug:<44} {typ:<6} {h:>4} {m:>6} {l:>3}")
    with_any = sum(1 for r in rows if r[0] or r[1] or r[2])
    print(f"\n{sum(1 for r in rows if r[0])} pages hold a high-risk claim, {with_any} of {len(rows)} hold any claim"
          f" (playbooks and checklists not counted).")
    total = sum(len(v) for v in claims.values())
    print(f"claims inside no page's cited pages: {sum(unplaced.values())} of {total}"
          f" (high {unplaced['high']}, medium {unplaced['medium']}, low {unplaced['low']})")
    return 0


# ---------------------------------------------------------------- stats and show

def cmd_stats(_: argparse.Namespace) -> int:
    toc = load_toc()
    m = load_manifest()
    pages = pages_of(m)
    print(f"{len(pages)} pages in {len(m['clusters'])} clusters")
    by_type = Counter(p["type"] for p in pages)
    print("by type:    " + ", ".join(f"{t} {by_type[t]}" for t in TYPES))
    by_domain = Counter(d for p in pages for d in p["domains"])
    print("by domain:  " + ", ".join(f"{d} {by_domain[d]}" for d in DOMAINS))
    fw = Counter(",".join(p["frameworks"]) or "none" for p in pages)
    print("frameworks: " + ", ".join(f"{k} {v}" for k, v in fw.most_common()))
    print(f"ipad only:  {sum(1 for p in pages if p['platforms'] == ['ipad'])}")
    print(f"aliases:    {sum(len(p['aliases']) for p in pages)}")
    print(f"links:      {sum(len(p['links']) for p in pages)}")
    per_book: Counter = Counter()
    per_chapter: Counter = Counter()
    for p in pages:
        chs = {parse_source(s)[0] for s in p["sources"] if parse_source(s)}
        for ch in chs:
            per_chapter[ch] += 1
        for b in {toc[ch]["book"] for ch in chs if ch in toc}:
            per_book[b] += 1
    print("pages citing each book: " + ", ".join(f"{b} {n}" for b, n in per_book.items()))
    print()
    print(f"{'cluster':<28} {'pages':>5}  types")
    for cl in m["clusters"]:
        t = Counter(p["type"] for p in cl["pages"])
        print(f"{cl['id']:<28} {len(cl['pages']):>5}  " + ", ".join(f"{k} {t[k]}" for k in TYPES if t[k]))
    thin = [f"{ch} ({per_chapter[ch]})" for ch in toc if ch not in SKIP_CHAPTERS and per_chapter[ch] <= 1]
    print()
    print("chapters cited by at most one page: " + (", ".join(thin) or "none"))
    return 0


def cmd_show(a: argparse.Namespace) -> int:
    m = load_manifest()
    pages = pages_of(m)
    chosen = [p for p in pages if p["slug"] == a.name] or [p for p in pages if p["cluster"] == a.name]
    if not chosen:
        sys.exit(f"`{a.name}` is neither a page nor a cluster")
    chapters: dict[str, list[str]] = defaultdict(list)
    for p in chosen:
        print(f"{p['slug']}  [{p['type']}]  cluster {p['cluster']}")
        print(f"  title:   {p['title']}")
        print(f"  summary: {p['summary']}")
        if p["aliases"]:
            print(f"  aliases: {', '.join(p['aliases'])}")
        print(f"  domains: {', '.join(p['domains'])} · frameworks: {', '.join(p['frameworks']) or 'none'}"
              f" · platforms: {', '.join(p['platforms'])}")
        print(f"  sources: {', '.join(p['sources'])}")
        if p["links"]:
            print(f"  links:   {', '.join(p['links'])}")
        if p.get("notes"):
            print(f"  notes:   {p['notes']}")
        print()
        for s in p["sources"]:
            parsed = parse_source(s)
            if parsed:
                chapters[parsed[0]].append(s.split(" ", 1)[1])
    print("files to read:")
    for ch, spans in chapters.items():
        print(f"  sources/{ch}.md · raw/chapters/{ch}.md  ({', '.join(sorted(set(spans), key=spans.index))})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check").set_defaults(fn=cmd_check)
    p = sub.add_parser("coverage")
    p.add_argument("--minor", action="store_true", help="include minor concepts and APIs")
    p.add_argument("--all", action="store_true", help="count playbooks and checklists as covering pages too")
    p.set_defaults(fn=cmd_coverage)
    p = sub.add_parser("risk")
    p.add_argument("--all", action="store_true", help="also list pages with only medium or low claims")
    p.set_defaults(fn=cmd_risk)
    sub.add_parser("stats").set_defaults(fn=cmd_stats)
    p = sub.add_parser("show")
    p.add_argument("name", help="a page slug or a cluster id")
    p.set_defaults(fn=cmd_show)
    p = sub.add_parser("inventory")
    p.add_argument("books", nargs="*", help="book keys (intro, a11y, design, ux, tech, journal); default: all")
    p.set_defaults(fn=cmd_inventory)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
