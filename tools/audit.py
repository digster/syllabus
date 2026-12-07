#!/usr/bin/env python3
"""Audit topic pages against the page contract in CLAUDE.md.

    python3 tools/audit.py                 # every topic page under docs/
    python3 tools/audit.py world-models    # one or more slugs

Prints one summary line per page, then a FAIL line for each contract violation
and a WARN line for each thing worth a look. Exits 1 if any page has a FAIL.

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
  * module and resource counts agreeing across meta tags, hero, footer and the
    catalog card; the hero's hours and the "Full course" route equal to the sum of
    module efforts; every other route in #paths that states hours ("Working
    knowledge (≈40 h): M01–M07, M09, …") opening with its module list, and its
    hours equal to the sum of the modules listed; hero and footer dates equal to
    syllabus:updated;
  * no <style> block, no inline style but the template's rail one, no absolute
    internal links, no external links above #resources, no leftover placeholders,
    exactly one h1.
WARN — resource codes written in prose, which renumbering does not rewrite.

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


@dataclass
class AuditResult:
    slug: str
    fails: list[str] = field(default_factory=list)
    warns: list[str] = field(default_factory=list)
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
    return r


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit topic pages against the page contract.")
    parser.add_argument("slugs", nargs="*", help="topic slugs (default: every topic page)")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="repository root")
    parser.add_argument("-q", "--quiet", action="store_true", help="hide WARN lines")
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
        failed += bool(r.fails)
    log.info("%d of %d pages failed", failed, len(slugs))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
