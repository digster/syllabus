"""Minimal, contract-conformant topic pages for testing tools/wire.py and tools/audit.py.

The pages are tiny but carry every structure the tools inspect: meta counts, the
hero meta row, the rail, a "Full course" route, modules with all six parts,
resources with all five parts, and the footer. They also meet every advisory
rule the audit warns about (a reviewed date, why-paragraphs that name a module,
exact cost tags, dated bylines), so a valid page audits with no FAIL and no WARN.
Tests build one, break it in a single place, and check that exactly that breakage
is caught.
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
REPO_ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import audit  # noqa: E402  (path set up above)
import wire   # noqa: E402

SLUG = "test-topic"
DATE = "2026-12-07"


def module(n: int, cited: list[str], effort: int) -> str:
    items = "\n".join(
        f'            <li><a class="cite" href="#r-00" data-code="R-00">{t}</a> — read it.</li>'
        for t in cited)
    # The audit warns when a why-paragraph after M01 names no other module.
    why = f"Why module {n} exists." if n == 1 else f"Why module {n} exists, after M{n - 1:02d}."
    return f'''        <article class="module" id="m{n}">
          <div class="module-head">
            <span class="module-code">M{n:02d}</span>
            <h3 class="module-title">Module {n}</h3>
            <span class="module-effort">≈{effort} h</span>
          </div>
          <p class="module-why">{why}</p>
          <h4>Concepts</h4>
          <ul class="concepts">
            <li>A concept with a verb attached</li>
          </ul>
          <h4>Work through</h4>
          <ul class="assigned">
{items}
          </ul>
          <div class="callout callout--practice"><h4>Practice</h4><p>Build it.</p></div>
          <div class="callout callout--trap"><h4>Where people go wrong</h4><p>The trap.</p></div>
          <div class="callout callout--check"><h4>Checkpoint</h4><p>You can do it.</p></div>
        </article>
'''


def resource(i: int, title: str) -> str:
    return f'''            <li class="resource" id="r-00">
              <span class="r-code">R-00</span>
              <span class="r-title"><a href="https://example.org/{i}">{title}</a></span>
              <span class="r-byline">— An Author, 2025</span>
              <p class="r-note">What it is good for.</p>
              <div class="r-tags">
                <span class="tag tag--free">Free</span>
                <span class="tag">Beginner</span>
              </div>
              <span class="r-used">USED</span>
            </li>
'''


def draft(citations: dict[int, list[str]], titles: list[str], *, efforts: dict[int, int] | None = None,
          paths_cites: tuple[str, ...] = (), prose: str = "", routes: tuple[str, ...] = ()) -> str:
    """A page with placeholder ids. ``citations`` maps module number to the titles its
    work-through cites, one per item; ``titles`` lists the resources in page order;
    ``routes`` are extra #paths items, given as the HTML inside each <li>."""
    nums = sorted(citations)
    efforts = efforts or {n: 2 for n in nums}
    rail = "\n".join(
        f'        <li class="rail-item"><a href="#m{n}"><span class="rail-code">M{n:02d}</span>'
        f'<span class="rail-title">Module {n}</span></a></li>' for n in nums)
    route_items = "\n".join(f"          <li>{r}</li>" for r in routes)
    extra_paths = "\n".join(
        f'          <li><a class="cite" href="#r-00" data-code="R-00">{t}</a> — extra.</li>'
        for t in paths_cites)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Test Topic — Syllabus Library</title>
<meta name="syllabus:modules" content="{{{{N_MODULES}}}}">
<meta name="syllabus:resources" content="{{{{N_RESOURCES}}}}">
<meta name="syllabus:updated" content="{DATE}">
<meta name="syllabus:reviewed" content="{DATE}">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<div class="wrap">
  <div class="topic-hero">
    <h1>Test Topic</h1>
    <div class="meta-row">
      <span class="meta">{{{{N_MODULES}}}} modules</span>
      <span class="meta">{{{{N_RESOURCES}}}} resources</span>
      <span class="meta">≈{{{{N_HOURS}}}} hours</span>
      <span class="meta">Reviewed {DATE}</span>
      <span class="meta">Updated {DATE}</span>
    </div>
  </div>
  <div class="layout">
    <nav class="rail" aria-label="Modules">
      <ul class="rail-list">
{rail}
      </ul>
      <p class="rail-label" style="margin-top:1.25rem">Also</p>
      <ul class="rail-list">
        <li class="rail-item"><a href="#resources"><span class="rail-code">§</span><span class="rail-title">Resources</span></a></li>
      </ul>
    </nav>
    <main class="content" id="main">
      <section class="section" id="paths">
        <ul>
          <li><strong>Full course (≈{{{{N_HOURS}}}} h):</strong> every module in order.</li>
{route_items}
{extra_paths}
        </ul>
        <p>{prose}</p>
      </section>
      <section class="section" id="syllabus">
{"".join(module(n, citations[n], efforts[n]) for n in nums)}      </section>
      <section class="section" id="resources">
        <div class="resource-group">
          <h3>Books</h3>
          <ol class="resource-list">
{"".join(resource(i, t) for i, t in enumerate(titles, 1))}          </ol>
        </div>
      </section>
    </main>
  </div>
  <footer class="site-footer">
    <span>Updated {DATE} · {{{{N_MODULES}}}} modules · {{{{N_RESOURCES}}}} resources</span>
  </footer>
</div>
</body>
</html>
'''


def catalog(slug: str, modules: int, resources: int, date: str = DATE,
            desc: str = "What the page covers and who it is for.") -> str:
    return f'''<!DOCTYPE html>
<html lang="en"><body>
<li class="card"><a href="{slug}/"><span class="card-code">TS-01</span>
<span><span class="card-title">Test Topic</span><span class="card-desc">{desc}</span></span>
<span class="card-meta">{modules} modules · {resources} resources · {date}</span></a></li>
</body></html>
'''


def standard_draft() -> str:
    """Three modules, four resources; R-B is cited twice in M01 and once in M03."""
    return draft({1: ["Book A", "Book B", "Book B"], 2: ["Book C"], 3: ["Book D", "Book B"]},
                 ["Book A", "Book B", "Book C", "Book D"], efforts={1: 2, 2: 3, 3: 4})


class Site:
    """A temporary repository root holding docs/<slug>/index.html and the catalog."""

    def __init__(self, page_html: str, card: str | None = None):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "docs" / SLUG).mkdir(parents=True)
        self.page = self.root / "docs" / SLUG / "index.html"
        self.page.write_text(page_html, encoding="utf-8")
        if card is None:
            nm = page_html.count('<article class="module"')
            nr = page_html.count('<li class="resource"')
            card = catalog(SLUG, nm, nr)
        (self.root / "docs" / "index.html").write_text(card, encoding="utf-8")

    def audit(self) -> "audit.AuditResult":
        return audit.audit_page(self.root, SLUG)

    def close(self) -> None:
        self._tmp.cleanup()


def wired_standard() -> str:
    html, _ = wire.wire(standard_draft())
    return html
