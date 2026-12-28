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

    def assertWarns(self, html, fragment, card=None):
        """The page still passes (no FAIL) and carries a WARN containing ``fragment``."""
        result = self.audit(html, card)
        self.assertEqual(result.fails, [])
        self.assertTrue(any(fragment in w for w in result.warns),
                        f"expected a WARN containing {fragment!r}, got {result.warns}")

    def broken(self, old, new, count=1):
        html = wired_standard()
        self.assertTrue(old in html, f"test fixture changed: {old!r} not found")
        return html.replace(old, new, count)


class ValidPage(AuditTestCase):
    def test_valid_page_passes_cleanly(self):
        result = self.audit(wired_standard())
        self.assertEqual(result.fails, [])
        self.assertEqual(result.warns, [])
        self.assertEqual(result.stats, {"modules": 3, "resources": 4, "citations": 5, "hours": 9})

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
            "</a> — read it for book a.</li>",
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


def with_section(html, section_id, inner):
    """Insert a section the minimal fixture does not carry, ahead of the syllabus."""
    marker = '      <section class="section" id="syllabus">'
    assert marker in html
    return html.replace(marker, f'      <section class="section" id="{section_id}">{inner}</section>\n{marker}', 1)


class SiblingPointers(AuditTestCase):
    """Numbers that name a module of another page."""

    def audit_with_sibling(self, prose):
        """Audit a page whose #paths carries ``prose``, beside a two-module sibling page."""
        html, _ = wire.wire(draft({1: ["Book A"], 2: ["Book B"]}, ["Book A", "Book B"], prose=prose))
        site = Site(html)
        self.addCleanup(site.close)
        other = site.root / "docs" / "other-topic"
        other.mkdir()
        (other / "index.html").write_text(wire.wire(draft({1: ["Book A"], 2: ["Book A"]}, ["Book A"]))[0],
                                          encoding="utf-8")
        return site.audit()

    LINK = '<a href="../other-topic/">Other Topic</a>'

    def test_target_titles_are_printed_for_every_way_of_pointing(self):
        for prose in (f"The market is M02 of {self.LINK}.",
                      f"Read {self.LINK} M02 first.",
                      f"See {self.LINK}; the proof (M02 of the sibling page) is there."):
            with self.subTest(prose=prose):
                result = self.audit_with_sibling(prose)
                self.assertEqual(result.fails, [])
                self.assertEqual(result.looks, ["points at other-topic M02 — Module 2"])

    def test_ranges_and_lists_are_expanded_once(self):
        result = self.audit_with_sibling(f"Read {self.LINK} M01–M02 and M02 first.")
        self.assertEqual(result.looks, ["points at other-topic M01 — Module 1",
                                        "points at other-topic M02 — Module 2"])

    def test_missing_module_fails(self):
        result = self.audit_with_sibling(f"The market is M07 of {self.LINK}.")
        self.assertEqual(result.fails, ["points at other-topic M07, which does not exist"])

    def test_own_module_numbers_near_a_sibling_link_are_ignored(self):
        result = self.audit_with_sibling(f"{self.LINK} — where M02 hands over.")
        self.assertEqual((result.fails, result.looks), ([], []))


class Advisories(AuditTestCase):
    """Rules from CLAUDE.md that the published pages do not all meet yet: WARN, not FAIL."""

    def test_citation_text_that_is_not_the_title(self):
        html = self.broken('data-code="R-03">Book C</a>', 'data-code="R-03">Book C, chapter 2</a>')
        self.assertWarns(html, "citations whose text is not their resource's title")

    def test_why_paragraph_naming_no_module(self):
        self.assertWarns(self.broken("Why module 2 exists, after M01.", "Why module 2 exists."),
                         "1 module-why paragraphs name no other module: m2")

    def test_inline_element_in_a_work_through_row(self):
        html = self.broken("</a> — read it for book a.</li>", "</a> — read <em>it</em>.</li>")
        self.assertWarns(html, "1 work-through rows carry an inline element besides the citation: m1 (R-01)")

    def test_cost_tag_wording(self):
        html = self.broken('<span class="tag tag--free">Free</span>', '<span class="tag tag--free">Free online</span>')
        self.assertWarns(html, "1 cost tags are not exactly 'Free' or 'Paid': ['Free online']")

    def test_resource_without_a_cost_tag(self):
        html = self.broken('<span class="tag tag--free">Free</span>', '<span class="tag">~300 pp</span>')
        self.assertWarns(html, "1 resources carry no cost tag: r-01")

    def test_malformed_tag_class(self):
        html = self.broken('<span class="tag tag--free">', '<span class="tagtag--free">')
        self.assertWarns(html, "1 tag spans with an unknown class: ['tagtag--free']")

    def test_garbled_tag_text(self):
        html = self.broken('<span class="tag">Beginner</span>', '<span class="tag">Beginner â†’ Advanced</span>')
        self.assertWarns(html, "1 tags with characters outside ASCII")

    def test_permitted_symbols_in_tag_text(self):
        level = '<span class="tag">Beginner</span>'
        # the middle dot is not on the brief's list of permitted symbols
        dotted = self.broken(level, '<span class="tag">Beginner → Advanced · ≈2× ~40 pp</span>')
        self.assertWarns(dotted, "1 tags with characters outside ASCII")
        clean = self.broken(level, '<span class="tag">Beginner → Advanced ≈2× ~40 pp</span>')
        self.assertEqual(self.audit(clean).warns, [])

    def test_core_share(self):
        html = self.broken('<span class="tag">Beginner</span>',
                           '<span class="tag tag--core">Core</span><span class="tag">Beginner</span>')
        self.assertWarns(html, "Core is on 1 of 4 resources (25%)")

    def test_core_on_a_communities_entry(self):
        html = self.broken("<h3>Books</h3>", "<h3>Communities &amp; staying current</h3>")
        html = html.replace('<span class="tag">Beginner</span>',
                            '<span class="tag tag--core">Core</span><span class="tag">Beginner</span>', 1)
        self.assertWarns(html, "Core on a Communities entry: r-01")

    def test_byline_with_neither_year_nor_ongoing(self):
        self.assertWarns(self.broken("— An Author, 2025", "— An Author, maintained"),
                         "1 bylines with neither a year nor 'ongoing': r-01")

    def test_ongoing_byline_is_accepted(self):
        html = self.broken("— An Author, 2025", "— An Author, ongoing")
        self.assertEqual(self.audit(html).warns, [])

    def test_plain_http_resource_link(self):
        self.assertWarns(self.broken('href="https://example.org/1"', 'href="http://example.org/1"'),
                         "1 resource links use plain http: r-01")

    def test_talk_that_is_a_channel(self):
        html = self.broken("<h3>Books</h3>", "<h3>Talks &amp; video</h3>")
        html = html.replace('href="https://example.org/1"', 'href="https://www.youtube.com/@somechannel"', 1)
        self.assertWarns(html, "Talks & video entries whose address is a channel, handle or feed: r-01")

    def test_single_video_is_not_a_channel(self):
        html = self.broken("<h3>Books</h3>", "<h3>Talks &amp; video</h3>")
        html = html.replace('href="https://example.org/1"', 'href="https://www.youtube.com/watch?v=abcdefghijk"', 1)
        self.assertEqual(self.audit(html).warns, [])

    def test_modules_whose_sources_are_old(self):
        html = self.broken("— An Author, 2025", "— An Author, 2019", count=4)
        self.assertWarns(html, "3 modules whose newest dated source is before 2024: m1 (2019), m2 (2019), m3 (2019)")

    def test_evergreen_bylines_do_not_make_a_module_look_fresh(self):
        # Each of these carries a recent year that belongs to the checker, not the content.
        for byline in ("ongoing, checked 2026-12-07", "Autumn 2025 offering",
                       "2019, checked 2026-12-07", "annual, 2026"):
            with self.subTest(byline=byline):
                html = self.broken("— An Author, 2025", "— An Author, 2019", count=4)
                html = html.replace("— An Author, 2019", f"— An Author, {byline}", 1)   # Book A, cited by m1
                self.assertWarns(html, "3 modules whose newest dated source is before 2024: m1 (2019)")

    def test_a_module_with_only_evergreen_sources_is_not_called_old(self):
        html = self.broken("— An Author, 2025", "— An Author, ongoing", count=4)
        self.assertEqual(self.audit(html).warns, [])

    def test_resource_assigned_twice_by_one_module(self):
        html, _ = wire.wire(draft({1: ["Book A", "Book A"]}, ["Book A"]))
        self.assertWarns(html, "1 modules assign the same resource twice: m1 (R-01)")

    def test_two_rows_with_one_text(self):
        html = self.broken("read it for book b.", "read it for book a.")
        self.assertWarns(html, "1 sets of work-through rows share one text: m1 (R-01, R-02)")

    def test_reviewed_date_missing(self):
        html = self.broken('<meta name="syllabus:reviewed" content="2026-12-07">\n', "")
        html = html.replace('      <span class="meta">Reviewed 2026-12-07</span>\n', "")
        self.assertWarns(html, "no syllabus:reviewed date")

    def test_reviewed_date_not_shown_in_the_hero(self):
        self.assertFails(self.broken("Reviewed 2026-12-07", "Reviewed 2026-08-09"),
                         "hero does not show 'Reviewed 2026-12-07'")

    def test_reviewed_date_later_than_updated(self):
        html = wired_standard().replace('name="syllabus:reviewed" content="2026-12-07"',
                                        'name="syllabus:reviewed" content="2026-12-08"')
        html = html.replace("Reviewed 2026-12-07", "Reviewed 2026-12-08")
        self.assertFails(html, "syllabus:reviewed 2026-12-08 is later than syllabus:updated 2026-12-07")

    def test_short_about(self):
        html = with_section(wired_standard(), "about", "<p>Too short.</p><p>Still short.</p>")
        self.assertWarns(html, "#about is 4 words; the contract asks for at least 120")

    def test_about_at_the_floor_is_accepted(self):
        html = with_section(wired_standard(), "about", f"<p>{'word ' * 60}</p><p>{'word ' * 60}</p>")
        self.assertEqual(self.audit(html).warns, [])

    def test_mastery_list_too_short(self):
        items = "".join(f"<li>You can do thing {i}.</li>" for i in range(2))
        html = with_section(wired_standard(), "mastery", f'<ul class="checklist">{items}</ul>')
        self.assertWarns(html, "#mastery has 2 claims; the contract asks for at least 10")

    def test_mastery_claims_in_the_first_person(self):
        items = "".join(f"<li>You can do thing {i}.</li>" for i in range(9)) + "<li>I can do the last thing.</li>"
        html = with_section(wired_standard(), "mastery", f'<ul class="checklist">{items}</ul>')
        self.assertWarns(html, "1 mastery claims are not written 'You can…'")

    def test_mastery_claim_with_a_leading_clause_is_accepted(self):
        items = "".join(f"<li>You can do thing {i}.</li>" for i in range(9)) + "<li>Given a channel, you can bound it.</li>"
        html = with_section(wired_standard(), "mastery", f'<ul class="checklist">{items}</ul>')
        # ten claims for three modules is "more than one per module", which is its own warning
        self.assertEqual([w for w in self.audit(html).warns if "You can" in w], [])

    def test_more_mastery_claims_than_modules(self):
        items = "".join(f"<li>You can do thing {i}.</li>" for i in range(10))
        html = with_section(wired_standard(), "mastery", f'<ul class="checklist">{items}</ul>')
        self.assertWarns(html, "#mastery has 10 claims for 3 modules")

    def test_long_catalog_card(self):
        html = wired_standard()
        self.assertWarns(html, "catalog card description is 71 words; the brief caps it at 70",
                         card=catalog(SLUG, 3, 4, desc="word " * 71))
        self.assertEqual(self.audit(html, catalog(SLUG, 3, 4, desc="word " * 70)).warns, [])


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
