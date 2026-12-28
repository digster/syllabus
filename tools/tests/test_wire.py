"""Unit tests for tools/wire.py: the citation graph is generated, never hand-maintained."""
import json
import re
import tempfile
import unittest
from pathlib import Path

import pagekit
from pagekit import draft, standard_draft, wire


class WireHappyPath(unittest.TestCase):
    def setUp(self):
        self.html, self.stats = wire.wire(standard_draft())

    def test_resources_numbered_in_document_order(self):
        self.assertEqual(re.findall(r'<li class="resource" id="(r-\d+)"', self.html),
                         ["r-01", "r-02", "r-03", "r-04"])
        self.assertEqual(re.findall(r'<span class="r-code">(R-\d+)</span>', self.html),
                         ["R-01", "R-02", "R-03", "R-04"])

    def test_citations_point_at_their_titles(self):
        cites = re.findall(r'href="#(r-\d+)" data-code="(R-\d+)">([^<]+)<', self.html)
        expected = {"Book A": "r-01", "Book B": "r-02", "Book C": "r-03", "Book D": "r-04"}
        for rid, code, title in cites:
            self.assertEqual(rid, expected[title])
            self.assertEqual(code, rid.upper())

    def test_back_references_are_sorted_and_deduplicated(self):
        used = re.findall(r'<span class="r-used">(.*?)</span>', self.html)
        self.assertEqual(used[1], 'Used in <a href="#m1">M01</a> <a href="#m3">M03</a>')
        self.assertEqual(self.stats.used["r-02"], [1, 3])
        # A module that cites one resource twice is still listed once.
        _, stats = wire.wire(draft({1: ["Book A", "Book A"]}, ["Book A"]))
        self.assertEqual(stats.used["r-01"], [1])

    def test_count_placeholders_and_hours_are_filled(self):
        self.assertNotIn("{{", self.html)
        self.assertIn('<meta name="syllabus:modules" content="3">', self.html)
        self.assertIn('<span class="meta">4 resources</span>', self.html)
        self.assertIn('<span class="meta">≈9 hours</span>', self.html)  # 2 + 3 + 4
        self.assertIn("Full course (≈9 h)", self.html)
        self.assertEqual((self.stats.modules, self.stats.resources, self.stats.citations, self.stats.hours),
                         (3, 4, 5, 9))

    def test_rewiring_a_wired_page_changes_nothing(self):
        again, _ = wire.wire(self.html)
        self.assertEqual(again, self.html)


class WireEdgeCases(unittest.TestCase):
    def test_alias_resolves_a_short_label(self):
        page = draft({1: ["Short"]}, ["A Very Long Title: With a Subtitle"])
        html, _ = wire.wire(page, {"Short": "A Very Long Title: With a Subtitle"})
        self.assertIn('href="#r-01" data-code="R-01">Short</a>', html)

    def test_ids_widen_past_99(self):
        titles = [f"Paper {i}" for i in range(1, 102)]
        html, stats = wire.wire(draft({1: titles}, titles))
        self.assertEqual(stats.resources, 101)
        self.assertIn('id="r-100"', html)
        self.assertIn('href="#r-101" data-code="R-101">Paper 101</a>', html)
        self.assertIn('<span class="r-code">R-09</span>', html)  # still zero-padded below 10

    def test_prose_codes_are_left_alone(self):
        # Documented limitation: codes written into prose are not rewritten (audit warns).
        html, _ = wire.wire(draft({1: ["Book A"]}, ["Book A"], prose="Read R-77 first."))
        self.assertIn("Read R-77 first.", html)


class WireRefusals(unittest.TestCase):
    def assertRefused(self, page, fragment, aliases=None):
        with self.assertRaises(wire.WireError) as ctx:
            wire.wire(page, aliases)
        self.assertTrue(any(fragment in p for p in ctx.exception.problems), ctx.exception.problems)

    def test_duplicate_titles(self):
        self.assertRefused(draft({1: ["Deep Learning"]}, ["Deep Learning", "Deep Learning"]),
                           "duplicate resource titles")

    def test_unresolvable_citation(self):
        self.assertRefused(draft({1: ["Book A", "No Such Book"]}, ["Book A"]), "unresolvable citations")

    def test_resource_cited_only_outside_modules(self):
        # Citing from #paths alone leaves r-used empty, which the contract forbids.
        self.assertRefused(draft({1: ["Book A"]}, ["Book A", "Book B"], paths_cites=("Book B",)),
                           "resources cited by no module")

    def test_uncited_resource(self):
        self.assertRefused(draft({1: ["Book A"]}, ["Book A", "Orphan"]), "resources cited by no module")

    def test_malformed_citation(self):
        page = draft({1: ["Book A"]}, ["Book A"]).replace(' data-code="R-00"', "", 1)
        self.assertRefused(page, "full href/data-code pattern")


class WireCommandLine(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_writes_the_wired_page(self):
        src, dst = self.dir / "draft.html", self.dir / "out.html"
        src.write_text(standard_draft(), encoding="utf-8")
        with self.assertLogs("wire", level="INFO"):
            self.assertEqual(wire.main([str(src), str(dst)]), 0)
        self.assertEqual(dst.read_text(encoding="utf-8"), pagekit.wired_standard())

    def test_writes_nothing_when_refusing(self):
        src, dst = self.dir / "draft.html", self.dir / "out.html"
        src.write_text(draft({1: ["Book A"]}, ["Book A", "Orphan"]), encoding="utf-8")
        with self.assertLogs("wire", level="ERROR"):
            self.assertEqual(wire.main([str(src), str(dst)]), 1)
        self.assertFalse(dst.exists())

    def test_reads_an_alias_file(self):
        src, dst, aliases = self.dir / "d.html", self.dir / "o.html", self.dir / "a.json"
        src.write_text(draft({1: ["Short"]}, ["Long Title"]), encoding="utf-8")
        aliases.write_text(json.dumps({"Short": "Long Title"}), encoding="utf-8")
        with self.assertLogs("wire", level="INFO"):
            self.assertEqual(wire.main([str(src), str(dst), "--aliases", str(aliases)]), 0)


if __name__ == "__main__":
    unittest.main()
