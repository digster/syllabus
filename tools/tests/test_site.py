"""Regression tests against the real site in docs/.

These are what make a green result meaningful (LEARNINGS.md: "Verify the page
against a page that is known good"): the audit must pass every published page,
and wiring must reproduce every page whose citations use exact titles byte for
byte — both as an idempotent re-wire and from fully placeholdered markup.
"""
import re
import unittest

from pagekit import REPO_ROOT, audit, wire

PAGES = audit.topic_slugs(REPO_ROOT)


def placeholdered(html: str) -> str:
    """Reset every structured number to the placeholders a draft would carry."""
    html = re.sub(r'(<li class="resource" id=")r-\d+(">\s*<span class="r-code">)R-\d+', r"\1r-00\2R-00", html)
    html = re.sub(r'<a class="cite" href="#r-\d+" data-code="R-\d+">',
                  '<a class="cite" href="#r-00" data-code="R-00">', html)
    return re.sub(r'<span class="r-used">.*?</span>', '<span class="r-used">USED</span>', html, flags=re.S)


def uses_exact_titles(html: str) -> bool:
    titles = dict(re.findall(r'<li class="resource" id="(r-\d+)">.*?<span class="r-title"><a href="[^"]*">(.*?)</a>',
                             html, re.S))
    return all(titles.get(rid) == text
               for rid, text in re.findall(r'<a class="cite" href="#(r-\d+)" data-code="R-\d+">(.*?)</a>', html))


class PublishedSite(unittest.TestCase):
    def test_site_has_pages(self):
        self.assertGreater(len(PAGES), 0)

    def test_every_page_passes_the_audit(self):
        for slug in PAGES:
            with self.subTest(slug=slug):
                self.assertEqual(audit.audit_page(REPO_ROOT, slug).fails, [])

    def test_wiring_reproduces_exact_title_pages(self):
        checked = 0
        for slug in PAGES:
            html = (REPO_ROOT / "docs" / slug / "index.html").read_text(encoding="utf-8")
            if not uses_exact_titles(html):
                continue  # pages with short citation labels need their alias table
            checked += 1
            with self.subTest(slug=slug):
                self.assertEqual(wire.wire(html)[0], html, "re-wiring changed the page")
                self.assertEqual(wire.wire(placeholdered(html))[0], html, "wiring from placeholders differs")
        self.assertGreater(checked, 0, "no page uses exact citation titles, so nothing validated wire.py")


if __name__ == "__main__":
    unittest.main()
