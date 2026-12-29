# Prompts

A running log of what was actually asked for in this repo, oldest first. Append a
new entry at the bottom each time; don't rewrite what's above it.

This is a record, not a brief. The instructions for building a page live in
`CLAUDE.md`; how the site is wired lives in `ARCHITECTURE.md`; what went wrong
along the way lives in `LEARNINGS.md`. Nothing here should repeat any of them.

Entries marked **(reconstructed)** predate this log. They were recovered from
`memory/`, the commit messages and the diffs — the intent is accurate, the exact
wording is not. Entries without that marker are verbatim.

---

## 2026-08-02 — repo scaffolding

**(reconstructed — no prompt recorded)**

The initial commit landed `CLAUDE.md`, `README.md`, `templates/topic-template.html`,
`docs/index.html`, `docs/assets/style.css` and `docs/assets/site.js` in one go —
the whole format, with no topic pages yet. Authored directly rather than through
a session that left a trace, so there is no prompt to quote.

→ `6a31cde`

---

## 2026-08-03 — first topic page

> Add a syllabus on information theory.

Quoted verbatim in `memory/2026-08-03.md`. Read as Shannon information theory,
not information science and not quantum information.

→ `docs/information-theory/` (MA-01, 13 modules, 49 resources), the first
`.cat-group`, the `.cite` nowrap fix, plus `docs/.nojekyll` and `PROMPT.md`,
both of which the repo map promised and neither of which existed. `419bc86`

---

## 2026-08-03 — follow-up, on cutting a blocked resource

**(reconstructed)**

> You dropped *A Mind at Play* because the publisher's site 403s a checker. That
> isn't a reason to cut a real book — fix the rule, not the page.

Reconstructed from `memory/2026-08-03.md` and `3cf65ba`; the memory file records
the decision as "the wrong call" that "exposed a bad rule rather than a bad
judgement", which is the shape of the correction being pushed back on.

→ Established **Inaccessible ≠ unciteable** in `CLAUDE.md`: cut only when you
cannot confirm a thing exists; keep it and bracket the caveat when the server
merely refuses you. Redefined `tag--unverified` to mean *identity not
established*. Added R-09 and renumbered `r-09`…`r-49` → `r-10`…`r-50`. `3cf65ba`

---

## 2026-08-05 — crypto and blockchain

> add a new syllabus for crypto/blockchain  and its ecosystem(nft, defi, dao etc).

Asked one clarifying question, because the topic spans a protocol-engineering
course and an economics course and one page cannot hold both at the depth bar.
The answer chose **two cross-linked pages** over one combined page or a
tech-plus-economics blend.

→ `docs/blockchain-systems/` (CS-01) and `docs/defi-and-onchain-economics/`
(EF-01), 13 modules and 50 resources each; two new catalog groups; one shared
`code` rule in the stylesheet; `ARCHITECTURE.md` created.
`4b76a63` `e218b07` `b0160d6` `2f10655`

---

## 2026-08-05 — follow-up, on this file

> PROMPT.md should follow not have  the same repeated instructions as the project
> claude instructions. It should follow our usual prompt file guidelines. erase
> the current prompt file and retroactively fill it based on your best
> assumptions.

`PROMPT.md` had been written as a standalone restatement of the brief in
`CLAUDE.md` — duplicated instructions, and two copies to keep in sync.

→ Replaced with this log. Updated the four places that described `PROMPT.md` as
the standalone brief: `CLAUDE.md`'s repo map, `README.md`'s layout block and
"Adding a topic" section, and `ARCHITECTURE.md`'s repo map and conventions.

---

## 2026-08-06 — removing a topic

> remove the information theory topic.

The first removal in this repo, so the exit path had never been walked. Deleting
the folder and the catalog card is the visible half; the other half is the
inbound cross-link from `blockchain-systems`'s `next` section, which would have
become a 404 nothing on that page could reveal.

→ Deleted `docs/information-theory/`, dropped the MA-01 card and the now-empty
Mathematics &amp; statistics group, demoted the inbound `next` link to plain text,
and moved the `README.md` "Adding a topic" example off the removed slug. The
historical record — `PROMPT.md`, `LEARNINGS.md`, `memory/` — is left intact.

---

## 2026-08-06 — crypto coverage gaps, then removing the size ceilings

> between the two crypto related syllabus in the repo, what important topics
> might be missing? Only mention them, do not change anything in the repo yet.

Read both pages and keyword-swept them. Answered in chat only: ten subjects big
enough to be their own pages (applied cryptography, on-chain privacy, wallets and
custody, contract-security practice, derivatives, non-EVM execution, Bitcoin's
script and channel layer, mining as an industry, monetary economics and CBDCs, ZK
engineering) plus the gaps inside the existing thirteen modules each.

> suggest topics which can be added in the current 2 pages.

Same material re-cut as per-page additions: which need a module slot, which fit as
concept blocks inside a named existing module. Noted that both pages sat at 13
modules and exactly 50 resources — the stated ceilings — so any addition would
have to displace something.

> why is there is a contract band of 14 and 50? how were these arbitrary no
> selected? quality coverage should not be based on an arbitrary no but on the
> rightful coverage needed. there can be a floor but not a ceiling. update the
> instructions with the right language.

The ceilings had been failing quietly for three pages: every page written to the
depth bar overshot the word range, and both crypto pages stopped at exactly 50
resources.

→ Replaced the bands in `CLAUDE.md` with a "Size: floors, not ceilings" section —
floors kept (8 modules, ~2,500 words, 25 resources), maxima removed, bloat now
caught by four quality tests instead of a number. Resources become "at least 25,
no upper limit". Added guidance that growing an existing page is a normal update,
two anti-patterns about stopping short of a field's real extent, and a pre-flight
item on naming deliberate omissions. `LEARNINGS.md`'s open "page-length guidance
is loose" note is now marked resolved with the evidence.

---

## 2026-08-06 — information theory, rebuilt

> add a syllabus for information theory.

Then, during planning:

> Instead of next, give quantum information an additional module.

The slug had been deleted four commits earlier as a deliberate exercise in
walking the removal path, and the size ceilings had been removed two commits
after that — so this was a fresh build to the current brief rather than a revert
of `0f7e79b`. The quantum follow-up turned a `next` pointer into M20, placed
after the whole classical arc because the module only teaches by contrast.

→ Added `docs/information-theory/` (MA-01, 21 modules, 94 resources, ~16,800
words of syllabus body), re-created the Mathematics &amp; statistics catalog group,
and restored the inbound `next` link on `blockchain-systems` that the removal had
demoted to plain text.

---

## 2026-08-06 — remove the blockchain topics

> remove the two blockchain related topics.

→ Deleted `docs/blockchain-systems/` (CS-01) and `docs/defi-and-onchain-economics/`
(EF-01), their catalog cards, and the now-empty `Computer science` and
`Economics & finance` groups. The inbound `next` link from
`information-theory` was demoted to plain text. Catalog is MA-01 only.

---

## 2026-08-06 — crypto and blockchain, rebuilt as two pages

> add a new syllabus for crypto/blockchain  and its ecosystem(nft, defi, dao etc).

The same request as 2026-08-05, made again after the two pages it produced were
deleted earlier the same day. Four clarifications during planning: split into two
linked pages rather than one (as before); cover Bitcoin, Ethereum and a real
alternative-L1 module rather than being Ethereum-only; **rebuild from scratch
rather than restoring `ab866bc^`**; and keep the original slugs, codes and
catalog groups so the URLs stay permalinks.

The from-scratch decision is the substance of the session. The deleted pages
stopped at exactly 13 modules and 50 resources because the brief capped them
there, and that ceiling had since been removed — so restoring them would have
re-shipped pages shaped by a deleted rule.

→ Added `docs/blockchain-systems/` (CS-01, 22 modules, 111 resources, ~17,600
words) and `docs/defi-and-onchain-economics/` (EF-01, 22 modules, 76 resources,
~16,500 words), re-created the Computer science and Economics & finance catalog
groups, and re-linked the `information-theory` erasure-coding `next` entry that
the removal had demoted to plain text.

Follow-up in the same session:

> regarding the talks and videos sections, what do you mean by flagged not
> padded? are those videos not added? even if YouTube does not allow the access
> to you and if they are good, reputed resources, you should have added them.

Correct pushback. Nothing confirmed had been cut, but the group had been
under-researched and the thinness reported as curation — and the stated reason
(YouTube blocks automated checks) was false: YouTube returns 200 to curl with a
browser user agent, only WebFetch gets 429.

→ Talks &amp; video went 4 → 8 on CS-01 and 3 → 7 on EF-01, each new entry cited
from a module; resource counts moved to 115 and 80.

---

## 2026-08-07 — Information Theory: the Talks &amp; video group, applied to itself

> recently we added new learnings regarding the video section in the learnings
> and claude file. See if its feasible for the thin video section in the
> information theory topic.

The rule added on 2026-08-06 — a thin group is a research result, not a
curation decision — had been written after the blockchain pages and never
applied to the page that shipped with the same defect. `information-theory`'s
Talks &amp; video group held three entries behind the sentence "A short group,
because this field's best teaching is written", which is the excuse the rule
names.

→ Talks &amp; video 3 → 14 and Courses &amp; lecture series 7 → 10; resources
94 → 108, ids renumbered in document order, every new entry cited from a module.
Fourteen of twenty-one modules now have a video assignment where four did before.

---

## 2026-08-09 — five AI and ML syllabi in one pass

> add syllabus for(separately) - ml(classical), ai(deep learning), generative
> ai(llm), generative ai(non llm), ai(think artificial intelligence by peter
> norvig).

Five pages, not one: the parenthesised readings are five different subjects
that share a marketing word, and the word "separately" settles it. The library
had no AI or ML coverage at all before this.

The plan's load-bearing artefact was a boundary table, because transformers,
reinforcement learning and probabilistic modelling each have a defensible home
on more than one of the five, and *no two modules teach the same thing* is the
test most easily failed by a set of pages built in sequence. Each subject was
assigned one owner; the others cite it in a sentence and link the sibling from
`#next`.

→ A new `Artificial intelligence` catalog group with five cards:
`classical-ai` AI-01 (22 modules, 125 resources), `classical-machine-learning`
AI-02 (20, 91), `deep-learning` AI-03 (21, 99), `large-language-models`
AI-04 (22, 107), `generative-models-beyond-language` AI-05 (22, 124).
`information-theory`'s `#next` gained links to AI-02, AI-03 and AI-05, where it
had been discussing statistical learning theory, the information bottleneck and
the rate–distortion reading of the ELBO as unlinked prose.

---

## 2026-12-07 — World Models (AI-06)

> Plan to add a topic on world models.

Then, as a comment on the plan's claim that the topic had two lineages:

> what about jepa? wouldn't latent approaches count as a separate lineage?

and, once the revised plan was up:

> work on the plan.

Read as learned models of environment dynamics in machine learning, not the
cognitive-science sense. The comment was right and changed the plan's spine:
the page is organised around four lineages — control and model-based RL,
joint-embedding prediction, generative simulation, explicit simulation — with
JEPA given two modules of its own, and "latent versus pixel" treated as an axis
that cuts across the lineages rather than as a fifth one.

→ `world-models` AI-06: 22 modules, 190 resources, 219 citations, ≈127 h, in the
`Artificial intelligence` catalog group. `classical-ai`, `deep-learning`,
`generative-models-beyond-language` and `large-language-models` each gained a
`#next` link to it, with their updated dates bumped.

---

## 2026-12-07 — hour totals, and the tools committed

> fix the hours and commit the scripts

Two follow-ups from the World Models report: three pages whose stated total
hours had drifted from their module efforts, and the wiring and audit scripts
that four sessions had rebuilt from scratch in a scratchpad.

→ `blockchain-systems` ≈205 → ≈217 h, `defi-and-onchain-economics` ≈185 → ≈181 h,
`information-theory` ≈160 → ≈156 h, in the hero and the "Full course" route, with
dates bumped. `tools/wire.py`, `tools/audit.py` and a 44-test suite in
`tools/tests/`; the audit now fails on hours drift. README, ARCHITECTURE and the
CLAUDE.md workflow, repo map and pre-flight point at the tools.

---

## 2026-12-07 — route hours, and a check for them

> yes, fix the routes and add the check

The previous report had found 22 partial routes in `#paths`, across every page
written before `world-models`, whose stated hours disagreed with the modules they
list — all but one understated.

→ All 22 set to their modules' sums (largest change: `blockchain-systems`
working knowledge ≈70 → ≈108 h), `classical-machine-learning` re-dated.
`tools/audit.py` now fails on any route whose hours drift from its listed modules
or that states hours without listing them; it reproduced exactly the 22
hand-verified discrepancies before the fix, and 10 new tests cover it (54 total).

---

## 2026-12-15 — editorial review of every topic

> Think of yourself as an editor and go through the repo and see if there are any
> improvements or updates that can be done to the various topics. Do not edit but
> create a new feedback document/artifact which can be worked on by an AI model
> later on to act on the feedback.

Read as: review the nine published pages against the brief, change nothing in
`docs/`, and leave a work order a later session can act on item by item.

→ `reviews/2026-12-15-editorial-review.md`: 106 findings with ids and priorities
(33 P1, 52 P2, 21 P3) — 16 cross-cutting, the rest per page — plus a link and
identity check of all 1,039 resource entries, a ranked list of topics the pages
point at and the library lacks, the decisions that need the owner, and a
suggested order of work. No topic page, stylesheet, template or tool was edited.

---

## 2026-12-15 — review of the brief itself

> Similarly, also give a feedback/improvements for the project's claude file. Do
> not update it yet.

Read as: the same kind of findings document, about `CLAUDE.md`, with the file
left untouched.

→ `reviews/2026-12-15-claude-md-review.md`: 30 items (`CM-01`…`CM-30`) with line
references, evidence from the nine pages and the tools, and draft wording for
each proposed rule. `CLAUDE.md` was not edited.


---

## 2026-12-15 — the brief reworked, and the topic review re-read against it

> Work on the whole claude file feedback and after that review if it changes any
> of the topic feedback that you had given.

Read as: apply all thirty `CM-nn` items to `CLAUDE.md`, then say what the revised
brief does to the page review — without editing a topic page.

→ `CLAUDE.md` rewritten (3,537 → 5,279 words), with the template,
`ARCHITECTURE.md` (an ownership table), `LEARNINGS.md` and `tools/audit.py`
(warn-only checks for the new rules, 23 tests) changed to match; an outcome is
recorded under each item of `reviews/2026-12-15-claude-md-review.md`.
`reviews/2026-12-15-editorial-review.md` gained 27 notes, eight new items (X-17
to X-23, IT-09), a decisions table, a revised order of work and Appendix C. No
topic page was edited. Finished on 2026-12-16.

## 2026-12-16 — work through the topic review

> Work on the whole feedback for the topic fixes.

(Then "continue" after a restart. Asked before starting, and answered: fix row
overflow in content and stylesheet; group the rail into parts on world-models
only; add all four proposed modules.)

→ Every item of `reviews/2026-12-15-editorial-review.md` carries an outcome
(114 items; 27 done in part, with what remains stated). Seven new modules
(EF-01 prediction markets; CS-01 Bitcoin after Taproot; AI-02 nearest
neighbours, conformal prediction and anomaly detection; AI-03 dense prediction
and speech recognition), seven frontier modules rewritten as
dated disagreements, six pages re-reviewed to 2026-12-16, the ownership table
extended, two audit warnings added through tests (80 tests). Twelve commits on
`claude/elegant-cerf-ditfhp`.


---

## 2026-12-28 — in-depth review of the content

> do an in-depth review of the content.

Read as "Review" in `CLAUDE.md`: read and report, change no page. The December review
had just been worked through, so this one went after what a script cannot see: whether
statements are true, exercises finish, frontier evidence is current and pages agree.

→ `reviews/2026-12-28-content-review.md`: 83 findings (23 P1, 52 P2, 8 P3), eleven
exercises run, 553 arXiv and DOI identities and 514 other links checked.
`generative-models-beyond-language` is not covered and still needs its own read.

## 2026-12-28 — work through the content review

> Yes to both the decisions and work on everything.

(Answering the review's two questions: keep the exercise scripts in the repository, and
print compute needs beside exercises that need a GPU.)

→ Every item of `reviews/2026-12-28-content-review.md` carries an outcome (83 items; two
done in part). Seven frontier modules rewritten on 2026 evidence, 32 exercise checks in
`tools/practice-checks/`, new audit checks (88 tests), 80 sources added or replaced.
`generative-models-beyond-language` still needs its own review.

> use that split and also work on the things you can work on from still open.

(The split: *Van Loon* belongs to the DeFi page and read-only re-entrancy to the blockchain
page. "Still open" is the last section of the content review.)

→ Both subjects given one owner; `classical-ai` refreshed in full; 35 more exercises run and
fourteen corrected; `generative-models-beyond-language` checked for links, chapters,
exercises and frontier sources, though not reviewed in full.

> What do you mean about the thing in the screenshot? Also, don't keep asking me at the end
> what needs to be refreshed. Give me a list of all the things that might need to be refreshed.

(The screenshot was the line of the last report saying one module was left alone.)

→ Answered in chat, with the full list of what may need a refresh. No page changed. Reports
no longer end by asking what to refresh next.

> Okay, work on them one after the other.

→ Seven pages refreshed in full and an eighth except for one module; 43 more exercises run and
twelve corrected; 86 resources added. The dated items wait for their dates.

## 2026-12-29 — a robotics page

> plan to add a topic on robotics and wait for my word.

→ A plan in chat: one page, 26 modules in seven parts, the overlaps with three pages settled,
and a list of what would be left out. Nothing changed in the repository.

> Yes and also write one line nubs for the topics in left out on purpose so that if we add any
> related topics in the future, they can be linked.

→ `docs/robotics/` (EN-01, 26 modules, 278 resources, 205 h) in a new Engineering group; six
one-line entries for the subjects it leaves out; 25 exercise checks; links from Classical AI and
World Models.
