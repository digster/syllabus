# Review of the project brief (`CLAUDE.md`) — 2026-12-15

Feedback on the brief itself, written the same way as
`2026-12-15-editorial-review.md` and meant to be read after it. `CLAUDE.md` was
not edited. The page review found 106 things wrong with nine pages; this file
asks which of those the brief caused, permitted, or could have prevented.

**Status, later on 2026-12-15: worked through.** All thirty items were applied to
`CLAUDE.md`, with companion changes to the template, `ARCHITECTURE.md`,
`LEARNINGS.md` and `tools/audit.py`. The outcome is under each item on a line
beginning `→`. Six of them were decisions; each was taken as the default this
file recommended, and each is marked so it can be reversed: CM-02, CM-03, CM-05,
CM-13, CM-16, CM-18. No topic page was edited. What the new rules make of the
nine pages is in the page review, under *After the brief changed*.

## How to use this file

- Items are `CM-01`…`CM-30`. Priorities: **P1** — the brief contradicts its own
  tools or itself, or lacks a rule whose absence produced a P1 finding on the
  pages; **P2** — a rule that is stated but not operational, or missing with
  visible consequences; **P3** — economy and housekeeping.
- Cross-references like `X-03` or `CAI-01` point into the page review.
- *Proposed wording* blocks are drafts in the brief's own voice, for the owner
  to accept, alter or reject. They are not edits and nothing here should be
  applied without that decision; several depend on choices listed under
  *Decisions needed* in the page review.
- Everything quoted from the brief carries its line number as of commit
  `0de851c` (377 lines, 3,537 words). Every count was measured on 2026-12-15.
- When the brief does change, apply CM-22 first: a new rule is a list of things
  the existing pages now do wrong.

## Verdict

The brief works. Nine pages built from it clear the depth bar, and the parts of
it that were written after something went wrong are visibly doing their job:
nothing has been cut for being unreachable since "Inaccessible ≠ unciteable"
went in, no page has been trimmed to a word count since the ceilings came out,
and module bodies on every page follow the shape of the second calibration pair
under *The depth bar*. Those sections should survive any rewrite
untouched (CM-30).

Its weaknesses are of five kinds:

1. **It contradicts its tools in two places** and miscounts in a third (CM-01 to
   CM-03). A session that follows the brief to the letter fails the audit.
2. **It still contains ceilings that every page breaks** — the same defect it
   removed from the module and word counts in August, in three smaller places
   (CM-04, CM-05).
3. **It describes how to build one page and not how to keep a library.** There
   is no rule for what happens between pages, after a page ships, or when the
   brief itself changes (CM-09 to CM-11, CM-22).
4. **Several rules are intentions, not tests.** "The handful", "effort
   estimate", "note the year", "check each link" — each produced drift that the
   page review measured (CM-12 to CM-21).
5. **Half of its checklist restates the audit**, while the things only a
   person can check are missing from it (CM-25).

## A. Where the brief contradicts the tools, or itself

- **CM-01 · P1 · "Retire the id by leaving the gap" fails the audit.**
  Lines 309–310: "When you remove a resource, renumber nothing: retire the id by
  leaving the gap, or renumber the whole list and fix every citation."
  `tools/audit.py` line 179 fails any page whose "resource ids are not gapless
  and in order". The advice also predates `wire.py`, which renumbers for free.
  The one real hazard in renumbering is the one the brief does not mention:
  resource codes written into prose, which the wiring does not rewrite
  (`LEARNINGS.md`, "Renumbering must rewrite prose references"; the audit warns
  about 112 of them across eight pages).
  *Proposed wording (replacing lines 309–311):*
  > When you add or remove a resource, re-wire the page with `tools/wire.py`; it
  > renumbers everything and regenerates every back-reference. Ids are gapless —
  > the audit fails on a gap. Before you re-wire, look at the audit's warning
  > about resource codes written in prose ("read R-19 first"): the wiring does
  > not rewrite those, so either turn each into a `cite` anchor or fix it by
  > hand afterwards. Never leave a half-renumbered page.

  The paragraph below it (lines 315–322) still describes inserting a module as
  renumbering `r-used` by hand; say that `wire.py` regenerates `r-used` and that
  only `#mN` references in prose, routes, the capstone and other pages need
  hand-fixing.

  → done 2026-12-15: *Updating an existing topic* now says to re-wire with
  `wire.py`, that ids are gapless and that the audit fails on a gap; the
  paragraph on growing a page says `wire.py` regenerates the back-references
  and lists what is still fixed by hand. Two differences from the draft: the
  warning about codes in prose became a rule of its own in the citation
  contract ("Never write a bare resource code in prose"), and one sentence was
  added after testing — a page whose citations use short labels will not
  re-wire until the labels match the titles. That is true of six pages (page
  review, X-17).
- **CM-02 · P1 · "Cite it from `paths`, `next`, or the group's intro line" is impossible.**
  Lines 212–214 offer that as the home for a resource that fits no module.
  `tools/wire.py` lines 118–120 refuse to write a page with "resources cited by
  no module", and the audit requires every `r-used` to be non-empty and to name
  modules. `LEARNINGS.md` recorded this in August ("Citations from outside a
  module have no back-reference") and the brief was never reconciled. The
  practical result is X-06: conference home pages, forums and listing sites
  assigned as module reading so that they have a back-reference — eleven such
  citations on five pages, concentrated in the frontier modules that most need
  real sources. **Decision** (page review, decision 3). Either:
  (a) change the tools so `r-used` may name `#paths`, `#next` or the entry's own
  group intro, and keep the brief's sentence; or
  (b) keep the tools and replace the sentence:
  > Every resource is assigned by at least one module — `wire.py` will not write
  > a page otherwise. A Communities or Tools entry that no module teaches from
  > belongs in the frontier module's work-through with an instruction specific
  > enough to act on ("read one OpenReview thread for a paper you know"), or it
  > does not belong on the page. A venue's home page is never a reading.

  (a) is the better fit for the brief's intent; (b) is cheaper.

  → done 2026-12-15: option (b), the cheaper one: the tools are unchanged and
  the sentence is replaced almost as drafted, ending "A venue's home page is
  never a reading." This was taken as a default so the brief stops
  contradicting `wire.py`; it is reversible — option (a) needs `wire.py`,
  `audit.py` and their tests changed. Consequence for the pages: the eleven
  citations in X-06 are now contract violations.
- **CM-03 · P1 · The update instruction names three dates; there are four, and none means "reviewed".**
  Lines 307–309: "Bump `meta[name="syllabus:updated"]`, the footer date, and the
  card's date". The hero's meta-row carries a fourth copy, and the audit fails
  if hero or footer differ from the meta tag. More seriously (X-02), the rule
  makes "Updated" mean "last touched": all nine pages read 2026-12-07 because of
  an hours correction, and eight were last researched in August. **Decision**
  (page review, decision 2). *Proposed wording if a second date is adopted:*
  > A page carries two dates. `syllabus:updated` changes on any edit and appears
  > in the footer and on the catalog card. `syllabus:reviewed` changes only when
  > the page's claims and resources were re-researched, and is the date shown in
  > the hero — it is the one a reader should trust. A mechanical fix bumps the
  > first and never the second.

  That needs a template line, an audit check and one backfill pass over the nine
  pages using the dates in X-02.

  → done 2026-12-15: two dates adopted, additively. `syllabus:updated` keeps
  every place it had (hero, footer, card) so the audit's existing check holds;
  `syllabus:reviewed` is new and appears in the hero as "Reviewed YYYY-MM-DD".
  The draft moved "Updated" out of the hero, which the audit would have
  failed. Template has the meta line and the hero span. `audit.py` warns while
  the date is missing and fails a page whose reviewed date is not shown or is
  later than its updated date (3 tests). Not done: the backfill on the nine
  pages — page review, X-02.
- **CM-04 · P2 · "A one-line `module-why`" (line 193) describes no module on the site.**
  Measured across all 194 modules: the why-paragraph has a median of 66–82
  words by page and two to three sentences; the shortest on any page is 51 words. The
  template's placeholder asks for more than a line
  (`WHY_THIS_MODULE_EXISTS_AND_WHAT_IT_UNLOCKS`), and the pages are right — the
  why-paragraph is where the dependency test from lines 79–87 actually gets
  written down ("…it comes after M09 because the mechanism is GRPO with a
  different reward source"). Make the contract say what the paragraph is for:
  > …a `module-why` of two or three sentences that says which earlier module
  > this one needs and what later module it unlocks, by number…

  With the numbers present in every why-paragraph, CM-15 becomes checkable.

  → done 2026-12-15: the contract reads "a `module-why` of two or three
  sentences", and a bullet under it says the paragraph names the earlier
  modules this one needs and what it unlocks, by number (`M01` needs none).
  Template placeholder changed to match. `audit.py` warns on a why-paragraph
  that names no module; 73 of 185 do not (page review, X-18).
- **CM-05 · P2 · Two ceilings survived the August clean-up.** Line 183 specifies
  `about` as "120–200 words"; seven of nine pages run 213–272 and the two that
  comply are at 177 and 194. Line 189 specifies mastery as "~10 testable
  claims"; all nine pages have 12–20. The brief's own note at lines 169–174
  states the principle that applies: "A ceiling that every honest page violates
  is measuring the wrong thing." **Decision** (page review, decision 7).
  *Proposed:* `about` — "two paragraphs; at least 120 words, and short enough to
  read before deciding whether to stay"; mastery — "at least ten testable
  claims, at most one per module". The template repeats both numbers in comments
  (lines 68 and 169) and must change with them.

  → done 2026-12-15: both ceilings are now floors. `about`: "two paragraphs,
  at least 120 words, short enough to read before deciding whether to stay".
  `mastery`: "at least ten testable claims, at most one per module, each
  written 'You can…'" — the voice question from the page review's decision 7
  was settled here too, in favour of the seven pages. Template comments
  changed. All nine pages meet the numbers; CS-01 and EF-01 fail the voice (35
  claims).
- **CM-06 · P2 · The brief never says where one page may link to another.**
  The contract table mentions sibling links only for `next` (line 190), and
  `LEARNINGS.md` asserts that `next` "is the one place pages link to each
  other". In fact seven pages link siblings from `before-you-start`, two from
  `about`, and the two crypto pages from inside modules and a route. That is
  good practice — a prerequisite should link the page that teaches it — and it
  is unwritten. State it, with the constraint from `ARCHITECTURE.md` (root only,
  never a fragment) and the consequence: a reference such as "Deep Learning M09"
  is prose that a renumbering on the other page silently breaks (CM-11).

  → done 2026-12-15: stated in the new section *More than one page* ("Link it
  at its root, never at a fragment, from anywhere above `#resources`"), and
  the `before-you-start` row now asks for "a resource that fills it or the
  sibling page that teaches it". The sentence in `LEARNINGS.md` that said
  `next` is the one place pages link was corrected.

## B. Rules the brief does not have

Each of these traces to findings in the page review.

- **CM-07 · P1 · Nothing says what one resource is, or what belongs in each group.**
  Lines 225–229 list nine group names and stop. Consequences (X-03): six Talks &
  video groups made mostly of YouTube channels, podcast feeds and personal home
  pages; a conference filed under Courses (AI-03 R-08); leaderboards and a code
  repository filed under Practice (AI-04 R-101 to R-103); a blog under Talks
  (AI-02 R-65); the same course filed twice (AI-01 R-22 and R-81). Three pages
  got it right without being told, which shows the rule is cheap to follow.
  *Proposed wording (new bullet after the group list):*
  > **One entry is one thing a reader can open and finish, or return to for a
  > stated purpose.** A talk is one video or one playlist, not a channel; a
  > paper is one paper; an author's home page is not a resource unless it is the
  > canonical index of a named body of work. What each group holds:
  > *Books* — book-length texts, including free ones. *Courses* — a taught
  > sequence with an order: lectures plus notes or assignments. *Papers &
  > primary sources* — papers, specifications, statutes, original
  > announcements. *Talks & video* — single talks, lecture recordings cited by
  > number, tutorials, single podcast episodes. *Articles, essays & blogs* —
  > single posts and essays. *Reference & documentation* — things you look up
  > in. *Tools, datasets & playgrounds* — things you run or query, including
  > leaderboards. *Practice* — problem sets, exercises with a way to check your
  > answer, challenge series. *Communities & staying current* — feeds, venues,
  > forums, channels and newsletters, cited only as CM-02 allows.

  → done 2026-12-15: added after the group list, close to the draft: the
  one-thing rule, then a line for each of the nine groups. Leaderboards are
  placed in Tools; lecture recordings cited by number in Talks. The draft's
  closing clause about Communities was dropped because the citation contract
  now carries it (CM-02).
- **CM-08 · P1 · The workflow has no step in which the finished prose is checked against its sources.**
  The steps run research → arc → resources → write → catalog → audit → report.
  The audit is explicit that it does not check "whether a note's claims are
  true". The page review found, on pages that passed every check: a
  counterexample that is false (CAI-01); a result stated the opposite way round
  from the paper cited for it (CML-01); a page contradicting itself between two
  modules (BS-03); a module whose callout and worked example disagree by a
  factor of two (IT-02); two practice exercises whose finish line cannot occur
  (CAI-03); and three imprecise statements on AI-05 (GEN-06).
  *Proposed wording (new step between writing and the audit):*
  > **Read it back as a sceptic.** Before the audit, reread every module against
  > its sources. Every number in a concept, practice or checkpoint has been
  > computed or looked up, not recalled — if a practice says "done when X
  > happens", you have reason to believe X happens. Every result attributed to a
  > paper matches that paper's abstract. Every small example ("the two-line
  > counterexample") has been worked. Then grep the page for each named system
  > that appears in more than one module and check the modules agree.

  → done 2026-12-15: workflow step 6, "Read it back as a sceptic", between
  writing and the catalog card, and the first hand-check on the pre-flight
  list.
- **CM-09 · P1 · "What has changed recently" is one clause in step 1, and it does not survive contact with a long build.**
  AI-05 was written on 2026-08-09 with an excellent and current theory half and
  an application half whose newest primary sources are from 2023–24 (GEN-01 to
  GEN-05). A crude measure makes the pattern visible: counting only dated
  bylines, the newest source cited by AI-05's M16 and M18–M21 is from 2023, and
  seven modules on each of AI-04 and AI-05 cite nothing dated after 2023. The
  page built with the most recency work — AI-06, about 70 searches and 45
  abstracts read — has four such modules, all on classical material. The stated
  budget of "15–30 searches" (line 48) matches what the five-page session spent
  per page (about 26) and is roughly a third of what the best page took.
  *Proposed wording (extending step 1):*
  > Budget at least 30 searches for a page, and more for a live field. Do a
  > separate recency pass after the arc is fixed: for every module that is not
  > settled history, find what has been published or shipped in the last
  > eighteen months and decide, on the record, whether it changes the module.
  > In the report, list each module with the year of its newest primary source;
  > a module on a live subject whose newest source is more than two years old
  > needs a sentence saying why.

  The same count is cheap to add to the audit as a warning.

  → done 2026-12-15: step 1 budgets "at least 30 searches for a page, and more
  for a live field"; the recency pass is its own step 3, after the arc is
  fixed; step 9 asks for the year of each module's newest primary source, with
  a sentence for any live module whose newest is over two years old.
  `audit.py` now prints that list as a warning (page review, Appendix C).
- **CM-10 · P1 · The brief has one trigger and one lifecycle stage.**
  Lines 13–23 define what a topic name means. Nothing defines what "refresh
  this page", "review the library" or "work through the review" mean, how often
  a page should be revisited, or how a page marks the sentences it expects to
  go stale. CS-01 invented a convention for the last on its own — "check the
  current table rather than trusting this sentence" — and it is the only reason
  that page's re-check list can be produced by grep.
  *Proposed wording (new section after "Updating an existing topic"):*
  > ## Keeping a page current
  > "Refresh `<slug>`" means: re-run the recency pass for every module,
  > re-check every link (status, final address and title — a redirect to a home
  > page is a dead link), re-verify every sentence that states the present, fix
  > what moved, and set `syllabus:reviewed`. "Review" means read and report —
  > write findings to `reviews/YYYY-MM-DD-<subject>.md` with ids, priorities,
  > evidence and actions, and change nothing else. "Work through the review"
  > means act on its items in the order it gives and record the outcome under
  > each. A sentence that will not stay true says so on the page, with its date:
  > "as of 2026-12, …; check the current table". Pages on live fields are due a
  > refresh twice a year; say so in the report when one is overdue.

  → done 2026-12-15: new section *Keeping a page current* defines "Refresh
  `<slug>`", "Review" and "Work through the review", the dated-sentence
  convention and the cadence (live fields twice a year, slower ones yearly).
  The trigger section points at it. "The items it marks as decisions are mine"
  was added so a later session does not settle them.
- **CM-11 · P1 · The brief has no rules for the space between pages.**
  The no-overlap test (lines 152–153) is per page. When five pages were built
  in one session the author invented an ownership table to stop the same
  subject being taught three times; it worked, and it lives only in
  `memory/2026-08-09.md` and `memory/2026-12-07.md`, outside the window a new
  session reads (X-04). Since then: one page promises material that its sibling
  does not contain (CML-03), two pairs of pages teach the same material, and
  four missing topics are each named two different ways (page review,
  *Candidate new topics*).
  *Proposed wording (new section):*
  > ## More than one page
  > Before writing a page that touches a subject another page teaches, decide
  > which page owns it and record that in the ownership table in
  > `ARCHITECTURE.md`. The owner teaches it; every other page names it in a
  > sentence and links the owner. Sibling links go to the page root, never to a
  > fragment, and may appear anywhere above `#resources`. When you refer to a
  > sibling's module by number, check the number, and when you renumber a
  > page's modules, grep the other pages for references to it. When you add a
  > page, grep every other page's `#next` and prerequisites for plain-text
  > mentions of the topic and turn them into links; when you promise that a
  > sibling covers something, grep the sibling to confirm it does. Name a topic
  > the library lacks the same way on every page that points at it.

  → done 2026-12-15: new section *More than one page*: one owner per subject,
  linking a sibling, promises, adding a page, naming topics the library lacks.
  The ownership table it refers to now exists — `ARCHITECTURE.md`, *Who owns
  what*: eighteen decided rows consolidated from the two memory logs, and nine
  rows observed in the page review that nobody has decided.
- **CM-12 · P2 · The depth bar asks pages to name things and never asks them to source what they name.**
  "Name things" (line 99) is honoured everywhere. The citation contract governs
  how to cite, not when. Result (X-05): trap callouts that turn on a named study
  with no entry in `#resources` — itemised in CML-05, DL-02, LLM-03, CAI-04.
  *Proposed wording (new bullet under the depth bar):*
  > **Source what you assert.** If a concept, trap or checkpoint says a result
  > has been shown, the paper that showed it is a resource and the module
  > assigns it. If the result is contested, assign both sides.

  → done 2026-12-15: "Source what you assert" is the second bullet under the
  depth bar, as drafted.
- **CM-13 · P2 · "The handful that carry the syllabus" (line 242) is not a test, and the cost and level tags have no vocabulary.**
  Core is on 56%, 56% and 48% of entries on three pages and on 10–12% on two
  (X-07). Cost tags come in four spellings and two pages mix all four; 43 cost
  tags disagree with OpenAlex (X-08). **Decision** (page review, decisions 4
  and 5). *Proposed wording:*
  > **Tags.** `tag--core` marks what a reader on the shortest route cannot do
  > without — rarely more than fifteen entries, never a venue, a feed or a
  > tool. Cost is exactly one of `Free` or `Paid`, and describes the linked
  > address: a paper with a legal free copy elsewhere stays `Paid` and its note
  > says where the free copy is. Level is one of Beginner, Intermediate or
  > Advanced, or a range between two of them. Check cost for anything with a
  > DOI against OpenAlex rather than from memory.

  → done 2026-12-15: as drafted for cost (`Free` / `Paid`, describing the
  address linked; OpenAlex for anything with a DOI) and level (Beginner,
  Intermediate, Advanced, or a range). Core differs from the draft: "about one
  entry in ten, never a venue or a feed" instead of "rarely more than fifteen
  entries" — a fixed count would have been one more ceiling on pages that run
  from 80 to 190 entries, and "or a tool" was dropped because a practice can
  depend on one. Both were decisions (page review, 4 and 5) taken as defaults.
  `audit.py` warns on cost wording, on Core above 15% and on Core in
  Communities; it does not check level words. 549 cost tags and seven pages'
  Core share now fail the rule (X-07, X-08).
- **CM-14 · P2 · "Effort estimate" is never defined, and the estimates do not agree with each other.**
  Hours per module by page: CS-01 9.9, EF-01 8.2, MA-01 7.4, then 5.5–6.2 on
  all six AI pages — for modules of the same length (650–1,100 words) with
  practices of the same weight. The earlier pages were not harder; the estimate
  drifted down by 40% between August sessions. Individual figures are not
  credible on their own terms either: AI-03 M16 is "≈7 h" for five readings
  including a graduate course, plus implementing DQN and PPO from scratch, ten
  seeds each, with ablations. Routes and the hero total are sums of these
  numbers, and the audit faithfully checks the arithmetic of a quantity nobody
  defined. *Proposed wording:*
  > **Effort** is the time for a capable reader to do the assigned reading as
  > scoped in the work-through lines and complete the practice to its finish
  > line — not to skim. Estimate the two parts separately and add them. If the
  > practice alone is a weekend, the module is not six hours.

  Then re-estimate the nine pages in one pass so the routes are comparable.

  → done 2026-12-15: "Effort" is defined in the page contract as drafted. Not
  done: re-estimating the nine pages — page review, X-20.
- **CM-15 · P2 · The dependency test is applied to module order and not to routes.**
  Lines 79–87 require each module to name what had to come before it. The
  contract for `paths` (line 185) constrains only the hours. Three pages offer
  routes that skip a module the page itself declares required (X-10: IT-01,
  DL-06, CAI-10). *Proposed addition to the `paths` row:* "a route includes
  every module that its modules name as needed, or says what the reader should
  take from the one it skips". With CM-04 in place this can be audited.

  → done 2026-12-15: "A route includes every module its modules say they need,
  or says what to take from the one it skips", under the page contract. Not
  yet auditable: it needs the why-paragraphs to carry module numbers first
  (CM-04, X-18).
- **CM-16 · P2 · The brief prescribes grouping the rail and provides no way to do it.**
  Lines 157–160: "If the rail has become an undifferentiated wall, the problem
  is grouping and titling". Every page has 20–22 modules in one flat list, and
  the template, stylesheet and audit support exactly one module list. AI-06 was
  designed in five Parts and refers to them eight times without being able to
  show them (WM-01). **Decision** (page review, decision 6). If adopted, the
  contract gains: "above about twelve modules, group the rail under part labels
  and use the same part names in prose".

  → done 2026-12-15: in part. A page organised in parts must show them:
  `#paths` names each part and its modules, prose uses the same names, and
  nothing refers to a part the page does not define. Grouping the rail is
  permitted, not required, "once `style.css` has a spacing rule for the extra
  labels" — the audit already accepts several `rail-label` + `rail-list`
  pairs, but the stylesheet has no rule for them and adding one is a design
  change left to the owner. The draft's "above about twelve modules" threshold
  was not adopted for the same reason.
- **CM-17 · P2 · Page-format rules are living in `LEARNINGS.md`.**
  The brief says to read that file before starting a page, which treats nearly
  700 lines of mixed material as required reading. Most of it is environment
  knowledge (which hosts refuse curl, how to query oEmbed) and belongs there.
  Five entries are rules about what a page may contain and belong in the brief's
  HTML and resource rules, in a line each:
  - a work-through row contains one citation and no other inline element — no
    `<em>`, `<code>` or second link (X-01; the audit enforces only the first
    half);
  - resource titles are unique on a page, disambiguated in the title itself;
  - a resource that is code or data gets a descriptive title, not a bare
    repository name;
  - resource codes are not written into prose — use a `cite` anchor;
  - tag text is ASCII apart from `~`, `→` and `≈`, and is scanned before wiring.

  And two belong in the workflow: resolve arXiv papers by title search, never
  from a remembered id; read the abstract before characterising anything from
  the last two years.

  → done 2026-12-15: all seven lines are in the brief. Work-through row and
  tag text: *HTML rules*. Unique titles: *Resource rules*. Bare codes in
  prose: the citation contract. Title search and reading the abstract:
  workflow step 4. Two were narrowed after measuring them against the pages:
  the tag rule also permits `×` (three legitimate tags use it), and the
  descriptive-title rule applies to "a code or data resource named with one
  hyphenated word" — the broad version would have condemned about sixty
  product names and real paper titles. Ten `LEARNINGS.md` entries are marked
  as promoted; they keep the reasons. `audit.py` warns on inline elements in a
  row, on tag classes and on tag text.
- **CM-18 · P2 · Step 5 says where the catalog card goes and nothing about what it says.**
  The card template in `docs/index.html` asks for "one line on what the syllabus
  covers and who it is for". `ARCHITECTURE.md` says the description doubles as
  search text. The six AI cards resolved that tension with 107–151 words of
  keywords and no statement of audience (X-15). **Decision** (page review,
  decision 8). *Proposed wording:* "the card says, in at most sixty words, what
  the page covers and who it is for; terms a reader would search for and that do
  not fit go in the card's keyword attribute."

  → done 2026-12-15: with two changes. The cap is seventy words, not sixty:
  CS-01's card is 68 words and EF-01's 66, so the page review's "60 words, as
  CS-01, EF-01 and MA-01 manage" was wrong. And there is no keyword attribute,
  because `site.js` would have to search it; the card is instead to be written
  "in the words a reader would type into the filter". A decision (page review,
  8) taken as a default. `audit.py` warns above seventy; six cards are over
  and none of the nine says who the page is for.
- **CM-19 · P2 · The report is the brief's main enforcement mechanism, and it is written in chat.**
  Step 7 lists what to report; the thin-group rule and three checklist items
  depend on the report saying so. Chat does not persist. The durable record is
  the memory file, and step 8 asks only that the session be "written up" there.
  `memory/2026-08-09.md` — five pages, 546 resources — contains no statement
  about group sizes and no list of what was left out on purpose, so nobody could later tell that two of its Talks groups held one
  specific talk each. `memory/2026-12-07.md` has all of it under its own headings, and is the
  model. *Proposed wording (replacing the memory clause in step 8):*
  > …and write the session up in `memory/YYYY-MM-DD.md` with these headings,
  > each present even when empty: *What shipped* (counts and hours), *Left out
  > on purpose*, *Kept but unreachable*, *Could not confirm*, *Groups searched
  > and found sparse*, *Newest source per module*, *Ownership decisions*. The
  > chat report is a summary of that file, not a substitute for it.

  → done 2026-12-15: step 10 lists the seven headings, "each present even when
  empty", and says the chat report summarises the file. Forward-only: the two
  existing memory files were left as written.
- **CM-20 · P2 · "Note the year in the byline" (line 275) is honoured by exception.**
  Eighteen bylines read "current offering" or "taught annually"; twenty-seven
  more have neither a year nor a status; module prose uses "now" and "currently" 14
  to 35 times a page (X-14). *Proposed wording:*
  > **Dates.** Every byline carries a year, or — for something continuously
  > maintained — "ongoing" plus the date you checked it. A course byline names
  > the offering whose recordings and assignments you verified, never "current
  > offering". In prose, a statement about the present carries its date or a
  > dated source: "the default since 2024", not "now the default".

  → done 2026-12-15: the *Dates* bullet under Resource rules, as drafted.
  `audit.py` warns on a byline with neither a year nor "ongoing": 86 on the
  nine pages, more than X-14 counted, because "maintained", "current" and
  "annual" are not dates either.
- **CM-21 · P2 · "Include the unsettled parts" produced the weakest modules on most pages.**
  The frontier modules are the shortest on four pages, the most likely to cite
  venues instead of sources, and where the staleness concentrates (DL-03,
  CAI-02, LLM M22, GEN-02). AI-06 M22 shows the form that works. *Proposed
  wording (new bullet under the depth bar):*
  > **The frontier module is a list of named disagreements.** For each: the
  > strongest position on each side with its primary source and date, what
  > result would count against each, and the experiment that would settle it.
  > No bullet that would read the same in two years.

  → done 2026-12-15: added under the depth bar as drafted.
- **CM-22 · P2 · Nothing says what to do when this file changes.**
  `LEARNINGS.md` has the rule ("A promoted rule has to be applied backwards,
  not just forwards"). It is a rule about `CLAUDE.md` and belongs in it; X-09
  is a fresh instance — twenty-two entries on the three
  oldest pages still lack the bracketed refusal note that was added after them.
  *Proposed wording (new short section at the end):*
  > ## When this file changes
  > A new rule is evidence that the existing pages break it. In the same
  > session, grep every page for the thing the rule forbids and either fix what
  > you find or list it in `reviews/` with a count. If the rule can be checked
  > by a script, add the check to `tools/audit.py` through its tests. If the
  > rule changes a number or a name that the template repeats, change the
  > template too.

  → done 2026-12-15: new section *When this file changes*, as drafted — and
  then applied to this change. Every new rule was measured against the nine
  pages (page review, *After the brief changed*); the rules a script can see
  were added to `tools/audit.py` as warnings, with 23 tests (page review,
  X-16, lists them and the ones not added); the template was changed
  wherever it repeats a number or a name.

## C. What the pages show about the brief's defaults

- **CM-23 · P2 · Every page has 20, 21 or 22 modules.** In catalog order: 22,
  20, 21, 22, 22, 22, 22, 22, 21. The brief recognised this pattern once before
  — "the two crypto pages landed on exactly 50 resources each, which is what a
  binding cap looks like rather than a coincidence" — and the same reasoning
  applies. Nothing in the brief sets the number; the pages are calibrating on
  each other. Information theory, DeFi and classical AI are not the same size,
  and the page review lists subjects that were left off pages which had "room"
  by any measure but this one (X-13). *Proposed wording (added to the size
  section):*
  > Do not take the module count from a sibling page. Derive it from the arc,
  > and in the report say which subjects you merged into one module and which
  > you split, and why. Nine pages in a row landed on 20–22 modules; treat that
  > as an anchor to resist, not a house style.

  → done 2026-12-15: added to *Size*, as drafted.
- **CM-24 · P3 · Notes are the rule most consistently kept, with one exception worth a check.**
  Median note length is 40–52 words on eight pages. On AI-06 it is 25, and 47
  of 190 notes are under 20 words and describe the paper rather than say which
  parts to read (WM-08). The rule at lines 238–241 is fine; a length warning in
  the audit would have caught it.

  → done 2026-12-15: no change to the brief; the rule was fine. No audit check
  either — the brief gives no number for a note's length, and a tool should
  not invent one. WM-08 stands as a page finding.

## D. Economy and housekeeping

- **CM-25 · P3 · Half the pre-flight checklist restates the audit, and the hand-checks that matter are missing.**
  Of the fourteen items at lines 328–347, seven are checked by `audit.py` in
  full (lines 330–334, 337, 338, 347) and line 328 already says so. Meanwhile
  nothing on the list covers the checks only a person can make. *Proposed
  replacement:* keep the audit line, then list only what it cannot see —
  > - [ ] Read back as a sceptic: numbers computed, attributed results checked,
  >       no two modules disagree (CM-08).
  > - [ ] Recency pass done; newest source per module is in the report (CM-09).
  > - [ ] No load-bearing part of the field is missing; anything left out is
  >       named in the memory file with the reason.
  > - [ ] Every resource is one thing, in the right group (CM-07); every group
  >       was searched, and a sparse one is recorded as searched-and-sparse.
  > - [ ] Every URL was fetched this session, the final address and title are
  >       the thing claimed, and every refusal is bracketed in its note.
  > - [ ] Every route includes what its modules need (CM-15).
  > - [ ] Promises about sibling pages checked against those pages (CM-11).
  > - [ ] Rendered at 380, 768 and 1280 px, JavaScript on and off, **after web
  >       fonts have loaded**: no horizontal scroll, no dead anchor.
  > - [ ] The catalog card is in the right group and says who the page is for.

  The "quick greps" block (lines 349–358) predates the audit and can go.

  → done 2026-12-15: the checklist is the audit line plus ten hand-checks, in
  the order of the workflow; the quick-greps block is gone.
- **CM-26 · P3 · Two instructions refer to something that no longer exists.**
  Lines 67 and 344–345 tell the session to remove the `.empty-state` paragraph
  from the catalog. It has been gone since the first topic was added; only the
  stylesheet rule remains.

  → done 2026-12-15: both references removed. The unused `.empty-state` rule
  in `style.css` was left alone.
- **CM-27 · P3 · The repo map omits `memory/` and `reviews/`, and the start-of-session reading list is split across two files.**
  The map (lines 27–43) says to read `ARCHITECTURE.md` and `LEARNINGS.md`. The
  instruction to read the latest memory files exists only in the owner's
  private global file, which a session started from another account or tool
  will not have. Add both folders and one sentence: "before a first edit, read
  the two most recent `memory/` files and any review in `reviews/` with open
  items".

  → done 2026-12-15: the repo map lists `memory/` and `reviews/` and ends with
  the reading list for a first edit.
- **CM-28 · P3 · The historical note at lines 169–174 duplicates `LEARNINGS.md`.**
  Its purpose — stopping a ceiling from being reintroduced — needs one sentence
  and a pointer. The six lines it frees are about what CM-23 needs.

  → done 2026-12-15: cut to one sentence with a pointer to `LEARNINGS.md`.
- **CM-29 · P3 · Three anti-patterns to add, each observed more than once.**
  "A channel, a feed or a home page listed as a resource"; "a conference's home
  page assigned as reading"; "'now', 'currently' or 'recently' with no date
  attached".

  → done 2026-12-15: all three added; the list has fourteen entries.

## E. What must not be lost in a rewrite

- **CM-30 · Keep these as they are.** They are the reason the pages are good,
  and each is specific enough that a tidier paraphrase would weaken it:
  - the framing at lines 5–11 ("The page is the teacher… because nobody else
    will");
  - both calibration pairs under *The depth bar* (lines 114–131) — every page's
    module bodies follow the second example's shape;
  - *Size: floors, not ceilings* and its four tests (lines 133–160);
  - the citation contract (lines 198–214), apart from the sentence in CM-02;
  - "A thin group is a research result, not a curation decision",
    "Inaccessible ≠ unciteable", and "`tag--unverified` is about identity, not
    reachability" (lines 230–265) — the three rules written from failures, and
    the three most reliably followed;
  - "Never invent" (lines 271–274);
  - the anti-patterns list, and in particular its last two entries.

  → done 2026-12-15: honoured. The rewrite was assembled by script from the
  old file's line ranges, and each range named here was asserted
  byte-identical to the original — except the one sentence CM-02 replaces.

## Size of the change

The brief is 3,537 words. The proposed wording above runs to about 1,450
words; it replaces or removes about 400 (CM-01, CM-02, CM-25, CM-26, CM-28).
Adopted in full, the brief grows by roughly 30% and gains two subjects it does
not cover at all: maintenance and multi-page work. If that is too long for a
file every session loads, the mechanics in *HTML rules* and *Naming* (lines
278–303, about 230 words) are the part a session needs least often and could
move to `ARCHITECTURE.md` behind a one-line pointer, and the group definitions
in CM-07 could live in the template's comments, where the author meets them at
the moment of filing.

→ measured 2026-12-15, after applying: the estimate was low. The brief went from
377 lines and 3,537 words to 534 lines and 5,279 words — up 49%, not 30%. The
1,450-word figure counted only the blocks drafted above; items with no drafted
wording (CM-06, CM-16, CM-17, CM-18, CM-27) added text too, and the two new
sections and the group definitions came out longer than their drafts. The two
economies offered in this paragraph were not taken and are still available:
moving *HTML rules* and *Naming* to `ARCHITECTURE.md` would recover about 300
words, and moving the group definitions into the template about 130.

## Order of applying

1. **CM-01, CM-26, CM-27** — corrections with no decision in them.
2. **The decisions** — CM-02, CM-03, CM-05, CM-13, CM-16, CM-18 — together with
   the ones in the page review they correspond to (decisions 2 to 8 there).
3. **The missing rules** — CM-07 to CM-12, CM-14, CM-15, CM-17, CM-19 to CM-23.
4. **The checklist** — CM-25, last, because its contents depend on the rest.
5. **Apply backwards** (CM-22): the page review is already most of that list.

→ done 2026-12-15, in this order. Step 5 is the page review's new section,
*After the brief changed*, and the warnings `tools/audit.py` now prints.

## How brief gaps map to page findings

| Brief item | Page-review findings it would have prevented or caught |
|---|---|
| CM-02 | X-06 |
| CM-03 | X-02 |
| CM-07 | X-03; DL-01, LLM-01, LLM-02, CAI-08, CML-06, BS-10, DEFI-05 |
| CM-08 | CAI-01, CAI-03, CML-01, GEN-06, BS-03, IT-02 |
| CM-09, CM-10 | GEN-01 to GEN-05, GEN-07; BS-01 to BS-08; DEFI-01 to DEFI-04; CAI-02; CML-02, CML-04; LLM-05, LLM-10; WM-04 |
| CM-11 | X-04; CML-03; DL-08; IT-06 |
| CM-12 | X-05; DL-02, LLM-03, CML-05, CAI-04 |
| CM-13 | X-07, X-08; CAI-09, DL-07, LLM-11 |
| CM-15 | X-10; IT-01, DL-06, CAI-10 |
| CM-16 | X-11; WM-01 |
| CM-17 | X-01 |
| CM-18 | X-15 |
| CM-19 | X-03 (unreported thin groups); DEFI-05; IT-07 |
| CM-20 | X-14; LLM-10 |
| CM-21 | DL-03, CAI-02, GEN-02 |
| CM-22 | X-09; BS-09, IT-05, DEFI-09 |
| CM-23 | X-13 |
