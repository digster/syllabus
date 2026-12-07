#!/usr/bin/env python3
"""Wire a topic page's citation graph from resource titles.

Write a page with every citation's link text equal to its resource's title and
placeholder numbers (``href="#r-00" data-code="R-00"``, ``id="r-00"``,
``<span class="r-code">R-00</span>``, ``<span class="r-used">USED</span>``),
then run::

    python3 tools/wire.py DRAFT.html docs/<slug>/index.html [--aliases aliases.json]

What it does (see LEARNINGS.md, "Generate the citation graph; do not maintain it
by hand"):

* numbers resources ``r-01``…``r-NN`` in document order and sets each visible
  ``R-NN`` code to match;
* resolves every ``<a class="cite">`` by its link text against the resource
  titles — exactly, or through an optional alias table mapping short labels to
  titles — and rewrites its ``href`` and ``data-code``;
* regenerates every ``r-used`` back-reference from the set of modules (``#mN``)
  that cite the resource;
* fills ``{{N_MODULES}}``, ``{{N_RESOURCES}}`` and ``{{N_HOURS}}`` from the page
  itself (hours are the sum of the module-effort estimates).

It refuses — exits non-zero and writes nothing — if two resources share a
title, a citation resolves to nothing, a citation is malformed, or a resource is
cited by no module. Wiring an already-wired page whose citations all use exact
titles reproduces it byte for byte, which is how the script is validated.

Limitation: resource codes written into prose (``"read R-19 first"``) are not
rewritten. ``tools/audit.py`` warns about them.
"""
from __future__ import annotations

import argparse
import json
import logging
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

log = logging.getLogger("wire")

# One resource block's head: id, visible code, and the title link.
RESOURCE_RE = re.compile(
    r'(<li class="resource" id=")r-\d+(">\s*<span class="r-code">)R-\d+(</span>\s*'
    r'<span class="r-title"><a href="[^"]*">)(.*?)(</a>)', re.S)
CITE_RE = re.compile(r'<a class="cite" href="#r-\d+" data-code="R-\d+">(.*?)</a>', re.S)
MODULE_RE = re.compile(r'<article class="module" id="m(\d+)">.*?</article>', re.S)
USED_RE = re.compile(r'<span class="r-used">.*?</span>', re.S)
EFFORT_RE = re.compile(r'<span class="module-effort">≈(\d+) h</span>')


class WireError(Exception):
    """The page cannot be wired; ``problems`` lists every reason found."""

    def __init__(self, problems: list[str]):
        super().__init__("; ".join(problems))
        self.problems = problems


@dataclass
class WireStats:
    modules: int
    resources: int
    citations: int
    hours: int
    used: dict[str, list[int]] = field(default_factory=dict)


def resource_id(n: int) -> str:
    """Resource ids are zero-padded to two digits and widen naturally past 99."""
    return f"r-{n:02d}"


def wire(html: str, aliases: dict[str, str] | None = None) -> tuple[str, WireStats]:
    """Return the wired page and its statistics, or raise WireError.

    ``aliases`` maps a citation's link text to the exact title it stands for.
    """
    aliases = aliases or {}
    problems: list[str] = []

    # 1. Titles in document order decide the new ids.
    titles = [m.group(4) for m in RESOURCE_RE.finditer(html)]
    if len(titles) != html.count('<li class="resource"'):
        problems.append("a resource block does not match the expected markup")
    duplicates = sorted({t for t in titles if titles.count(t) > 1})
    if duplicates:
        problems.append(f"duplicate resource titles: {duplicates}")
    title_to_id = {t: resource_id(i) for i, t in enumerate(titles, 1)}

    # 2. Resolve each citation and record which module it sits in.
    modules = [(m.start(), m.end(), int(m.group(1))) for m in MODULE_RE.finditer(html)]

    def module_at(pos: int) -> int | None:
        return next((n for start, end, n in modules if start <= pos < end), None)

    def resolve(text: str) -> str | None:
        return title_to_id.get(text) or title_to_id.get(aliases.get(text, ""))

    citing: dict[str, set[int]] = {rid: set() for rid in title_to_id.values()}
    unresolved: list[str] = []
    for m in CITE_RE.finditer(html):
        rid = resolve(m.group(1))
        if rid is None:
            unresolved.append(m.group(1))
            continue
        n = module_at(m.start())
        if n is None:
            log.debug("citation outside any module: %s", m.group(1))
        else:
            citing[rid].add(n)
    if html.count('<a class="cite"') != len(CITE_RE.findall(html)):
        problems.append("a citation does not match the full href/data-code pattern")
    if unresolved:
        problems.append(f"unresolvable citations: {sorted(set(unresolved))}")
    uncited = [t for t, rid in title_to_id.items() if not citing[rid]]
    if uncited:
        problems.append(f"resources cited by no module: {uncited}")
    if problems:
        raise WireError(problems)

    # 3. Rewrite citations, then resource heads, then back-references.
    html = CITE_RE.sub(
        lambda m: (f'<a class="cite" href="#{resolve(m.group(1))}" '
                   f'data-code="{resolve(m.group(1)).upper()}">{m.group(1)}</a>'), html)

    numbering = iter(range(1, len(titles) + 1))

    def renumber(m: re.Match) -> str:
        rid = resource_id(next(numbering))
        return f"{m.group(1)}{rid}{m.group(2)}{rid.upper()}{m.group(3)}{m.group(4)}{m.group(5)}"
    html = RESOURCE_RE.sub(renumber, html)

    order = iter(titles)

    def back_reference(_: re.Match) -> str:
        nums = sorted(citing[title_to_id[next(order)]])
        links = " ".join(f'<a href="#m{n}">M{n:02d}</a>' for n in nums)
        return f'<span class="r-used">Used in {links}</span>'
    html = USED_RE.sub(back_reference, html)

    # 4. Counts that live in the hero, meta tags and footer.
    hours = sum(int(h) for h in EFFORT_RE.findall(html))
    html = (html.replace("{{N_MODULES}}", str(len(modules)))
                .replace("{{N_RESOURCES}}", str(len(titles)))
                .replace("{{N_HOURS}}", str(hours)))

    stats = WireStats(modules=len(modules), resources=len(titles),
                      citations=len(CITE_RE.findall(html)), hours=hours,
                      used={title_to_id[t]: sorted(citing[title_to_id[t]]) for t in titles})
    return html, stats


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("source", type=Path, help="draft page with placeholder ids")
    parser.add_argument("dest", type=Path, help="where to write the wired page")
    parser.add_argument("--aliases", type=Path,
                        help="JSON object mapping citation link text to resource title")
    parser.add_argument("-v", "--verbose", action="store_true", help="log debug detail")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(name)s: %(levelname)s: %(message)s")

    aliases = json.loads(args.aliases.read_text(encoding="utf-8")) if args.aliases else {}
    try:
        html, stats = wire(args.source.read_text(encoding="utf-8"), aliases)
    except WireError as err:
        for problem in err.problems:
            log.error(problem)
        log.error("nothing written")
        return 1
    args.dest.write_text(html, encoding="utf-8")
    log.info("wired %s: %d modules, %d resources, %d citations, ≈%d h",
             args.dest, stats.modules, stats.resources, stats.citations, stats.hours)
    return 0


if __name__ == "__main__":
    sys.exit(main())
