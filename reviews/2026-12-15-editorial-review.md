# Editorial review of the Syllabus Library — 2026-12-15

A review of all nine published topic pages, written as a work order for a later
session. Nothing in `docs/` was changed. Every finding has an id, a priority, the
evidence, and the action; anything that could not be verified here is marked as a
lead to check, not a fact to copy.

**Revised 2026-12-16.** `CLAUDE.md` was rewritten on 2026-12-15
(`2026-12-15-claude-md-review.md` records what changed and why), and this file
was then re-read against the revised brief. Still nothing in `docs/` has been
changed, and no finding below has been fixed. What the revision did here:

- sixteen cross-cutting items and eleven page items carry a note beginning
  `→ 2026-12-16, after the brief changed:` saying how their basis or action moved;
- eight items are new — X-17 to X-23 under *After the brief changed*, and IT-09 on
  the information-theory page;
- seven of the ten decisions were taken by default in the brief and three are
  still open (*Decisions needed*);
- the order of work is revised, and Appendix C is new.

Everything else is as written on 2026-12-15; the revision only added text.

## How to use this file

**Ids.** `X-nn` items cut across pages. Page items use the prefixes `CAI`
(classical-ai), `CML` (classical-machine-learning), `DL` (deep-learning), `LLM`
(large-language-models), `GEN` (generative-models-beyond-language), `WM`
(world-models), `BS` (blockchain-systems), `DEFI` (defi-and-onchain-economics) and
`IT` (information-theory). Link findings are in their own section and are referred
to by page and resource code.

**Priorities.**
- **P1** — a reader is being told something wrong, shown something broken, or
  shown a state of the field that has moved. Fix first.
- **P2** — a real weakness against the brief in `CLAUDE.md`; fix on the next visit
  to the page.
- **P3** — polish, consistency, or a decision to record.

**What was verified, and what was not.**
- *Verified on 2026-12-15, in this session:* `tools/audit.py` (0 fail on all nine
  pages) and the 54 tool tests; every resource URL's reachability and, for arXiv
  ids, DOIs and YouTube links, its identity; a browser render at 380/768/1280 px
  with JavaScript on and off; every count, grep result and piece of arithmetic
  quoted below; every statement of the form "the page says…".
- *Not verified:* anything introduced with **lead** or **leads**. Those are papers,
  systems and events recalled by the reviewer, whose knowledge of the literature
  stops in mid-2026 and is unreliable for 2025–26 in exactly the way
  `LEARNINGS.md` describes ("Read the abstract before writing the sentence").
  Treat each lead as a search query. `CLAUDE.md` applies in full: never invent a
  title, author, year or URL; resolve arXiv papers by title through the API;
  read the abstract before characterising a recent result; if a thing cannot be
  confirmed to exist, do not add it.
- *Also not verified:* statements about what happened in the world after a
  page's sources were written ("replaced in 2024", "removed in April 2025",
  "the largest on record"). Unless the link section reports a live result, these
  are the reviewer's recollection too. They are reliable enough to justify the
  re-check and not reliable enough to copy onto a page.
- *Judgement:* statements that a module is thin, stale or mis-sequenced are the
  reviewer's reading of the page against the brief. Where a recommendation would
  reverse a decision logged in `LEARNINGS.md` or `memory/`, that is said.

**Working through it.**
1. One page per session is the right grain; the cross-cutting items in the next
   section are best done first because several change what "done" means for a page.
2. Follow *Updating an existing topic* in `CLAUDE.md`: edit in place, renumber
   modules when one is inserted (never park a module out of dependency order),
   re-wire with `tools/wire.py`, run `tools/audit.py <slug>`, re-check at 380 px
   in a browser **with web fonts loaded** (see X-01), bump the dates, log the
   session in `PROMPT.md` and `memory/`.
3. Record the outcome under each item in this file as a new line —
   `→ done 2027-01-08 (commit abc1234)`, `→ declined: <reason>`, or
   `→ checked, page was right: <evidence>` — so the next reader can see what is
   left. Do not delete items.
4. Items marked **Decision** need the repository owner; do not settle them
   unilaterally. They are collected in *Decisions needed* near the end.
5. *Added 2026-12-16.* `CLAUDE.md` now defines "work through the review"
   (*Keeping a page current*): act on the items in the order given, record the
   outcome under each, and leave the decisions to the owner. A line beginning
   `→ 2026-12-16, after the brief changed` is not an outcome — it says the rule
   behind the item moved. Two items were acted on in part while the brief and
   its tools were revised, X-04 and X-16, and their notes say so.
6. *Added 2026-12-16.* `python3 tools/audit.py` now prints a WARN for each rule
   of the revised brief a page does not meet: 85 lines across the nine pages
   today, 0 fail. That list is the mechanical half of this review in a form that
   can be re-run. A page visit is finished when its warnings are gone or the
   session report says why one stands.

## Summary

The library is in good structural health and the writing clears the depth bar on
every page. The problems are of four kinds.

1. **Things that are wrong or broken now.** Four work-through items overflow the
   page at 380 px on three pages once web fonts load (X-01). One module teaches a
   false counterexample (CAI-01) and one states a result the opposite way round
   from the paper it cites (CML-01). Seven resource links are dead or land on the
   wrong page, and six sites have been renamed — L2Beat is now ETHBEAT, LMArena is
   now Arena, a16z crypto is now a16z Frontier, Papers with Code is gone.
2. **Pages that are older than their date says.** All nine pages read "Updated
   2026-12-07" because of an hours-only fix; eight were last researched in August
   2026 and several describe 2022–2024 (X-02). Worst affected: `blockchain-systems`,
   `defi-and-onchain-economics`, the application half of
   `generative-models-beyond-language`, and the frontier modules of `classical-ai`,
   `classical-machine-learning`, `deep-learning` and `large-language-models`.
3. **A resource layer that is uneven across pages.** Three pages have Talks &
   video groups made of specific, cited talks; the other six cite whole YouTube
   channels, podcast feeds and personal home pages (X-03). "Core" is on more than
   half the entries on three pages (X-07). Many trap callouts rest on a named
   finding that has no entry in `#resources` (X-05).
4. **Gaps between pages.** The table of which page owns which subject exists only
   in session logs, one cross-page promise is already broken, and several
   mainstream subjects are owned by no page (X-04, X-13).

→ 2026-12-16, after the brief changed: a fifth kind. **5. Rules the pages
predate.** The revised brief turned several of this review's observations into
contract rules and added rules of its own, and every page breaks some of them:
six pages cannot be re-wired because their citation labels are not titles
(X-17), 549 cost tags are in a retired wording (X-08), seven pages have Core on
more than 15% of entries (X-07), 86 bylines carry no date (X-14), 73
why-paragraphs do not say which module they need (X-18), and eight of nine
frontier modules are not in the form the brief now asks for (X-23). One of these
checks also found a markup bug nobody had seen (IT-09). Almost all of it is
mechanical, and `tools/audit.py` now lists it page by page.

### Scorecard

| Code | Slug | Content last researched | Items (P1) | In one line |
|---|---|---|---|---|
| AI-01 | `classical-ai` | 2026-08-09 | 10 (2) | Excellent; one factual error, a frontier module with its key number missing |
| AI-02 | `classical-machine-learning` | 2026-08-09 | 9 (3) | Strong; calibration claim reversed, tabular frontier stale, three missing topics |
| AI-03 | `deep-learning` | 2026-08-09 | 10 (3) | Best mechanism modules; weak frontier, channel-level videos, uncited findings |
| AI-04 | `large-language-models` | 2026-08-09 | 13 (5) | Strong arc; evaluation and agents under-sourced, one real talk, one real problem set |
| AI-05 | `generative-models-beyond-language` | 2026-08-09 | 11 (5) | Theory half current and excellent; application half frozen at 2022–24 |
| AI-06 | `world-models` | 2026-12-07 | 8 (1) | The model page; refers to "Parts" the reader cannot see |
| CS-01 | `blockchain-systems` | 2026-08-06 | 12 (5) | Durable concepts; most checking owed of any page |
| EF-01 | `defi-and-onchain-economics` | 2026-08-06 | 9 (4) | Honest and well argued; cases stop in 2023, regulation in mid-2025, thinnest resources |
| MA-01 | `information-theory` | 2026-08-07 | 8 (1) | Most finished; two routes skip a required module, three claims to re-check |

→ 2026-12-16: the scorecard counts the original 106 items. With the eight added
on this date there are 114: 23 cross-cutting, and MA-01 has 9 (2 at P1).

## Cross-cutting findings

- **X-01 · P1 · rendering · Work-through items overflow at 380 px on three pages.**
  Measured in Chromium at a 380 px viewport with the site's web fonts loaded:
  `classical-ai` scrolls to 392 px, `classical-machine-learning` to 430 px,
  `defi-and-onchain-economics` to 403 px. The overflowing elements are four
  `ul.assigned > li` rows: AI-01 M06 → R-35; AI-02 M06 → R-70 and M14 → R-70;
  EF-01 M02 → R-58. Cause: `.assigned li { display: flex }` turns every inline
  element in the row into its own flex item, and flex items do not wrap. Each of
  the four rows has an `<em>` or `<code>` in its description, which splits the
  text into three items after the citation. Seven more rows have the same shape
  and happen to fit today: AI-01 M02 R-112, M06 R-83, M07 R-40; AI-02 M15 R-70;
  AI-03 M01 R-11, M03 R-14; MA-01 M05 R-04. This is the third appearance of one
  bug — `LEARNINGS.md` records a second citation in a row (2026-08-07) and a
  hyphenated one-word title (2026-12-07). Earlier sessions did not see this
  instance because Google Fonts was unreachable from the sandbox and their checks
  ran on fallback fonts; the fonts load now, so every earlier "no overflow at
  380 px" result should be treated as unconfirmed.
  *Action, minimum:* remove the inline element from the eleven rows (plain text
  reads fine), re-measure with fonts loaded.
  *Action, root cause — **Decision**:* `LEARNINGS.md` concluded "the fix is not a
  stylesheet change". Three recurrences argue the other way. A hanging-indent
  layout — `.assigned li { display: block; position: relative; padding-left: … }`
  with the `→` marker positioned absolutely — keeps the look and lets the row wrap
  like prose, which also removes the one-citation-per-row restriction. Either way,
  add an audit check that an `.assigned li` has exactly one element child (X-16).

  → 2026-12-16, after the brief changed: the rule is now in the brief (*HTML
  rules*: "A work-through row is one citation followed by plain text") and
  `tools/audit.py` warns on each row by module and resource code — the same
  eleven as above. The minimum action is therefore owed under the contract.
  The root-cause decision is still open: the brief wrote the content rule, and
  a stylesheet change would make that rule unnecessary. `ARCHITECTURE.md` now
  says to measure after `document.fonts.ready`.

  → done 2026-12-16: both halves, as the owner decided. The inline elements
  are gone from all eleven rows (the text is kept), and `.assigned li` is now
  a block with a hanging indent instead of a flex line, so a row wraps like
  prose and no inline element can push the page sideways again. Measured in
  Chromium after document.fonts.ready: classical-machine-learning M06 went
  from 430 px to 380 px at a 380 px viewport. The look changed a little — the
  description now flows after the citation instead of sitting in a column
  beside it. LEARNINGS.md records the reversal of its August conclusion; the
  brief keeps the one-citation, plain-text rule as a reading rule.
- **X-02 · P1 · freshness · "Updated 2026-12-07" does not mean what a reader takes it to mean.**
  The meta tag, hero, footer and catalog card of all nine pages carry 2026-12-07.
  For eight of them that date records the correction of route hours; their
  content was last researched on 2026-08-06 (CS-01, EF-01), 2026-08-07 (MA-01)
  and 2026-08-09 (AI-01 to AI-05). The page-level findings below show how much
  that matters on the fast-moving pages. *Action — **Decision**:* separate the
  two facts. Either add `meta[name="syllabus:reviewed"]` (content last
  re-researched) and show it in the hero, keeping "updated" for any edit, or
  reserve "updated" for content changes and stop bumping it for mechanical fixes.
  Then set a cadence: AI-04, AI-05, AI-06, CS-01 and EF-01 need a re-research
  pass at least twice a year; AI-02, AI-03 and AI-01's frontier modules yearly;
  MA-01 rarely. CS-01 already marks its own perishable sentences ("check the
  current table rather than trusting this sentence") — grep for "check the
  current", "check its status" and "as of 2026" to get the re-check list for free.

  → 2026-12-16, after the brief changed: decided by default in the brief: two
  dates. `syllabus:updated` is unchanged; `syllabus:reviewed` is new, is shown
  in the hero as "Reviewed YYYY-MM-DD", and is in the template. No published
  page carries it, and the audit warns on all nine. *Action now:* add the meta
  line and the hero span to each page with the date its content was last
  researched — CS-01 and EF-01 2026-08-06, MA-01 2026-08-07, AI-01 to AI-05
  2026-08-09, AI-06 2026-12-07 — never the day of the edit. The cadence is in
  the brief (*Keeping a page current*): live fields twice a year, slower ones
  yearly. By the calendar nothing is overdue; the first refreshes fall due in
  February 2027 (CS-01, EF-01, AI-04, AI-05). The P1 staleness items on CS-01,
  EF-01 and AI-05 show that August's research already described an earlier
  year, so "not overdue" does not mean "current". Still open: whether the
  catalog card should show the reviewed date instead of the updated one (the
  audit expects updated).

  → done 2026-12-16: every page now carries `syllabus:reviewed` and a hero
  "Reviewed" date, set to the date its content was last researched (CS-01 and
  EF-01 2026-08-06, MA-01 2026-08-07, AI-01 to AI-05 2026-08-09, AI-06
  2026-12-07); a page re-researched in this session gets 2026-12-16 when its
  visit ends, and its note in the page section says so. The catalog card keeps
  the updated date, which is what the audit expects; the owner can still
  change that.
- **X-03 · P1 · resources · Six Talks & video groups are mostly not talks.**
  The brief says a thin group is a research result that the report must explain;
  the report for the five pages built on 2026-08-09 (`memory/2026-08-09.md`) says
  nothing about group sizes at all.

  | Page | Entries | Specific talks | Channel, feed, archive or home page | Mis-filed | Modules citing no talk or course |
  |---|---|---|---|---|---|
  | AI-01 | 9 | 3 (R-84, R-85, R-86), plus R-82, a 40-talk programme archive | R-83, R-87, R-88, R-89 | R-81 duplicates course R-22 | 7 of 22 |
  | AI-02 | 6 | 2 (one talk, twice: R-60, R-64) | R-61, R-62, R-63 | R-65 is a blog | 11 of 20 |
  | AI-03 | 6 | 1 (R-67) | R-66, R-68, R-70 | R-65, R-69 are courses; R-08 NeurIPS is under Courses | 11 of 21 |
  | AI-04 | 6 | 1 (R-73) | R-74, R-75, R-76, R-77 | R-78 is a course | 11 of 22 |
  | CS-01 | 8 | 3 (R-58, R-63, R-65) | R-59, R-60, R-61, R-64 | R-62 is the video half of course R-12 | 12 of 22 |
  | EF-01 | 7 | 1 (R-42) | R-39, R-40, R-41, R-44, R-45 | R-43 is cited for one named episode | 11 of 22 |
  | AI-05 | 14 | 14 | — | — | 6 of 22 |
  | AI-06 | 18 | 18 | — | — | 5 of 22 |
  | MA-01 | 14 | 12 | R-71, R-82 (collections, cited for named talks) | — | 3 of 21 |

  *Action:* adopt AI-05/AI-06 practice as the rule — a video resource is one
  video or one playlist, confirmed through oEmbed, titled so that it is
  distinguishable, and cited by the module that needs it. Where a module already
  names the talk it means ("his Simons Institute talk *A Personal History of
  Practical SAT Solving*", "the 'Perpetual Swaps 101' episode"), promote that to
  the resource. Channels and feeds belong in Communities & staying current. Then
  search the group properly for each page; leads are in the page sections.

  → 2026-12-16, after the brief changed: now a contract violation, not a
  preference. The brief defines an entry as "one thing a reader can open and
  finish, or return to for a stated purpose", says what each group holds, and
  lists "a channel, a feed or a home page listed as a resource" as an
  anti-pattern. The group definitions settle the filing questions raised on
  the pages: a leaderboard is a Tool, lecture recordings cited by number are
  Talks, a taught sequence is a Course, feeds and venues are Communities. The
  same defect outside the Talks groups is X-19.

  → done in part 2026-12-16: Talks & video groups are fixed on AI-04, AI-03
  and AI-02: channels replaced by single videos confirmed by oEmbed, courses
  refiled, and lectures cited by number inside course entries. AI-01 is done
  in part (CAI-08). AI-05's group was already compliant. The audit now warns
  on a Talks entry whose address is a channel, handle or feed (X-16), and no
  page triggers it.
- **X-04 · P1 · cross-page · The ownership table lives in session logs, and one promise between pages is already broken.**
  The decisions about which page owns MDPs, deep RL, the transformer, diffusion,
  JEPA and so on are recorded only in `memory/2026-08-09.md` and
  `memory/2026-12-07.md`. New sessions are told to read the last two memory
  files, so the first table drops out of view as soon as two more sessions are
  logged — including this one. Evidence that the boundary is already slipping:
  - AI-05 `#before-you-start` says kernel density estimation and the curse of
    dimensionality are "on Classical Machine Learning". Neither phrase appears on
    that page (CML-03).
  - CS-01 M19 and EF-01 M21 both teach the Tornado Cash sanctions and *Van Loon*
    in near-identical sentences; the two crypto pages never had a boundary table.
  - AI-03 M18 and AI-04 M17 both teach sparse autoencoders, activation patching,
    logit lens and induction heads; AI-04 has moved on to attribution graphs and
    AI-03 has not (DL-08).
  - Three pages each own a slice of the "can language models plan / do they have
    world models" question (AI-01 M22, AI-04 M15, AI-06 M16) and are at different
    dates of evidence (CAI-02).
  - Cross-page references by module number — eleven of them, all correct today —
    are checked by nothing; a renumbering on the target page breaks them silently.
  *Action:* move the two tables into `ARCHITECTURE.md` as one maintained "who owns
  what" section, add the crypto pair to it, and add an audit check that a sibling
  link followed by `Mnn` names a module that exists (X-16). Fix the AI-05 pointer
  under CML-03.

  → 2026-12-16, after the brief changed: done in part on 2026-12-15. The
  ownership table is in `ARCHITECTURE.md` (*Who owns what*): eighteen decided
  rows consolidated from the two memory logs, so it no longer drops out of
  view, and the brief's new section *More than one page* makes it the place
  such decisions are recorded. Still owed: an owner for each of the nine rows
  listed there as observed and never decided — protocol layer against economic
  layer on the two crypto pages, MEV, erasure coding and data availability,
  Tornado Cash and *Van Loon*, read-only re-entrancy, mechanistic
  interpretability, language models and planning, kernel density estimation
  and the curse of dimensionality, double descent; the audit check on sibling
  module numbers (X-16); and the AI-05 pointer (CML-03).

  → done 2026-12-16: The ownership table in ARCHITECTURE.md gains 20 rows
  decided while working through this review: the three new AI-02 modules,
  AI-03's dense-prediction and speech modules, MoE, model collapse, diffusion
  for text (kept in step on AI-04 and AI-05), training-data copyright (text on
  AI-04, images on AI-05), prediction markets, Bitcoin after Taproot,
  post-quantum migration, quantum LDPC, ARC, and video physics. The broken KDE
  promise is resolved by teaching it on AI-02. Two rows stay open as decisions
  for the owner: Van Loon (CS-01 M19 against EF-01 M22) and read-only
  re-entrancy (CS-01 M12 against EF-01 M14). Module numbers in the open rows
  are updated for EF-01's renumbering.
- **X-05 · P2 · sourcing · Named findings without a source.** The depth bar asks
  pages to name results, and they do — but on AI-02, AI-03, AI-04 and AI-01's
  M20/M22 a trap callout or checkpoint frequently rests on a named study that is
  not in `#resources` (itemised in CML-05, DL-02, LLM-03, CAI-02, CAI-04).
  *Rule to apply on every visit:* if a callout says "it has been shown", "the
  evidence is", "studies find" or names an author, the study is a resource and
  the module cites it; if there are two sides, cite both.

  → 2026-12-16, after the brief changed: now a rule of the depth bar: "Source
  what you assert … If the result is contested, assign both sides." The action
  is unchanged.

  → done in part 2026-12-16: Named findings are now sourced on AI-05, AI-04
  (LLM-03), AI-02 (CML-05), AI-03 (DL-02) and AI-01's deployed-systems claims
  (CAI-04). AI-06 and MA-01 were not re-read sentence by sentence; their gaps
  are the ones named under WM-05 and IT-07.
- **X-06 · P2 · contract · The back-reference rule manufactures filler citations.**
  `r-used` can only point at modules, so every Communities and Tools entry has to
  be cited from some module's Work-through list. The result is conference home
  pages assigned as reading: AI-03 M21 → NeurIPS, ICML, ICLR; AI-04 M07 → ACL
  Anthology and M22 → ICLR; AI-01 M22 → ICAPS, IJCAI, JAIR; AI-02 M18 → SIGKDD,
  NeurIPS; AI-05 M12 → a support forum. These dilute the modules that most need
  real sources (the frontier modules). *Action — **Decision**:* either let
  `r-used` also name `#paths`, `#next` and a group's own intro line (a change to
  `wire.py`, `audit.py` and the brief — the brief already says a resource may be
  cited from those places), or keep the rule and cite such entries only from the
  frontier module with a specific instruction ("read one OpenReview thread for a
  paper you know" is a good one; "browse a recent proceedings" is not).

  → 2026-12-16, after the brief changed: decided by default: the tools stay as
  they are, and the brief no longer offers `paths`, `next` or a group intro as
  a home for a resource. It says a Communities or Tools entry that no module
  teaches from "goes in the frontier module's work-through with an instruction
  specific enough to act on … or it comes off the page. A venue's home page is
  never a reading." The eleven citations above are therefore contract
  violations: for each, write a specific instruction in the frontier module or
  remove the entry. GEN-11 and LLM-04 are the same finding on their pages.

  → done in part 2026-12-16: Venue home pages assigned as reading are removed
  from the frontier modules of AI-05 (CVPR), AI-04 (ICLR, ACL Anthology),
  AI-02 (ICML, NeurIPS, SIGKDD), AI-03 (NeurIPS, ICML) and AI-01 (ICAPS,
  IJCAI, JAIR). Feeds kept in Communities now carry a specific instruction in
  the frontier module. Still assigned: AI-01's AAAI (M20), AAMAS (M18), KR
  (M09) and SAT Association (M06) entries.
- **X-07 · P2 · tags · "Core" has stopped meaning anything on six pages.** The
  brief: "`tag--core` for the handful that carry the syllabus". Share of entries
  tagged Core: AI-04 60/107 (56%), AI-03 55/99 (56%), AI-05 59/124 (48%), AI-02
  37/91 (41%), EF-01 29/80 (36%), AI-01 42/125 (34%), CS-01 25/115 (22%), MA-01
  13/108 (12%), AI-06 19/190 (10%). Conferences (AI-04 R-107, AI-03 R-98, AI-01
  R-119) and a tokenizer playground (AI-04 R-92) are Core. *Action:* cut each
  page to the entries a reader on the working-knowledge route cannot do without —
  MA-01 and AI-06 show the level — and add an audit warning above an agreed share.

  → 2026-12-16, after the brief changed: decided by default: Core marks "what
  a reader on the shortest route cannot do without — about one entry in ten,
  never a venue or a feed". The audit warns above 15% and on Core in
  Communities. Seven pages are over (target in brackets): AI-03 55 of 99
  (about 10), AI-04 60 of 107 (11), AI-05 59 of 124 (12), AI-02 37 of 91 (9),
  EF-01 29 of 80 (8), AI-01 42 of 125 (12), CS-01 25 of 115 (12). MA-01 (13 of
  108) and AI-06 (19 of 190) comply. Core sits on a Communities entry on four
  pages: AI-01 R-119, AI-03 R-98, AI-04 R-107 and — not listed above — CS-01
  R-112. The test is the brief's: take the page's shortest route and keep Core
  only on what that route cannot do without.

  → done 2026-12-16: Core is now about one in ten on every page, with no Core
  venue or feed: AI-05 18/192, AI-04 18/183, AI-02 14/141, AI-03 13/147, AI-01
  14/136, plus CS-01 and EF-01 from the earlier pass. The audit reports no
  Core warning anywhere.
- **X-08 · P2 · tags · Two vocabularies for cost, and 43 cost tags that disagree with OpenAlex.**
  Pages use "Free online"/"Paid" (CS-01, EF-01, MA-01, AI-06 mostly) or
  "Free"/"Paywalled" (AI-03, AI-04, AI-05), and AI-01 and AI-02 mix all four
  (AI-01: Free 68, Free online 7, Paywalled 39, Paid 11). One-off values: "Free
  tier", "Free to audit", "Free materials", "~regular article". *Action —
  **Decision**:* pick one pair and say so in the brief. Then correct the tags
  below, checked against `api.openalex.org` on 2026-12-15:
  - *Tagged paid, open at the publisher (hybrid OA) — the tag is wrong:* AI-03
    R-63; AI-05 R-50, R-51, R-52.
  - *Tagged paid, free to read at the publisher (bronze):* AI-01 R-33, R-39,
    R-42, R-47, R-50, R-52, R-54, R-56, R-61, R-62, R-63; AI-02 R-33, R-37, R-39,
    R-41, R-42, R-51; MA-01 R-33, R-53.
  - *Tagged paid, a legal repository copy exists (green) — keep the tag for the
    linked DOI and say where the free copy is in the note:* AI-01 R-27, R-30,
    R-38, R-43, R-69, R-70, R-76; AI-02 R-48, R-52, R-55; AI-03 R-13, R-23; MA-01
    R-29, R-38, R-62.
  - *Tagged free, OpenAlex reports closed — check by hand, OpenAlex may be wrong:*
    AI-01 R-28; AI-02 R-29, R-34, R-43; MA-01 R-48.

  → 2026-12-16, after the brief changed: decided by default: cost is exactly
  `Free` or `Paid` and describes the address linked; level is Beginner,
  Intermediate, Advanced or a range. 549 cost tags are in another wording:
  AI-06 190 ("Free online" 183, "Paywalled" 7), CS-01 114, EF-01 73 and MA-01
  70 (all "Free online"), AI-01 46, AI-02 34, AI-03 12, AI-05 7, AI-04 3. All
  but three are a rename that can be scripted ("Free online" → `Free`,
  "Paywalled" → `Paid`); "Free tier" (AI-03), "Free to audit" and "Free
  materials" (AI-02) need a judgement about the address linked. AI-06 writes
  the level as "Introductory" on 31 entries; the word is now Beginner. The
  brief also settles the three OpenAlex lists above: hybrid and bronze entries
  are free at the address linked and become `Free`; green ones stay `Paid` and
  the note says where the free copy is. Fourteen of MA-01's cost tags are
  malformed as well — IT-09.

  → done 2026-12-16: all of it. 549 tags renamed to `Free`/`Paid`; AI-02's
  "Free to audit" and AI-03's "Free tier" are free at the address linked and
  became `Free`; AI-02 R-07's "Free materials" turned out to be understated —
  the authors' page carries MIT Press's official free PDF of the whole book,
  so it is `Free` and the note says so. OpenAlex was re-queried: the 23 bronze
  and hybrid entries are now `Free`; the green ones stay `Paid` and nine notes
  now say where the legal free copy is (arXiv, HAL, Columbia and Utrecht
  repositories, LeCun's own site) — three green copies were not cited because
  the repository upload is not clearly the author's (Turing 1950, Lloyd 1982,
  Cybenko 1989). Of the five tagged free and listed as closed: AI-01 R-28
  stays `Free` (ACM's 1951–2000 backfile has been free since April 2022),
  AI-02 R-29 and R-43 stay `Free` (Project Euclid opens IMS articles after
  three years), each with a bracket saying OpenAlex disagrees; AI-02 R-34 and
  MA-01 R-48 become `Paid` with the free copy named (Caruana's Cornell page;
  the ICLR 2018 version on OpenReview). AI-06's 31 "Introductory" level tags
  are now `Beginner`. The audit's cost and tag warnings are clear on all nine
  pages.
- **X-09 · P2 · contract · The "refused an automated check" bracket was never applied backwards.**
  The rule entered the brief after CS-01, EF-01 and MA-01 were written. The AI
  pages bracket every GitHub and publisher refusal; the three older pages have
  twenty-two unbracketed ones. The list is in the link section. `LEARNINGS.md`
  already says "a promoted rule has to be applied backwards"; this is that.

  → 2026-12-16, after the brief changed: the brief now carries the rule this
  item quotes from `LEARNINGS.md`, as its section *When this file changes*.
  The list is unchanged.

  → done 2026-12-16: brackets added to 21 notes: GitHub (12), Wiley (3),
  rate-limit pages on Cyfrin and solana.com (4), Cloudflare on DefiLlama and
  BIRS (2), and the IACR archive. CS-01 R-15 (zkhack.dev) now answers 200 and
  needs none. AI-04 R-102 is handled with the Arena rename (LLM-10).
- **X-10 · P2 · structure · Routes that skip a module the page says is required.**
  The audit checks a route's hours against its module list; nothing checks the
  list against the dependencies the modules declare. Three cases: MA-01's
  communications route omits M04 and its machine-learning route omits M06
  (IT-01); AI-03's working-knowledge and systems routes omit M08 (DL-06); AI-01's
  working-knowledge route includes M16 without M14 (CAI-10). *Action:* for every
  route on every page, read each included module's why-line and the "Mnn" tokens
  in it, and either add the module or say what the reader should take from it.

  → 2026-12-16, after the brief changed: now a rule of the page contract: "A
  route includes every module its modules say they need, or says what to take
  from the one it skips." The three cases stand. A script cannot check it
  until the why-paragraphs name their modules by number, so do X-18 on a page
  before re-reading its routes.

  → done 2026-12-16: the three cases fixed by adding the skipped modules:
  MA-01's machine-learning route gains M06 (≈79 h) and its communications
  route M04 (≈78 h); AI-03's working-knowledge route gains M08 (≈57 h) and its
  systems route M08 (≈63 h); AI-01's working-knowledge route gains M14 (≈64
  h). The audit re-checked every sum. A full pass of every route against its
  modules' stated needs follows X-18 on each page.
- **X-11 · P2 · structure · Twenty-two modules in one flat rail.** Every page has
  20–22 modules and a single ungrouped rail list. The brief's own test: "if the
  rail has become an undifferentiated wall, the problem is grouping and titling".
  AI-06 was written in five Parts and refers to them eight times without ever
  showing them (WM-01); most other pages have an equally clear internal grouping
  (MA-01: quantities → source coding → channel coding → extensions → uses; CS-01:
  Bitcoin → consensus → execution → scaling → the rest). *Action — **Decision**:*
  allow several `rail-label` + `rail-list` pairs inside the module rail. That
  needs a class in `style.css` (the template's one permitted inline style is on
  the "Also" label), a template change, and a check that `audit.py`'s rail test
  accepts more than one list.

  → 2026-12-16, after the brief changed: partly decided. The brief now
  requires that a page organised in parts shows them — "`#paths` names each
  part and its modules, prose uses the same names, and nothing refers to a
  part the page does not define" — and permits a grouped rail "once
  `style.css` has a spacing rule for the extra labels". WM-01 can therefore be
  fixed today in `#paths` and prose with no stylesheet change, and the audit's
  rail test already accepts several lists. Still the owner's: the spacing rule
  in `style.css`, and whether pages without declared parts should adopt them.

  → done 2026-12-16: as the owner decided: `world-models` names its five parts
  in `#paths` and groups its rail under them (WM-01); the other pages keep a
  flat rail until they declare parts. `style.css` gained `.rail-list +
  .rail-label { margin-top: 1.25rem }`, and `site.js` now collects module
  links from every rail list — it used `querySelector('.rail-list')`, which
  would have left Parts II–V without scroll-spy. Checked in Chromium at 380
  and 1280 px: no horizontal scroll, and the active item follows the module in
  view in all five parts.
- **X-12 · P3 · contract · Three places where the pages and the contract disagree, uniformly.**
  `#about` is specified at 120–200 words; seven pages run 213–272 (only AI-06,
  177, and EF-01, 194, comply). `#mastery` is specified as "~10 testable claims";
  pages have 12–20, usually one per module, which is defensible. CS-01 and EF-01
  write the mastery list as "I can…"; the other seven as "You can…". ***Decision**:*
  change the numbers in the brief or the pages, and pick one voice.

  → 2026-12-16, after the brief changed: decided by default, in favour of the
  pages. `#about` is "two paragraphs, at least 120 words": every page has two
  paragraphs and 177–272 words. `#mastery` is "at least ten testable claims,
  at most one per module, each written 'You can…'": every page has 12–20
  claims and no more claims than modules. What remains is the voice — 16
  claims on CS-01 and 19 on EF-01 begin "I can". Nothing has checked that each
  claim maps to a different module. LLM-12 is withdrawn, and so are the
  `#about` halves of BS-11 and IT-05.

  → done 2026-12-16: the voice: CS-01's 16 and EF-01's 19 mastery claims now
  begin "You can".
- **X-13 · P2 · coverage · Subjects no page owns.** Each is raised under a page;
  collected here because the fix may be a new module, a new page or an explicit
  non-goal: speech and audio recognition (DL-05; zero mentions library-wide);
  dense prediction after 2020 — detection and segmentation transformers (DL-05);
  conformal prediction, nearest-neighbour and kernel density methods, anomaly
  detection (CML-03); multi-agent path finding and probabilistic programming
  (CAI-05); prediction markets and memecoin launch mechanics (DEFI-03);
  general-purpose zkVMs (BS-02); Bitcoin after Taproot (BS-06). Also worth
  noting: reinforcement learning is split three ways (tabular on AI-01, one
  deep-RL module on AI-03, model-based on AI-06) with no page a reader can be
  sent to for "RL" — see *Candidate new topics*.

  → 2026-12-16, after the brief changed: unchanged, and still decision 9. When
  each is settled, record it in the ownership table (X-04): a subject with a
  new owner gets a row, and a stated non-goal gets a row saying no page owns
  it.

  → done in part 2026-12-16: Settled by building: speech recognition and dense
  prediction are AI-03 M16 and M15; conformal prediction, nearest neighbours,
  KDE and anomaly detection are AI-02 M08, M03 and M14; multi-agent path
  finding is in AI-01 M20; prediction markets are EF-01 M11; memecoin launch
  mechanics are in EF-01 M03; Bitcoin after Taproot is CS-01 M22. All are
  recorded in the ownership table. Still open: probabilistic programming
  (AI-01 points to AIMA's chapter), general-purpose zkVMs beyond CS-01's
  proving material, and the three-way split of reinforcement learning, which
  is a candidate-topic decision for the owner.
- **X-14 · P3 · dating · Undated and relative-time statements.** Bylines reading
  "current offering" or "taught annually": AI-05 five, AI-04 four, AI-03 four,
  AI-01 two, and one each on AI-02, CS-01, EF-01 — say which offering's
  recordings and assignments were actually checked. Bylines with no year and no
  status: AI-02 R-24 to R-28; AI-03 R-09, R-10, R-83; MA-01 R-18, R-23, R-92,
  R-103, R-104; AI-01 R-25; AI-06 R-11, R-12, R-164, R-166, R-169 to R-172,
  R-174, R-177, R-179, R-182, R-189. In module prose, "now" and "currently" appear 14–35
  times a page ("now the dominant on-policy method", "now standard in frontier
  models", "the central design argument in lending right now"). *Rule:* a claim
  about the present carries its date or a dated source.

  → 2026-12-16, after the brief changed: now a rule (*Dates*) and an
  anti-pattern, and the rule is stricter than this item was: "Every byline
  carries a year, or — for something continuously maintained — 'ongoing' and
  the date you checked it." "Maintained", "current", "annual" and "daily" are
  neither. The audit counts 86 such bylines: AI-05 19 (R-06, R-07, R-09, R-94,
  R-95, R-98 to R-101, R-103, R-107, R-110, R-111, R-113, R-116 to R-118,
  R-120, R-121); AI-06 16 (R-04, R-165 and R-190 as well as the thirteen
  above); AI-01 14 (R-20, R-21, R-25, R-26, R-83, R-87 to R-89, R-100, R-113,
  R-119 to R-122); AI-02 11 (R-23 to R-28, R-61, R-62, R-88 to R-90); AI-03 10
  (R-06 to R-10, R-69, R-83, R-92, R-97, R-98); MA-01 7 (R-18, R-23, R-91,
  R-92, R-103, R-104, R-107); AI-04 5 (R-06, R-10, R-78, R-100, R-107); CS-01
  2 (R-11, R-89); EF-01 2 (R-10, R-51). The prose half is unchanged and no
  script checks it.

  → done in part 2026-12-16: No byline on any page is now undated: the audit's
  undated-byline warning is clear on all nine pages. Present-tense claims are
  dated on every page refreshed this session (AI-05, AI-04, AI-02, AI-03,
  CS-01, EF-01) and in the passages edited on AI-01, AI-06 and MA-01; those
  three pages were not swept sentence by sentence.
- **X-15 · P2 · site · The catalog.** (a) `docs/index.html` line 21: the header's
  "Source" link is still the placeholder `https://github.com/USERNAME/REPO`; the
  README has asked for it to be set since the first commit. (b) The card template
  says "one line on what the syllabus covers and who it is for"; the AI cards run
  to 107–151 words (AI-06: 1,099 characters). `ARCHITECTURE.md` explains why — the
  description doubles as filter text — but at 380 px the six AI cards are a wall
  of keywords and none says who the page is for. ***Decision**:* cap the visible
  description (say 60 words, as CS-01, EF-01 and MA-01 manage) and, if the
  keywords are wanted for the filter, carry them in a `data-keywords` attribute
  that `site.js` also searches.

  → 2026-12-16, after the brief changed: (b) is decided by default, with a
  correction. The brief caps the card at seventy words and asks that it say
  what the page covers and who it is for "in the words a reader would type
  into the filter"; there is no keyword attribute, because `site.js` would
  have to be changed to search it. The statement above that CS-01, EF-01 and
  MA-01 manage sixty words was wrong — they run 68, 66 and 46. Six cards are
  over the cap (AI-01 118, AI-02 107, AI-03 117, AI-04 118, AI-05 132, AI-06
  151) and none of the nine names its reader. Before cutting an AI card, list
  the filter terms it would lose and keep the ones a reader would type. (a) is
  unchanged and still owed.

  → done in part 2026-12-16: (a): the header's Source link now points at
  github.com/digster/syllabus, and the README says so. (b) is done page by
  page; see each page's note.

  → done 2026-12-16: (b) done: every catalog card is now at most 70 words and
  names its audience — AI-01 57, AI-02 59, AI-03 54, AI-04 51, AI-05 59, AI-06
  52 — and the audit's card warning is clear.
- **X-16 · P2 · tooling · Checks worth adding to `tools/audit.py`, through its tests.**
  (1) An `.assigned li` has exactly one element child (X-01). (2) A sibling link
  followed by `Mnn` names an existing module on the target page (X-04). (3) Warn
  when Core exceeds an agreed share (X-07). (4) Cost-tag vocabulary (X-08).
  (5) `#about` word count (X-12). (6) Warn on a Talks & video entry whose URL is a
  channel, handle or feed (X-03). (7) Warn on `http://` resource links and on a
  placeholder URL in the catalog header (X-15). Separately, the link and identity
  check run for this review was a throwaway script; the library now has 1,039
  links and no committed way to re-check them. A `tools/linkcheck.py` — arXiv ids
  through the export API in batches of 40 with a three-second pause, DOIs through
  Crossref one at a time, YouTube through oEmbed, everything else `curl -L` with
  a browser user agent and a per-host lock, comparing returned titles with page
  titles and reporting cross-host redirects — would have caught every item in the
  link section and is worth committing with tests rather than rebuilding.

  → 2026-12-16, after the brief changed: done in part on 2026-12-15/16, in
  `tools/audit.py`, as warnings with 23 new tests (77 in all); all nine pages
  still report 0 fail. Added from this list: (1) inline elements in a
  work-through row; (3) Core above 15%, and Core on a Communities entry; (4)
  cost-tag wording, a resource with no cost tag, an unknown tag class, tag
  text outside the permitted characters; (5) `#about`, now as a floor of 120
  words. Added from the revised brief: a citation whose text is not its
  resource's title; a why-paragraph that names no module; a byline with
  neither a year nor "ongoing"; a module whose newest dated source is over two
  years older than the review date; a missing `syllabus:reviewed` (and a FAIL
  when one is present but not shown in the hero, or later than the updated
  date); `#mastery` size and voice; a catalog card over seventy words. Not
  added: (2) sibling module numbers; (6) channel and feed addresses; (7)
  `http://` links and the catalog placeholder; level-tag words, because a
  level tag has no class to find it by; routes against declared prerequisites,
  which needs X-18 first; note length, for which the brief gives no number;
  and `tools/linkcheck.py`, which is still worth building. Each warning is
  meant to become a FAIL once all nine pages are clean of it.

  → done in part 2026-12-16: Two more warnings added through tests (80 tests):
  (6) a Talks & video entry whose address is a channel, handle or feed (no
  page triggers it), and (7) plain-http resource links. Ten such links remain
  on five pages, and each host was tried over https and failed, so the warning
  stands for them as a record. Still not built: (2) sibling module-number
  checking, and tools/linkcheck.py; this session's link checks again used a
  scratch script.

### After the brief changed (added 2026-12-16)

`CLAUDE.md` gained a section called *When this file changes*: "A new rule is
evidence that the existing pages break it." Each rule the brief gained on
2026-12-15 was therefore measured against the nine pages. Where a rule matched
an item above, the result is in that item's note. The rest is here. Every count
in this section is what `python3 tools/audit.py` prints on 2026-12-16 unless it
says otherwise, so it can be re-run instead of trusted.

| Page | WARN lines | Citations that are not titles (labels) | Why-paragraphs naming no module | Cost tags to rename | Core now / about a tenth | Bylines with no date | Codes in prose | Rows with an inline element | Modules, newest source before 2024 | Card words |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-01 | 11 | 4 (2) | 1 | 46 | 42 / 12 | 14 | 13 | 4 | 18 of 22 | 118 |
| AI-02 | 10 | 4 (3) | 8 | 34 | 37 / 9 | 11 | 18 | 3 | 20 of 20 | 107 |
| AI-03 | 10 | — | 15 | 12 | 55 / 10 | 10 | 5 | 2 | 15 of 21 | 117 |
| AI-04 | 9 | — | 13 | 3 | 60 / 11 | 5 | 3 | — | 7 of 22 | 118 |
| AI-05 | 9 | 7 (3) | 13 | 7 | 59 / 12 | 19 | 4 | — | 7 of 22 | 132 |
| AI-06 | 6 | — | 9 | 190 | 19 / 19 | 16 | — | — | 4 of 22 | 151 |
| CS-01 | 10 | 29 (20) | 5 | 114 | 25 / 12 | 2 | 8 | — | 15 of 22 | 68 |
| EF-01 | 10 | 13 (9) | 1 | 73 | 29 / 8 | 2 | 9 | 1 | 16 of 22 | 66 |
| MA-01 | 10 | 23 (21) | 8 | 70 | 13 / 11 | 7 | 52 | 1 | 11 of 21 | 46 |
| **All** | **85** | **80 (58)** | **73** | **549** | | **86** | **112** | **11** | **113 of 194** | |

"Codes in prose" counts distinct codes, as the audit does. MA-01's 70 cost tags
are 56 the audit reports as wording and 14 it reports as an unknown class
(IT-09). The column on sources is explained in Appendix C and is a prompt for a
recency pass, not a finding in itself.

- **X-17 · P1 · tooling · Six pages cannot be re-wired.** `wire.py` matches a
  citation to its resource by link text. Six pages cite some resources by a
  short label and were wired with alias tables that lived in a session
  scratchpad and were never committed: CS-01 29 citations under 20 labels, MA-01
  23 under 21, EF-01 13 under 9, AI-05 7 under 3, AI-01 4 under 2, AI-02 4 under
  3. On those pages the tool stops with "unresolvable citations" and writes
  nothing, so adding, removing or re-filing one resource means renumbering by
  hand. Most of the P1 work on CS-01, EF-01 and AI-05 adds resources, and X-03,
  X-06 and X-19 remove or re-file them, so this comes first on those six pages.
  *Action:* make each label equal its resource's title — or shorten the title,
  where the label is the better one ("Bitcoin and Cryptocurrency Technologies"
  reads better in a row than the title with its subtitle). Then wire the page
  onto itself (`python3 tools/wire.py docs/<slug>/index.html
  docs/<slug>/index.html`) and confirm with `git diff` that only the labels
  changed. `tools/tests/test_site.py` picks the page up from then on. The audit
  prints the labels; `LEARNINGS.md` has the history.

  → done 2026-12-16: all 80 mismatched citations now carry their resource's
  full title, and the Ethereum Yellow Paper's title gained "(Yellow Paper)" so
  the label people search for is in it. Each of the six pages was wired onto
  itself and came out byte-identical, and `test_site.py` now round-trips all
  nine pages instead of three.
- **X-18 · P2 · structure · Seventy-three why-paragraphs do not say which module they need.**
  The contract now reads: "The `module-why` says which earlier modules this one
  needs and what it unlocks, by number (`M01` needs none)." Of the 185 modules
  after a first module, 73 name no module at all in the why-paragraph: AI-03
  fifteen (M02, M03, M05–M08, M11–M16, M19–M21); AI-04 thirteen (M02, M03, M05,
  M06, M08, M12–M15, M17, M19, M21, M22); AI-05 thirteen (M05, M06, M09,
  M11–M14, M16, M17, M19–M22); AI-06 nine (M02, M03, M08, M14, M17, M18,
  M20–M22); AI-02 eight (M04, M06, M08, M10, M11, M14, M16, M20); MA-01 eight
  (M02, M03, M05, M10, M14, M15, M17, M21); CS-01 five (M04, M09, M12, M21, M22);
  AI-01 one (M20); EF-01 one (M22). The dependency is usually there in words
  ("the previous module's…") or in the concepts. It has to be a number for a
  route to be checked against it (X-10) and for a renumbering to find it.
  *Action:* one clause a paragraph, not a rewrite. Where a module needs nothing
  earlier, the dependency test says it is misplaced or optional, and the
  paragraph should say which.

  → done 2026-12-16: Every why-paragraph on all nine pages now names the
  modules it needs; the audit's why-paragraph warning is clear everywhere.
- **X-19 · P2 · resources · Whole blogs, feeds and report series outside the Talks groups.**
  X-03 under the new one-thing rule, in the other groups. Filed under Articles:
  AI-01 R-96 (Rodney Brooks's blog, cited by M20) and R-97 (a Substack, M22);
  AI-02 R-67 (Gelman's blog, M06) and R-69 (all of Distill, M05); AI-04 R-79
  (Simon Willison's blog, M18), R-80 (Interconnects, M21 and M22) and R-86 (a
  newsletter, M13); CS-01 R-67 and EF-01 R-52 (Flashbots Writings — the same
  index on both pages, M16 and M12); EF-01 R-47 (Paradigm Research, M07), R-48
  (Web3 is Going Just Great, a running record, M22) and R-51 (an annual report
  series, M03 and M15). Mis-filed under Articles on EF-01: R-50 DefiLlama is a
  Tool and R-53 ENS documentation is Reference. Filed under Reference and in
  fact feeds: EF-01 R-65 (Uniswap Blog), MA-01 R-88 (a journal's recent-issues
  page) and R-91 (an arXiv listing) — IT-07 noted the last two. *Action:* the
  citing module usually says which post or argument it means (CML-06 gives two);
  make that post the resource. Keep the feed, in Communities, only if a module
  gives a specific instruction for it (X-06). No script detects this: the list
  was made by reading titles and addresses, and more of the kind may remain, so
  read each Articles and Reference group when visiting its page.

  → done in part 2026-12-16: CS-01: Flashbots Writings replaced by the
  mev-boost design note. EF-01: Paradigm Research → the am-AMM paper;
  Flashbots Writings → the MEV-Share design; the State of Crypto series → the
  2025 report; Uniswap Blog removed in favour of the UNIfication proposal;
  DefiLlama and Web3 is Going Just Great moved to Tools; ENS documentation to
  Reference. Other pages in their own visits.
- **X-20 · P2 · contract · Effort was never defined, and the pages estimate it differently.**
  The brief now defines it: the time "to do the reading as scoped in the
  work-through lines and to finish the practice — not to skim", the two
  estimated separately and added. Hours per module today: CS-01 9.9, EF-01 8.2,
  MA-01 7.4, AI-01 6.2, AI-04 6.0, AI-05 6.0, AI-06 5.8, AI-03 5.7, AI-02 5.5 —
  for modules of similar length with practices of similar weight. The AI pages
  written on 2026-08-09 estimate 35–40% lower than the crypto pages written
  three days earlier, and single figures do not survive the definition: AI-03
  M16 is "≈7 h" for five readings including a graduate course, plus DQN and PPO
  from scratch with ten seeds each. *Action:* re-estimate a page when visiting
  it, after its content changes and not before, as two numbers per module. The
  hero total, the Full course line and every route follow, and the audit checks
  that arithmetic. Expect the six AI pages to rise.

  → done in part 2026-12-16: Efforts are re-estimated, as reading as scoped
  plus practice, on every module that gained readings this session (AI-05,
  AI-04, AI-02, AI-03, AI-01 M22, CS-01, EF-01), and the route sums are
  rechecked by the audit. AI-06 and MA-01 modules were not re-estimated.
- **X-21 · P2 · maintenance · Resource codes written in prose, on eight pages.**
  The brief: "Never write a bare resource code in prose … A `cite` anchor with
  the resource's title as its text works anywhere on the page, notes included."
  That was tested on a copy of AI-04 on 2026-12-15: a `cite` anchor inside a
  resource note wires and audits clean. The audit counts 112 distinct codes:
  MA-01 52, AI-02 18, AI-01 13, EF-01 9, CS-01 8, AI-03 5, AI-05 4, AI-04 3,
  AI-06 none. IT-08 raised this for MA-01 alone. *Action:* convert each to a
  `cite` anchor in the same visit as X-17, before any change that renumbers the
  page.

  → done 2026-12-16: 160 occurrences (112 distinct codes on eight pages)
  became `cite` anchors carrying the resource's title — almost all in resource
  notes and group intros. Two sat inside work-through rows, which may hold one
  citation only, and became plain text (AI-02 M16's "Rudin's 2019 paper";
  EF-01 M12's "the lead author of Flash Boys 2.0"). The audit's prose-code
  warning is now clear on every page.
- **X-22 · P3 · titles · Nine code and data resources are titled with one hyphenated word.**
  The brief says such a title "breaks at the hyphen in a work-through row; give
  it a descriptive title". AI-01 R-112 aima-python and R-118 ARC-AGI; AI-04 R-95
  lm-evaluation-harness; AI-05 R-97 k-diffusion, R-102 clean-fid, R-104 LAION-5B
  and R-115 denoising-diffusion-pytorch; AI-06 R-167 MBRL-Lib and R-184
  ARC-AGI-3. None overflows today for this reason (AI-01 R-112 is one of the
  X-01 rows for the other one). Rename when the page is next wired; the
  citations change with the titles. Found by a one-off script and a read of its
  hits, not by the audit.

  → done 2026-12-16: all nine renamed with a descriptive parenthesis — e.g.
  "aima-python (code for the AIMA algorithms)", "ARC-AGI-3 (interactive
  reasoning benchmark)" — and their citations with them; the four pages
  re-wire cleanly.
- **X-23 · P2 · depth · Eight frontier modules are lists of topics, not of disagreements.**
  The brief now says: "The frontier module is a list of named disagreements.
  For each: the strongest position on each side with its primary source and
  date, what result would count against each, and the experiment that would
  settle it. No bullet that would read the same in two years." AI-06 M22 was
  written that way ("What would count against each: for the generative side…").
  The other eight — AI-01 M22, AI-02 M19, AI-03 M21, AI-04 M22, AI-05 M22, CS-01
  M22, EF-01 M22, MA-01 M21 — state open questions as topics. By grep, none of
  the eight names a year from 2023 to 2026 anywhere in its concept list, and
  none uses any phrasing of "what would count against" or "what would settle
  it". AI-03 M21 is typical: "Architecture: is the transformer the end state?
  … the recall-versus-efficiency trade as the crux". This makes DL-03, CAI-02,
  GEN-02 and the M22 half of LLM-05 four instances of one finding, and adds
  AI-02, CS-01, EF-01 and MA-01 to it; MA-01's open problems move slowest and
  need the least. *Action:* when a frontier module is rebuilt for its own item,
  rebuild it in this form. For the four pages with no such item, do it at the
  page's refresh.

Two rules were measured and found already met: resource titles are unique on
every page, and no tag text uses a character outside the permitted set. One rule
looks forward only: the fixed headings for `memory/` files start with the next
session, and the two existing logs were left as written.

  → done in part 2026-12-16: CS-01: M23 rewritten as seven named
  disagreements, each with the positions, their sources and dates, what would
  count against each, and what would settle it — including a new one opened in
  December 2026 by the Anthropic–OpenAI cryptography disclosure (the joint
  statement and Tim Ruffing's Delving Bitcoin case added as sources). Other
  pages follow in their own visits.

  → done in part 2026-12-16: Frontier modules rewritten as named, dated
  disagreements with sides, counter-evidence and a settling experiment: CS-01
  M23, EF-01 M23, AI-05 M22, AI-04 M22, AI-02 M22, AI-03 M23 and AI-01 M22,
  the last with two disagreements. AI-06 M22 already argued positions and
  experiments. MA-01 M21 is still an annotated list of open problems.

## Link and identity check

Run on 2026-12-15 over all 1,039 resource entries (994 distinct URLs).

Method: arXiv entries (325) resolved by id through `export.arxiv.org/api` and the returned title compared with the page's; DOIs (113) through Crossref; YouTube through oEmbed; everything else `curl -L` with a browser user agent. **Identity is clean: every arXiv id and DOI resolves to the work the page says it is.** The failures are all about location.

### Dead or misdirected (fix: find the current canonical home; do not cut)

| Page | Id | Resource | What happens now | Lead |
|---|---|---|---|---|
| blockchain-systems | R-06 | The Blocksize War | `blog.bitmex.com/the-blocksize-war-chapter-1-first-strike/` redirects to the generic `www.bitmex.com/blog/` index; the obvious new path 404s | search BitMEX's relocated blog for the serialisation; fall back to the book's own record. LEARNINGS already notes `blocksizewar.com` is dead, so this entry has now lost both homes |
| classical-ai | R-23 | Introduction to RL with David Silver | `deepmind.com/learning-resources/…` redirects to the `deepmind.google` homepage | `davidstarsilver.wordpress.com/teaching/` answers 200 and is the author's own index |
| classical-machine-learning | R-15 | Causal Inference: What If | Harvard URL redirects to the author's profile page, not the book | `miguelhernan.org/whatifbook` answers 200, title "Causal Inference: What If (the book)" |
| defi-and-onchain-economics | R-04 | The Cryptopians | Hachette deep link redirects to the publisher homepage | find the current PublicAffairs/Hachette product page; confirm by ISBN 9781541763012 via OpenLibrary |
| defi-and-onchain-economics | R-44 | Bell Curve (podcast) | `blockworks.co/podcast/bellcurve` → `blockworks.com/podcast/bellcurve` → 404 | `blockworks.com/podcasts` is live; confirm the show still exists and under what name before relinking |
| deep-learning | R-89 | Papers with Code / trending research | `paperswithcode.com` now redirects to `huggingface.co/papers/trending` | the site was retired; retitle the entry for what it now is, or replace it, and check the note still describes something that exists. AI-04 R-106 is already "Hugging Face Papers" |
| deep-learning | R-95 | Mechanistic interpretability exercises | `neelnanda.io/…/getting-started` redirects to an Alignment Forum post titled "How to become a mechanistic interpretability researcher" | the destination is a different, newer document than the note ("…with solutions") describes — re-read it and re-title/re-note, or point at ARENA |

### Renamed since the page was written (URL still redirects; title, byline and prose are stale)

| Page | Id | Was | Is now |
|---|---|---|---|
| blockchain-systems | R-102 | L2Beat (`l2beat.com/scaling/summary`) | **ETHBEAT** — `ethbeat.org/layer2s/summary`, page title "ETHBEAT (formerly L2BEAT)". Also fix every prose mention in M13/M14/M22 |
| blockchain-systems | R-70 | a16z crypto, Zero Knowledge Canon | host is now `a16zfrontier.com` ("a16z Frontier") |
| defi-and-onchain-economics | R-51 | a16z crypto State of Crypto | redirects to `a16zfrontier.com/posts/article/state-of-crypto-report-2025/` — a single year's report, not the series index |
| large-language-models | R-102 | LMArena — LMSYS | `lmarena.ai` redirects to **`arena.ai`** (403 challenge to scripts). Byline "LMSYS" is two renames old |
| classical-ai | R-88 | `noambrown.github.io` | `noambrown.com` |
| world-models | R-144 | `furidamu.org/blog/2020/12/22/muzero-intuition/` | `julian.ac/blog/2020/12/22/muzero-intuition/` |

### Moved hosts (cosmetic — update to the destination so the link survives the redirect's retirement)

deep-learning R-82 `pytorch.org/docs` → `docs.pytorch.org`; R-84 `jax.readthedocs.io` → `docs.jax.dev`; R-67 3Blue1Brown topic URL → `?topic=neural-networks`. defi R-47 `research.paradigm.xyz` → `paradigm.xyz/writing`; R-60 `docs.compound.finance` → `docs.compound.xyz`; R-69 `docs.dydx.exchange` → `docs.dydx.xyz`. generative R-100 `c2pa.org/specifications/…/2.1/` → `spec.c2pa.org/…/2.1/` (and check whether 2.1 is still the current spec version). information-theory R-76 Simons talk → `simons.berkeley.edu/talks/polar-codes-i`. large-language-models R-88 `docs.sglang.ai` → `docs.sglang.io`. world-models R-148/R-149 `deepmind.google/discover/blog/…` → `deepmind.google/blog/…`.

### Refused an automated check and the note does not say so (contract: bracket it)

The AI pages bracket every GitHub and publisher refusal; the three older pages mostly do not — the rule was written after them and never applied backwards.
- **blockchain-systems:** R-02, R-03, R-04, R-81, R-82, R-83, R-100 (all `github.com`, 403 to curl); R-43 (`iacr.org` archive PDF, 403); R-16 (`updraft.cyfrin.io`, 429 Vercel checkpoint); R-51, R-92 (`solana.com`, 429 Vercel checkpoint); R-15 (`zkhack.dev`, Cloudflare challenge).
- **information-theory:** R-01, R-10 (`wiley.com`, 403); R-93, R-97, R-98, R-99, R-100 (`github.com`).
- **defi-and-onchain-economics:** R-01 (`wiley.com`), R-50 (`defillama.com`, Cloudflare), R-12 (`updraft.cyfrin.io`).
- **classical-machine-learning:** R-60 (`birs.ca`, Cloudflare).
- **large-language-models:** R-102 (see rename above).

### Could not be reached at all from this environment on 2026-12-15 (connection reset / timeout / TLS — not an HTTP refusal)

Re-test before deciding; LEARNINGS distinguishes DNS-dead (relocate or cut) from alive-but-refusing (keep and bracket), and these are neither yet.
- blockchain-systems R-101 `docs.circom.io` (proxy 502); R-31 `pmg.csail.mit.edu/papers/osdi99.pdf` (already bracketed).
- deep-learning R-91 `www.image-net.org`.
- defi-and-onchain-economics R-06 `davidgerard.co.uk/blockchain/book/` (timeout).
- information-theory R-13 `press.uillinois.edu` (TLS chain error); R-89 `portal.3gpp.org` (reset).
- world-models R-157/R-158 `wayve.ai` still 520 (already bracketed); R-145 `ai.meta.com` 400 (already bracketed).

### Fourteen `http://` links

classical-ai R-07, R-48, R-90; classical-machine-learning R-09, R-13, R-16, R-19, R-22; deep-learning R-79; information-theory R-20, R-84, R-105; world-models R-01, R-55. `https://` answers for `www.feat.engineering` (R-13), `bayes.cs.ucla.edu` (R-16) and `www.stat.columbia.edu` (R-09) — switch those. The rest did not answer over TLS from here; leave them and re-test.

### Byline-year convention

World-models bylines carry the publication-venue year (PlaNet 2019, Dreamer 2020, DreamerV2 2021, TD-MPC2 2024 …) where arXiv first-posting is a year earlier; the other pages mostly use the arXiv year. Thirteen entries differ. Not an error — pick one convention and state it once (suggest: venue year when published, arXiv year otherwise).

## Page by page

In catalog order. Each section opens with an overall reading, then its items.

→ 2026-12-16, after the brief changed: every page also owes the row for it in the
table under *After the brief changed* — re-wiring (X-17), why-paragraphs (X-18),
cost tags (X-08), Core (X-07), bylines (X-14), codes in prose (X-21), the
frontier module's form (X-23), an effort re-estimate (X-20), the reviewed date
(X-02) and the catalog card (X-15). Read that row, or run the audit on the slug,
before starting a page.

### AI-01 · `classical-ai` — Classical Artificial Intelligence

**Overall.** The most carefully argued page: nearly every module states a theorem, the step of the proof that matters, and a practice with a falsifiable finish line. The sequencing calls (SAT after CSP; the frame problem before probability) hold up. One outright factual error, two practice exercises whose acceptance conditions will not occur as written, and a final module that stops a year and a half before the page's date.

- **CAI-01 · P1 · accuracy · M05's arc-consistency counterexample is wrong.** "An arc-consistent CSP can still be unsatisfiable, and the 3-colouring of a triangle with domains {R,G,B} is the two-line counterexample." A triangle is 3-colourable — that CSP has six solutions. The standard counterexample is **2**-colouring a triangle (domains {R,G}: every arc is consistent, no solution exists), or 3-colouring K₄. Fix the bullet; check the same example is not echoed in the checkpoint or mastery list.

  → done 2026-12-16: M05 now uses 2-colouring a triangle with domains {R,G},
  says why every arc is consistent and no assignment exists, and notes that
  the three-colour counterexample is K₄. Neither the checkpoint nor the
  mastery list repeated the old example.
- **CAI-02 · P1 · staleness · M22 ("the module the rest of the page was building toward") leaves its own crux unanswered.** It calls the Mystery-Blocksworld obfuscation result "the crux", then says reasoning-trained models brought "real improvement on the standard domains" — and never says what happened on the obfuscated ones, which is the only number that bears on the argument. Its newest primary source is from 2024; three of nine work-through items are venue home pages (R-119 ICAPS, R-121 IJCAI, R-125 JAIR). Missing evidence that bears directly on "where the boundary sits": the PlanBench re-runs on reasoning models (lead: Valmeekam, Stechly & Kambhampati 2024, *LLMs Still Can't Plan; Can LRMs?*, and any 2025–26 follow-up); the neuro-symbolic systems that actually shipped results (leads: AlphaGeometry, *Nature* 2024; AlphaProof, 2024–25; FunSearch/AlphaEvolve as LLM-plus-evaluator loops — the LLM-Modulo pattern at scale); and the 2025 International Mathematical Olympiad results obtained *without* a formal verifier in the loop, which is the strongest available counter-evidence to the module's thesis and so must be on the page. Also named and unsourced: learned branching for SAT/MIP (leads: NeuroSAT; Gasse et al. 2019), SMT-based network verification (lead: Reluplex). *Action:* rebuild M22 around dated results on both sides; state the obfuscated-domain numbers with their date; coordinate with AI-04 M15 and AI-06 M16, which point here.

  → done in part 2026-12-16: M22 is rewritten around two dated disagreements,
  each with sides, what would count against each, and a settling experiment.
  The crux now has its number: o1-preview solved 97.8% of Blocksworld, 52.8%
  of Mystery Blocksworld and 37.3% of a fresh random obfuscation, against Fast
  Downward's 100% in 0.27 s (Valmeekam et al., September 2024). The IMO 2025
  natural-language gold (DeepMind, July 2025) is on the page as the strongest
  counter-evidence. AlphaGeometry, FunSearch and AlphaEvolve stand for
  verifier-in-the-loop systems, and learned branching folds into the same
  disagreement. The ICAPS, IJCAI and JAIR home pages are removed.
  Learned-branching papers are not cited individually.
- **CAI-03 · P2 · accuracy · Two practice exercises have finish lines that will not happen.**
  - M06: "You are done when… all three solvers fail on the pigeonhole formulas [PHP(n) for n up to 10]". A competition CDCL solver finishes PHP at these sizes — slowly. The resolution lower bound shows up as exponential growth in n, not as failure at n ≤ 10. Rewrite as "plot time against n for all three and show exponential growth; find the n at which each exceeds your time budget". Run it before fixing the numbers.
  - M04: "Write down the number of steps min-conflicts took as a multiple of n — for this problem it is famously near-constant." The famous result (Minton et al. 1992) is that the number of repair steps is roughly *independent of n* (about 50 for a million queens) **after a greedy initial placement**; as a multiple of n it tends to zero, and with a random start or O(n) conflict counting the exercise will not finish. State the initialisation and the incremental conflict counters, and cite the paper — the module's four citations include neither it nor Kirkpatrick et al. 1983 on annealing nor Wolpert & Macready 1997 for the no-free-lunch claim it makes.

  → done 2026-12-16: both exercises were run before their finish lines were
  rewritten. n-queens, min-conflicts with incremental counters: from Minton's
  greedy start, 60, 48 and 46 repairs at n = 1,000, 10,000 and 100,000; from
  random rows, 0.79n, 0.68n and 0.63n. The practice now asks for both starts
  at those three sizes, says why a million needs a cheaper start than a
  quadratic greedy pass, and gives the measured counts. Pigeonhole, CaDiCaL
  via PySAT: PHP(6) to PHP(10) took 0.00, 0.03, 0.26, 3.6 and 41 s — about
  tenfold per hole. The practice now asks for the time-against-n curve and the
  n at which each solver exceeds the reader's budget, and M06's concept bullet
  no longer says a solver will "never do PHP(n)". Minton et al. 1992,
  Kirkpatrick et al. 1983 and Wolpert and Macready 1997 are added and cited
  from M04.
- **CAI-04 · P2 · sourcing · M20 ("the evidence") cites no primary source for any deployed system except Cyc.** Its list — SAT in verification, CP in rostering, planning on spacecraft, spectrum auctions, Datalog in program analysis — is the page's central empirical claim and rests on a history book and three essays. *Leads:* Muscettola et al. 1998 (Remote Agent); Bresina et al. 2005 (MAPGEN); Biere et al. 1999 (bounded model checking); McDermott 1982 (R1/XCON); Leyton-Brown, Milgrom & Segal 2017 (the FCC incentive auction, solved with SAT — the single best modern example and it is absent); an AWS automated-reasoning paper for SMT in production. The practice already asks the reader to "find its primary paper"; give them two.

  → done 2026-12-16: M20's deployed systems now cite primary papers: bounded
  model checking (Biere et al. 1999), Amazon's SMT checking (Cook 2018), the
  FCC incentive auction (Leyton-Brown, Milgrom & Segal 2017), Remote Agent
  (Muscettola et al. 1998) and R1 (McDermott 1982), each confirmed through
  Crossref. MAPGEN has no primary paper, because none could be confirmed by
  DOI.
- **CAI-05 · P2 · coverage · Multi-agent path finding is claimed and not taught.** M20 credits search with "warehouse robot fleets"; the algorithm that runs them (conflict-based search, Sharon et al. 2015, and the MAPF literature) appears nowhere. One concept block in M03 or M19. Smaller absences worth a bullet: probabilistic programming and relational/open-universe models (AIMA 4e gives them a chapter; M13 stops at static networks), and Lenat & Marcus's 2023 paper on what LLMs might take from Cyc, which is M09's story continued into M22.

  → done in part 2026-12-16: Multi-agent path finding is now taught in M20
  through conflict-based search (Sharon et al. 2015), and Lenat & Marcus 2023
  is cited from M09. Probabilistic programming did not get its bullet; AIMA's
  chapter remains the pointer.
- **CAI-06 · P2 · contract · A prerequisite bullet links a resource that does not fill the gap.** "Algorithms and complexity, if graph traversal and big-O have gone rusty — Chapters 1–3 and 22 of [AIMA] assume them rather than teach them, so patch this first." The contract asks for a resource *that patches* each gap. Chapter 22 of the 4th edition is reinforcement learning, so the chapter list also looks wrong. Point at AIMA's Appendix A or add an algorithms text (leads: Erickson's free *Algorithms*; MIT 6.006 on OCW).

  → done 2026-12-16: The prerequisite now points at Erickson's free Algorithms
  (chapters 5 and 6), which patches the gap. The wrong AIMA chapter list is
  gone.
- **CAI-07 · P2 · staleness · ARC.** M21 uses ARC as the instrument that "resists memorisation" and R-118 says "attempt five puzzles by hand". Since the page's sources were written, ARC-AGI-1 was largely solved at high compute (late 2024), ARC-AGI-2 followed (2025) and AI-06 M21 already discusses ARC-AGI-3 (2026). Say which version, date the claim, and align the two pages.

  → done 2026-12-16: M21's ARC bullet is dated: o3 scored 75.7% on ARC-AGI-1
  at the public limit and 87.5% at 172× compute (ARC Prize, December 2024),
  ARC-AGI-2 followed (2025, paper cited), and ARC-AGI-3 is left to the
  world-models page, which already covers it.
- **CAI-08 · P2 · resources · Talks & video.** Nine entries; four are "X's talks and papers" home pages (R-83 Biere, R-87 Nau, R-88 Brown, R-89 Kaelbling) and R-81 duplicates R-22 (the same MIT 6.034 course filed once as a course and once as its videos). Seven of 22 modules cite no talk or course (M04, M08, M10, M12, M14, M20, M22). The citing modules already name the specific talk in two cases ("his Simons Institute talk *A Personal History of Practical SAT Solving*") — make that the resource. *Leads:* that Biere talk; a Helmert or Geffner ICAPS tutorial for M10; CS 188 lecture recordings by number for M13/M14; Koller's PGM course; a Kambhampati talk for M22.

  → done in part 2026-12-16: Biere's index page becomes the specific Simons
  talk, 'A Personal History of Practical SAT Solving' (13 May 2021). The
  duplicate 6.034 video entry is merged into the course entry. The Nau, Brown
  and Kaelbling home pages are removed without replacement: no single verified
  talk was found for each this session, so M11, M18 and M19 lose a talk
  citation.
- **CAI-09 · P2 · tags · Paywall tags disagree with OpenAlex on 19 entries.** See X-08; this page has the most. Examples: R-27 (Turing 1950), R-63 (Q-learning), R-62 (TD), R-61, R-52–R-56, R-76 are tagged Paywalled while a publisher-free or repository copy exists; R-28 is tagged free and OpenAlex reports it closed.

  → done 2026-12-16: Done in the cost-tag pass under X-08: every cost tag now
  matches OpenAlex, green copies are named in notes, and R-28's ACM backfile
  carries a bracket.
- **CAI-10 · P3 · routes.** "Working knowledge" includes M16 and omits M14, but M16's POMDP half is "updated by exactly the filtering equation from M14". Say the reader takes the MDP half only, or add M14 (the audit will check the hours). R-25 (CS 343) has no year; R-21 says "current offering".

  → done in part 2026-12-16: routes: M14 added to the working-knowledge route
  (≈64 h). Bylines: see X-14.

  → done 2026-12-16: R-25 (CS 343) and R-21 (CS 221) bylines now carry a
  checked date, and the Pac-Man projects name the Spring 2026 offering. Core
  goes from 40 to 14 of 136, and the card is down to 57 words with an
  audience.

### AI-02 · `classical-machine-learning` — Classical Machine Learning

**Overall.** The validation-first ordering is right and M06, M14 and M16 are the best practitioner-facing modules in the library — each practice exercise makes the reader commit the error before fixing it. Problems: one calibration statement that contradicts the paper the module cites for it, a frontier module (M19) that says of itself it will need rewriting and now does, and three mainstream topics the page never teaches.

- **CML-01 · P1 · accuracy · M04 states the direction of boosted-tree miscalibration the wrong way round for its own source.** Concept bullet: "boosted trees (pushed toward 0 and 1), bagged trees (pulled toward the middle)"; trap: "for a boosted ensemble it is systematically pushed toward the extremes". The cited study, R-34 (Niculescu-Mizil & Caruana 2005), reports the opposite for boosted trees and SVMs — they push predictions *away* from 0 and 1 (the sigmoid-shaped reliability curve, which is why Platt scaling suits them) — and finds bagged trees well calibrated, with naive Bayes the family pushed toward the extremes. Modern log-loss gradient boosting behaves differently again (roughly calibrated, drifting over-confident with many rounds). M04 calls calibration "the module's centre of gravity", so: re-read R-34's Section 4 and figures, restate each family's direction with the loss function named, and make the practice's expected reliability diagrams agree.

  → done 2026-12-16: re-read against the paper itself (Alexandru
  Niculescu-Mizil's Cornell copy). Its abstract says the opposite of the old
  bullet: boosted trees and stumps push probability away from 0 and 1 (the
  sigmoid-shaped distortion), naive Bayes pushes it toward 0 and 1, and neural
  nets and bagged trees are well calibrated. M04's concept bullet now gives
  each family's direction with the loss named; the trap says the direction
  depends on loss and depth; the practice asks the reader to predict each
  curve's bend and to fit the boosted model twice (shallow with early
  stopping, deep for many rounds). The claim that deep log-loss boosting
  drifts toward 0 and 1 is sourced to the same authors' UAI 2005 paper,
  Obtaining Calibrated Probabilities from Boosting, now a resource (arXiv
  1207.1403) and cited from M04. In passing: the free-copy pointer added to
  that study's note on 2026-12-16 named the wrong paper and was corrected.
- **CML-02 · P1 · staleness · M19 and the page's headline claim about trees need re-testing.** `#about` says boosted trees "have survived every serious attempt to displace them"; M09 repeats it from a 2022 benchmark (R-46); M19 cites the 2022 TabPFN paper (R-59) and says "later versions extend the envelope substantially" without a source. Since then: the second-generation TabPFN (lead: Hollmann et al., *Nature* 2025), other in-context tabular models (lead: TabICL), a living benchmark built to settle exactly this (lead: TabArena, 2025), and McElfresh et al. 2023 on *when* neural nets beat boosted trees. The module's own caution ("benchmark suites overlap heavily with the synthetic priors") must be applied to the new evidence, not used instead of it. Likewise "a well-tuned gradient-boosted model is usually within noise of [AutoML systems]" should be checked against the AutoML Benchmark (Gijsbers et al. 2024). *Action:* rewrite M19's tabular-foundation-model block with dated results and row-count regimes, then reconcile `#about`, the hero lede, M09's closing block and M19's decision-rule checkpoint so they say the same thing.

  → done 2026-12-16: M22 is rewritten as three dated disagreements, each with
  both sides, what would count against each, and a settling experiment.
  Foundation models against tuned boosting: TabPFN v2 (Nature, January 2025),
  TabICL (ICML 2025) and TabArena (June 2025) against TabArena's own boosting
  result, McElfresh et al. 2023 and benchmark overlap, with the live TabArena
  board added because 2026 secondary summaries disagree. Double descent:
  Belkin et al. and Hastie et al. 2019 against Nakkiran et al. 2020. AutoML:
  McElfresh against AMLB and TabArena's ensembling result. The about
  paragraph, M11's closing bullet (with ML Contests' 2025 winners count) and
  M22's checkpoint now say the same thing, dated.
- **CML-03 · P1 · coverage · Three standard topics are missing, and one of them is promised by a sibling page.**
  - **Conformal prediction** — distribution-free prediction sets with a finite-sample coverage guarantee; zero mentions on the page. It belongs beside calibration (M04) or uncertainty (M12) and is now routine in applied work (leads: Angelopoulos & Bates 2021, *A Gentle Introduction to Conformal Prediction*; Vovk, Gammerman & Shafer; the MAPIE library).
  - **Nearest neighbours, kernel density estimation and the curse of dimensionality** — k-NN appears once, in passing, in M07's trap; KDE never. AI-05's `#before-you-start` says "kernel density estimation, mixture models, the curse of dimensionality… is on Classical Machine Learning and which M01 assumes". Either teach it here (a natural home is M01–M02: the first nonparametric method and the reason distance-based methods fail in high dimension; ESL §2.5) or correct AI-05's pointer.
  - **Anomaly and outlier detection** — one passing mention; isolation forests, one-class SVM and local outlier factor are absent although the page's running examples (fraud, equipment failure) are anomaly problems. A block in M10.

  → done 2026-12-16: All three topics are now modules, which renumbers the
  page to 23 modules; the one cross-page reference (AI-04's 'M06 is the
  grounding', now M07) is fixed. New M03 covers nearest neighbours, kernel
  density estimation and a computed curse of dimensionality (Cover & Hart,
  Beyer et al., HNSW), which makes AI-05's pointer true. New M08 covers split
  conformal prediction with its finite-sample guarantee worked for n = 999,
  conditional-coverage limits, CQR, APS, covariate shift and adaptive
  conformal (Angelopoulos & Bates, Vovk et al., MAPIE). New M14 covers anomaly
  detection: LOF, isolation forest (c(256) ≈ 10.2, computed), one-class SVM
  and reconstruction, with ADBench's findings and Campos et al. on evaluation.
  Each new module has a mastery claim and an outcome.
- **CML-04 · P2 · staleness · M15 has no pretrained forecasting models.** The module is the time-series twin of M19's story and stops at gradient boosting on lag features. Add the pretrained forecasters as a baseline class to be tested against seasonal-naive like anything else (leads: Chronos, TimesFM, Moirai, 2024; the GIFT-Eval benchmark), with the sceptical literature (lead: Zeng et al. 2022, *Are Transformers Effective for Time Series Forecasting?*). The M-competition findings the module leans on are uncited (leads: Makridakis et al. on M4 and M5), as is purged/embargoed cross-validation (López de Prado 2018). M15 has four citations, none of them a paper or a talk.

  → done 2026-12-16: M18 gains pretrained forecasters as a baseline class:
  Chronos, TimesFM and Moirai, their 2025 successors Chronos-2 and Moirai 2.0,
  and GIFT-Eval. The sceptical side is Zeng et al. 2022, Meyer et al. 2025 on
  leakage, and Hyndman's August 2026 post. M4 and M5 are now cited for the
  M-competition findings, López de Prado for purged cross-validation, and the
  2026 Pythonic FPP chapter on foundation forecasters is added. The practice
  now includes a zero-shot forecaster. M18 goes from 4 citations to 17.
- **CML-05 · P2 · sourcing · Claims that need their paper.**
  - M14 "the accumulating evidence that SMOTE's benefit largely disappears once probabilities are calibrated and thresholds are tuned" (leads: van den Goorbergh et al. 2022; Elor & Averbuch-Elor 2022). Also add van Buuren's free *Flexible Imputation of Missing Data* for the MICE material.
  - M18 "the impossibility theorem" and "the COMPAS dispute… both being correct" (Kleinberg, Mullainathan & Raghavan 2016; Chouldechova 2017; the ProPublica analysis and Northpointe's reply). The module's filler citations — the scikit-learn "model-persistence and inspection sections", R-90 SIGKDD, R-89 NeurIPS — should make way for these and for a shift source (leads: Koh et al. 2021 WILDS; Rabanser et al. 2019 *Failing Loudly*).
  - M16 double/debiased ML (Chernozhukov et al. 2018) and the meta-learners (Künzel et al. 2019) are taught and uncited; the module has no video (lead: Brady Neal's causal-inference course).
  - M06 "LOOCV has low bias and high variance" is stated as fact; it is contested for stable learners, and R-36 (Arlot & Celisse) is the place the nuance lives. Say so.

  → done 2026-12-16: Every listed claim now cites its source. M17: Elor &
  Averbuch-Elor and van den Goorbergh et al. for SMOTE, and van Buuren for
  MICE. M21: Kleinberg et al., Chouldechova and ProPublica for the
  impossibility and COMPAS; Northpointe's reply is given through Chouldechova,
  because its own document now 404s. WILDS and Failing Loudly are added for
  shift. M19: DML, the meta-learners and Brady Neal's course. M07's LOOCV
  sentence now says the claim is contested and points to Arlot & Celisse. The
  scikit-learn, NeurIPS and SIGKDD filler citations are gone.
- **CML-06 · P2 · resources · Talks & video holds two deliveries of one talk.** R-60 and R-64 are the same Caruana talk, given in 2018 and 2022; R-61 and R-62 are "X's talks and papers" pages; R-63 is the StatQuest channel; R-65 (Harrell's *Statistical Thinking*) is a blog. Eleven of 20 modules cite no video or course (M06, M08–M11, M14–M16, M18–M20). Articles (4) cites the whole of *Distill* (R-69) for one article and the whole of Gelman's blog (R-67) for one argument. *Action:* replace with the specific items — Goh 2017 *Why Momentum Really Works*; Gelman & Loken 2013 *The Garden of Forking Paths*; the specific Hastie glmnet talk — and search for talks for M06, M09, M12, M16. *Leads:* Hastie/Tibshirani's ISL video lectures by chapter; a Tianqi Chen or Szilard Pafka talk on boosting; Richard McElreath's *Statistical Rethinking* lectures for M12 (also a missing book); Rob Hyndman forecasting talks for M15; Weinberger's CS4780 lectures by number for M08/M10.

  → 2026-12-16, after the brief changed: the Distill and Gelman entries are
  now contract violations as well as weak citations (X-19).

  → done 2026-12-16: Talks: the duplicate 2022 Caruana delivery, Rudin's and
  Hastie's index pages and StatQuest are removed. Hastie's page becomes his
  2013 glmnet webinar (M04). Harrell's blog becomes 'Classification vs.
  Prediction' (M05), Distill becomes Goh's 'Why Momentum Really Works' (M06),
  and Gelman's blog becomes 'The garden of forking paths' (M07). Statistical
  Learning is cited by ISL chapter from M02, M07, M10, M11, M12 and M13,
  CS4780 from M03 and M09, and Brady Neal's course from M19. McElreath's
  lectures were not added, because no stable 2026 playlist could be confirmed.
- **CML-07 · P2 · metadata.** Courses R-24–R-28 have no year. R-15 and R-60 need the link fixes in the link section. Five `http://` links. Core is on 37 of 91.

  → done 2026-12-16: Every course byline now names the offering checked: CS229
  (Autumn 2018 recordings; site checked against the Summer 2026 offering),
  Learning From Data (recorded 2012), CS4780 (Fall 2018), EE364a and Mohri
  (ongoing, checked), and Statistical Learning (self-paced, checked). The link
  fixes and http links were done earlier in this session. Core goes from 37 to
  14 of 141.
- **CML-08 · P3 · `#mastery` says "four kinds of leakage"; M06 teaches five** (preprocessing, target, group, temporal, duplicate); M06's checkpoint and the catalog card also say "four". Make them agree.

  → done 2026-12-16: M06's checkpoint and the mastery list now say five kinds
  of leakage, matching the five M06 teaches; the catalog card is corrected
  with it.
- **CML-09 · P3 · Practice and Communities are thin (4 and 5).** R-86 (the scikit-learn gallery) is documentation; R-85 (ML Contests) is a report. Leads: the ESL/ISL exercise solutions; Kaggle's "Playground" tabular series as graded practice; Hugging Face TabArena/OpenML tasks as self-benchmarks.

  → done in part 2026-12-16: ML Contests becomes its specific 2025 report and
  moves to Articles; the scikit-learn gallery moves to Reference. ICML,
  NeurIPS and SIGKDD (venues) are removed. JMLR stays, with a specific
  instruction (its open-source software track) in M16. TabArena's leaderboard
  is added to Tools. Practice remains thin. Searched and sparse: the
  candidates (Kaggle's Playground series, Géron's exercise notebooks) could
  not be confirmed by any route this session, so the book exercises remain the
  practice.

### AI-03 · `deep-learning` — Deep Learning

**Overall.** The mechanism modules (M03, M05, M09, M11) are the best teaching in the library: each names the alternative that lost and gives arithmetic the reader can check. The page weakens toward the end — M21 is generic — and its resource layer has the same channel-level video problem as AI-04. Several modules assert a named finding in the trap callout and cite nothing for it.

- **DL-01 · P1 · resources · Talks & video and Courses are mis-filed and channel-level.** Talks (6): R-66 StatQuest, R-68 Yannic Kilcher and R-70 AI Coffee Break are whole channels; R-65 Zero to Hero and R-69 CS25 are courses; only R-67 is a specific series. Courses (5) includes R-08 **NeurIPS**, a conference. Eleven of 21 modules (M05, M06, M08, M11–M13, M15, M17–M20) cite no video or course. *Action:* move R-08 to Communities, R-65/R-69 to Courses; replace each channel entry with the specific videos meant (M07 "the convolution videos", M10 "the state-space and mixture-of-experts explainers", M14 "his CLIP and ViT walkthroughs" — AI-06 already does this correctly for Kilcher: R-125, R-127, R-129 are single videos confirmed by oEmbed). Then search for talks for the uncovered modules. *Leads:* MIT 6.S191 lectures; Karpathy's CS231n 2016 lectures; a Tri Dao talk on FlashAttention/Mamba (M10); a Belkin or Arora talk on generalisation (M06/M17); Neel Nanda's walkthroughs of *A Mathematical Framework* (M18); Levine's CS 285 lecture on policy gradients cited by number (M16); Stanford CS224W lectures for M15.

  → done in part 2026-12-16: Zero to Hero and CS25 move to Courses, and
  NeurIPS (a venue) is removed. The channels are replaced by the specific
  videos meant: Kilcher's CLIP and ViT walkthroughs (M14) and his Mamba
  explainer (M10), each confirmed by oEmbed. StatQuest is removed; M07 already
  cites CS231n. Nanda's circuits walkthrough is added to M20. New course rows
  cite CS231n's detection lectures (M15) and Fleuret's course (M06). M17
  already cites CS 285, whose Fall 2023 lecture list was checked. Tri Dao and
  Belkin talks were not added.
- **DL-02 · P1 · sourcing · Named findings with no citation.** The page's own depth bar ("name things") is met in prose and then not sourced:
  - M05 trap: "later work injected deliberate covariate shift after the normalisation layer without hurting performance" → Santurkar et al. 2018, *How Does Batch Normalization Help Optimization?* Not in `#resources`.
  - M06 teaches double descent and capstone Project 2(b) requires reproducing it; no double-descent paper is on the page (leads: Belkin et al. 2019 *Reconciling modern machine-learning practice and the classical bias–variance trade-off*; Nakkiran et al. 2019 *Deep Double Descent*). Check whether AI-02 M19 already carries one and cross-reference rather than assuming.
  - M04's landscape block names saddle-point dominance, mode connectivity, the sharp/flat debate and edge of stability; only a textbook chapter is cited (leads: Cohen et al. 2021 *Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability*; Dinh et al. 2017 *Sharp Minima Can Generalize for Deep Nets*; Li et al. 2018 *Visualizing the Loss Landscape of Neural Nets*).
  - M08 trap: "multiple studies have shown that quite different attention distributions produce identical outputs" → Jain & Wallace 2019 *Attention is not Explanation* and Wiegreffe & Pinter 2019 *Attention is not not Explanation* (cite both; it is a two-sided result).
  - M10: the claim that a fixed-size state "provably cannot do exact recall over long contexts" → lead: Jelassi et al. 2024 *Repeat After Me: Transformers are Better than State Space Models at Copying*.
  - M16: "PPO's advantage… is largely attributable to code-level optimisations" → Engstrom et al. 2020 *Implementation Matters in Deep Policy Gradients*; the seed-variance trap → Agarwal et al. 2021 *Deep RL at the Edge of the Statistical Precipice* (already AI-06 R-47 — reuse that entry's wording); add CleanRL as the reference implementation the module tells the reader to use.
  - M19: ImageNet-v2 (Recht et al. 2019), the "careful ERM is competitive" finding (Gulrajani & Lopez-Paz 2020, *In Search of Lost Domain Generalization*), deep ensembles (Lakshminarayanan et al. 2017) are all named, none cited. The module has five papers and no book, course or video.
  - M21: "the architecture landscape is shaped by what matrix multiplication units are fast at" is Hooker's *The Hardware Lottery* (2020), uncited.

  → done 2026-12-16: Every listed claim now cites its source: Santurkar et al.
  (M05 trap), Nakkiran et al. and Belkin et al. (M06), Li et al., Dinh et al.
  and Cohen et al. for the landscape block (M04), Jain & Wallace with
  Wiegreffe & Pinter as two sides (M08), Jelassi et al. (M10), Engstrom et al.
  and Agarwal et al. (M17), Recht et al. with its 11–14 point drop, Gulrajani
  & Lopez-Paz and Lakshminarayanan et al. (M21), and Hooker (M23). CleanRL was
  not added; M17's practice already names reference implementations.
- **DL-03 · P1 · coverage · M21 (the frontier) is the weakest module on the page.** 623 words; three of its seven work-through items are conference landing pages (R-08, R-97, R-98) and a fourth (R-89) is a retired site. Its disagreements are stated generically ("is the transformer the end state?") where the page elsewhere names results. The model-collapse item cites only the *Nature* paper and none of the replies (lead: Gerstgrasser et al. 2024 *Is Model Collapse Inevitable?*, which shows accumulation rather than replacement changes the result) — a one-sided account of a contested finding. *Action:* rebuild around four or five named, dated disagreements with a primary source on each side; candidates: attention vs. state-space/hybrid recall; optimisers after AdamW (M04 already says Muon is "worth tracking, not yet a default" — check whether that is still true); model collapse and its replies; feature-learning theory; continual learning. Keep the conference entries in Communities but stop using them as module citations.

  → done 2026-12-16: M23 is rewritten as four dated disagreements, each with
  sides, what would count against each, and a settling experiment. Attention
  against fixed-state and hybrid models: Jelassi et al. against Waleffe et
  al.'s 8B hybrid, with Mamba-2 and Hooker. Optimisers after AdamW: Muon's 2×
  claim against Wen et al.'s 1.1× at 1.2B. Model collapse: Shumailov et al.
  against Gerstgrasser et al.'s accumulation result. Feature learning: NTK
  against Chizat et al. The retired Papers with Code entry and the ICML and
  NeurIPS landing pages are gone; ICLR stays in Communities with a specific
  OpenReview instruction. Continual learning was not added, for the same
  reason as LLM-09(c).
- **DL-04 · P2 · coverage · Self-distillation is under-weighted in M13.** DINO and JEPA share one closing bullet, yet the DINOv2/v3 line is the default frozen vision backbone across current robotics, world-model and VLM work (AI-06 builds two modules on it and cites DINOv2 itself). M13 should give the self-distillation family its own concept block and cite Caron et al. 2021 and Oquab et al. 2023; the uniformity/alignment diagnostic it names (Wang & Isola 2020) is also uncited. Hand JEPA off to AI-06 M11 in one sentence, as the boundary table intended.

  → done 2026-12-16: M13 gains a self-distillation block: DINO, DINOv2 (the
  frozen-backbone default) and DINOv3's Gram anchoring, each cited, with JEPA
  handed to the world-models page in one sentence. Wang & Isola is cited for
  the uniformity/alignment diagnostic.
- **DL-05 · P2 · coverage · Two gaps nothing in the library owns.** (a) **Speech and audio recognition** — CTC, wav2vec 2.0/HuBERT, Whisper appear on no page (grep: zero hits across `docs/`); AI-05 M15 covers audio *generation* only. (b) **Dense prediction after 2020** — DETR and Segment Anything appear on no page; M07's "beyond classification" stops at Faster R-CNN/YOLO and M14 covers only classification and CLIP. Also M14: "LLaVA-style… now the dominant recipe" is named and uncited, SigLIP is absent, and "Audio and video encoders following the same template" is a dead bullet. *Action:* extend M14 (dense prediction, VLM connectors with a citation) and either add a short audio/speech block to M14 or record the gap in `#before-you-start`'s non-goals and in `#next`.

  → done 2026-12-16: Both gaps are now modules, which renumbers the page to 23
  modules; no other page cites a module number that moved. New M15 covers
  dense prediction after 2020: COCO AP, DETR, RT-DETR, Mask2Former, OWL-ViT,
  Grounding DINO, and SAM, SAM 2 and SAM 3 (November 2025). New M16 covers
  speech recognition: log-mel input, CTC, RNN-T and attention decoders,
  Conformer, wav2vec 2.0, HuBERT and Whisper, with word error rate, the
  Careless Whisper hallucination study and the 2025 Open ASR Leaderboard. M14
  now cites LLaVA (dated) and SigLIP, and the dead audio/video bullet points
  to M16. AI-05 M15 stays the owner of audio generation.
- **DL-06 · P2 · structure · A route contradicts the page's own dependency claim.** "Working knowledge (≈52 h): M01–M07, M09, M20" skips M08, but M08's own why-line says "attention is unintelligible without the problem it solved" and M09 tells the reader the paper "assumes the seq2seq context from M08". Either add M08 (→ ≈57 h, and the audit will check the sum) or say in the route what the reader loses. The systems route has the same skip.

  → done 2026-12-16: M08 added to the working-knowledge route (≈57 h) and to
  the systems route (≈63 h).
- **DL-07 · P2 · tags and metadata.** Core is on 55 of 99 entries. R-63 (*AI Models Collapse…*, *Nature* 2024) is tagged Paywalled — check OpenAlex; this article is believed open access. R-09 (Fleuret) and R-83 (Tuning Playbook) have no year; R-06, R-07, R-69, R-92 say "current offering".

  → done 2026-12-16: Core goes from 55 to 13 of 147; no venue is Core. The
  Nature model-collapse paper was already Free (fixed in the cost-tag pass;
  OpenAlex hybrid). Bylines now carry the offering or the checked date: CS231n
  (Spring 2026), CS 285 (Fall 2023 recordings and the Spring 2026 offering),
  CS25 (V6), Fleuret (ongoing, checked), the Tuning Playbook (2023), fast.ai
  (2022 edition) and the CS231n assignments.
- **DL-08 · P2 · staleness.** R-89 (see link table) no longer exists as described. R-95 now redirects to a different document. M18 says sparse autoencoders are "currently the main tool"; AI-04 M17 already mentions attribution graphs and circuit tracing — bring M18 level with it (transcoders/attribution graphs, and the 2025 debate about SAE usefulness) and cross-link instead of letting the two pages drift. M10 "MoE is now standard in frontier models" and M04's optimiser bullet need "as of" dates.

  → done 2026-12-16: Papers with Code is removed; it now redirects to Hugging
  Face. Nanda's exercises page now redirects to a different post, so it
  becomes the ARENA curriculum, where those exercises live. M20's
  sparse-autoencoder bullet is dated, notes the 2025 attribution-graph work
  and Kantamneni et al.'s negative downstream result, and cross-links the LLM
  page. M10's MoE claim and M04's optimiser bullet are dated, with Muon's
  status taken from the two 2025 papers. Six other undated 'now' claims carry
  dates.
- **DL-09 · P3 · M15 placement.** The page says M15 (GNNs) can be skipped and nothing depends on it; by the brief's dependency test that makes it "misplaced or optional — say so and move it". It is said; consider moving it after M16 so the optional module does not sit between two that the routes use, or tie it forward (AI-05 M17 on molecules needs equivariant message passing — a one-line forward reference would give it a dependant).

  → done 2026-12-16: GNNs move after deep RL, to M18, so the optional module
  no longer sits between modules the routes use. Its why-paragraph says it is
  optional and points forward to the generative-models page's molecule module,
  which builds on its equivariant message passing.
- **DL-10 · P3 · theory module.** M17 has three papers and two books, no video, and names PAC-Bayes non-vacuous bounds, mean-field/feature-learning scaling and sharpness-aware minimisation without sources (leads: Dziugaite & Roy 2017; Chizat, Oyallon & Bach 2019 *On Lazy Training*; Foret et al. 2020).

  → done in part 2026-12-16: M19 now cites Dziugaite & Roy for non-vacuous
  PAC-Bayes, Chizat, Oyallon & Bach for lazy training, and Foret et al. for
  SAM. M12 also gains Besiroglu et al.'s 2024 Chinchilla replication. M19
  still has no video.

### AI-04 · `large-language-models` — Generative AI: Large Language Models

**Overall.** Strong arc; the evaluation-before-post-training placement and the M03 "which of three things does this choice optimise" frame are the page's best decisions and should not be disturbed. The weaknesses are in the resource layer (video and practice groups are thin once mis-filed entries are discounted, and several load-bearing claims have no source) and in date-anchoring.

- **LLM-01 · P1 · resources · Talks & video is one talk.** Of the six entries, four are whole YouTube channels (R-74 Yannic Kilcher, R-75 StatQuest, R-76 Trelis Research, R-77 Efficient NLP), one is a course (R-78 CS224N — belongs in Courses), and one is a specific video (R-73). A channel cited "for its reasoning-model explainers" (M10 → R-77) or "serving walkthroughs" (M11 → R-76) gives the reader nothing to click through to. Eleven of 22 modules (M04, M07, M12–M15, M17–M21) cite no talk or course at all. *Action:* run the video search this group never got; replace each channel-level entry with the specific videos the citing module means, and move CS224N to Courses. *Leads to verify (do not add unverified):* Karpathy "Intro to Large Language Models" (2023) and "State of GPT" (2023); CS336 lecture recordings for the data, evaluation and inference lectures (cite the specific lectures for M04/M07/M11); 3Blue1Brown's attention/MLP chapters; Sasha Rush "Large Language Models in Five Formulas"; Neel Nanda's mechanistic-interpretability walkthroughs for M17; a Simon Willison talk on prompt injection / the lethal trifecta for M18; Nathan Lambert's post-training talks for M09/M10; a conference talk on vLLM/PagedAttention for M11.

  → done 2026-12-16: The four channels are gone. Efficient NLP becomes Sasha
  Rush's test-time-scaling talk (M10), Trelis becomes the vLLM authors'
  PagedAttention talk (M11), and StatQuest and Yannic Kilcher are removed (M02
  already had the Zero to Hero tokenizer lecture). Added: Karpathy's Intro to
  LLMs (M01) and State of GPT (M08), the 3Blue1Brown attention and
  fact-storage chapters (M03, M17), Rush's Five Formulas (M05), Nanda's
  circuits walkthrough (M17), and Willison's prompt-injection talk (M18).
  CS224N moves to Courses, and CS336 Spring 2026 lectures 10, 12, 13 and 14
  are cited by number from M11, M07 and M04. Each video was confirmed by
  oEmbed or the course playlist. No Nathan Lambert talk was added; his book
  already covers M09–M10.
- **LLM-02 · P1 · resources · Practice group holds one practice resource.** R-102 LMArena and R-103 HELM are leaderboards (Reference or Tools), R-101 nanoGPT is code (Tools). Only R-100 is a problem set. *Action:* re-file those three and search the group properly. *Leads:* ARENA curriculum (interpretability/RL exercises, M17); Raschka's LLMs-from-scratch exercise repo (M02–M08); Karpathy's nanochat (2025, full pipeline incl. serving — also a capstone scaffold); Lakera Gandalf or an equivalent injection CTF and the AgentDojo benchmark (M18); Hugging Face "smol course" (M08); a Kaggle LLM competition write-up set (M07/M14).

  → 2026-12-16, after the brief changed: the brief's group definitions decide
  the filing: leaderboards and code are Tools ("what you run or query,
  leaderboards included"), and Practice is "problem sets and challenges with a
  way to check the answer".

  → done 2026-12-16: Arena (renamed from LMArena on 2026-01-28, now at
  arena.ai), HELM and nanoGPT move to Tools. Practice gains ARENA's exercise
  curriculum (M17), nanochat (M06), the Hugging Face smol course (M08) and
  PortSwigger's Web LLM attacks labs (M18). AgentDojo goes to Tools. Gandalf
  now redirects to Lakera's Agent Breaker, so the PortSwigger labs replace it.
  Raschka's exercise repository was not added, because it could not be reached
  by any route this session.
- **LLM-03 · P1 · sourcing · Load-bearing claims with no citation.** Each of these is the module's stated non-obvious point and currently rests on nothing in `#resources`:
  - M09 "reward-model overoptimisation, with a measured relationship between KL distance and true-quality decline" → Gao, Schulman & Hilton, *Scaling Laws for Reward Model Overoptimization* (2022).
  - M10 trap callout (chains are not explanations; "demonstrated by perturbing the reasoning") → Turpin et al. 2023 *Language Models Don't Always Say What They Think*; Lanham et al. 2023 *Measuring Faithfulness in Chain-of-Thought Reasoning*. Also self-consistency (Wang et al. 2022) is taught and used in the practice but uncited.
  - M10 "whether RLVR creates new capability or elicits… pass@k analyses cut both ways" → name the papers (lead: Yue et al. 2025, *Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?*) and at least one reply.
  - M16 "constraining can change the answer, not merely the format" → Tam et al. 2024 *Let Me Speak Freely?* and the dottxt rebuttal; the module should present it as contested, which it is.
  - M17 attribution graphs / circuit tracing, "features at scale… amplifying a feature changes behaviour", activation steering, and "interpretability illusions" are all named and none is cited (leads: Anthropic *Scaling Monosemanticity* 2024, *Circuit Tracing* / *On the Biology of a Large Language Model* 2025, Turner et al. activation addition or Zou et al. representation engineering, Makelov et al. on subspace-patching illusions).
  - M18 "privilege separation between planning and execution… deterministic policy checks outside the model" → Debenedetti et al. 2025 *Defeating Prompt Injections by Design* (CaMeL) and Willison's dual-LLM pattern; "a defence measured against fixed attacks tells you very little" → Nasr et al. 2025 *The Attacker Moves Second*; add AgentDojo as the benchmark.
  - M15 "multi-agent arrangements… frequently underperform a single well-prompted model" → Cemri et al. 2025 *Why Do Multi-Agent LLM Systems Fail?*, plus the 2025 exchange between Cognition (*Don't Build Multi-Agents*) and Anthropic (*How we built our multi-agent research system*).
  - M07 "differences of several points from formatting alone" and "a substantial part of ranking movement was formatting" → leads: Zheng et al. 2024 *Large Language Models Are Not Robust Multiple Choice Selectors*; Alzahrani et al. 2024 *When Benchmarks are Targets*; Biderman et al. 2024 *Lessons from the Trenches on Reproducible Evaluation of Language Models*; Miller 2024 *Adding Error Bars to Evals*; LMArena's style-control write-up; Singh et al. 2025 *The Leaderboard Illusion*.
  *Verification:* every lead above is recalled, not checked — resolve each by arXiv title search and read the abstract before writing the sentence (LEARNINGS, "Stop recalling ids", "Read the abstract").

  → done 2026-12-16: Every listed claim now cites its source, each found by
  title through the arXiv API with its abstract read. M09: Gao, Schulman &
  Hilton. M10: Turpin et al. and Lanham et al. in the concept and the trap,
  and self-consistency. The RLVR question moves to M22 as Yue et al. against
  ProRL. M16: Tam et al. against .txt's response, presented as contested. M17:
  Scaling Monosemanticity, Circuit Tracing and the biology paper (including
  its attention blind spot), activation addition, and Makelov et al. on
  illusions. M18: CaMeL with its 77%/84% AgentDojo numbers, Willison's
  dual-LLM pattern, and Nasr et al.'s adaptive attacks. M15: Cemri et al.,
  Cognition's post and Anthropic's multi-agent post, with its 15× token cost.
  M07: Zheng et al., Alzahrani et al., Biderman et al., Miller, LMSYS's
  style-control post and The Leaderboard Illusion. Representation engineering
  was not added; activation addition carries the steering claim.
- **LLM-04 · P1 · coverage · M07 is under-sourced for "the hardest problem here".** Two papers (HELM, MT-Bench), two leaderboards, a harness, a book chapter and R-105 ACL Anthology — the last is a seat-filler citation whose only job is to give R-105 a back-reference. Fix with LLM-03's evaluation leads; cite R-105 from M22 or drop it.

  → 2026-12-16, after the brief changed: R-105 can no longer be parked: it
  gets a specific instruction in M22 or comes off the page (X-06).

  → done 2026-12-16: M07 now cites the evaluation papers listed under LLM-03
  and CS336's evaluation lecture. ACL Anthology (a seat-filler citation) and
  ICLR (a venue) are removed.
- **LLM-05 · P1 · coverage · Long-horizon agent reliability lacks its central empirical frame.** M15 gives the 0.95¹⁰ compounding arithmetic and M22 asks "whether per-step reliability improves enough", but neither names METR's task-time-horizon measurement (Kwa et al. 2025, *Measuring AI Ability to Complete Long Tasks*) or its critiques, and "several widely reported advances did not transfer" (M22) names no example (lead: METR's 2025 randomised study of experienced open-source developers). Also absent: context engineering/compaction as a named practice, and computer-use agents with their benchmarks (OSWorld, τ-bench). *Action:* extend M15's failure section and M22; name things.

  → done 2026-12-16: M15 now names the METR time-horizon measure, context
  engineering (Anthropic's September 2025 guide), OSWorld and τ-bench with
  pass^k. M22 is rewritten as four disagreements with dated sources on both
  sides, what would count against each, and a settling experiment: diffusion
  against autoregression for text (the AI-05 conclusion mirrored word for
  word), RLVR eliciting or adding, agent reliability (METR horizons against
  METR's July 2025 developer trial: 19% slower), and chain-of-thought
  legibility (monitorability position paper against latent reasoning). Data
  and architecture point to the deep-learning page.
- **LLM-06 · P2 · coverage · M14 teaches named techniques without sources.** Late chunking, contextual chunk headers, HyDE, reciprocal rank fusion, graph-based retrieval and cross-encoder reranking are all in Concepts; Work-through has four papers from 2020–2024 and Ragas. *Leads:* Anthropic *Contextual Retrieval* (2024), Gao et al. HyDE (2022), Cormack et al. RRF (2009), Edge et al. GraphRAG (2024), Khattab & Zaharia ColBERT (2020), MTEB (Muennighoff et al. 2022) as the embedding benchmark the module never mentions, and one IR text (Manning, Raghavan & Schütze is free online) so that `#next`'s "fifty years of literature" has an entry point.

  → done 2026-12-16: M14 now sources every named technique: contextual
  retrieval (49%/67% failure reduction, from Anthropic's post), late chunking,
  HyDE, reciprocal rank fusion (Cormack et al. 2009, with k = 60), GraphRAG,
  ColBERT and MTEB. Introduction to Information Retrieval is added as the IR
  entry point; its site refused this session's checks, so the note carries a
  bracket and Crossref confirms the book.
- **LLM-07 · P2 · coverage · M04 (pretraining data) is the thinnest module relative to its own claim.** It opens "the single largest lever" and has 265 words of concepts. Unnamed where names exist: the extraction and language-ID tools the pipeline uses, DCLM / DataComp-LM as the controlled benchmark for filtering decisions, Dolma or *What's In My Big Data?* for corpus auditing, and the "code in the mixture improves reasoning" claim has no source. The line "litigation ongoing in several jurisdictions" is a dead bullet by the depth bar — name the rulings that have actually landed (leads: *Bartz v. Anthropic* and *Kadrey v. Meta* fair-use rulings and the Anthropic settlement, 2025; *Thomson Reuters v. Ross*, 2025; *Getty v. Stability AI* (UK), 2025; *NYT v. OpenAI* status) and date the sentence. Coordinate with AI-05 M21, which has the same exposure.

  → done 2026-12-16: M04 names DataComp-LM, Dolma, What's In My Big Data? and
  Aryabumi et al. for the code-in-the-mixture claim. The dead litigation
  bullet is replaced by rulings read from the documents themselves: Bartz v.
  Anthropic (order of 23 June 2025, from the docket), the $1.5 billion
  settlement (final approval 20 July 2026, from the court-approved notice),
  Kadrey v. Meta (order of 25 June 2025), and Thomson Reuters v. Ross in the
  Third Circuit (opinion filed 29 September 2026). The UK case links to AI-05
  M21, which owns it. NYT v. OpenAI is not named, because its status could not
  be confirmed from a primary source. Extraction and language-ID tools are
  covered through DCLM rather than named individually.
- **LLM-08 · P2 · coverage · M21 (serving economics) has no economics source.** Four citations: an inference-systems paper, the vLLM docs, an agents essay and a newsletter. *Leads:* a provider's prompt-caching and batch-pricing documentation (as Reference), Epoch AI's analyses of inference price trends, Artificial Analysis as the live price/latency tracker (Communities or Tools). State the date on any price ratio.

  → done 2026-12-16: M21 now cites Anthropic's prompt-caching docs (1.25×
  write, 0.1× read, dated 2026-12), OpenAI's Batch API docs (half price,
  24-hour window), Epoch AI's March 2025 price-trend analysis (9× to 900× a
  year) and Artificial Analysis as the live tracker.
- **LLM-09 · P2 · coverage · Small omissions worth one concept bullet each.** (a) Text watermarking as a decoding-time intervention (Kirchenbauer et al. 2023; SynthID-Text, *Nature* 2024) — fits M16, and AI-05 M21 already covers the image side. (b) Latent / non-verbal reasoning and chain-of-thought *monitorability* as an explicit open question in M10 (leads: Coconut, Hao et al. 2024; the 2025 multi-lab *Chain of Thought Monitorability* position paper). (c) Continual learning / persistent memory as a named M22 disagreement. (d) M12's "harder benchmarks requiring aggregation" names none (leads: NoLiMa, BABILong, ∞Bench, Chroma's *Context Rot* report). (e) M03 names multi-head latent attention and MoE routing but cites no MoE or MLA source (cross-link AI-03 M10 rather than duplicate).

  → done in part 2026-12-16: (a) Text watermarking goes into M16: Kirchenbauer
  et al. and SynthID-Text (Nature 2024, about 20 million live responses). (b)
  Coconut and the monitorability paper go into M10 and M22. (c) Not done: no
  pair of primary sources was found that states both sides of a
  continual-learning disagreement, so it is not on M22. (d) M12 names
  BABILong, NoLiMa and Chroma's Context Rot. (e) M03 cites DeepSeek-V2 for
  multi-head latent attention, adds a visual MoE guide, and leaves MoE routing
  to the deep-learning page.
- **LLM-10 · P2 · staleness · Undated "current" claims.** Bylines "current offering" on R-06, R-10, R-78, R-100 hide the year — say which offering's recordings and assignments were verified. R-102's byline "LMSYS" predates LMArena becoming a separate company (2025) and possibly a later rename — check name and URL. Prose anchors that will rot silently: hero "changed in the last eighteen months"; M09 "now the dominant on-policy method", "the current consensus pipeline"; M11 "now supported across the major open serving stacks"; M12 "two thousand tokens to a million in five years". Rewrite each as a dated statement.

  → done 2026-12-16: Bylines now name what was checked: CS336 and its
  assignments (Spring 2026), CS224N (Winter 2026), CS25 (V6, checked
  2026-12-16), and Arena with its rename. The hero sentence and fifteen
  undated 'now', 'current' and 'standard' claims carry dates — M09's GRPO and
  pipeline claims, M11's disaggregation (now sourced to DistServe), M12's
  context growth (GPT-3 2020 to Gemini 1.5 2024), M05's overtraining (quoted
  from the Llama 3 paper) and the rest.
- **LLM-11 · P2 · tags · Core is on 60 of 107 resources**, including R-107 (the ICLR conference) and R-92 (a tokenizer playground). The brief reserves it for "the handful that carry the syllabus". Cut to the 12–20 a reader should actually block out time for.

  → 2026-12-16, after the brief changed: the brief's figure is about one entry
  in ten — about 11 here, not 12–20 — and R-107, a venue, cannot be Core
  (X-07).

  → done 2026-12-16: Core goes from 58 to 18 of 183, all on the
  working-knowledge route. No venue or feed is Core.
- **LLM-12 · P3 · structure.** `#about` is 235 words against a 120–200 contract; `#mastery` has 20 items against "~10". Neither is wrong on its face (the mastery list maps one item per module, which is defensible) — decide the contract rather than trimming blindly; see X-12.

  → 2026-12-16, after the brief changed: withdrawn. The contract was changed
  to floors and this page meets them (X-12).
- **LLM-13 · P3 · books.** Five books, one of which (R-05) is the deep-learning text cited for a prerequisite refresher. Leads if the group is searched: Alammar & Grootendorst *Hands-On Large Language Models* (2024); Xiao & Zhu *Foundations of Large Language Models* (arXiv, 2025, free); an IR text per LLM-06.

  → done 2026-12-16: Books gain Hands-On Large Language Models (Alammar &
  Grootendorst, 2024), Foundations of Large Language Models (Xiao & Zhu, free
  on arXiv) and Introduction to Information Retrieval, each assigned by a
  module.

### AI-05 · `generative-models-beyond-language` — Generative AI Beyond Language

**Overall.** M01–M12 (the mathematical lineage through flow matching, distillation and latent diffusion) are excellent and current, and this is the one AI page whose Talks group is done properly — fourteen specific videos, each cited by the module that needs it. Use it as the model when fixing AI-03 and AI-04. The problem is the back half: M13–M17, M21 and M22 describe the field as it stood in 2022–early 2024. The page is dated 2026-12-07 and its newest primary paper is from 2024; a grep for a dozen 2024–2026 landmarks returns nothing.

- **GEN-01 · P1 · staleness · Autoregressive and unified image generation is taught as defeated; it came back.** M02's checkpoint asks the reader to "explain why autoregressive image models were displaced"; M13 offers three system architectures (latent diffusion, cascaded pixel-space, unCLIP — all 2022); M22 lists "unified multimodal generation" as an open frontier question. Since 2024 the visual-autoregressive line (leads: Tian et al. 2024 *Visual Autoregressive Modeling: Scalable Image Generation via Next-Scale Prediction*; Li et al. 2024 *Autoregressive Image Generation without Vector Quantization*) and image generation native to multimodal language models (leads: Chameleon and Transfusion, 2024; the 2025 GPT-4o and Gemini image-generation releases; open instruction-editing models such as FLUX.1 Kontext and Qwen-Image) changed both the taxonomy and the product — instruction-based editing inside a multimodal model is now the dominant interface, which also dates M18's inversion-first framing. *Action:* add the fourth system architecture to M13, rewrite M02's "where autoregression still wins" and its checkpoint, move unified generation in M22 from "open question" to "shipped; here is what remains open", and add a sentence in M18. *Verify* every name and date by search; read abstracts before characterising results.

  → done 2026-12-16: M02 now teaches the 2024 return of autoregressive image
  generation (VAR, MAR) and its checkpoint asks where it came back; M13 gains
  a fourth system architecture — image generation native to a multimodal model
  (Chameleon, Transfusion, 4o image generation) — with FLUX.1 Kontext for
  instruction editing, read in M18, whose inversion bullet is dated; M22's
  unified-generation question is rewritten as a disagreement over one model or
  two (Transfusion and BAGEL against Janus and Kontext). Qwen-Image was not
  added: the Kontext paper covers open instruction editing.
- **GEN-02 · P1 · staleness · M22's headline frontier item is two years behind.** Discrete diffusion for text is "the live one to watch" on this page and on AI-04, and it is sourced to SEDD (2023) and a 2023 blog post "written before discrete diffusion worked". Missing: masked-diffusion language models (leads: Sahoo et al. 2024 *Simple and Effective Masked Diffusion Language Models*; Nie et al. 2025 *Large Language Diffusion Models* (LLaDA)) and the commercial systems released in 2025 (Inception's Mercury; Google's Gemini Diffusion). "Not yet clearly better at scale" needs re-testing against those. Whatever is concluded here must be mirrored in AI-04 M22.

  → done 2026-12-16: M22 is rewritten as five named disagreements, each with
  dated sources on both sides, what would count against each, and a settling
  experiment. The first is diffusion against autoregression for text: MDLM,
  LLaDA, the data-constrained scaling result, Mercury and Gemini Diffusion on
  one side; the 16× pre-training gap, Gemini Diffusion's own GPQA and Global
  MMLU numbers, and LLaDA2.0's conversion from an autoregressive model on the
  other. Conclusion: not settled as of 2026-12 — diffusion wins on decoding
  speed and repeated data, autoregression on knowledge and reasoning per unit
  of training compute. The mirror into AI-04 M22 is done under LLM-05.
- **GEN-03 · P1 · staleness · M14 (video) stops at the Sora technical report.** Nothing open-weights is cited (leads: CogVideoX, HunyuanVideo, Wan, LTX-Video), the most detailed published description of a large video system is absent (lead: Meta's *Movie Gen* paper, 2024), joint audio–video generation is not mentioned (leads: Veo 3 and Sora 2, 2025), and the "video models as zero-shot reasoners" claim (lead: Wiedemer et al. 2025) is exactly the sort of contested result the module's world-model section exists to weigh. AI-06 owns interactivity and causality; this module still has to be current on generation itself.

  → done 2026-12-16: M14 gains 'What shipped after the Sora report': Movie
  Gen, HunyuanVideo and Wan (open weights), Sora 2 with joint audio, and
  Wiedemer et al. weighed against Kang et al.'s out-of-distribution physics
  result, with the world-models page linked as owner. CogVideoX and LTX-Video
  were not added; HunyuanVideo and Wan cover open-weights video.
- **GEN-04 · P1 · coverage · M21 omits the central fact about its own example dataset.** LAION-5B is cited twice (R-40 paper, R-104 release page) as the thing to "reread for what is actually in an open training set". The dataset was withdrawn in December 2023 after the Stanford Internet Observatory found CSAM links in it, and re-released as Re-LAION-5B in 2024. A module titled "memorisation, provenance and misuse" cannot leave that out, and the practice exercise ("search for near-duplicates against the training images") needs to say which release. Also: R-40 and R-104 are near-duplicates filed in two groups; "several jurisdictions where this is actively litigated" and "invisible watermarking" name nothing (leads: *Getty v. Stability AI* (UK, 2025), *Andersen v. Stability AI*, the studios' suit against Midjourney (2025), the US Copyright Office's 2025 reports on generative AI, EU AI Act Article 50 transparency duties; SynthID, Stable Signature, Tree-Ring watermarks; the US TAKE IT DOWN Act for the non-consensual-imagery bullet). R-100 pins C2PA spec 2.1 — check the current version. Coordinate the legal paragraph with LLM-07.

  → done 2026-12-16: M21 now states the LAION-5B withdrawal (Stanford Internet
  Observatory report, December 2023) and the Re-LAION-5B re-release (August
  2024), which replaces the old release page, so the R-40/R-104 duplicate is
  gone. The practice names the release to use. Named law: Getty v Stability AI
  [2025] EWHC 2863 (Ch), read from the judgment itself; the US Copyright
  Office report, Part 3; AI Act Article 50; the Digital Omnibus (Regulation
  (EU) 2026/1744), with its 2 December 2026 marking deadline for existing
  generators and its new prohibition on generating non-consensual intimate
  imagery; and the TAKE IT DOWN Act (Public Law 119-12). Named watermarks:
  Stable Signature, Tree-Ring and SynthID, plus Zhao et al.'s regeneration
  attack and the WAVES benchmark; the trap now says which kind of watermark
  the attack removes. C2PA moves to spec 2.5 with soft bindings. Andersen v.
  Stability and Disney/Universal v. Midjourney are named with filing dates
  only, because their status could not be confirmed from a primary source.
- **GEN-05 · P1 · coverage · M17 predates AlphaFold 3.** The module frames structure prediction as "the forward problem… solved" by AlphaFold 2 (R-52) and diffusion as the inverse-design tool. AlphaFold 3 (2024) made the structure predictor itself a diffusion model over all-atom complexes — the single most relevant development for this page — and it is not mentioned. Also unnamed: ProteinMPNN (the module describes "the inverse-folding step" without it), the open AF3-class models (Boltz, Chai), ESM3, RFdiffusion's all-atom successors, and for "crystal structures, materials" MatterGen (*Nature* 2025). The module's best line — "generative models are proposal distributions, and the verifier is what makes them useful" — should be tested against the 2025–2026 experimental record, not left on 2023 evidence.

  → done 2026-12-16: M17 now opens with AlphaFold 3 as a diffusion model over
  all-atom complexes, and names ProteinMPNN, RoseTTAFold All-Atom, ESM3 and
  MatterGen, each with its primary paper. The verifier line is now tested against
  the 2025 record: RFdiffusion-designed antibodies (Bennett et al., Nature, November 2025) worked, after
  yeast-display screening of many designs. Boltz-1 and Chai-1 are not added;
  AlphaFold 3 carries the point, and the Chai-1 record could not be found by
  DOI.
- **GEN-06 · P2 · accuracy · Three statements to tighten.**
  - M01 says a likelihood-trained model "puts mass… between modes, which is why likelihood-based samples look blurry", and M03's trap then correctly attributes blur to the fixed-variance Gaussian likelihood ("not a fixable bug, a consequence of the likelihood choice"). M01 over-generalises: autoregressive and flow models are likelihood-trained and not blurry. Make M01 agree with M03.
  - M05: "The original objective minimises the Jensen–Shannon divergence, which is mode-seeking — the reverse-KL asymmetry from M01". JS is symmetric. The mode-seeking reading belongs to the non-saturating generator loss (Arjovsky & Bottou 2017 decompose it into a reverse-KL term minus a JS term) and to the game dynamics. Reword, and cite that paper — it is the source for the claim and for the disjoint-support argument the WGAN bullet relies on.
  - M07: "uniform weighting over-weights the easy high-noise steps". Check the direction against Hang et al. 2023 (min-SNR) and Choi et al. 2022 (P2 weighting): both argue the unweighted ε-loss over-emphasises *low*-noise, high-SNR steps. If so the bullet is reversed.
  - M01 also carries two different "trilemmas": the why-line (exact likelihood / fast sampling / unconstrained architecture) and the concept bullet (quality / coverage / speed — Xiao et al. 2021). Name them as two things or pick one.

  → done 2026-12-16: all four, each checked against its source. M01 no longer
  says likelihood training makes samples blurry: it explains the mode-covering
  asymmetry, says the blur comes from an inflexible likelihood (M03's
  fixed-variance Gaussian), and notes that autoregressive and flow models are
  likelihood-trained and sharp. M05 now says Jensen–Shannon is symmetric and
  puts the mode-seeking behaviour where Arjovsky and Bottou's Theorem 2.5 puts
  it — the non-saturating −log D loss follows the gradient of KL(model ‖ data)
  − 2 JSD; that paper is added and cited from M05. M07's weighting bullet was
  reversed: the plain ε-loss weights the clean-image error by SNR and
  concentrates on the low-noise steps, which min-SNR-γ clamps (its paper: "to
  avoid the model focusing too much on small noise levels") and P2 all but
  removes ("minimal weights to the unnecessary clean-up stage"); both papers
  are added and cited from M07. The two trilemmas are now named as two, the
  second attributed to Xiao, Kreis and Vahdat, whose paper is added and cited
  from M01.
- **GEN-07 · P2 · staleness · M12 and M16 each miss a recent turn.** M12 presents the VAE latent as settled with *Simple Diffusion* as the lone dissent; 2024–2025 work on aligning or replacing the latent with pretrained representation spaces (leads: REPA, Yu et al. 2024; representation autoencoders, 2025) and the pixel-space revival (lead: Li & He 2025, *Back to Basics: Let Denoising Generative Models Denoise*) reopen it — a natural M22 disagreement. M16 calls score distillation "the module's centrepiece" and feed-forward 3D "now competitive"; by 2025 native 3D latent generators (leads: LRM 2023; TRELLIS 2024; Hunyuan3D-2) had largely replaced SDS in practice, multi-view diffusion is named without a source (Zero-1-to-3, MVDream), and feed-forward reconstruction (DUSt3R, VGGT) changed the "reconstruction is more mature" side. Keep SDS — the "generative model as a loss" idea transfers — but say plainly it is no longer how assets are made.

  → done 2026-12-16: M12 gains 'The latent, reopened (2024–25)': REPA,
  representation autoencoders and Li & He's pixel-space Back to Basics,
  carried into M22 as a disagreement. M16's score-distillation bullet is
  renamed, and the module now says plainly that native 3D generators (LRM,
  TRELLIS) replaced it in practice by 2025. Multi-view diffusion is sourced
  (Zero-1-to-3, MVDream) and feed-forward reconstruction (DUSt3R, VGGT) is
  added. Hunyuan3D-2 was not added; TRELLIS covers native 3D latents.
- **GEN-08 · P2 · coverage · M15 (audio) names families without members.** "Diffusion and flow-matching TTS", "the semantic/acoustic token split" and music generation have no sources (leads: SoundStream; AudioLM; Voicebox or F5-TTS; MusicGen; Stable Audio), full-duplex speech-to-speech models (lead: Moshi, 2024) are absent, and "the near-total absence of licensed training data at scale" should be re-checked against the 2025 label–generator licensing settlements. Note with DL-05 that *recognition* (ASR) has no home in the library.

  → done 2026-12-16: M15 now names its families' members: SoundStream and
  AudioLM for the semantic/acoustic token split, F5-TTS for flow-matching TTS,
  MusicGen for music, and Moshi for full-duplex speech. The licensing sentence
  is re-checked against the 2025 settlements (Universal and Warner with Udio,
  Warner with Suno), sourced to Music Business Worldwide. Stable Audio was not
  added. Recognition (ASR) is handled under DL-05.
- **GEN-09 · P2 · coverage · M20's argument stops one step short.** It establishes that FID's Inception feature space is the problem and then cites nothing that replaces the features (leads: Stein et al. 2023 *Exposing Flaws of Generative Model Evaluation Metrics*, FD-DINOv2; Jayasumana et al. 2024 *Rethinking FID*, CMMD). "The arena format" is mentioned with no pointer to a live image arena.

  → done 2026-12-16: M20 now cites the feature replacements: Stein et al. 2023
  (FD-DINOv2, with its human study) and Jayasumana et al. 2024 (CMMD). The
  arena format is described with its biases. No live image arena is linked,
  because none could be confirmed as one stable page rather than a feed.
- **GEN-10 · P2 · resources.** Books 5 (two are prerequisites from other pages; leads: Murphy *Probabilistic Machine Learning: Advanced Topics* part IV, free; Bishop & Bishop's diffusion chapter; Chan *Tutorial on Diffusion Models for Imaging and Vision*, arXiv 2024; Lai, Song et al. *The Principles of Diffusion Models*, arXiv 2025 — the monograph behind R-08). Courses 4, one of which (R-08) is a tutorial. Core is on 59 of 124. R-117 "CS236 lecture notes" sits under Practice; it is Reference. R-06/R-07/R-09/R-111/R-116 say "current offering".

  → done 2026-12-16: Books go from 5 to 9: The Principles of Diffusion Models
  (Lai, Song et al., 2025), Murphy's Advanced Topics (Part IV), Bishop &
  Bishop, and Chan's tutorial, each assigned by a module. CS236 lecture notes
  move to Reference. Every 'current offering' byline now names the offering
  checked (MIT 6.S184 IAP 2026, CS236 Fall 2023, CMU 10-799 Spring 2026), and
  maintained tools read 'ongoing, checked 2026-12-16'. Core goes from 59 to 18
  of 192, all from the working-knowledge route.
- **GEN-11 · P3 · seat-filler citations.** M01 → R-122 ("skim the top-level categories"), M12 → R-123 (a forum: "search before you post"), M19 → R-110 (Spaces) exist to give a Communities/Tools entry a back-reference. They are harmless individually; M12 already has nine better items. Prefer citing these from M22 or the group intro.

  → 2026-12-16, after the brief changed: the group intro is no longer
  available as a home (X-06). M22 with a specific instruction, or remove the
  entry.

  → done 2026-12-16: Awesome Diffusion Models moves from M01 to M22, with an
  instruction to find what was published on one disagreement after this page's
  newest source. Hugging Face forums (M12), Hugging Face Spaces (M19) and the
  CVPR home page (a venue as reading) are removed. The arXiv listing's row now
  says what to search for.

### AI-06 · `world-models` — World Models

**Overall.** The strongest page in the library and the one to imitate: every claim about a recent system is hedged to what its source says, vendor numbers are labelled as vendor numbers, Core is on 19 of 190 entries, every video is a specific talk, and M10/M17/M18 teach the reader to distrust the field's own evidence. It is eight days old, so little is stale. The findings are small, with one structural exception.

- **WM-01 · P1 · structure · The page refers to "Parts" the reader never sees.** Prose and resource notes say "Part II", "Part III" and "Part V" eight times (M03 "which organise Part II", M08 "Part III scales up", M09, M17 "every application in Part V", M18, R-168's note, R-189's citation). No Part is defined anywhere on the page — the rail is one flat list of 22 modules and there are no Part headings. The grouping exists only in the session's planning notes (`memory/2026-12-07.md`). *Action:* either introduce the Parts visibly (see X-11 — this page is the clearest case for grouping the rail: the four lineages are the page's thesis and the rail hides them) or replace each "Part N" with module ranges.

  → 2026-12-16, after the brief changed: the brief now has the rule (*Parts*,
  under the page contract), and the fix needs no stylesheet change: name the
  five parts and their modules in `#paths` and keep the eight references.
  Grouping the rail as well still waits on X-11.

  → done 2026-12-16: `#paths` now opens by naming the five parts and their
  modules — Part I Foundations (M01–M03), Part II The RL lineage (M04–M10),
  Part III Other lineages (M11–M16), Part IV Evaluation and theory (M17–M18),
  Part V Applications (M19–M22) — which is where the eight existing references
  already pointed, and the rail is grouped under the same labels (X-11).
- **WM-02 · P2 · sourcing · M19's central comparison cites only one side.** "World-action models against vision-language-action models" is called "the central live comparison", and the module cites three WAM papers, a WAM tutorial and a robustness study — but no VLA paper. A reader cannot check what a VLA is from this page (grep: no RT-2, OpenVLA or π0 anywhere). *Action:* add one or two canonical VLA sources (leads: Brohan et al. 2023 RT-2; Kim et al. 2024 OpenVLA; Black et al. 2024 π0) and whichever VLA the robustness study (R-106) actually used as its baseline.

  → done 2026-12-16: M19 now cites the VLA side: RT-2 (2023), OpenVLA (2024)
  and π0 (RSS 2025). The robustness study's strongest VLA baseline is named as
  π0.5, read from the study itself.
- **WM-03 · P2 · coverage · M20 names the open-loop failure and the non-reactive middle ground but not the reactive closed-loop simulators.** "The remaining limit is that other road users do not react" — the systems built to remove that limit (leads: Waymax; nuPlan's reactive agents; CARLA-based closed-loop benchmarks such as Bench2Drive) are not named, so the evaluation ladder the module builds stops one rung short.

  → done 2026-12-16: M20 gains the reactive closed-loop rung: nuPlan (2021),
  Waymax (2023) and Bench2Drive (NeurIPS 2024), each cited.
- **WM-04 · P2 · maintenance · Schedule a re-check rather than an edit.** These sentences were true on 2026-12-07 and are the ones that will go stale first: M14 Genie 4's "stated limits"; M19 "Runway's Praxis-1… benchmark numbers are the vendor's own" and "Cosmos 3 (2026)"; M20 GAIA-4 and the Waymo World Model; M21 "ARC-AGI-3… frontier AI systems scored below 1% at launch" and SIMA 2 as "an initial step"; M22 "the comparisons do not exist yet". When any is revisited, look specifically for independent replications of the vendor-reported results — the page's own M17 standard. `wayve.ai` (R-157, R-158) still answers 520 and Meta's blog (R-145) 400; the brackets are in place.

  → checked 2026-12-16, page was right: Nothing edited, as the item asks. The
  listed sentences (Genie 4, Praxis-1, Cosmos 3, GAIA-4, the Waymo World
  Model, ARC-AGI-3, SIMA 2, M22's missing comparisons) go to the session log's
  re-check list for the page's next refresh. The wayve.ai and Meta brackets
  stay in place.
- **WM-05 · P3 · thin module.** M09 (exploration by disagreement and offline pessimism) is the shortest module (607 words, five citations, no talk) and the page itself calls it skippable. COMBO is taught and not cited; R-49 (Levine et al.'s offline-RL tutorial) could carry it. Not urgent.

  → done in part 2026-12-16: COMBO is now cited from M09 (Yu et al., NeurIPS
  2021). M09 still has no talk.
- **WM-06 · P3 · byline years.** Thirteen bylines use venue year where arXiv says a year earlier (see the link section). Harmless; make it a stated convention.

  → done 2026-12-16: Made a stated convention: the brief's Dates rule now says
  a paper's year is its venue's year when it has one and its first arXiv year
  otherwise.
- **WM-07 · P3 · `#mastery` has 14 items for 22 modules** — nothing checks M08, M09, M15, M16 (probes versus coherence), M19, M20 or M21. Given the page's own emphasis, at least the probe/coherence distinction (M16) and open-loop versus closed-loop (M17/M20) deserve a line.

  → done in part 2026-12-16: Two mastery lines added: probe versus coherence
  (M16), and open-loop versus closed-loop evaluation (M17/M20). The list is
  now 16 for 22 modules; M08, M09 and M21 still have none.

- **WM-08 · P2 · notes · A quarter of the resource notes describe the paper instead of guiding the reader.** Median note length here is 25 words against 40–52 on every other page, and 47 of 190 notes are under 20 words — for example R-103 "UniPi: plan as text-conditioned video, act with an inverse dynamics model", R-46, R-58, R-110. The brief asks each note to say "what it's good for, what it assumes, and which parts to read". The module Work-through lines often carry the reading instruction ("Sections 3 and 4", "the bottleneck design"), so the information exists on the page; a reader arriving in `#resources` from a search does not see it. Lengthen the short notes, starting with the Papers group.

  → done in part 2026-12-16: Only the four named notes are rewritten (UniPi,
  Diffuser, V-JEPA, GAIA-2) to say what each is good for, what it assumes and
  what to read; the new VLA and driving entries carry full notes too. The
  other roughly 40 short notes are not done and stay open for the page's next
  refresh.

### CS-01 · `blockchain-systems` — Blockchain Systems

**Overall.** The conceptual spine is excellent and durable: Sybil resistance separated from fork choice (M01), policy versus consensus (M03), the Backbone properties (M04), accountable safety (M06), "availability is a third property" (M14). The page also models the right habit — it repeatedly tells the reader "check the current table rather than trusting this sentence". The trouble is that the page carries a 2026-12-07 date from an hours-only fix, while its substance was last researched on 2026-08-06 and parts of it describe 2022–2024. It is the page with the most checking owed.

- **BS-01 · P1 · staleness · Every forward-looking Ethereum statement needs re-verifying against December 2026.** M16: "ePBS… headliner of the Glamsterdam upgrade, targeted for late 2026 — check the current status". M21 lists Glamsterdam as upcoming "with FOCIL pushed to the following upgrade" (unnamed). M22's trap uses the same items. Establish from the specs and the EF blog: did Glamsterdam activate, when, and with what; what the following upgrade is called and contains; whether slot-time or gas-limit changes shipped. Then sweep M07 ("12-second slots"), M08, M14 (blob counts after the blob-parameter-only forks), M16, M20, M21 and M22 in one pass. M22's "Beam Chain redesign discussion" and R-63 should be checked against the later "lean" consensus roadmap naming.

  → done 2026-12-16: re-verified against primary sources on 2026-12-16.
  Glamsterdam (ePBS EIP-7732, block-level access lists EIP-7928, gas
  repricing) ran on Sepolia from 2026-10-06 and on Hoodi from 2026-12-15, with
  mainnet pencilled in for 2027-01-26 (EF testnet announcement; ACDE #250).
  FOCIL was chosen in April 2026 as Hegotá's consensus headliner (EF
  Checkpoint #9) and in December 2026 put in doubt when client teams moved to
  strip Hegotá to a minimal post-quantum fork. Mainnet still runs 12-second
  slots, a 60M gas limit and a 14/21 blob target/maximum — read directly from
  a node's eth_config, not recalled. M14, M16, M21 and M23 now say so with
  dates; the Beam Chain references became the lean Ethereum programme
  (ethereum.org security roadmap, ZK Podcast episode). The Beam Chain
  keynote's link, which pointed at a speaker page, now points at the archived
  talk.
- **BS-02 · P1 · staleness · M15 and M22 predate general-purpose zkVMs and real-time proving.** M15's zkEVM section is the 2022 Type 1–4 taxonomy; "zkVM" and "RISC-V" do not appear on the page, and M22 treats real-time proving of L1 blocks as a hypothetical ("if… becomes cheap enough"). By 2025 the dominant architecture was a RISC-V zkVM over a small-field STARK with recursion and a final SNARK wrap, several teams had demonstrated near-real-time proving of mainnet blocks, and the Ethereum Foundation had published targets and a plan for proofs at L1. *Action:* add the zkVM architecture, small-field provers and proof-security levels to M15 (leads: SP1, RISC Zero, Jolt/Lasso, Plonky3, Binius; the EF's real-time-proving definition and its L1-zkEVM roadmap posts) and rewrite M22's "proving as an industry" from the measured state. Verify every claim; this area moves monthly.

  → done 2026-12-16: M15 gains the zkVM architecture (RISC-V, small-field
  STARK, recursion, SNARK wrap) and the EF's July 2025 real-time-proving
  definition, sourced to its post, with Ethproofs as the live check; M23's
  proving disagreement is rewritten from the measured state (ethereum.org's
  zkEVM roadmap page: active research, in no client as of 2026-12). Named
  teams beyond the definition (SP1, RISC Zero) are mentioned only through the
  sources; no proving-time figures were added because Ethproofs is the place
  to read them.
- **BS-03 · P1 · accuracy and staleness · M17's descriptions of Sui and Solana are out of date, and M06 contradicts M17.** M06 says "Libra/Diem, Aptos and Sui all descend from HotStuff"; M17 says Sui uses "Narwhal for mempool, Bullshark for ordering" (a DAG protocol, not a HotStuff descendant) — the page disagrees with itself — and Sui replaced Narwhal/Bullshark with Mysticeti in 2024. For Solana, M17 teaches Proof of History under Tower BFT; a replacement consensus (Alpenglow) was approved by validator governance in 2025, and a second independent validator client (Firedancer) changes the client-diversity picture M20 discusses only for Ethereum. Also missing from "the same problem, four different answers": the fifth answer, parallelising the EVM itself (lead: Monad's optimistic execution), and Ethereum's own block-level access lists — M21 names them as a Glamsterdam item, and they are precisely "Ethereum reintroducing explicit read/write sets", the thesis sentence of M03 and M17. Make that connection explicit.

  → done 2026-12-16: M06 no longer says Sui descends from HotStuff; M17 now
  says Sui launched on Narwhal/Bullshark and moved to Mysticeti in mid-2024
  (the Mysticeti paper, added), that Alpenglow's Votor replaced Tower BFT on
  mainnet in October 2026 with Rotor unscheduled (Anza's announcement, added;
  solana.com's status page answered 429 and was not cited), that Firedancer
  reached mainnet in December 2025, and adds a fifth answer — parallelising
  the EVM itself — with Monad (mainnet November 2025, its docs added) and
  Ethereum's block-level access lists, tied back to M03's read/write sets. The
  module title now says five answers. Firedancer stake shares were not added:
  trackers disagreed.
- **BS-04 · P1 · staleness · The exploit and incident record stops in 2022.** M12 and M18 name The DAO, Parity, bZx, Harvest, Ronin, Wormhole, Nomad, Poly. M12 asserts "most 'hacks' of large protocols in the last few years were key compromises, not contract bugs" and names none. Leads, each of which sharpens an existing bullet: Bybit, February 2025 (the largest theft on record, via a compromised signing interface — the canonical case for the privileged-role bullet); Euler 2023 and Balancer v2 2025 (accounting and rounding — M12's "round in the protocol's favour"); the 2023 Vyper compiler re-entrancy-lock bug (M10 says Vyper "has had its own compiler-level exploits" without naming it); Radiant 2024 and Multichain 2023 (key custody); Cetus on Sui 2025 (an arithmetic bug in Move code, which qualifies M17's "a whole class of M12 bugs becomes a compile error" — and whose validator-coordinated freeze is an M21 question). M20's client-diversity evidence is "the 2016 Geth/Parity split, and the Prysm-dominance scares"; the real incidents since are better evidence (leads: the May 2023 finality stalls; the January 2024 Nethermind bug; the Holesky testnet failure during Pectra testing, February 2025; the Prysm incident after Fusaka, December 2025). M04 says selfish mining is "rarely observed" — check the August–September 2025 Monero reorgs attributed to a single pool, which may be the first sustained public instance.

  → done 2026-12-16: M12 now names Bybit (February 2025, a tampered signing
  interface, NCC Group's analysis added) and Balancer v2 (November 2025, a
  rounding error, Trail of Bits' analysis added); M10 names the July 2023
  Vyper compiler bug (the Vyper team's post-mortem added); M17 names Cetus
  (May 2025, a hand-written shift-overflow check Move does not guard, Cyfrin's
  analysis added) and the validator freeze that followed; M20 replaces the
  two-incident list with Holesky's Pectra non-finality (2025) and the
  Fusaka-day Prysm incident (2025-12-04, the client's own postmortem added);
  M04 adds the 2025 Qubic campaign on Monero (Lee and Kim, AFT 2026, added)
  and its checkpoint no longer says selfish mining is rarely observed. Not
  added: Euler 2023, Radiant, Multichain, the May 2023 finality stalls and the
  January 2024 Nethermind bug — each would need its own source and the module
  already carries the pattern.
- **BS-05 · P1 · staleness · M09 presents EOF as "the direction".** "Precompiles and the EOF direction… Read what problem it solves". EOF was scheduled for Fusaka and removed by core developers in April 2025; the later discussion moved to much larger proposals about the execution layer. As written the bullet teaches a cancelled feature as the roadmap. Reframe it as a worked example of an alternative that lost — it is a better M21 case study than most (a fully specified, implemented change voted out on scope and complexity) — and verify its current status.

  → done 2026-12-16: M09 now presents EOF as the alternative that lost —
  specified, implemented, scheduled for Fusaka, removed on 2025-04-28 — with a
  row to EIP-7607 through the EIPs index, and M21 uses it as the worked case
  of governance by scope.
- **BS-06 · P2 · coverage · Bitcoin after Taproot is absent.** The page's Bitcoin material ends at Taproot and full-RBF. Since then: inscriptions and the fee-market and policy fights they caused; the 2025 dispute over relay policy for data-carrying outputs, with a visible share of nodes moving to an alternative implementation — the largest Bitcoin governance conflict since the block size war and a direct application of M03's policy-versus-consensus distinction and M21's "who can veto" question; BitVM-style optimistic verification and the covenant-opcode debate (the Bitcoin counterpart to M13). `Knots`, `OP_RETURN`, `Ordinals`, `BitVM` and `OP_CAT` all return zero hits. M22's post-quantum paragraph should name the concrete Bitcoin proposals as well.

  → done 2026-12-16: a new module, M22 "Bitcoin after Taproot: inscriptions,
  relay policy, BitVM and the covenant debate" (≈9 h), placed before the
  frontier because it needs M03, M13 and M21; the frontier is now M23. Sources
  added: the Ordinal Theory Handbook, BRC-20: Hope or Hype (Wang and Yu,
  2023), Bitcoin Core 30.0's release notes (the -datacarriersize change, read
  directly), the BitVM paper (Linus, 2023) and the BitVM2 bridge paper (USENIX
  Security 2026); it also reads BIP-110 (closed), BIP-119 (draft), BIP-347
  (complete) and BIP-360 (draft) through the BIPs repository, statuses read
  from the files. Knots' node share was left as "a visible minority" because
  trackers disagreed by a factor of three. A mastery claim was added for it.
- **BS-07 · P2 · coverage · M19's legal paragraph names one case and its technology paragraph predates three launches.** "The developer-liability question is separate and still live in several jurisdictions" — name the prosecutions and their outcomes (leads: the Tornado Cash developer trials in the Netherlands and the US; the Samourai Wallet pleas and sentences, 2025). Technology: association-set pools went live on mainnet in 2025 (lead: Privacy Pools); a privacy-first L2 with client-side proving launched (lead: Aztec); Monero is replacing ring signatures with full-chain membership proofs, which changes the "anonymity set" description; and "undermined by low shielded-pool usage" should be re-checked against Zcash's 2025 shielded-supply figures.

  → done 2026-12-16: M19's legal paragraph now names the Pertsev conviction
  and appeal, Storm's August 2025 verdict and April 2027 retrial, and the
  Samourai sentences (DOJ release added), each dated; Privacy Pools (March
  2025) and Aztec's Ignition chain (November 2025) are added with sources. Not
  added: Monero's FCMP++ (no primary source for its status — only third-party
  reports of a stress-test network) and Zcash's 2025 shielded-supply figures
  (not found from a primary source).
- **BS-08 · P2 · coverage · M16 and M18 miss shipped infrastructure.** M16: TEE-based collaborative block building (lead: BuilderNet), preconfirmations as a new hop in the supply chain, and the 2023 relay exploit and the prosecution that followed — the concrete case for "relays… unpaid, unaccountable infrastructure". M18: "succinct proofs of consensus are the current route" should name a shipped instance (lead: the 2025 IBC release connecting to Ethereum with a ZK light client); restaking slashing went live in 2025, so "an unresolved argument, not a solved design" can now be tested against data. M13: Arbitrum's permissionless fraud-proof protocol (BoLD) and which rollups reached Stage 1 or 2 — and the tracker itself is now **ETHBEAT**, not L2Beat (see link section; the name appears in M13's prose).

  → done 2026-12-16: M16 adds BuilderNet (its launch post) and the
  relay-exploit prosecution through to the November 2026 acquittal; M18 adds
  IBC Eureka (April 2025, SP1 light client, permissioned relayers at launch)
  and EigenLayer's April 2025 slashing launch, each with its source; M13 adds
  Arbitrum's BoLD (February 2025, its documentation) and uses the ETHBEAT
  name. Preconfirmations were not added: no primary source read.
- **BS-09 · P2 · contract · Bracketed refusal notes are missing on twelve entries** (R-02–R-04, R-15, R-16, R-43, R-51, R-81–R-83, R-92, R-100) and R-06 (*The Blocksize War*) currently has no working home. R-101 `docs.circom.io` could not be reached. See the link section.

  → done 2026-12-16: the twelve refusals are bracketed (X-09). The Blocksize
  War's free serialisation and the book's site are both gone, so the entry now
  links its Open Library record and is tagged Paid. docs.circom.io still could
  not be reached (proxy 502 on two days) and its note says so, with the
  compiler repository named.
- **BS-10 · P2 · resources · Talks & video.** Eight entries: R-59 (Devcon Archive), R-60 (a YouTube channel), R-61 (a podcast feed) and R-64 (an archive) are collections; R-62 is the video half of course R-12. That leaves three specific talks (R-58, R-63, R-65). Twelve of 22 modules cite no talk or course (M05, M07–M09, M11–M13, M16–M20). M21 tells the reader to watch "one All Core Devs call in full" from R-60 — pick one. *Leads:* specific Devcon/Devconnect talks via `archive.devcon.org` on Gasper, PBS, statelessness and account abstraction; a16z crypto research seminars; Bitcoin Optech's recorded workshops; SBC (Science of Blockchain Conference) talks for M04–M07; a Paradigm or Flashbots MEV talk for M16. The 2026-08-06 learning about this group was applied (4 → 8) but stopped short of per-module coverage.

  → done in part 2026-12-16: the five non-talks are replaced by specific
  items: the ACDE #250 recording (for M21's "watch one call"), two ZK Podcast
  episodes (Ethproofs and zkVMs; lean Ethereum Part 1), Pieter Wuille's 2018
  Taproot talk (oEmbed-confirmed), and the Beam Chain keynote at its archive
  address; a FOCIL talk from Devcon SEA is added for M16. Modules citing no
  talk or course fall from twelve to nine; M05, M07–M09, M11–M12, M17–M18 and
  M20 still have none — searched for M16 and M21 only.
- **BS-11 · P3 · `#about` is 226 words; `#mastery` uses "I can…" where every other page uses "You can…".** Pick one voice library-wide.

  → 2026-12-16, after the brief changed: the `#about` half is withdrawn
  (X-12). The voice is decided — "You can…" — which is 16 claims to rewrite
  here.
- **BS-12 · P3 · frontier.** The 2025–26 wave of payment- and issuer-run chains is a live test of M06's "when you should not use a blockchain at all" and deserves a sentence in M22; coordinate with EF-01 M21.

  → done 2026-12-16: M23 gains a named disagreement on payment chains —
  Tempo's March 2026 mainnet as the case (DL News report added) — framed
  against M06's "when not to use a blockchain".

### EF-01 · `defi-and-onchain-economics` — DeFi, NFTs and On-Chain Economics

**Overall.** The most intellectually honest page in the library: M04 before M06 (microstructure before AMMs), LVR instead of "impermanent loss", the five-source yield decomposition in M14, and a final module that asks what replicated. Its mechanisms are durable. Its *cases* stop in 2023, its regulatory module describes the perimeter as of mid-2025, and it has the smallest and thinnest resource list in the library (80 entries; four groups of three or four).

- **DEFI-01 · P1 · staleness · M21 ("the perimeter, as it currently stands") describes a perimeter that has moved.** The securities section rests on *Ripple* and *LBRY* (2023) and calls the case law "genuinely mixed"; the US enforcement posture changed in 2025 (major exchange and issuer cases dismissed or settled, new agency statements on which activities fall outside securities law) and none of that is on the page. "The CLARITY Act… remains pending in the Senate. Check its status" and "agency rulemaking… has run behind [the GENIUS deadline]" are both instructions to the reader that the page should now carry out. Also absent: who else legislated (leads: Hong Kong's stablecoin regime, the UK regime, the end of MiCA's transitional period in 2026), and names for "a theory that has been advanced in litigation" (leads: *CFTC v. Ooki DAO*; *Samuels v. Lido DAO*, 2024) and for the developer-liability cases (coordinate with BS-07). M18's legal wrappers omit the Wyoming DUNA, which became the common choice in 2025. *Action:* re-research the whole module from primary sources and date every sentence.

  → done 2026-12-16: M22 (was M21) re-researched from 2025–26 sources and
  every present-tense sentence dated: Ripple ended with both appeals dropped
  in August 2025; the SEC's 2025 dismissals (The Block) and the May 2025 staff
  view on protocol staking (Commissioner Peirce's statement, sec.gov) are
  added; GENIUS's OCC rule was finalised on 2026-10-21 and takes effect
  2027-01-18 (OCC release added); CLARITY cleared Senate Banking in May 2026
  and failed cloture 49–50 on 2026-09-15 (DLA Piper analysis added); MiCA's
  transition ended 2026-07-01 (ESMA statement added); Hong Kong's Stablecoins
  Ordinance from 2025-08-01 (HKMA page added); Ooki DAO and Samuels v. Lido
  DAO named (JD Supra analysis added); the Wyoming DUNA and Uniswap's DUNI
  proposal in M19 (was M18). The UK regime was not added: no primary source
  read. The module's opening sentence no longer says "now" without a date.
- **DEFI-02 · P1 · staleness · The stress-event record ends in 2023.** Worked cases: Black Thursday (2020), Terra (2022), the 2022 unwind, the CRV position and the USDC depeg (2023). The largest liquidation event on record — October 2025 — is absent, and it is a single case that exercises four modules at once: cascades and bad debt (M08), a synthetic dollar mispriced on one venue (M09), a venue using its own order book as a collateral oracle (M10), and auto-deleveraging at scale (M11 names ADL as "the mechanism of last resort" with no example). Also absent: the 2025 synthetic-stablecoin failures that propagated through curated lending vaults (M08's "central design argument in lending right now" has no evidence from after the argument was tested; "curator" does not appear), the Bybit theft (M05 teaches "blind-signing" and uses Safe for its practice — this is the case), and the Compound governance capture attempt of 2024 (M19's attacks are Beanstalk and Tornado; a whale accumulating votes in the open market is the more common threat).

  → done 2026-12-16: M12 (was M11) now uses 2025-10-10 — about 9 billion
  liquidated in a day and Hyperliquid's first auto-deleveraging in over two
  years (insights4vc reconstruction added) — and M10 adds the exchange that
  priced collateral from its own order book and paid 83 million (The Block
  added); M09 names USDe's /bin/bash.66 print on that venue. M08 adds the
  November 2025 Stream Finance/xUSD contagion through curated vaults and the
  end of Elixir's deUSD (The Block added). M05 adds the Bybit theft as the
  blind-signing case (NCC analysis and an Unchained episode added). M20 (was
  M19) adds Compound's July 2024 Proposal 289 (The Block added).
- **DEFI-03 · P1 · coverage · Three of the period's largest on-chain activities are not on the page.**
  - **Prediction markets** — zero mentions. They are a mechanism-design subject in their own right, their settlement uses a fourth oracle architecture that M10's "the three architectures" omits (optimistic, dispute-based — lead: UMA), and their disputed resolutions are the best current cases of oracle manipulation by governance.
  - **Memecoins and launchpad bonding curves** — zero mentions. M03 analyses emissions, points and vote-escrow but not the token-launch mechanism that dominated 2024–25 by user count, and the wallet-level loss studies are exactly the evidence M22 wants.
  - **Synthetic dollars and yield tokenisation by name** — M09 and M14 describe "delta-neutral 'synthetic dollar' designs" and never name one (`Ethena`, `USDe`, `Pendle` return zero hits); the depth bar says name things, and M11's practice is literally this trade.
  Decide which are modules and which are concept blocks; prediction markets look like a module (after M10, before M11) by the dependency test.

  → done 2026-12-16: prediction markets are a new module, M11, between oracles
  and derivatives: LMSR and its b·ln n loss bound (Hanson 2003, author's
  copy), what a price means (Wolfers and Zitzewitz 2004; Manski 2006), pm-AMM
  (Paradigm 2024), optimistic resolution (UMA's docs) and the March 2025
  disputed resolution (The Block), and the US regulatory path (Kalshi,
  Polymarket's return). M10 gains the optimistic oracle as a fourth
  architecture. Memecoin launchpads are a concept block in M03 with Mancino's
  pump.fun study (fewer than 2% of tokens graduate); Ethena's USDe is named in
  M09 and its docs added. Pendle was not named: no part of the page needed it
  once synthetic dollars were named. Modules M11–M22 became M12–M23; the
  blockchain page's pointer to the MEV module was updated.
- **DEFI-04 · P1 · staleness · M15's central example may be resolved.** "The fee switch as the central governance decision", sourced to R-65 "as the best-documented instance of this decision being made in public". Uniswap governance was asked in late 2025 to activate protocol fees and restructure Labs and Foundation; if that passed, the module's open question has an answer and the first data on what it did to liquidity. Check, and check the wider 2025 turn to token buybacks, which changes M03's "four defensible jobs" discussion.

  → done 2026-12-16: resolved: Uniswap's UNIfication passed on 2025-12-25 —
  fee switch on v2/v3 mainnet pools, buyback and burn, a 100-million-UNI
  retroactive burn (the proposal and the vote report added). M16 (was M15) now
  states it, with buybacks as the 2025 answer to M03's question; what it did
  to liquidity is set as an experiment in M23's disagreements rather than
  claimed.
- **DEFI-05 · P2 · resources · Thin groups, unreported.** Courses 4 (two are general blockchain courses), Tools 4, Practice 4 (R-77 is documentation, R-75 is a toolchain), Communities 3. Talks & video (7) is five podcast feeds or archives (R-39, R-40, R-41, R-44, R-45), one archived podcast cited for a named episode (R-43 — make the episode the resource), and one talk (R-42). R-44's link is dead. Eleven of 22 modules cite no talk or course. The 2026-08-06 session doubled this group and the result is still mostly feeds. *Leads:* Campbell Harvey's DeFi course (Duke/Coursera); the specific Berkeley DeFi MOOC lectures by number for M06–M11; Tim Roughgarden's LVR lecture; a16z crypto research talks on AMM design; Tarun Chitra or Guillermo Angeris on CFMMs; Devcon talks on oracle design and on liquidation design from `archive.devcon.org`; Tenderly and DefiLlama's API for Tools; Paradigm CTF and the DeFiHackLabs repository of reproduced exploits for Practice (M13's exercise is exactly that repository's format).

  → done in part 2026-12-16: the feeds and archives are gone from Talks:
  Devcon Archive, Epicenter, Bell Curve (dead) and Bankless are removed rather
  than kept as channels; Unchained and Uncommon Core became the specific
  episodes the modules meant (Bybit, Ep. 791; Perpetual Swaps 101). Talks now
  holds three specific items — searched for M05, M06 and M11 only, so this is
  not yet searched-and-sparse. DefiLlama and Web3 is Going Just Great moved to
  Tools, ENS documentation to Reference; GG24 joined Communities. Courses and
  Practice were not re-searched: the Duke DeFi course (Coursera) and
  DeFiHackLabs (GitHub 403) were found but not added.
- **DEFI-06 · P2 · sourcing · M04 teaches Glosten–Milgrom and cites a practitioner book.** The module has three citations; its named model (Glosten & Milgrom 1985), Kyle (1985) and anything on payment for order flow are absent, and `#next` then promises "inventory models, information-based models, optimal execution" as a future topic. One or two primary papers plus a free microstructure text would let M04 carry M06–M07 properly. M02 (four citations) and M16 (four) are similarly thin.

  → done in part 2026-12-16: M04 now cites Glosten and Milgrom (1985) and Kyle
  (1985), both confirmed via Crossref, and names Kyle's lambda. No free
  microstructure text was added; M02 and M17 were not deepened.
- **DEFI-07 · P2 · coverage · M16–M17 omit the one NFT development that tests M16's own ladder.** Bitcoin inscriptions put the asset fully on-chain by construction — the top rung of the "permanence ladder" — and produced a complete market cycle of their own; they are not mentioned (coordinate with BS-06). M17's "what survived" list should be re-checked against 2025–26 marketplace data.

  → done in part 2026-12-16: M17 (was M16) puts Bitcoin inscriptions at the
  top of the permanence ladder and links Blockchain Systems, which now owns
  the mechanism (its new M22). M18's "what survived" list was not re-checked
  against marketplace data.
- **DEFI-08 · P3 · staleness.** M20: the biometric project the module alludes to without naming has been renamed and has a regulatory record worth citing; quadratic-funding and retro-funding programmes both changed operator or method in 2025, so "the evidence is not yet in" should be re-tested. M11's "options… remain unsolved" and M08's reference to current lending designs need a date.

  → done 2026-12-16: M21 (was M20) names World's 2025 suspension in Indonesia
  and the Kenyan High Court's deletion order (The Block added), Optimism's
  2025 move to metrics-based retro funding and its own report of lost builder
  trust (Optimism's post added), and Gitcoin's domain-based GG24 (its
  allocation post added); the "evidence is not yet in" sentence now says what
  the programmes publish as of 2026. M09's options sentence and M08's lending
  sentence are dated.
- **DEFI-09 · P3 · contract.** R-01 (Wiley), R-12 (Cyfrin), R-50 (DefiLlama) refuse automated checks without a bracketed note; R-04 and R-44 are dead links; R-51 now resolves to one year's report on a renamed site (see link section). `#mastery` uses "I can…" (as does CS-01); other pages use "You can…".

  → 2026-12-16, after the brief changed: the voice is decided — "You can…" —
  which is 19 claims to rewrite here (X-12).

  → done 2026-12-16: done with X-09 and X-12; The Cryptopians now links its
  Open Library record (the publisher page still redirects to the home page);
  Bell Curve is removed; State of Crypto points at the 2025 report on a16z
  Frontier. R-01's Wiley refusal is bracketed.

### MA-01 · `information-theory` — Information Theory

**Overall.** The most finished page. Every module turns on an operational statement, the trap callouts are the field's real errors (differential entropy, "Huffman is optimal", capacity as an operating point, binned mutual information), and the Talks group — rebuilt on 2026-08-07 — is specific throughout. What follows is mostly precision work: three statements to check against their sources, two routes that skip a module the page says is required, and one frontier that has moved.

- **IT-01 · P1 · structure · Two routes skip a module the page itself declares a prerequisite.**
  - *Communications and coding route* = "M01–M03, M05, M08–M12, M14". It omits M04, whose why-line says "You need this module before M09's Gaussian capacity", and M09's derivation is "two lines, given M04".
  - *Applied machine learning route* = "M01–M05, M07, M13, then M16–M18". It omits M06, but M07's compressor↔predictor equivalence is defined "via arithmetic coding" and M07's practice begins "use its next-token probabilities to drive the arithmetic coder you wrote in M06".
  Add the modules (the audit will require the hours to be re-summed: +6 h and +9 h) or say in each route what to read of the skipped module.

  → done 2026-12-16: both routes now include the module they skipped: the
  communications route M04 (≈78 h), the machine-learning route M06 (≈79 h).
- **IT-02 · P2 · accuracy · Three claims to check against the primary source before the next edit.**
  - M10: "The BEC has zero dispersion in a case worth knowing; the BSC does not." In Polyanskiy–Poor–Verdú (R-44) the BEC's dispersion is δ(1−δ), not zero; what the BEC lacks is the ½·log n third-order term that the BSC has. The bullet appears to conflate the two. Re-read R-44's BSC and BEC theorems and restate.
  - M10's trap says "at n = 128 the normal approximation may already sit 20–30% below capacity", and M08's trap says "off by 30%". For the module's own worked example — BSC(0.11), ε = 10⁻³, n = 128 — the normal approximation gives R ≈ 0.24–0.27 against C = 0.5, a loss of about 46–52% (V ≈ 0.89, Q⁻¹(10⁻³) ≈ 3.09). Either change the example or the prose so the exercise and the callout agree; 20–30% is right for longer blocks or higher ε.
  - M14's trap: "single-letter characterisations… provably do not exist for some multi-user problems", repeated in M21 and in M21's practice ("provably cannot be single-letterised"). For the classical broadcast, interference and relay channels the established fact is that none is *known*; a proof of non-existence is a much stronger claim and no source on the page supports it. Cite the theorem meant (leads: non-computability results for finite-state channel capacity, Elkouss & Pérez-García 2018; Boche et al. on zero-error capacity; the quantum non-additivity results in M20, which do prove regularisation is unavoidable *there*) or soften to "none is known, and there are structural reasons to doubt one exists".
  - Smaller: M02 gives Shannon's estimate for English as "1.0–1.5 bits/letter with enough context"; Shannon's 1951 prediction-game bounds are usually quoted as 0.6–1.3. That paper (*Prediction and Entropy of Printed English*) is what the bullet describes and it is not in `#resources`.

  → done 2026-12-16: all four. (1) M10: checked against Theorems 52 and 53 of
  the paper's own copy — the BSC expansion has +½ log₂ n, the BEC has none
  (remainder O(1)) while its dispersion is δ(1−δ); the bullet now says exactly
  that. (2) Computed for BSC(0.11), ε = 10⁻³, n = 128: C = 0.500, V = 0.891,
  normal approximation 0.242 (52% below capacity), 0.270 with the ½ log₂ n
  term (46% below); about 18% below at n = 1024. M10's trap now gives those
  numbers and M08's says "off by half — M10 works the numbers". (3) M14's
  trap, M21's concept bullet and M21's practice no longer say single-letter
  formulas provably do not exist for classical multi-user channels: none is
  known, the regularised expressions are not computable, and only for quantum
  channels (M20, Hastings) is the single-letter formula proved not to be the
  capacity. (4) M02 now gives Shannon's 0.6–1.3 bits/letter bounds and cites
  Prediction and Entropy of Printed English, added as a resource (Paid at the
  IEEE Xplore address; Crossref confirms the record).
- **IT-03 · P2 · coverage · M20's quantum error correction stops at the surface code.** Two developments belong in a page dated 2026: asymptotically good quantum LDPC codes (leads: Panteleev & Kalachev 2021–22; Breuckmann & Eberhardt; IBM's bivariate-bicycle codes, *Nature* 2024) — which is M12's LDPC story lifted into M20 and makes the page's own "M11's parity-check machinery, lifted" thread complete — and the first below-threshold surface-code experiment (lead: Google Quantum AI, *Nature* 2024/25), which turns "a threshold around 1%… what every fault-tolerance roadmap is costed against" from theory into a measured result. Add to M20 and to M21's quantum open problems.

  → done 2026-12-16: M20 now has quantum LDPC codes: Panteleev & Kalachev's
  asymptotically good construction (STOC 2022) and IBM's bivariate-bicycle
  codes (Nature 2024: 0.8% threshold; 12 logical qubits on 288 physical,
  against nearly 3,000 for the surface code). The surface-code threshold is
  now a measured result: Google's below-threshold memory (Nature 2025: Λ =
  2.14, 0.143% per cycle at distance 7, 2.4× beyond break-even). M21's quantum
  open problems add whether good qLDPC codes can be built with realistic
  connectivity.
- **IT-04 · P3 · coverage · Short-blocklength coding since polar.** M10 and Capstone B are about n ≈ 100–500, and M12 ends at CRC-aided polar codes (2016). The line that followed — Arıkan's polarization-adjusted convolutional codes (2019), which sit on the finite-blocklength bound at n = 128, and guessing-based universal decoders (GRAND, Duffy–Médard) — is the natural "what happened next" for exactly that regime. One concept bullet in M12; verify both.

  → done 2026-12-16: M12 gains one bullet on the short-blocklength line after
  polar codes. PAC codes are sourced to Arıkan's 2019 Shannon Lecture, whose
  own simulation puts a PAC code at n = 128, rate ½ very close to the normal
  approximation for FER above 10⁻³. GRAND is sourced to Duffy, Li & Médard
  (IEEE Trans. IT 2019).
- **IT-05 · P2 · contract · Refusals not bracketed; `#about` over length.** R-01, R-10 (Wiley) and R-93, R-97–R-100 (GitHub) refuse automated checks and their notes do not say so; R-13 and R-89 could not be reached at all on 2026-12-15 (see link section). `#about` is 219 words against 120–200.

  → 2026-12-16, after the brief changed: the `#about` half is withdrawn
  (X-12). The refusals stand.
- **IT-06 · P3 · `#next` asymmetry.** AI-04, AI-01 and AI-06 each link here; this page links to none of them, although M07 and M17 are about language models as compressors, M21 lists tokenisation and text watermarking as open information-theoretic questions, and AI-01's M13 names loopy belief propagation as M12's decoder. A line each for AI-04 and AI-01 would close the loop.

  → done 2026-12-16: The next section now links Large Language Models
  (compression and watermarking) and Classical AI (belief propagation as M12's
  decoder on loopy graphs).
- **IT-07 · P3 · thin groups.** Communities has three entries and Practice four; arXiv cs.IT (R-91) and IEEE Trans. IT (R-88) are filed under Reference. The 2026-08-07 session searched Talks and not these two. M09 (three citations, all books, no video) and M10 (no video) are the least-sourced modules — leads: a Polyanskiy or Durisi finite-blocklength tutorial; David Tse's Gaussian-channel lectures from *Fundamentals of Wireless Communication* (book free online, also a candidate for M09).

  → done in part 2026-12-16: arXiv cs.IT and IEEE Transactions on Information
  Theory move from Reference to Communities. Tse & Viswanath's free
  Fundamentals of Wireless Communication is added and cited from M09. No
  finite-blocklength talk was found and confirmed this session, so M09 and M10
  still have no video, and Practice is unchanged.
- **IT-08 · P3 · maintenance.** This page writes resource codes into prose 52 times ("read R-19 first"); `wire.py` does not rewrite them. Any insertion needs the token-mapping renumber from LEARNINGS, or — better — a one-time conversion of those mentions into `cite` anchors so the wiring owns them.

  → 2026-12-16, after the brief changed: now a rule on every page (X-21). On
  this page it has to follow X-17: the page cannot be re-wired at all until
  its 23 citation labels match their titles.

  → done 2026-12-16: 75 occurrences converted with X-21, after X-17 made the
  page re-wirable.

- **IT-09 · P1 · markup · Fourteen tags have a malformed class and render as bare text (added 2026-12-16).**
  `class="tagtag--free"` — a missing space — on R-24, R-25 and R-26 (Courses)
  and on R-70 to R-74 and R-76 to R-81 (Talks & video). The span matches no rule
  in `style.css`, so "Free online" appears unstyled beside the styled tags. It
  came in with commit `2f231ac` on 2026-08-07 and passed the audit and every
  browser check since, because the audit looked for the parts of a resource and
  not at the classes inside them; it now warns on an unknown tag class and on a
  resource with no cost tag. *Action:* `class="tag tag--free"`, and the text
  `Free` (X-08). Small, visible, and a two-minute fix.

  → done 2026-12-16: `class="tag tag--free"` on all fourteen, with the text
  `Free`.

## Candidate new topics

Each page's `#next` names adjacent topics the library does not have. Counting how
many pages point at the same gap gives a demand ranking. The same topic is named
differently on different pages; when one is built, every mention below has to
become a link, so normalise the names first.

| Pages pointing at it | Topic, as named | Named on |
|---|---|---|
| 3 | Causal inference | AI-01, AI-02, AI-06 |
| 2 | AI safety and alignment | AI-03, AI-04 (and AI-01 M21 frames it) |
| 2 | Mechanism design and auction theory | CS-01, EF-01 (and AI-01 M18 introduces it) |
| 2 | Applied cryptography | CS-01, MA-01 |
| 2 | "Numerical computing and accelerator programming" / "Accelerator programming" | AI-03, AI-04 |
| 2 | "Optimisation theory" / "Convex and stochastic optimisation" | AI-03, AI-02 |
| 2 | "Robotics, control and state estimation" / "Optimal control and robotics" | AI-01, AI-06 |
| 2 | "Automated reasoning and formal verification" / "Programming language theory and formal methods" | AI-01, CS-01 |
| 1 | Distributed systems, properly | CS-01 |
| 1 | Operations research and combinatorial optimisation | AI-01 |
| 1 | Bayesian statistics and probabilistic programming | AI-02 |
| 1 | Machine learning systems and MLOps | AI-02 |
| 1 | Information retrieval | AI-04 |
| 1 | Stochastic calculus and numerical methods for SDEs | AI-05 |
| 1 | Optimal transport | AI-05 |
| 1 | Computer graphics and inverse rendering | AI-05 |
| 1 | Predictive processing and computational cognitive science | AI-06 |
| 1 | Market microstructure, properly | EF-01 |
| 1 | Financial regulation and securities law | EF-01 |
| 1 | Corporate governance and collective action | EF-01 |
| 1 | Quantum computation | MA-01 |
| 1 | Digital communications and signal processing | MA-01 |
| 1 | Stochastic thermodynamics | MA-01 |

→ 2026-12-16, after the brief changed: the brief now says "Topics the library
lacks are named the same way on every page that points at them, so the mentions
can be found the day one is built." Four are named two ways — the four rows above
that carry two names. Choose one name for each on the next visit to either page.

Three the pages do not name but the review suggests considering:
- **Reinforcement learning** as one page. It is currently three slices on three
  pages (X-13), and it is a prerequisite of AI-04 M09–M10 and AI-06 throughout.
- **Probability and statistics.** Every page's `#before-you-start` assumes it and
  patches it with a book chapter; "Mathematics & statistics" holds one page.
- **Distributed systems** is the natural second entry under "Computer science",
  which also holds one page, and CS-01 M06 already says it is "a tour… not a
  course".

Causal inference is the clear first choice: three pages teach a module on why it
matters and then stop at the door.

## Decisions needed

These change the brief, the template, the stylesheet or the tools, so they are the
owner's to make. Each is argued in the item named.

1. **X-01** — fix the work-through overflow in content only, or change
   `.assigned li` so the class of bug cannot recur (reverses a note in
   `LEARNINGS.md`).
2. **X-02** — what "Updated" means, whether to add a separate reviewed date, and
   the re-research cadence per page.
3. **X-06** — whether `r-used` may point at `#paths`, `#next` or a group intro, so
   that Communities entries stop being assigned as module reading.
4. **X-07** — a ceiling, or at least an audit warning, for the share of Core tags.
5. **X-08** — one vocabulary for cost tags.
6. **X-11** — grouping the module rail into Parts.
7. **X-12** — the `#about` and `#mastery` numbers in the contract, and "I can" versus
   "You can".
8. **X-15** — a cap on catalog card descriptions, with keywords moved to an attribute.
9. **New modules versus stated non-goals** — prediction markets on EF-01
   (DEFI-03); conformal prediction, density estimation and anomaly detection on
   AI-02 (CML-03); speech recognition and modern dense prediction on AI-03
   (DL-05); Bitcoin after Taproot on CS-01 (BS-06). Each adds a module or two to a
   page that already has 20–22; the brief says size is decided by the subject, so
   the question is only where each belongs.
10. **Whether reviews like this one are a standing practice.** If so, `reviews/`
    belongs in `CLAUDE.md`'s repo map and workflow, alongside the cadence from X-02.

→ 2026-12-16, after the brief changed. Seven of these were taken by default when
the brief was rewritten, each as the option this review or the brief review
recommended. A default is not the owner's decision: each is one edit to
`CLAUDE.md` to reverse, and the item's note says what was chosen.

| # | Item | Status | What the brief now says |
|---|---|---|---|
| 1 | X-01 | decided by the owner 2026-12-16 | Content and stylesheet: one citation then plain text, and `.assigned li` changed so the bug cannot recur |
| 2 | X-02 | taken by default | Two dates: `updated` for any edit, `reviewed` for re-research; live fields twice a year, slower ones yearly. Open detail: which date the catalog card shows |
| 3 | X-06 | taken by default | The tools are unchanged; a resource is assigned by a module or comes off the page |
| 4 | X-07 | taken by default | Core is about one entry in ten, never a venue or a feed; the audit warns above 15% |
| 5 | X-08 | taken by default | `Free` or `Paid`, describing the address linked |
| 6 | X-11 | decided by the owner 2026-12-16 | Parts must be shown in `#paths`; the rail is grouped by part on `world-models` only |
| 7 | X-12 | taken by default | Floors instead of ranges, and "You can…" |
| 8 | X-15 | taken by default | Seventy words, saying who the page is for; no keyword attribute |
| 9 | new modules or stated non-goals | decided by the owner 2026-12-16 | All four built: prediction markets (EF-01), Bitcoin after Taproot (CS-01), nearest neighbours, conformal prediction and anomaly detection (AI-02), dense prediction and speech (AI-03) |
| 10 | reviews as standing practice | taken by default | `reviews/` is in the repo map and "Review" and "Work through the review" are defined |

One more for the owner, raised by the brief review: the brief is now 5,279 words,
49% longer than it was, and two ways of shortening it were left untaken.

## Suggested order of work

1. **Mechanical, no research (one short session).** X-01 minimum fix on the eleven
   rows; CAI-01; CML-08; X-15(a); the route fixes in X-10; the bracketed refusal
   notes in X-09; the link-table rows whose replacement URL was confirmed here
   (AI-01 R-23, AI-02 R-15, the renames, the moved hosts). Re-audit and re-render
   all nine pages.
2. **Decisions** above, so that later sessions do not have to be redone.
3. **Accuracy checks that need a primary source open:** CML-01, IT-02, GEN-06,
   BS-03 (the M06/M17 contradiction), CAI-03.
4. **Re-research passes, most stale first:** CS-01 (BS-01 to BS-08), EF-01
   (DEFI-01 to DEFI-04), AI-05 (GEN-01 to GEN-05, GEN-07), AI-04 (LLM-03 to
   LLM-10), AI-02 (CML-02 to CML-04), AI-01 M22 (CAI-02), AI-03 M21 (DL-03).
5. **Resource layer, page by page:** Talks & video and Practice (X-03 and the page
   items), then Core (X-07) and cost tags (X-08). AI-05, AI-06 and MA-01 are the
   reference for what done looks like.
6. **Tooling and structure:** X-16, then X-04's ownership table.

### Revised order, 2026-12-16

The order above still holds for the original items. With the items the revised
brief added, and with the audit now listing the mechanical ones, this is the
order to use.

1. **Make every page re-wirable (no research; one session).** X-17 on the six
   pages, with X-21 in the same pass. Nothing that touches a resource can be
   done safely on those pages until this is.
2. **Mechanical fixes on all nine pages (no research; one session).** X-01's
   eleven rows; IT-09; CAI-01; CML-08; X-15(a); the reviewed date (X-02); the
   cost-tag rename, scripted, then the OpenAlex corrections by hand (X-08); the
   mastery voice on CS-01 and EF-01 (X-12); the bracketed refusals (X-09); the
   link-table rows whose replacement was confirmed; the route fixes (X-10).
   Re-audit and re-render. The measure is the warning count: 85 today.
3. **The three open decisions** (1, 6 and 9), and confirmation or reversal of the
   seven defaults.
4. **Accuracy checks that need a primary source open** — CML-01, IT-02, GEN-06,
   BS-03, CAI-03 — unchanged.
5. **Refreshes, most stale first** — CS-01, EF-01, AI-05, AI-04, AI-02, then
   AI-01 M22 and AI-03 M21. Each is now the brief's "Refresh `<slug>`": the
   recency pass for every module (Appendix C says where to start), every link,
   every sentence that states the present, then the reviewed date. Do the page's
   why-paragraphs (X-18), bylines and dated prose (X-14) and frontier form
   (X-23) in the same visit, and re-estimate effort last (X-20).
6. **Resource layer, page by page.** Talks and Practice (X-03), blogs and feeds
   (X-19), the eleven venue citations (X-06), Core (X-07), the catalog card
   (X-15(b)), titles (X-22).
7. **Tooling.** What is left of X-16 — sibling module numbers and
   `tools/linkcheck.py` — and promote each audit warning to a FAIL as it reaches
   zero on all nine pages. An owner for each of the nine undecided rows in the
   ownership table (X-04).

## Appendix A — how this review was done

- Read `README.md`, `ARCHITECTURE.md`, `LEARNINGS.md`, `PROMPT.md`, the template and
  the last two memory files; ran `tools/audit.py` and the test suite.
- Extracted each page to plain text and read the whole of every page above
  `#resources` — hero, about, prerequisites, routes, outcomes, all 194 modules,
  capstones, mastery lists and `#next` — about 178,000 words.
- Read every resource entry's title, byline, tags and back-references (1,039
  entries). Resource **notes** were read in full only for the entries this review
  comments on; the rest were checked mechanically for length and for the
  refused-check bracket. No external resource was opened and read for content.
- Mechanical passes: resource-group counts, tag vocabulary, Core share, per-module
  word and citation counts, citation formats per module, sibling-link graph,
  cross-page module references, relative-time phrase counts, byline dating,
  `#about` and `#mastery` sizes, targeted greps for specific names.
- Link and identity check as described in X-16. arXiv year "mismatches" were
  reviewed by hand and are a convention difference, not errors. Crossref lookups
  that failed under concurrency were re-run one at a time; all resolved.
- Browser check with Playwright and Chromium: every page and the catalog at 380,
  768 and 1280 px, JavaScript on and off; no dead in-page anchors; overflow only
  as reported in X-01.

Limits worth knowing: the reviewer's knowledge of events ends in mid-2026, so the
review can say that a page is silent about 2025–26 developments it knows of, and
cannot say what happened between August and December 2026. `world-models`
describes several systems newer than that knowledge; they were not second-guessed.

## Appendix B — resource groups by page

| Page | Books | Courses | Papers | Talks | Articles | Reference | Tools | Practice | Communities | Total | Core |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AI-01 `classical-ai` | 18 | 8 | 54 | 9 | 8 | 5 | 10 | 6 | 7 | 125 | 42 |
| AI-02 `classical-machine-learning` | 22 | 6 | 31 | 6 | 4 | 5 | 8 | 4 | 5 | 91 | 37 |
| AI-03 `deep-learning` | 5 | 5 | 54 | 6 | 11 | 5 | 5 | 4 | 4 | 99 | 55 |
| AI-04 `large-language-models` | 5 | 5 | 62 | 6 | 8 | 5 | 8 | 4 | 4 | 107 | 60 |
| AI-05 `generative-models-beyond-language` | 5 | 4 | 58 | 14 | 12 | 7 | 10 | 7 | 7 | 124 | 59 |
| AI-06 `world-models` | 9 | 7 | 106 | 18 | 20 | 5 | 14 | 5 | 6 | 190 | 19 |
| CS-01 `blockchain-systems` | 10 | 8 | 39 | 8 | 12 | 19 | 9 | 6 | 4 | 115 | 25 |
| EF-01 `defi-and-onchain-economics` | 8 | 4 | 26 | 7 | 10 | 14 | 4 | 4 | 3 | 80 | 29 |
| MA-01 `information-theory` | 16 | 10 | 42 | 14 | 5 | 5 | 9 | 4 | 3 | 108 | 13 |

Groups at five or fewer that no session report has explained as
searched-and-sparse: Books on AI-03, AI-04, AI-05; Courses on AI-03, AI-04, AI-05,
EF-01; Articles on AI-02, MA-01; Tools on AI-03, EF-01; Practice on AI-02, AI-03,
AI-04, EF-01, MA-01, AI-06; Communities on AI-03, AI-04, CS-01, EF-01, MA-01.
`memory/2026-12-07.md` does explain AI-06's Practice and Communities.

## Appendix C — modules whose newest dated source is before 2024 (added 2026-12-16)

The brief's report now asks for "the year of each module's newest primary
source; a module on a live subject whose newest source is over two years old
needs a sentence saying why." This is that list for the pages as they stand,
printed by the audit: for each module, the latest year in the bylines of the
resources it cites.

Read it as a prompt, not a verdict. It sees only years written in bylines, so an
undated byline (X-14) is invisible to it. A module on settled material is
supposed to be on this list — MA-01 M09 on the Gaussian channel is not stale.
And a module can cite a 2025 paper and still describe 2022. What the list is
good for is finding where a recency pass has the most to do: AI-02 has no module
at all whose newest dated source is from 2024 or later.

| Page | Modules | Which, with the year of the newest dated source |
|---|---|---|
| AI-01 | 18 of 22 | M04 2023, M05 2020, M06 2021, M07 2020, M08 2023, M09 2020, M10 2016, M11 2020, M12 2020, M13 2020, M14 2020, M15 2022, M16 2022, M17 2018, M18 2020, M19 2011, M20 2019, M21 2021 |
| AI-02 | 20 of 20 | M01 2014, M02 2023, M03 2015, M04 2022, M05 2022, M06 2011, M07 2018, M08 2009, M09 2022, M10 2012, M11 2022, M12 2016, M13 2018, M14 2022, M15 2021, M16 2022, M17 2022, M18 2023, M19 2023, M20 2022 |
| AI-03 | 15 of 21 | M01 2023, M04 2023, M06 2023, M07 2023, M08 2015, M10 2023, M12 2023, M13 2023, M14 2022, M15 2021, M16 2018, M17 2023, M18 2023, M19 2020, M20 2023 |
| AI-04 | 7 of 22 | M05 2023, M08 2023, M11 2023, M12 2023, M13 2022, M16 2023, M17 2023 |
| AI-05 | 7 of 22 | M05 2019, M09 2022, M16 2023, M18 2023, M19 2023, M20 2023, M21 2023 |
| AI-06 | 4 of 22 | M02 2022, M04 2023, M05 2023, M09 2020 |
| CS-01 | 15 of 22 | M01 2018, M02 2019, M03 2023, M04 2021, M05 2023, M06 2022, M07 2022, M09 2022, M10 2018, M12 2019, M13 2021, M14 2022, M15 2023, M16 2023, M17 2022 |
| EF-01 | 16 of 22 | M01 2021, M02 2022, M03 2023, M04 2022, M06 2023, M07 2022, M08 2021, M10 2022, M11 2022, M12 2022, M13 2022, M14 2021, M15 2023, M16 2022, M18 2022, M22 2022 |
| MA-01 | 11 of 21 | M01 2018, M02 2022, M05 2023, M06 2023, M08 2016, M09 2006, M11 2020, M12 2017, M13 2023, M14 2017, M15 2017 |

Where the list and the page items agree: AI-04 M16 and M17 (structured output;
interpretability) are in LLM-03; AI-05 M16, M20 and M21 are GEN-07, GEN-09 and
GEN-04; CS-01 M13 to M17 (rollups, data availability, proofs, MEV, other chains)
are in BS-01 to BS-03 and BS-08. EF-01 M22, "What
actually replicated", has nothing dated after 2022. AI-02 M19, the page's
frontier, has nothing after 2023 (CML-02).
