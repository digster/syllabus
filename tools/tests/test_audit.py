"""Unit tests for tools/audit.py: each test breaks a valid page in exactly one place."""
import unittest

from pagekit import SLUG, Site, audit, catalog, draft, wire, wired_standard


class AuditTestCase(unittest.TestCase):
    def audit(self, html, card=None):
        site = Site(html, card)
        self.addCleanup(site.close)
        return site.audit()

    def assertFails(self, html, fragment, card=None):
        result = self.audit(html, card)
        self.assertTrue(any(fragment in f for f in result.fails),
                        f"expected a FAIL containing {fragment!r}, got {result.fails}")

    def broken(self, old, new, count=1):
        html = wired_standard()
        self.assertTrue(old in html, f"test fixture changed: {old!r} not found")
        return html.replace(old, new, count)


class ValidPage(AuditTestCase):
    def test_valid_page_passes_cleanly(self):
        result = self.audit(wired_standard())
        self.assertEqual(result.fails, [])
        self.assertEqual(result.warns, [])
        self.assertEqual(result.stats, {"modules": 3, "resources": 4, "citations": 6, "hours": 9})

    def test_topic_slugs_finds_page_folders(self):
        site = Site(wired_standard())
        self.addCleanup(site.close)
        self.assertEqual(audit.topic_slugs(site.root), [SLUG])


class ModuleContract(AuditTestCase):
    def test_missing_part(self):
        self.assertFails(self.broken('<div class="callout callout--trap">', '<div class="callout">'),
                         "m1: missing trap")

    def test_parts_out_of_order(self):
        html = wired_standard()
        trap = '<div class="callout callout--trap"><h4>Where people go wrong</h4><p>The trap.</p></div>'
        check = '<div class="callout callout--check"><h4>Checkpoint</h4><p>You can do it.</p></div>'
        html = html.replace(f"{trap}\n          {check}", f"{check}\n          {trap}", 1)
        self.assertFails(html, "out of order")

    def test_two_citations_in_one_work_through_item(self):
        html = wired_standard().replace(
            "</a> — read it.</li>",
            '</a> and <a class="cite" href="#r-03" data-code="R-03">Book C</a> — read it.</li>', 1)
        self.assertFails(html, "work-through item with 2 citations")

    def test_rail_missing_a_module(self):
        self.assertFails(self.broken('<li class="rail-item"><a href="#m2">', '<li class="other"><a href="#m2">'),
                         "rail does not list every module")

    def test_module_code_mismatch(self):
        self.assertFails(self.broken('<span class="module-code">M02</span>', '<span class="module-code">M09</span>'),
                         "m2: module-code")


class CitationGraph(AuditTestCase):
    def test_gap_in_resource_ids(self):
        html = self.broken('id="r-04">\n              <span class="r-code">R-04',
                           'id="r-05">\n              <span class="r-code">R-05')
        self.assertFails(html, "not gapless")

    def test_data_code_mismatch(self):
        self.assertFails(self.broken('href="#r-03" data-code="R-03"', 'href="#r-03" data-code="R-04"'),
                         "data-code R-04 does not match")

    def test_back_reference_missing_a_module(self):
        self.assertFails(self.broken('Used in <a href="#m1">M01</a> <a href="#m3">M03</a>',
                                     'Used in <a href="#m1">M01</a>'),
                         "r-02 r-used [1] != citing modules [1, 3]")

    def test_dangling_anchor(self):
        self.assertFails(self.broken('href="#r-03" data-code="R-03"', 'href="#r-99" data-code="R-99"'),
                         "dangling anchor #r-99")


class Counts(AuditTestCase):
    def test_meta_resource_count(self):
        self.assertFails(self.broken('content="4">', 'content="5">'), "meta syllabus:resources")

    def test_footer_counts(self):
        self.assertFails(self.broken("· 3 modules · 4 resources</span>", "· 3 modules · 5 resources</span>"),
                         "footer counts")

    def test_catalog_card(self):
        self.assertFails(wired_standard(), "catalog card says", card=catalog(SLUG, 3, 5))

    def test_missing_catalog_card(self):
        self.assertFails(wired_standard(), "no catalog card", card=catalog("other-topic", 3, 4))

    def test_hero_hours_drift(self):
        # The bug that motivated this check: a hand-written total that drifted.
        self.assertFails(self.broken("≈9 hours", "≈12 hours"), "hero says ≈12 hours, modules sum to 9")

    def test_full_course_hours_drift(self):
        self.assertFails(self.broken("Full course (≈9 h)", "Full course (≈10 h)"), "'Full course' route says ≈10 h")

    def test_stale_footer_date(self):
        self.assertFails(self.broken("<span>Updated 2026-12-07 ·", "<span>Updated 2026-08-01 ·"),
                         "dates do not both match")


class RouteModuleLists(unittest.TestCase):
    """The leading module list of a route description, as audit.route_modules reads it."""

    def test_forms_used_on_the_published_pages(self):
        cases = {
            "M01–M07, M09, M20. The mechanism plus one architecture family.": {1, 2, 3, 4, 5, 6, 7, 9, 20},
            "M01–M08, then M13. That is the classical core.": {1, 2, 3, 4, 5, 6, 7, 8, 13},
            "M01–M05, M07, M13, then M16–M18. Skips the channel-coding half.": {1, 2, 3, 4, 5, 7, 13, 16, 17, 18},
            "M01, M03–M10. Learned models for decision-making.": {1, 3, 4, 5, 6, 7, 8, 9, 10},
            "M01-M03 and M05 plus M08.": {1, 2, 3, 5, 8},
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(audit.route_modules(text), expected)

    def test_list_ends_at_the_first_other_word(self):
        # The template's wording: a skipped module must not be counted.
        self.assertEqual(audit.route_modules("M01–M03, skip M05, do the M02 project."), {1, 2, 3})

    def test_the_above_extends_the_previous_route(self):
        self.assertEqual(audit.route_modules("the above plus M10, M11. Skips the theory.", {1, 2}), {1, 2, 10, 11})

    def test_no_leading_list(self):
        self.assertEqual(audit.route_modules("start at M10, then M12."), set())
        self.assertEqual(audit.route_modules("every module in order."), set())


class RouteHours(AuditTestCase):
    """Routes in #paths that state hours must equal the modules they list (efforts 2, 3, 4)."""

    def page(self, *routes):
        html, _ = wire.wire(draft({1: ["Book A", "Book B", "Book B"], 2: ["Book C"], 3: ["Book D", "Book B"]},
                                  ["Book A", "Book B", "Book C", "Book D"], efforts={1: 2, 2: 3, 3: 4},
                                  routes=routes))
        return html

    def test_correct_route_passes(self):
        result = self.audit(self.page("<strong>Working knowledge (≈5 h):</strong> M01, M02. The core."))
        self.assertEqual(result.fails, [])

    def test_drifted_route_fails(self):
        self.assertFails(self.page("<strong>Working knowledge (≈4 h):</strong> M01, M02. The core."),
                         "route 'Working knowledge' says ≈4 h, its modules sum to 5")

    def test_the_above_plus_accumulates(self):
        ok = self.page("<strong>Short (≈2 h):</strong> M01. Start here.",
                       "<strong>Longer (≈6 h):</strong> the above plus M03. Then this.")
        self.assertEqual(self.audit(ok).fails, [])
        self.assertFails(self.page("<strong>Short (≈2 h):</strong> M01. Start here.",
                                   "<strong>Longer (≈4 h):</strong> the above plus M03. Then this."),
                         "route 'Longer' says ≈4 h, its modules sum to 6")

    def test_route_without_a_module_list_fails(self):
        self.assertFails(self.page("<strong>Quick tour (≈3 h):</strong> the interesting bits."),
                         "does not open with its module list")

    def test_route_listing_a_missing_module_fails(self):
        self.assertFails(self.page("<strong>Odd (≈5 h):</strong> M01, M09."), "modules that do not exist: [9]")

    def test_routes_without_hours_are_not_checked(self):
        result = self.audit(self.page("<strong>Already working in this area:</strong> start at M02."))
        self.assertEqual(result.fails, [])


class MarkupRules(AuditTestCase):
    def test_style_block(self):
        self.assertFails(self.broken("</head>", "<style>p{}</style></head>"), "<style> block")

    def test_extra_inline_style(self):
        self.assertFails(self.broken('<p class="module-why">', '<p class="module-why" style="color:red">'),
                         "inline style")

    def test_absolute_internal_link(self):
        self.assertFails(self.broken('href="../assets/style.css"', 'href="/assets/style.css"'),
                         "absolute internal link")

    def test_external_link_above_resources(self):
        self.assertFails(self.broken("Why module 1 exists.",
                                     'Why <a href="https://example.org">module 1</a> exists.'),
                         "external links above #resources")

    def test_leftover_placeholder(self):
        self.assertFails(self.broken("<h1>Test Topic</h1>", "<h1>Test Topic {{N_HOURS}}</h1>"),
                         "leftover placeholder {{")

    def test_prose_resource_code_only_warns(self):
        result = self.audit(self.broken("<p></p>", "<p>Read R-02 first.</p>"))
        self.assertEqual(result.fails, [])
        self.assertTrue(any("R-02" in w for w in result.warns), result.warns)


class CommandLine(AuditTestCase):
    def test_exit_codes(self):
        good = Site(wired_standard())
        self.addCleanup(good.close)
        with self.assertLogs("audit", level="INFO"):
            self.assertEqual(audit.main(["--root", str(good.root), "-q"]), 0)
        bad = Site(wired_standard().replace("≈9 hours", "≈1 hours"))
        self.addCleanup(bad.close)
        with self.assertLogs("audit", level="INFO"):
            self.assertEqual(audit.main(["--root", str(bad.root), "-q"]), 1)
        with self.assertLogs("audit", level="ERROR"):
            self.assertEqual(audit.main(["--root", str(good.root), "no-such-topic"]), 2)


if __name__ == "__main__":
    unittest.main()
