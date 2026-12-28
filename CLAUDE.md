# CLAUDE.md — Syllabus Library

## What this repo is

A static site of **study plans**. One topic per page. Each page is a deep,
sequenced syllabus followed by a categorised, vetted resource list that the
syllabus links into.

The reader is a capable self-learner with no teacher and no cohort. The page is
the teacher. It has to decide *what* to study, in *what order*, *why* that order,
and *how the reader knows they've got it* — because nobody else will.

## The trigger

**When I give you a topic name in this repo — anything from "add Kalman filters"
to just "graph neural networks" — that means: build the full topic page, add it
to the catalog, and report back.** No need to ask what I want.

Ask **one** clarifying question only when the topic is genuinely ambiguous about
*which field* it belongs to ("transformers" — power engineering or deep learning?)
or spans wildly different depths ("statistics" — an intro or a graduate sequence?).
Otherwise pick a sensible reading, state the interpretation in one line at the top
of your reply, and build.

A topic name is the common case, not the only one. What "refresh", "review" and
"work through the review" mean is under *Keeping a page current*.

## Repo map

```
CLAUDE.md                     ← you are here
ARCHITECTURE.md               ← how the site is wired, and which page owns which subject
PROMPT.md                     ← log of what was asked for; append an entry each session
LEARNINGS.md                  ← accumulated gotchas; read before starting a page
README.md
memory/YYYY-MM-DD.md          ← one log per session, with fixed headings (workflow step 10)
reviews/YYYY-MM-DD-*.md       ← findings with ids and priorities, to be worked through
templates/topic-template.html ← copy this to start a page (never published)
tools/wire.py                 ← generates a page's citation graph from resource titles
tools/audit.py                ← checks pages against this file's contract mechanically
tools/tests/                  ← tests for both; run them before changing either
tools/practice-checks/        ← scripts that run a page's exercises, one folder per slug
docs/                         ← the entire published site
  .nojekyll                   ← keep; stops GitHub Pages running Jekyll
  index.html                  ← the catalog; update it every time you add a topic
  assets/style.css            ← the only stylesheet; the class contract
  assets/site.js              ← rail scroll-spy + catalog filter
  <topic-slug>/index.html     ← one folder per topic
  <topic-slug>/assets/…       ← only if a page needs its own diagram/image
```

Before a first edit, read `ARCHITECTURE.md`, `LEARNINGS.md`, the two most recent
`memory/` files, and any file in `reviews/` that still has open items.

## Workflow

1. **Research before writing.** Budget at least 30 searches for a page, and more
   for a live field. You are looking for: how the field is actually taught (real
   university syllabi, course pages), what the canonical texts are, what the
   seminal papers are, what practitioners say beginners get wrong, and what has
   changed recently. Prefer primary sources over listicles. Never build a
   syllabus purely from memory — your picture of a live field is stale, and half
   the URLs you remember have moved.
2. **Design the arc before writing prose.** Decide the module sequence first and
   check it against the dependency test below. Sequence is the part that makes a
   syllabus worth reading; get it wrong and no amount of good writing saves it.
   If the arc touches a subject another page teaches, settle who owns it now
   (*More than one page*).
3. **Do a recency pass.** With the arc fixed, go through it module by module: for
   every module that is not settled history, find what was published or shipped
   in the last eighteen months and decide, on the record, whether it changes the
   module. Research done before the arc existed does not cover this. For each
   frontier disagreement, search for the *settling experiment* by description as
   well as the topic: two of ours had already been run and published.
4. **Collect and verify resources.** Assemble the list, then check each link
   resolves and is the thing you think it is. Two different failures, two
   different answers: if you cannot confirm the thing *exists*, cut it — cut is
   usually right there. If you have confirmed it exists but the URL won't answer
   an automated check, **keep it** and say so in brackets. See *Inaccessible ≠
   unciteable* under Resource rules. Find a paper by its title, never from a
   remembered id, and read the abstract before writing a sentence about anything
   from the last two years.
5. **Write the page** from `templates/topic-template.html`, with every citation's
   link text equal to its resource's title and placeholder numbers, then wire it:
   `python3 tools/wire.py draft.html docs/<slug>/index.html` (see `ARCHITECTURE.md`).
6. **Read it back as a sceptic**, before the audit, which cannot see any of this.
   Every number in a concept, practice or checkpoint has been computed or looked
   up, not recalled. A practice whose finish line a laptop can test has been run,
   and the script is in `tools/practice-checks/<slug>/` (its README says how); one
   that cannot be run here says what should happen in terms a source supports. Every result attributed to a paper matches its
   abstract. Every small example has been worked. Then grep for each named
   system that appears in more than one module and check the modules agree.
7. **Update `docs/index.html`** — a card inside the right `.cat-group`, between the
   `CATALOG:START` / `CATALOG:END` markers. The card says, in at most seventy
   words, what the page covers and who it is for, in the words a reader would
   type into the filter.
8. **Verify**: `python3 tools/audit.py <slug>` must report 0 fail. Each WARN is a
   rule in this file the page does not meet: clear it, or say in the report why
   it stands. Then work through the pre-flight checklist near the bottom of this
   file for what no script can check.
9. **Report** in chat: topic, slug, module count, resource count, hours, anything
   you deliberately left out, any resource you kept but could not reach, and any
   resource you could not confirm at all. The last two are different — keep them
   separate. Give the year of each module's newest primary source; a module on
   a live subject whose newest source is over two years old needs a sentence
   saying why.
10. **Log it.** Append an entry to `PROMPT.md` — what I asked, verbatim, and one
    line on what it produced. `PROMPT.md` is a record, never a restatement of
    anything in this file. Then write the session up in `memory/YYYY-MM-DD.md`
    under these headings, each present even when empty: *What shipped* (counts
    and hours), *Left out on purpose*, *Kept but unreachable*, *Could not
    confirm*, *Groups searched and found sparse*, *Newest source per module*,
    *Ownership decisions*. The chat report summarises this file; it does not
    replace it.

## Sequencing: the dependency test

Order modules by what the *next* module needs, not by what a textbook's table of
contents happens to do. For each module, name the module that had to come before
it and why. If a module has no such dependency, it is either misplaced or optional
— say so and move it.

A syllabus that works usually moves through these gears, though not every topic
has all five:

1. **The problem** — what breaks without this field. History and motivation, kept short.
2. **Foundations** — the vocabulary and the two or three load-bearing ideas.
3. **Mechanism** — how the thing actually works, one layer below the usable API.
4. **Theory / limits** — why it works, when it fails, what's provably impossible.
5. **Practice and frontier** — how it's used in anger, plus open problems and live debates.

## The depth bar

"Not surface level" is the whole point of this repo. Concretely:

- **Name things.** Named algorithms, theorems, papers, systems, failure modes,
  people. A bullet that could belong to any topic is a dead bullet.
- **Source what you assert.** If a concept, trap or checkpoint says a result has
  been shown, the paper that showed it is a resource and the module assigns it.
  If the result is contested, assign both sides.
- **Go one layer below the interface.** If the reader could get this from a
  library's Getting Started page, it doesn't belong in a module body.
- **Include the "why is it like this" layer** — design tradeoffs, historical
  accidents, alternatives that lost and why.
- **Include what practitioners know and books don't** — the failure modes, the
  rules of thumb, the thing everyone gets wrong on their first project.
- **Include the unsettled parts.** Open problems, active disagreements, results
  that don't replicate, techniques that are fashionable but unproven.
- **The frontier module is a list of named disagreements.** For each: the
  strongest position on each side with its primary source and date, what result
  would count against each, and the experiment that would settle it. No bullet
  that would read the same in two years.
- **Every module ends in something the reader can do**, and a checkpoint they can
  fail.

Calibration:

> ✗ "Learn the basics of neural network training. Understand backpropagation and
> gradient descent."

> ✓ "**Backpropagation as reverse-mode autodiff.** Derive the gradients for a
> two-layer MLP by hand, then check them numerically. Understand why reverse mode
> costs one backward pass for many-inputs-to-one-output while forward mode costs
> one pass *per input* — and why that ratio is the reason deep learning is
> tractable at all. Locate where vanishing gradients originate in a stack of
> sigmoids, and why ReLU changes the picture without fixing it."

> ✗ "Read about consensus algorithms."

> ✓ "**Why consensus is hard, precisely.** Work through the FLP impossibility
> result — no deterministic consensus in an asynchronous system with one crash
> fault — and then explain why Raft and Paxos ship anyway (they trade liveness for
> safety under partial synchrony, they don't beat FLP). Trace one Raft leader
> election through a partition on paper. Checkpoint: you can say what a system
> gives up when it claims 'strong consistency and high availability'."

## Size: floors, not ceilings

**There is no maximum number of modules, words or resources.** The right size is
whatever the topic's actual structure requires. Fields are not the same size as
each other, and capping a big one just means teaching less of it and calling the
page finished.

**The floors are real**, because thinness is a genuine failure mode. A page that
clears the depth bar does not come in under **8 modules** or **~2,500 words** of
syllabus body. Under either, you are listing topics instead of teaching them —
and the fix is deeper module bodies, not more module headings.

Above the floor, size is not evidence of anything, good or bad. A page is too
long only when it fails one of the tests below — and each failure has a fix that
is never "cut until the count looks conventional":

- **Every module earns its slot by the dependency test.** If nothing later needs
  it and no reader would miss it, it is filler at any page length. Cut it or fold
  it into its neighbour.
- **No two modules teach the same thing.** Overlap means the arc is wrong. Merge
  them and re-sequence; don't delete the better one to save space.
- **Nothing is inflated to look thorough.** Restating a concept in three bullets,
  or listing named systems without saying what each one decided differently, is
  padding. Padding is a quality failure whether the page has 9 modules or 25.
- **The page stays navigable.** The rail is the test: a reader scanning it should
  be able to find the module they want and see why it sits where it does. If the
  rail has become an undifferentiated wall, the problem is grouping and titling,
  not length.

If a topic turns out to be two subjects wearing one name, split it into two slugs
that link each other from `next` — that is a structural judgement, not a length
one. Say so in the report and let me decide.

Report the counts you landed on and why the page needed them. Never trim
coverage to hit a number, and never inflate to reach one either.

Do not take the module count from a sibling page. Derive it from the arc, and in
the report say which subjects you merged into one module and which you split,
and why. Nine pages in a row landed on 20–22 modules; treat that as an anchor to
resist, not a house style.

> This file once capped pages at 8–14 modules and 5,000 words, and every page
> built to the depth bar broke the cap. Do not reintroduce a ceiling —
> `LEARNINGS.md` has the history.

## Page contract

Sections in this order, with these `id`s. Don't reorder, don't rename, don't skip:

| `id` | Section | Notes |
|---|---|---|
| — | Hero | eyebrow = category, `h1`, 2–3 sentence lede, meta row with counts, hours, level and both dates |
| `about` | What this topic is | **the short description**: two paragraphs, at least 120 words, short enough to read before deciding whether to stay |
| `before-you-start` | Prerequisites, audience, explicit non-goals | for each gap, link a resource that fills it or the sibling page that teaches it |
| `paths` | At least two routes through the material | short route + full route; a route that states hours opens with its module list, and the hours are those modules' sum (audited) |
| `outcomes` | Capability statements | "you can derive/build/debug…", never "you will learn about…" |
| `syllabus` | The modules | `<article class="module" id="mN">` each |
| `capstone` | One or two integrative projects | must need several modules at once |
| `mastery` | Self-assessment checklist | at least ten testable claims, at most one per module, each written "You can…" |
| `next` | Adjacent topics | link sibling pages in this library when they exist |
| `resources` | The categorised list | **always last** |

Every module carries, in this order: code + title + effort estimate, a
`module-why` of two or three sentences, `Concepts` (nested where a concept has
real sub-structure), `Work through` (the citation list), a `callout--practice`, a
`callout--trap`, and a `callout--check`.

- **The `module-why`** says which earlier modules this one needs and what it
  unlocks, by number (`M01` needs none). It is where the dependency test is
  written down, and what a route is checked against.
- **Effort** is the time for a capable reader to do the reading as scoped in the
  work-through lines and to finish the practice — not to skim. Estimate the two
  separately and add them. If the practice alone is a weekend, the module is
  not six hours.
- **Compute.** A practice that needs a GPU for more than an evening ends with its
  own line, `<p><strong>Compute:</strong> …</p>`: roughly how many GPU-hours on
  which card, and the smallest version that still shows the effect. Effort counts
  the reader's hours, not the machine's, so without this line the hours mislead.
- **A route** includes every module its modules say they need, or says what to
  take from the one it skips.
- **Parts.** If the page is organised in parts, show them: `#paths` names each
  part and its modules, prose uses the same names, and nothing refers to a part
  the page does not define. The rail may be grouped under part labels as well —
  one `rail-label` + `rail-list` pair per part, which the audit, the stylesheet
  and `site.js` all handle (`world-models` is the example).

## The citation contract

This is the mechanical rule the whole page hangs on.

- Resources live **only** in `#resources`, at the bottom. Nothing above it links
  out to the open web directly.
- Every resource gets a sequential id: `id="r-07"` and a visible code `R-07`.
  Numbering runs continuously across all groups, in page order.
- The syllabus references a resource **by anchor**:
  `<a class="cite" href="#r-07" data-code="R-07">Designing Data-Intensive Applications</a>`
  The `data-code` attribute is what renders the little R-07 next to the link — it
  must match the target's id.
- Every resource carries back-references to the modules that cite it:
  `<span class="r-used">Used in <a href="#m3">M03</a> <a href="#m7">M07</a></span>`
- **Both directions must be complete.** No citation pointing at a missing id, no
  resource that nothing cites. Every resource is assigned by at least one module
  — `wire.py` will not write a page otherwise, and a citation from `paths`,
  `next` or a group's intro does not count. A Communities or Tools entry that no
  module teaches from goes in the frontier module's work-through with an
  instruction specific enough to act on ("read one OpenReview thread for a paper
  you know"), or it comes off the page. A venue's home page is never a reading.
- **Never write a bare resource code in prose** ("read R-19 first"): the wiring
  renumbers anchors, not sentences. A `cite` anchor with the resource's title as
  its text works anywhere on the page, notes included.

## Resource rules

- **At least 25 entries. No upper limit.** A topic gets as many resources as it
  takes to cover the material and the range of ways people learn it. The guard
  against an unfiltered dump is not a cap — it is that every entry carries a real
  note, at least one module cites it, and it is the best available thing for the
  job it does. A page with 22 modules needs the resources those 22 modules cite;
  that is a well-covered page, not a bloated list. Stop adding when the next
  entry would not change what any reader does.
- **Groups, in the template's order:** Books · Courses & lecture series · Papers &
  primary sources · Talks & video · Articles, essays & blogs · Reference &
  documentation · Tools, datasets & playgrounds · Practice: problem sets & project
  ideas · Communities & staying current. Drop a group only if the topic truly has
  nothing for it. Never invent new groups without adding them to the template.
- **One entry is one thing a reader can open and finish, or return to for a
  stated purpose.** A talk is one video or one playlist, not a channel. A paper
  is one paper. An author's home page is not a resource unless it is the
  canonical index of a named body of work. What each group holds:
  - *Books* — book-length texts, free ones included.
  - *Courses* — a taught sequence: lectures with notes or assignments.
  - *Papers & primary sources* — papers, specifications, statutes, original
    announcements.
  - *Talks & video* — one talk, tutorial or podcast episode; lecture recordings
    cited by number.
  - *Articles* — single posts and essays.
  - *Reference* — what you look things up in.
  - *Tools* — what you run or query, leaderboards included.
  - *Practice* — problem sets and challenges with a way to check the answer.
  - *Communities* — feeds, venues, forums, channels and newsletters.
- **A thin group is a research result, not a curation decision.** Keeping a group
  and under-filling it is the same failure as cutting a good resource, and it is
  harder to spot because nothing was visibly dropped. If a group ends up short,
  the report says which of two things happened: you searched and the topic really
  has little there, or you did not search it properly. "Flagged rather than
  padded" is not an answer to that question. Verification being awkward for a
  format — video especially — is a reason to work harder on it, never a reason to
  stop early.
- **Every entry needs a note** — one or two sentences on what it's good for, what
  it assumes, and which parts to read. "A great introduction to X" is not a note.
  "Chapters 1–6 are the clearest treatment of the CAP tradeoff in print; skip the
  ETL chapter, it's dated" is a note.
- **Tags:** `tag--core` marks what a reader on the shortest route cannot do
  without — about one entry in ten, never a venue or a feed. Cost is exactly
  `Free` (`tag--free`) or `Paid` (`tag--paid`) and describes the address you
  linked: a paper with a legal free copy elsewhere stays `Paid`, and its note
  says where the copy is. Check anything with a DOI against OpenAlex, not
  memory. Level is Beginner, Intermediate or Advanced, or a range. Add length or
  format where useful (`~600 pp`, `12 h`, `45 min`). Mark paywalls honestly.
- **Verification.** Check every URL. Link the canonical home — the author's page,
  the publisher, the arXiv abstract page, the university course page — not a
  mirror, not a PDF-farm, not a link aggregator. If a book is legitimately free
  online (many classics are), link the author's or publisher's own copy and tag it
  `tag--free`; don't link pirated scans.
  A link that answers is not thereby right: follow the redirect and read the
  title. A deep link that now lands on a home page is a dead link, and some shops
  ignore the words in an address and serve whatever book has that number.
- **Chapter and page references** are read off the book's contents page this
  session, in the edition the entry links. A chapter number from memory is wrong
  often enough to assume it is.
- **Inaccessible ≠ unciteable.** A resource that is genuinely excellent does not
  get cut because someone else's web server won't talk to a script. Publisher
  sites, societies and journals routinely answer 403, 202 or a Cloudflare
  challenge to anything that isn't a browser, and a site can simply be down the
  week you happen to look. If you have confirmed the resource is what you think
  it is, **keep it and link its canonical home anyway** — then state the problem
  in brackets at the end of the note:
  `(Publisher page returns 403 to automated link checks — it opens normally in a
  browser.)` or `(Site was down as of 2026-08-03.)` Confirm identity by another
  route rather than dropping the entry: a DOI record via Crossref, an ISBN via
  OpenLibrary, the author's own page, an arXiv listing.
- **`tag--unverified` is about identity, not reachability.** Use it when you
  could not establish that the resource is what you claim — uncertain author,
  year, edition, or a URL you are not sure points at the right thing. A confirmed
  work behind an unreachable link gets the bracketed note and **no** tag; adding
  the tag there tells the reader something false about the resource.
- **Don't pad, and don't ration either.** Ten excellent resources beat forty with
  thirty seat-fillers — but forty excellent resources also beat ten, and dropping
  a genuinely load-bearing text because the list already looks long is the same
  error in the other direction. Cover the range: something for the reader who
  learns by video, something for the one who wants the original paper.
- **Never invent** a title, author, year, ISBN or URL. If you're unsure a thing
  exists, search. If you still can't confirm it exists at all, cut it — this is
  the one case where cutting is right, and it is not the same as a link that
  merely refused your checker.
- **Dates.** Every byline carries a year, or — for something continuously
  maintained — "ongoing" and the date you checked it. A course byline names the
  offering whose recordings and assignments you verified, never "current
  offering". A paper's year is its venue's year when it has one and its first
  arXiv year otherwise, so a byline and an arXiv listing can differ by one.
  Flag anything where the state of the art has moved since
  publication. In prose, a statement about the present carries its date or a
  dated source: "the default since 2024", not "now the default".
- **Titles are unique on a page**, disambiguated in the title itself when two
  works share a name: the title is what the wiring matches on. A code or data
  resource named with one hyphenated word (`jepa-wms`) breaks at the hyphen in a
  work-through row; give it a descriptive title (`jepa-wms (code and
  checkpoints)`).

## HTML rules

- Hand-written HTML, no build step, no framework, no bundler.
- **One stylesheet:** `docs/assets/style.css`. No `<style>` blocks in pages, no
  inline `style` attributes except the one already in the template's rail. If a
  page genuinely needs a new visual pattern, add the class to the shared
  stylesheet and note it in your report — don't fork the design.
- Relative links only (`../assets/style.css`, `../` for home). Nothing depends on
  the repo name, so it works on `user.github.io/repo/` and on a custom domain.
- Semantic elements: `main`, `section`, `article`, `nav`, `h1`→`h4` in order, `ol`
  for the resource lists.
- Must work with JavaScript off and read cleanly at 380 px wide — measured after
  the web fonts have loaded, because the fallback fonts are narrower.
- Escape `&` as `&amp;` in titles. Use `—` and `→` directly, not entities.
- Keep the `<meta name="syllabus:*">` values accurate — they're the audit trail.
- **A work-through row is one citation followed by plain text** — no second
  citation, no `<em>`, `<code>` or other inline element. A row is scanned, not
  read: one thing to open, then what to take from it. A module assigns a resource
  once, and no two rows share a sentence. (Rows were flex lines until
  2026-12-16, and inline elements in them scrolled the page sideways at 380 px;
  `LEARNINGS.md` has the history.) The audit fails a second citation and warns
  about the rest.
- Tag text is plain ASCII apart from `~`, `→`, `≈` and `×`. Scan the tag spans
  before wiring — a garbled tag passes every check.

## Naming

- **Slug:** lowercase, hyphenated, no stop-words unless needed for sense:
  `information-theory`, `kalman-filters`, `rust-ownership`. Folder = slug,
  file = `index.html`, so the URL is `/<slug>/`.
- **Topic code** on the catalog card: two-letter category prefix + sequence within
  that category — `CS-03`, `MA-01`, `PH-02`. Categories currently in use are
  whatever `.cat-group` headings exist in `docs/index.html`; add a new group in
  alphabetical position if nothing fits.
- **Module ids** are `m1`…`mN` (no zero padding in the id, `M01` in the visible
  code). Resource ids are `r-01`…`r-NN` (zero-padded).

## More than one page

Everything above tests one page. These are for the library.

- **One owner per subject.** Before writing a page that touches a subject another
  page teaches, decide which page owns it and record that in the ownership table
  in `ARCHITECTURE.md`. The owner teaches it; every other page names it in a
  sentence and links the owner. "No two modules teach the same thing" holds
  across pages too.
- **Linking a sibling.** Link it at its root, never at a fragment, from anywhere
  above `#resources` — a prerequisite should link the page that teaches it. When
  you cite a sibling's module by number, check the number; when you renumber a
  page's modules, grep the other pages for references to it. The audit prints the
  title behind every such number on a LOOK line: read them, because it can only
  fail a number that does not exist, not one that names the wrong module.
- **Promises.** When you say a sibling covers something, grep the sibling and
  confirm it does.
- **Adding a page.** Grep every other page's `next` and prerequisites for
  plain-text mentions of the new topic and turn them into links. Removing one is
  the reverse; `LEARNINGS.md` has what it breaks.
- **Topics the library lacks** are named the same way on every page that points
  at them, so the mentions can be found the day one is built.

## Updating an existing topic

Edit in place — the URL is the permalink and should not move.

**A page carries two dates.** `syllabus:updated` changes on any edit; it appears
in the hero, in the footer and on the catalog card, and the audit checks that
they agree. `syllabus:reviewed` changes only when the page's claims and resources
were re-researched; it appears in the hero as "Reviewed YYYY-MM-DD", and it is the
date a reader should trust. A mechanical fix bumps the first and never the second.

**Resources.** When you add or remove a resource, re-wire the page with
`tools/wire.py`: it renumbers everything and regenerates every back-reference.
Ids are gapless — the audit fails on a gap. The wiring matches a citation to its
resource by title, so a page whose citations use short labels will not re-wire
until the labels match the titles; fix the labels first rather than renumbering
by hand. Never leave a half-renumbered page.

If I ask for a genuinely different treatment of the same topic rather than an
update, make a new slug (`statistics-graduate`) and link the two from each
other's `next` section.

**Growing a page is a normal update, not a special case.** New modules and new
resources do not have to displace anything that already exists — a page gaining
six modules because the field moved or because the first pass under-covered it
is the system working. Re-sequence if a new module belongs earlier: module ids
follow page order, so inserting one means renumbering the modules after it.
`wire.py` regenerates the back-references; what you fix by hand is every `#mN`
link and every module number written in prose — why-paragraphs, routes, the
capstone, the mastery list — and any reference to this page's modules from
another page. That is tedious but mechanical, and it is the correct move — never
park a module out of dependency order just to avoid the renumber.

## Keeping a page current

A page ships once and is read for years. Three requests besides a topic name
mean something specific:

- **"Refresh `<slug>`"** — re-run the recency pass for every module; re-check
  every link for status, final address and title; re-verify every sentence that
  states the present; fix what moved; then set `syllabus:reviewed`.
- **"Review"** — read and report. Findings go in `reviews/YYYY-MM-DD-<subject>.md`
  with ids, priorities, evidence and actions, and nothing else changes.
- **"Work through the review"** — act on its items in the order it gives and
  record the outcome under each one. The items it marks as decisions are mine.

A sentence that will not stay true says so on the page, with its date: "as of
2026-12, …; check the current table". Pages on live fields are due a refresh
twice a year and slower ones yearly; when one is overdue, say so in your report,
whatever you were asked to do.

## Pre-flight checklist

Run this before you tell me it's done.

- [ ] `python3 tools/audit.py <slug>` reports 0 fail, and every WARN is cleared
      or explained in the report. It checks structure, the citation graph,
      counts, hours, both dates and the style rules, and warns about tags,
      bylines, why-paragraphs and the other rules its docstring lists;
      everything below is what it cannot see.
- [ ] Every LOOK line read: the sibling module named is the one meant.
- [ ] Every practice a laptop can check was run, and its script kept.
- [ ] Read back as a sceptic: every number computed, every attributed result
      checked against its source, no two modules disagreeing.
- [ ] Recency pass done; the newest source per module is in the report.
- [ ] No load-bearing part of the field is missing. Anything left out on purpose
      is named in the report and the memory file, with the reason — never
      omitted for page length.
- [ ] Every resource is one thing, in the right group. Every group was actually
      searched; one that came out thin is recorded as searched-and-sparse, not
      left to look deliberate.
- [ ] Every external URL was fetched or searched this session — no remembered
      links — and its final address and title are the thing claimed.
- [ ] Any URL that refused an automated check is still on the page, with the
      refusal stated in brackets in its note — not quietly dropped.
- [ ] Every route includes what its modules need.
- [ ] Anything this page says a sibling covers is on the sibling.
- [ ] `docs/index.html` has the card, in the right group, saying what the page
      covers and who it is for.
- [ ] Rendered at 380, 768 and 1280 px, JavaScript on and off, after the web
      fonts have loaded: no horizontal scroll, no dead anchor.

## When this file changes

A new rule is evidence that the existing pages break it. In the same session,
grep every page for what the rule forbids, and either fix what you find or list
it in `reviews/` with a count. If a script can check the rule, add the check to
`tools/audit.py` through its tests. If the rule changes a number or a name that
the template repeats, change the template too.

## Anti-patterns

Things that will make me ask for a rewrite:

- Modules named after chapters of one book, in that book's order.
- "Week 1 / Week 2" scheduling. Effort estimates, not calendars.
- Resource notes that are marketing copy.
- A resource list that's all books, or all YouTube.
- Concept bullets that are single nouns with no verb attached.
- Filler openers — "In today's fast-paced world", "X has revolutionised Y".
- Emoji, badge rows, "🚀 Let's dive in!", or any other README-voice.
- Inventing a URL because a plausible one should exist.
- Softening the depth because the topic is hard. If it's hard, say so and sequence it better.
- Stopping short of the topic's real extent because the page already "feels long".
  Coverage is decided by the subject, not by the scroll bar.
- Reporting a page as complete while knowing a load-bearing part of the field is
  missing from it. Say what you left out and why — that belongs in the report
  every time, not only when I ask.
- A channel, a feed or a home page listed as a resource.
- A conference's home page assigned as reading.
- "Now", "currently" or "recently" with no date attached.
