#!/usr/bin/env python3
"""Audit topic pages against the page contract in CLAUDE.md.

    python3 tools/audit.py                 # every topic page under docs/
    python3 tools/audit.py world-models    # one or more slugs

Prints one summary line per page, then a FAIL line for each contract violation,
a WARN line for each thing worth a look, and a LOOK line for each pointer into
another page's modules. Exits 1 if any page has a FAIL.

FAIL — mechanical parts of the contract:
  * module ids m1..mN in order, matching M-codes, an effort estimate, and the six
    required parts (why, concepts, work-through, practice, trap, checkpoint) in
    that order; exactly one citation per work-through item (LEARNINGS.md: the
    .assigned flex-row trap);
  * the rail lists every module, in order;
  * resource ids r-01..r-NN gapless and in order, visible codes matching, and every
    resource carrying title, byline, note, tags and back-references;
  * every citation well-formed, its data-code matching its href, its target present;
  * every r-used naming exactly the modules that cite the resource, and none empty;
  * every in-page anchor resolving;
  * every sibling module cited by number ("M16 of <link>", "<link> M01–M03", "M08 of
    the sibling page") existing on that sibling;
  * module and resource counts agreeing across meta tags, hero, footer and the
    catalog card; the hero's hours and the "Full course" route equal to the sum of
    module efforts; every other route in #paths that states hours ("Working
    knowledge (≈40 h): M01–M07, M09, …") opening with its module list, and its
    hours equal to the sum of the modules listed; hero and footer dates equal to
    syllabus:updated; and, when the page has a syllabus:reviewed date, the hero
    showing it and it being no later than the updated date;
  * no <style> block, no inline style but the template's rail one, no absolute
    internal links, no external links above #resources, no leftover placeholders,
    exactly one h1.
WARN — rules in CLAUDE.md that the published pages did not all meet when the rule
was written. Each is a to-do, not a style opinion; promote one to FAIL once every
page is clean of it:
  * resource codes written in prose, which renumbering does not rewrite;
  * a citation whose text is not its resource's title (wire.py cannot re-wire the
    page without an alias table);
  * a module-why after M01 that names no other module;
  * a work-through row with an inline element besides its citation;
  * a module assigning one resource twice, or two rows of one module saying the same
    thing about different resources;
  * a cost tag that is not exactly "Free" or "Paid", a resource with no cost tag, a
    tag span with an unknown class, tag text outside ASCII, →, ≈ and ×;
  * Core on more than 15% of resources, or on a Communities entry;
  * a byline with neither a year nor "ongoing";
  * a module whose newest dated source is more than two years older than the
    page's review date — a byline saying "ongoing", "offering", "checked" or
    "annual" is evergreen and does not count, because the year in it is ours;
  * no syllabus:reviewed date; #about under 120 words; #mastery under ten claims,
    more claims than modules, or claims not written "You can…"; a catalog card
    description over seventy words.
LOOK — a pointer that resolves but may name the wrong module. The target's title is
printed beside it, because a number that merely exists proves nothing: four broken
pointers survived two reviews that way. Read them whenever a page is renumbered.

A route's module list is the run of module references at the start of its text,
joined by commas, "then", "and" or "plus"; it ends at the first other word, so
"M01–M07, skip M05" lists M01–M07. "the above plus M10" adds to the previous
route's list. Not checked, because it is free text: whether a note's claims are
true. That stays with the reviewer.
"""
from __future__ import annotations

import argparse
import html
import logging
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

log = logging.getLogger("audit")
REPO_ROOT = Path(__file__).resolve().parent.parent

MODULE_PARTS = [  # required parts of a module, in this order
    ("module-head", r'<div class="module-head">'),
    ("why", r'<p class="module-why">'),
    ("concepts", r'<h4>Concepts</h4>\s*<ul class="concepts">'),
    ("work-through", r'<h4>Work through</h4>\s*<ul class="assigned">'),
    ("practice", r'<div class="callout callout--practice">'),
    ("trap", r'<div class="callout callout--trap">'),
    ("check", r'<div class="callout callout--check">'),
]
RESOURCE_PARTS = ("r-title", "r-byline", "r-note", "r-tags", "r-used")
PLACEHOLDERS = ("{{", 'id="r-00"', 'data-code="R-00"', ">R-00<", ">USED<")

# Numbers and vocabularies the advisory (WARN) checks take from CLAUDE.md. Change
# them there first; these only mirror it.
TAG_CLASSES = {"tag", "tag tag--core", "tag tag--free", "tag tag--paid", "tag tag--unverified"}
COST_TAGS = {"tag tag--free": "Free", "tag tag--paid": "Paid"}
TAG_TEXT = re.compile(r"[\x20-\x7e→≈×]+")   # ASCII (which includes ~) plus three symbols
CORE_SHARE = 0.15          # "about one entry in ten"; warn with some headroom
SOURCE_AGE_YEARS = 2       # "a module … whose newest source is over two years old"
ABOUT_MIN_WORDS = 120
MASTERY_MIN_CLAIMS = 10
CARD_MAX_WORDS = 70
LIST_LIMIT = 8             # ids shown in one WARN line before it is truncated
RESOURCE_BLOCK = re.compile(
    r'<li class="resource" id="(r-\d+)">(.*?)</li>\s*(?=<li class="resource"|</ol>)', re.S)
YEAR = re.compile(r"\b(1[5-9]\d\d|20\d\d)\b")
# A byline with one of these words is dated by whoever last checked it, not by its content.
EVERGREEN = re.compile(r"\b(ongoing|offerings?|checked|annual(ly)?)\b", re.I)
# Module numbers next to a sibling page: "M08 and M16", "M01–M03 and M09–M12".
_REFS = r"M\d+(?:\s*(?:[–-]|,|and|,\s*and)\s*M\d+)*"
_LINK = r'<a href="\.\./([a-z0-9-]+)/">[^<]*</a>'
SIBLING_REFS = [   # (pattern, group holding the numbers, group holding the slug or None)
    (re.compile(rf"\b({_REFS})\s+of\s+{_LINK}"), 1, 2),
    (re.compile(rf"{_LINK}\s+({_REFS})"), 2, 1),
    (re.compile(rf"\b({_REFS})\s+of\s+the\s+sibling\s+page"), 1, None),
]
# Addresses that name a whole channel or feed rather than one video, playlist or episode.
CHANNEL_URL = re.compile(r"youtube\.com/(@|c/|channel/|user/)|/feed/?$|/rss/?$|\.rss$|/podcast/?$", re.I)


@dataclass
class AuditResult:
    slug: str
    fails: list[str] = field(default_factory=list)
    warns: list[str] = field(default_factory=list)
    looks: list[str] = field(default_factory=list)
    stats: dict[str, int] = field(default_factory=dict)


def topic_slugs(root: Path) -> list[str]:
    """Every docs/<slug>/index.html, which is what makes a folder a topic."""
    return sorted(p.parent.name for p in (root / "docs").glob("*/index.html"))


def _module_spans(s: str) -> list[tuple[int, int, int]]:
    return [(m.start(), m.end(), int(m.group(1)))
            for m in re.finditer(r'<article class="module" id="m(\d+)">.*?</article>', s, re.S)]


def _check_modules(s: str, r: AuditResult) -> dict[int, int]:
    """Module structure; returns each module's effort estimate in hours."""
    mods = re.findall(r'<article class="module" id="m(\d+)">(.*?)</article>', s, re.S)
    nums = [int(n) for n, _ in mods]
    if nums != list(range(1, len(mods) + 1)):
        r.fails.append(f"module ids not sequential: {nums}")
    efforts: dict[int, int] = {}
    for n, body in mods:
        code = re.search(r'<span class="module-code">M(\d+)</span>', body)
        if not code or int(code.group(1)) != int(n):
            r.fails.append(f"m{n}: module-code does not match the id")
        effort = re.search(r'<span class="module-effort">≈(\d+) h</span>', body)
        if effort:
            efforts[int(n)] = int(effort.group(1))
        else:
            r.fails.append(f"m{n}: no effort estimate")
        last = -1
        for name, pattern in MODULE_PARTS:
            m = re.search(pattern, body)
            if not m:
                r.fails.append(f"m{n}: missing {name}")
            elif m.start() < last:
                r.fails.append(f"m{n}: {name} out of order")
            else:
                last = m.start()
        assigned = re.search(r'<ul class="assigned">(.*?)</ul>', body, re.S)
        for item in re.findall(r"<li>(.*?)</li>", assigned.group(1), re.S) if assigned else []:
            count = item.count('<a class="cite"')
            if count != 1:
                r.fails.append(f"m{n}: work-through item with {count} citations: {item[:60]}")
    rail = re.findall(r'<li class="rail-item"><a href="#m(\d+)"><span class="rail-code">M(\d+)</span>', s)
    if [int(a) for a, _ in rail] != nums or any(int(a) != int(b) for a, b in rail):
        r.fails.append("rail does not list every module in order")
    r.stats["modules"] = len(mods)
    return efforts


MODULE_REF = re.compile(r"M(\d+)(?:\s*[–-]\s*M(\d+))?")
LIST_JOIN = re.compile(r"\s*(?:,\s*(?:(?:then|and|plus)\b\s*)?|(?:then|and|plus)\b\s*)")
THE_ABOVE = re.compile(r"the above(?:\s+plus\b)?\s*", re.I)


def route_modules(text: str, previous: set[int] | None = None) -> set[int]:
    """The modules a route lists at the start of its description.

    Reads module references ("M03", "M06–M10") joined by commas, "then", "and" or
    "plus", and stops at the first other word. A leading "the above (plus)" starts
    from ``previous``, the modules of the route before it.
    """
    text = text.strip()
    modules: set[int] = set()
    pos = 0
    above = THE_ABOVE.match(text)
    if above:
        modules |= previous or set()
        pos = above.end()
    while (ref := MODULE_REF.match(text, pos)):
        first = int(ref.group(1))
        modules |= set(range(first, int(ref.group(2) or first) + 1))
        pos = ref.end()
        join = LIST_JOIN.match(text, pos)
        if not join or join.end() == pos:
            break
        pos = join.end()
    return modules


def _check_routes(s: str, efforts: dict[int, int], r: AuditResult) -> None:
    """Each partial route's stated hours must equal the modules it lists."""
    paths = re.search(r'<section class="section" id="paths">(.*?)</section>', s, re.S)
    if not paths:
        r.fails.append("no #paths section")
        return
    previous: set[int] = set()
    for item in re.findall(r"<li>(.*?)</li>", paths.group(1), re.S):
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", item)))
        route = re.match(r"\s*(.*?)\s*\(≈(\d+) h\):\s*(.*)", text)
        if not route or route.group(1).startswith("Full course"):
            continue
        label, stated = route.group(1), int(route.group(2))
        modules = route_modules(route.group(3), previous)
        if not modules:
            r.fails.append(f"route '{label}' states ≈{stated} h but does not open with its module list")
            continue
        previous = modules
        unknown = sorted(modules - efforts.keys())
        if unknown:
            r.fails.append(f"route '{label}' lists modules that do not exist: {unknown}")
            continue
        total = sum(efforts[m] for m in modules)
        if total != stated:
            r.fails.append(f"route '{label}' says ≈{stated} h, its modules sum to {total}")


def _check_resources(s: str, r: AuditResult) -> None:
    heads = re.findall(r'<li class="resource" id="r-(\d+)">\s*<span class="r-code">R-(\d+)</span>', s)
    if [int(a) for a, _ in heads] != list(range(1, len(heads) + 1)):
        r.fails.append("resource ids are not gapless and in order")
    if any(a != b for a, b in heads):
        r.fails.append("an r-code differs from its id")
    if len(heads) != s.count('<li class="resource"'):
        r.fails.append("a resource block has unexpected markup")
    blocks = re.findall(r'<li class="resource" id="r-\d+">(.*?)</li>\s*(?=<li class="resource"|</ol>)', s, re.S)
    for block in blocks:
        for part in RESOURCE_PARTS:
            if f'class="{part}"' not in block:
                r.fails.append(f"resource missing {part}: {block[:70]}")
    r.stats["resources"] = len(heads)

    ids = {f"r-{a}" for a, _ in heads}
    cites = list(re.finditer(r'<a class="cite" href="#(r-\d+)" data-code="(R-\d+)">', s))
    if len(cites) != s.count('<a class="cite"'):
        r.fails.append("a citation does not match the full href/data-code pattern")
    spans = _module_spans(s)
    citing: dict[str, set[int]] = {}
    for m in cites:
        rid, code = m.group(1), m.group(2)
        if code != rid.upper():
            r.fails.append(f"data-code {code} does not match href #{rid}")
        if rid not in ids:
            r.fails.append(f"citation to missing resource #{rid}")
        for start, end, n in spans:
            if start <= m.start() < end:
                citing.setdefault(rid, set()).add(n)
    for m in re.finditer(r'<li class="resource" id="(r-\d+)">.*?<span class="r-used">(.*?)</span>', s, re.S):
        rid, used = m.group(1), m.group(2)
        listed = {int(x) for x in re.findall(r'href="#m(\d+)"', used)}
        if not listed:
            r.fails.append(f"{rid} has no back-reference")
        elif listed != citing.get(rid, set()):
            r.fails.append(f"{rid} r-used {sorted(listed)} != citing modules {sorted(citing.get(rid, set()))}")
    r.stats["citations"] = len(cites)


def _check_counts(root: Path, slug: str, s: str, r: AuditResult, hours: int) -> None:
    nm, nr = r.stats["modules"], r.stats["resources"]
    for name, expected in (("modules", nm), ("resources", nr)):
        meta = re.search(rf'<meta name="syllabus:{name}" content="(\d+)">', s)
        if not meta or int(meta.group(1)) != expected:
            r.fails.append(f"meta syllabus:{name} is not {expected}")
        if f'<span class="meta">{expected} {name}</span>' not in s:
            r.fails.append(f"hero meta row does not say {expected} {name}")
    if f"· {nm} modules · {nr} resources</span>" not in s:
        r.fails.append("footer counts are wrong")
    updated = re.search(r'<meta name="syllabus:updated" content="([\d-]+)">', s)
    date = updated.group(1) if updated else "?"
    if not updated or s.count(f"Updated {date}") != 2:
        r.fails.append("hero and footer dates do not both match syllabus:updated")
    # The second date: when the claims and resources were last re-researched. A page
    # without one only warns (see _advise_sections); one that has it must be consistent.
    reviewed = re.search(r'<meta name="syllabus:reviewed" content="([\d-]+)">', s)
    if reviewed:
        when = reviewed.group(1)
        if f'<span class="meta">Reviewed {when}</span>' not in s:
            r.fails.append(f"hero does not show 'Reviewed {when}'")
        if when > date:   # ISO dates compare correctly as strings
            r.fails.append(f"syllabus:reviewed {when} is later than syllabus:updated {date}")

    hero = re.search(r'<span class="meta">≈(\d+) hours</span>', s)
    if not hero:
        r.fails.append("hero has no hours estimate")
    elif int(hero.group(1)) != hours:
        r.fails.append(f"hero says ≈{hero.group(1)} hours, modules sum to {hours}")
    full = re.search(r"Full course \(≈(\d+) h\)", s)
    if full and int(full.group(1)) != hours:
        r.fails.append(f"'Full course' route says ≈{full.group(1)} h, modules sum to {hours}")
    r.stats["hours"] = hours

    catalog = (root / "docs" / "index.html").read_text(encoding="utf-8")
    card = re.search(rf'<a href="{re.escape(slug)}/">.*?<span class="card-meta">(.*?)</span>', catalog, re.S)
    expected = f"{nm} modules · {nr} resources · {date}"
    if not card:
        r.fails.append("no catalog card in docs/index.html")
    elif card.group(1) != expected:
        r.fails.append(f"catalog card says '{card.group(1)}', expected '{expected}'")


def _check_markup(s: str, r: AuditResult) -> None:
    targets = set(re.findall(r'\sid="([^"]+)"', s))
    for anchor in sorted(set(re.findall(r'href="#([^"]+)"', s))):
        if anchor not in targets:
            r.fails.append(f"dangling anchor #{anchor}")
    if "<style" in s:
        r.fails.append("<style> block present")
    if s.count("style=") != 1 or 'style="margin-top:1.25rem"' not in s:
        r.fails.append(f"{s.count('style=')} inline style attributes (only the rail's one is allowed)")
    if re.search(r'href="/(?!/)', s):
        r.fails.append("absolute internal link")
    if 'id="resources"' in s:
        external = re.findall(r'<a [^>]*href="https?://[^"]+"', s[:s.index('id="resources"')])
        if external:
            r.fails.append(f"{len(external)} external links above #resources, e.g. {external[0][:70]}")
    for token in PLACEHOLDERS:
        if token in s:
            r.fails.append(f"leftover placeholder {token}")
    if s.count("<h1") != 1:
        r.fails.append("expected exactly one h1")
    prose = re.sub(r'data-code="R-\d+"|<span class="r-code">R-\d+</span>', "", s)
    stray = sorted(set(re.findall(r"\bR-\d+\b", prose)))
    if stray:
        r.warns.append(f"{len(stray)} resource codes in prose — renumbering will not rewrite them: {stray[:5]}")


def _text(fragment: str) -> str:
    """Visible text of an HTML fragment: tags dropped, entities decoded, spaces collapsed."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def _some(items: list[str]) -> str:
    """The first few of a list for a WARN line, saying how many were left out."""
    shown = ", ".join(items[:LIST_LIMIT])
    return shown if len(items) <= LIST_LIMIT else f"{shown}, … (+{len(items) - LIST_LIMIT} more)"


def _advise_modules(s: str, r: AuditResult, bylines: dict[str, str], review_year: int | None) -> None:
    """Why-paragraphs, work-through rows and the age of each module's sources."""
    no_ref: list[str] = []
    inline: list[str] = []
    twice: list[str] = []
    same_text: list[str] = []
    old: list[str] = []
    for n, body in re.findall(r'<article class="module" id="m(\d+)">(.*?)</article>', s, re.S):
        # The why-paragraph is where the dependency test is written down, by number.
        why = re.search(r'<p class="module-why">(.*?)</p>', body, re.S)
        if int(n) > 1 and why and not re.search(r"\bM\d\d+\b", _text(why.group(1))):
            no_ref.append(f"m{n}")
        # .assigned li is a flex row: any element after the citation is an item that
        # cannot wrap, and the page scrolls sideways at 380 px.
        assigned = re.search(r'<ul class="assigned">(.*?)</ul>', body, re.S)
        codes: Counter[str] = Counter()
        texts: dict[str, list[str]] = {}
        for item in re.findall(r"<li>(.*?)</li>", assigned.group(1), re.S) if assigned else []:
            cite = re.search(r'<a class="cite"[^>]*data-code="(R-\d+)"[^>]*>.*?</a>', item, re.S)
            rest = item.replace(cite.group(0), "", 1) if cite else item
            code = cite.group(1) if cite else "?"
            if re.search(r"<[a-zA-Z]", rest):
                inline.append(f"m{n} ({code})")
            codes[code] += 1
            texts.setdefault(_text(rest), []).append(code)
        twice += [f"m{n} ({code})" for code, count in codes.items() if count > 1]
        # Two papers with one sentence between them: the row says nothing about either.
        same_text += [f"m{n} ({', '.join(cs)})" for cs in texts.values() if len(set(cs)) > 1]
        years = [int(y) for rid in set(re.findall(r'href="#(r-\d+)"', body))
                 if not EVERGREEN.search(bylines.get(rid, ""))
                 for y in YEAR.findall(bylines.get(rid, ""))]
        if review_year and years and max(years) < review_year - SOURCE_AGE_YEARS:
            old.append(f"m{n} ({max(years)})")
    if no_ref:
        r.warns.append(f"{len(no_ref)} module-why paragraphs name no other module: {_some(no_ref)}")
    if inline:
        r.warns.append(f"{len(inline)} work-through rows carry an inline element besides the citation: "
                       f"{_some(inline)}")
    if twice:
        r.warns.append(f"{len(twice)} modules assign the same resource twice: {_some(twice)}")
    if same_text:
        r.warns.append(f"{len(same_text)} sets of work-through rows share one text: {_some(same_text)}")
    if old:
        r.warns.append(f"{len(old)} modules whose newest dated source is before "
                       f"{review_year - SOURCE_AGE_YEARS}: {_some(old)}")


def _module_titles(root: Path, slug: str) -> dict[int, str]:
    page = root / "docs" / slug / "index.html"
    if not page.exists():
        return {}
    return {int(n): _text(title) for n, title in re.findall(
        r'<article class="module" id="m(\d+)">.*?<h3 class="module-title">(.*?)</h3>',
        page.read_text(encoding="utf-8"), re.S)}


def _check_siblings(root: Path, slug: str, s: str, r: AuditResult) -> None:
    """Module numbers cited on other pages: a missing one fails, the rest are printed to be read."""
    body = s[s.find("<main"):s.find('id="resources"')]
    links = Counter(re.findall(r'href="\.\./([a-z0-9-]+)/"', body))
    # "the sibling page" with no link beside it means the page this one links most.
    default = links.most_common(1)[0][0] if links else None
    titles: dict[str, dict[int, str]] = {}
    seen: set[tuple[str, int]] = set()
    for pattern, refs, target in SIBLING_REFS:
        for m in pattern.finditer(body):
            sibling = m.group(target) if target else default
            if sibling is None:
                r.fails.append(f"'{_text(m.group(0))}' but the page links no sibling")
                continue
            names = titles.setdefault(sibling, _module_titles(root, sibling))
            for first, last in MODULE_REF.findall(m.group(refs)):
                for n in range(int(first), int(last or first) + 1):
                    if (sibling, n) in seen:
                        continue
                    seen.add((sibling, n))
                    if n in names:
                        r.looks.append(f"points at {sibling} M{n:02d} — {names[n]}")
                    else:
                        r.fails.append(f"points at {sibling} M{n:02d}, which does not exist")
    r.looks.sort()


def _advise_resources(s: str, r: AuditResult) -> dict[str, str]:
    """Citation labels, tags, Core and bylines; returns each resource's byline text."""
    blocks = dict(RESOURCE_BLOCK.findall(s))
    titles = {rid: m.group(1) for rid, block in blocks.items()
              if (m := re.search(r'<span class="r-title"><a href="[^"]*">(.*?)</a>', block, re.S))}
    # wire.py matches a citation to its resource by exact link text.
    labels = [text for rid, text in re.findall(r'<a class="cite" href="#(r-\d+)" data-code="R-\d+">(.*?)</a>', s, re.S)
              if rid in titles and titles[rid] != text]
    if labels:
        r.warns.append(f"{len(labels)} citations whose text is not their resource's title — wire.py cannot "
                       f"re-wire this page without an alias table: {_some(sorted(set(labels)))}")

    wrong_cost: list[str] = []
    no_cost: list[str] = []
    bad_class: list[str] = []
    bad_text: list[str] = []
    core: list[str] = []
    undated: list[str] = []
    bylines: dict[str, str] = {}
    for rid, block in blocks.items():
        tags = re.findall(r'<span class="(tag[^"]*)">(.*?)</span>', block, re.S)
        for cls, text in tags:
            if cls not in TAG_CLASSES:
                bad_class.append(cls)
            if cls in COST_TAGS and text != COST_TAGS[cls]:
                wrong_cost.append(text)
            if not TAG_TEXT.fullmatch(html.unescape(text)):
                bad_text.append(text)
        if not any(cls in COST_TAGS for cls, _ in tags):
            no_cost.append(rid)
        if any(cls == "tag tag--core" for cls, _ in tags):
            core.append(rid)
        byline = re.search(r'<span class="r-byline">(.*?)</span>', block, re.S)
        bylines[rid] = _text(byline.group(1)) if byline else ""
        if byline and not YEAR.search(bylines[rid]) and "ongoing" not in bylines[rid].lower():
            undated.append(rid)
    if wrong_cost:
        r.warns.append(f"{len(wrong_cost)} cost tags are not exactly 'Free' or 'Paid': {sorted(set(wrong_cost))}")
    if no_cost:
        r.warns.append(f"{len(no_cost)} resources carry no cost tag: {_some(no_cost)}")
    if bad_class:
        r.warns.append(f"{len(bad_class)} tag spans with an unknown class: {sorted(set(bad_class))}")
    if bad_text:
        r.warns.append(f"{len(bad_text)} tags with characters outside ASCII, →, ≈ and ×: {sorted(set(bad_text))[:5]}")
    if blocks and len(core) > CORE_SHARE * len(blocks):
        r.warns.append(f"Core is on {len(core)} of {len(blocks)} resources ({round(100 * len(core) / len(blocks))}%) "
                       "— the brief says about one in ten")
    communities = re.search(r"<h3[^>]*>\s*Communities.*?</h3>(.*?)</ol>", s, re.S)
    venue_core = [rid for rid in (re.findall(r'<li class="resource" id="(r-\d+)">', communities.group(1))
                                  if communities else []) if rid in core]
    if venue_core:
        r.warns.append(f"Core on a Communities entry: {_some(venue_core)}")
    if undated:
        r.warns.append(f"{len(undated)} bylines with neither a year nor 'ongoing': {_some(undated)}")
    # Resource links should be https; a plain-http link is usually a stale copy of one that moved.
    plain_http = [rid for rid, block in blocks.items()
                  if re.search(r'<span class="r-title"><a href="http://', block)]
    if plain_http:
        r.warns.append(f"{len(plain_http)} resource links use plain http: {_some(plain_http)}")
    # A talk is one video or one playlist, never a channel, a handle or a feed (the brief's resource rules).
    talks = re.search(r"<h3[^>]*>\s*Talks.*?</h3>(.*?)</ol>", s, re.S)
    channels = [rid for rid, url in (re.findall(r'<li class="resource" id="(r-\d+)">.*?<span class="r-title"><a href="([^"]+)"',
                                                talks.group(1), re.S) if talks else [])
                if CHANNEL_URL.search(url)]
    if channels:
        r.warns.append(f"Talks & video entries whose address is a channel, handle or feed: {_some(channels)}")
    return bylines


def _advise_sections(root: Path, slug: str, s: str, r: AuditResult) -> int | None:
    """The reviewed date, #about, #mastery and the catalog card; returns the review year."""
    reviewed = re.search(r'<meta name="syllabus:reviewed" content="(\d{4})-', s)
    updated = re.search(r'<meta name="syllabus:updated" content="(\d{4})-', s)
    if not reviewed:
        r.warns.append("no syllabus:reviewed date — the page does not say when it was last re-researched")

    about = re.search(r'<section class="section" id="about">(.*?)</section>', s, re.S)
    if about:
        words = sum(len(_text(p).split()) for p in re.findall(r"<p[^>]*>(.*?)</p>", about.group(1), re.S))
        if words < ABOUT_MIN_WORDS:
            r.warns.append(f"#about is {words} words; the contract asks for at least {ABOUT_MIN_WORDS}")

    mastery = re.search(r'<section class="section" id="mastery">(.*?)</section>', s, re.S)
    if mastery:
        claims = [_text(item) for item in re.findall(r"<li[^>]*>(.*?)</li>", mastery.group(1), re.S)]
        if len(claims) < MASTERY_MIN_CLAIMS:
            r.warns.append(f"#mastery has {len(claims)} claims; the contract asks for at least {MASTERY_MIN_CLAIMS}")
        if len(claims) > r.stats.get("modules", len(claims)):
            r.warns.append(f"#mastery has {len(claims)} claims for {r.stats['modules']} modules "
                           "(at most one per module)")
        # "Given a channel, you can…" and "You have built…" are the reader's voice; "I can…" is not.
        other_voice = [c for c in claims if not (c.startswith("You ") or "you can" in c.lower())]
        if other_voice:
            r.warns.append(f"{len(other_voice)} mastery claims are not written 'You can…', "
                           f"e.g. '{other_voice[0][:50]}'")

    catalog = (root / "docs" / "index.html").read_text(encoding="utf-8")
    card = re.search(rf'<a href="{re.escape(slug)}/">(.*?)</a>', catalog, re.S)
    desc = re.search(r'<span class="card-desc">(.*?)</span>', card.group(1), re.S) if card else None
    if desc and (words := len(_text(desc.group(1)).split())) > CARD_MAX_WORDS:
        r.warns.append(f"catalog card description is {words} words; the brief caps it at {CARD_MAX_WORDS}")

    stamp = reviewed or updated
    return int(stamp.group(1)) if stamp else None


def audit_page(root: Path, slug: str) -> AuditResult:
    """Audit docs/<slug>/index.html (and its catalog card) under ``root``."""
    r = AuditResult(slug)
    s = (root / "docs" / slug / "index.html").read_text(encoding="utf-8")
    efforts = _check_modules(s, r)
    hours = sum(efforts.values())
    _check_routes(s, efforts, r)
    _check_resources(s, r)
    _check_counts(root, slug, s, r, hours)
    _check_markup(s, r)
    _check_siblings(root, slug, s, r)
    # Advisory checks last, so the FAIL lines above read the same as they always have.
    review_year = _advise_sections(root, slug, s, r)
    _advise_modules(s, r, _advise_resources(s, r), review_year)
    return r


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit topic pages against the page contract.")
    parser.add_argument("slugs", nargs="*", help="topic slugs (default: every topic page)")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="repository root")
    parser.add_argument("-q", "--quiet", action="store_true", help="hide WARN and LOOK lines")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(name)s: %(levelname)s: %(message)s")

    slugs = args.slugs or topic_slugs(args.root)
    missing = [s for s in slugs if not (args.root / "docs" / s / "index.html").exists()]
    if missing:
        log.error("no such topic page: %s", ", ".join(missing))
        return 2
    failed = 0
    for slug in slugs:
        r = audit_page(args.root, slug)
        print(f"{slug}: {r.stats} — {len(r.fails)} fail, {len(r.warns)} warn")
        for line in r.fails:
            print(f"  FAIL {line}")
        for line in [] if args.quiet else r.warns:
            print(f"  WARN {line}")
        for line in [] if args.quiet else r.looks:
            print(f"  LOOK {line}")
        failed += bool(r.fails)
    log.info("%d of %d pages failed", failed, len(slugs))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
