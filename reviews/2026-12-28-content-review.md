# Content review of the Syllabus Library — 2026-12-28

A sceptical read of the published pages, twelve days after the December editorial
review was worked through. It looks for what `tools/audit.py` cannot see: whether
the statements are true, whether the exercises work, whether the evidence is
current, and whether the pages agree with each other. Nothing under `docs/` was
changed.

**Not covered: `generative-models-beyond-language` (AI-05).** The page was read, but
the reply that carried its findings was stopped by a safety filter in the session, so
no findings for it are recorded here. Treat it as unreviewed. It is also left out of
the link and repetition checks below.

**Worked through on 2026-12-28.** Every item carries its outcome. What is left is listed
under *What is still open* at the end.

## How to use this file

- Ids continue the numbering of `2026-12-15-editorial-review.md`, so an id is unique
  across both files.
- **P1**: a reader is told something wrong, given an exercise that cannot work, sent to
  the wrong place, or shown a debate that has moved. **P2**: a real weakness against
  `CLAUDE.md`. **P3**: small corrections.
- Every claim here was computed, checked against a source, or read directly off the
  pages in this session, except where it is marked **lead**. A lead is recalled and
  must be checked first.
- Record the outcome under each item (`→ done …`, `→ declined: …`), as before.

## Summary

The structure and the writing are in very good shape: 0 audit failures, sequencing that
holds, and prose that clears the depth bar on every page covered. What is left is of four kinds.

1. **Exercises that do not do what they promise (X-24).** Eleven were run; nine cannot
   be finished as written. For a reader with no teacher this is the most damaging kind
   of error, because they will blame themselves.
2. **Frontier modules that were already behind when they were stamped "Reviewed" (X-25).**
   Two of the "settling experiments" the pages ask for had been run and published.
3. **A handful of plainly wrong statements**: CML-11, DL-11, DEFI-12, IT-10 and IT-11.
4. **Wrong destinations**: four pointers between the two crypto pages (X-27), two links
   that open children's books (X-31), and twelve wrong chapter or page references (X-30).

83 items: 23 P1, 52 P2, 8 P3.

| Code | Slug | P1 | P2 | P3 | In one line |
|---|---|---|---|---|---|
| — | cross-cutting | 5 | 3 | — | Run the exercises; make the freshness check honest; check sibling numbers |
| AI-01 | `classical-ai` | 2 | 11 | 1 | Well argued; its closing thesis needs the 2025–26 planning results |
| AI-02 | `classical-machine-learning` | 4 | 8 | 1 | Most exercises to fix; tabular frontier a generation behind |
| AI-03 | `deep-learning` | 3 | 7 | 1 | One false claim about theory; two frontier debates have moved |
| AI-04 | `large-language-models` | 2 | 7 | 1 | Strongest applied page; architecture stops in 2024, agents evidence superseded |
| AI-05 | `generative-models-beyond-language` | — | — | — | not covered, see above |
| AI-06 | `world-models` | — | 3 | 1 | The model page; nothing wrong at P1 |
| CS-01 | `blockchain-systems` | 2 | 5 | 1 | Current and careful; broken pointers to its sibling |
| EF-01 | `defi-and-onchain-economics` | 3 | 4 | 1 | A capstone attack that cannot work; one wrong account of a depeg |
| MA-01 | `information-theory` | 2 | 4 | 1 | Arithmetic is right; one codec fact and one finish line are not |

## Suggested order of work

1. **Quick and mechanical:** X-31 (two links), BS-13 and DEFI-10 (four pointers), CML-17,
   CML-18, CML-19, BS-16, BS-18 and the wrong references in CAI-17 and CML-16.
2. **The two audit checks:** X-27 (sibling module titles) and X-25 (evergreen bylines).
   Both through tests. The second will print the real list of stale modules.
3. **Wrong statements:** CML-11, DL-11, DEFI-12, DEFI-11, IT-10, IT-12, IT-13, CAI-13,
   CAI-19, CAI-20, BS-15.
4. **Exercises:** X-24 and the items it names, then every other numeric finish line.
5. **Frontier modules**, one page per session: AI-02 M22, AI-01 M22, AI-04 M22 with M03,
   AI-03 M23. Agree who owns sparse and hybrid attention before the last two.
6. **One visit after 26 January 2027** for the dated sentences in X-26. BS-14 should not
   wait for it.
7. **AI-05**, which still needs its own read.

## Decisions needed

| Item | Question | Recommendation |
|---|---|---|
| X-24 | Keep the scripts that check exercises in the repository? | Yes, under `tools/practice-checks/`; otherwise each session starts again. **Decided 2026-12-28: yes** |
| X-28 | Require a compute line beside practices that need a GPU? | Yes; the hours mislead without it. **Decided 2026-12-28: yes** |
| from December, still open | Which page owns *Van Loon* (CS-01 M19 or EF-01 M22) and read-only re-entrancy (CS-01 M12 or EF-01 M14)? Both are still taught twice | EF-01 for the ruling, CS-01 for the bug class. **Decided 2026-12-28: as recommended** |

## Cross-cutting findings

- **X-24 · P1 · exercises · Finish lines are being written without running the exercise.** This is the most common serious defect left on the site. Eleven practices with a checkable finish line were run or simulated for this review. Nine cannot be met as written (CAI-12, CAI-15, CAI-16, CML-12, CML-13, CML-14, CML-15, DL-13, IT-11), one shows a much smaller effect than promised (DL-16), and one depends on a convention the page does not state (IT-16). A capstone attack is impossible by the page's own reasoning (DEFI-11), and two more practices fail on inspection (LLM-18, DL-18). The brief already says it ("if a practice says 'done when X happens', you have reason to believe X happens"), and December's review found two of the same kind (CAI-03) and fixed only those two. A self-learner with no teacher concludes that *they* failed.
  *Action:* (1) fix the ones listed; (2) work through every other practice with a numeric or "you will see" finish line, running what fits on a laptop; (3) keep the scripts in the repository, for example `tools/practice-checks/<slug>/`, so the next session re-runs them instead of re-deriving them. **Decision** for the owner, since it adds a directory.

  → done 2026-12-28: the owner decided to keep the scripts. `tools/practice-checks/` holds 32, with an index, covering AI-01, AI-02, AI-03, CS-01, EF-01 and MA-01; all pass against the pages as they now stand, and workflow step 6 in `CLAUDE.md` requires one for every exercise a laptop can test. Running more of them found five broken finish lines this review had missed (AI-02 M03, M05 and M10; AI-03 M10; CS-01 M04). In part: no script for AI-04, AI-05 or AI-06, whose exercises mostly need pretrained models or a GPU, and some laptop-sized exercises on the other pages were read but not run.

- **X-25 · P1 · freshness · "Reviewed 2026-12-16" does not mean the frontier was searched to that date.** On pages stamped twelve days ago the evidence stops in January 2025 (AI-02 M22), in September 2025 with nothing later than June 2024 on one side (AI-03 M23), and in July or December 2025 (AI-04 M22), while papers that moved those debates had been public for anything from one month to twenty. AI-01 (stamped August) stops in July 2025. The audit's freshness check cannot see this because an evergreen byline counts as new: AI-04 M03 shows "2026" from a course offering, but its newest dated source is 2024; AI-04 M08 is the same; AI-02 M22 shows "2026" from a leaderboard "checked 2026-12-16".
  *Action:* make `tools/audit.py` ignore bylines containing "ongoing", "offering", "checked" or "annual" when it computes a module's newest source (tests first), and re-run. For each frontier disagreement, search the *title of the settling experiment* as well as the topic: two had already been run (CAI-11, LLM-14) and a third in part (DL-12).

  → done 2026-12-28: `audit.py` ignores evergreen bylines when it dates a module's newest source (tests first), and `CLAUDE.md` step 3 asks for a search for the settling experiment itself. On the honest count, modules whose newest source is over two years old run from none (AI-04, AI-05) to 19 (AI-01); most teach settled material. `syllabus:reviewed` was not moved on any page, because only the frontier modules were searched again.

- **X-26 · P1 · dates · Dated sentences that expire by the end of January 2027.** Schedule one short visit for all of them.

  | Date | Where | What changes |
  |---|---|---|
  | already moved | CS-01 M23 | the elliptic-curve disclosure (BS-14) |
  | 3 January 2027 | EF-01 M22 | the CLARITY Act dies with the Congress and must be reintroduced |
  | 18 January 2027 | EF-01 M09, M22, M23 | the GENIUS Act and the OCC rule take effect |
  | 26 January 2027, not final | CS-01 M16, M21, M23 | Glamsterdam mainnet, ePBS and block-level access lists; the scope of Hegotá |

  → done 2026-12-28 in part: every dated sentence was rewritten to stay true after its date, naming the day and what to check. CS-01 M23 was brought up to 28 December. Still to do after 26 January 2027: say whether Glamsterdam reached mainnet (CS-01 M16, M21, M23) and what became of the elliptic-curve claims.

- **X-27 · P1 · tooling · Sibling module numbers are still unchecked, and they broke.** Four pointers between the two crypto pages name the wrong module (BS-13, DEFI-10). X-04 and X-16 asked for this check in December and it was not built. Match `Mnn` near a sibling link *and* the phrase "of the sibling page" (two of the four use only the phrase), and print the target module's title so a person can see the mismatch. A number that merely exists would pass; these did.

  → done 2026-12-28: the audit fails a sibling module number that does not exist and prints the title behind every other one on a LOOK line. It found the four broken pointers and no more.

- **X-28 · P2 · effort · Hours do not say what hardware or how much compute.** WM-10 has the worst cases; AI-03 M12 (a ladder of seven models) and M17 (two agents, ten seeds) are the same. The brief defines effort as reading plus finishing the practice. *Action:* add a compute line to any practice that needs a GPU for more than an evening. A brief change, so a **Decision**.

  → done 2026-12-28: the owner agreed. The rule is in `CLAUDE.md` and the template, and thirteen practices carry a compute line (AI-03 M12, M13, M17; AI-04 M08, M09, M10, M20; AI-06 M06, M07, M10, M11, M19, M21). Figures are measured ones with their source where one was found, and are called estimates otherwise. AI-05 has none yet.

- **X-29 · P2 · repetition · One module assigning the same thing twice, or several papers with one sentence.** AI-02 M09 cites CS4780 twice. Identical row text appears on six papers in AI-06, five in MA-01, three in AI-04 M12 and two in AI-02 M16. It came from adding sources in batches in December. Both are easy audit checks.

  → done 2026-12-28: two audit warnings, and every case fixed except one set of five rows on AI-05 M17, left for that page's own review.

- **X-30 · P2 · reading pointers · Chapter numbers and page counts are being written from memory.** Twelve were wrong among those checked, on five pages (CAI-17, CML-16, DL-21, LLM-23, BS-18). Three separate papers are called "two pages" and run to four, four and five. *Action:* on each page visit, open the contents page of every book that is assigned by chapter.

  → done 2026-12-28: all twelve corrected from contents pages; the rule is in `CLAUDE.md`.

- **X-31 · P1 · links · Two resource links open children's books.** AI-01 R-18 (Melanie Mitchell, *Artificial Intelligence*) opens *Ordinary People Change the World Gift Set*. EF-01 R-03 (Zeke Faux, *Number Go Up*) opens *Devin's Gift*. The site keys on the number in the address and ignores the words after it, so both return 200 with a plausible-looking URL. The December link check reported every identity clean. Neither correct address was found in one search; look up the ISBN. For any link that answers, compare the page `<title>` with the resource title, not just the host.

  → done 2026-12-28: both links now open the right book, checked by page title, and every address added in this pass was compared with its live title.

## Page by page

### AI-01 · `classical-ai` — Classical Artificial Intelligence

- **CAI-11 · P1 · staleness · M22's planning disagreement stops in September 2024, and the experiment it asks for has been published.** The "Not yet" side is o1-preview (Valmeekam et al.); "the settling experiment is PlanBench-style obfuscation, regenerated so it cannot be memorised". That is the design of Corrêa, Pereira and Seipp, [arXiv 2511.09378](https://arxiv.org/abs/2511.09378): first posted 12 November 2025, retitled in v2 *Frontier Large Language Models Rival State-of-the-Art Planners*. Freshly generated IPC-style tasks, plans checked by a validator, classical planners as the baseline: Gemini 3.1 Pro solves 245 of 360 against 234 for the strongest planner, GPT-5 is level with the baselines, and on obfuscated tasks performance drops but Gemini 3.1 Pro "remains competitive". Two more belong with it: *Analysis of Optimality of LLMs on Planning Problems* ([2604.02910](https://arxiv.org/abs/2604.02910), April 2026) and the same Corrêa group's LLM-written heuristics beating domain-independent ones ([2503.18809](https://arxiv.org/abs/2503.18809), NeurIPS 2025), which is the page's own Project 2 stretch goal. This is the module the page says everything builds toward, and the page's thesis is now the contested side.
  *Action:* rewrite the first M22 disagreement around 2511.09378; add the three papers; then re-read `#about` ("examines with the evidence on whether language models can plan"), the M22 trap, the checkpoint, Project 2 and the mastery line. Check AI-04 M15/M22 and AI-06 M16 in the same edit.

  → done 2026-12-28: M22 opens with the 2024 and the 2026 evidence side by side, a new second disagreement asks what a planner is still for, and `#about`, the outcome, the trap, the checkpoint, Project 2 and the mastery line follow. Four sources added, one of them the planning textbook's own chapter on language models.

- **CAI-12 · P1 · exercise fails · M03's 15-puzzle practice cannot finish as written.** "A 6-tile pattern database you build yourself … done when the PDB expands at least an order of magnitude fewer nodes than Manhattan." Run for this review: over 1,000 random solvable boards the mean heuristic value is Manhattan 36.7; one 6-tile PDB 16.3 (counting pattern-tile moves) or 33.9 (counting all moves); disjoint 6-6-3 PDBs 41.0. One 6-tile PDB is therefore *weaker* than Manhattan: with IDA* on eight boards it hit a 60-million-node cap on 8 of 8 (additive) and 5 of 8 (all moves), where Manhattan hit it on 2. The disjoint 6-6-3 set averaged 1.5 million nodes over twenty boards. Misplaced tiles hit the cap on every board, and plain A* would exhaust a laptop's memory long before.
  *Action:* ask for a disjoint 6-6-3 (or 7-8) partition; run IDA*, or keep A* and move to the 8-puzzle; use misplaced tiles only on short scrambles.

  → done 2026-12-28: IDA* with disjoint 6-6-3 databases, and the weak single database is now part of the lesson.

- **CAI-13 · P2 · accuracy · M10's complexity bullet.** "PlanSAT is PSPACE-complete; bounded PlanSAT is NP-complete." Bounded plan existence is also PSPACE-complete for propositional STRIPS in general (Bylander 1994, as stated in [Basel's planning course](https://ai.dmi.unibas.ch/_files/teaching/hs25/po/slides/po-b07.pdf)). It is NP-complete when the bound is written in unary (polynomially long plans) or for restricted fragments such as positive preconditions. The drawn moral, "plan length is what you pay for", survives only with that condition stated.

  → done 2026-12-28: stated with the condition, and Bylander added.

- **CAI-14 · P2 · accuracy · M10: the delete relaxation is "polynomial to solve approximately".** Finding *some* relaxed plan is polynomial; approximating the optimal relaxed cost h⁺ within a constant factor is not, unless P = NP (Betz and Helmert, 2009 — lead, not re-read here). Say "polynomial to solve, NP-hard to solve optimally".

  → done 2026-12-28: the lead was right. Betz and Helmert's Theorem 2 was read and the paper added.

- **CAI-15 · P2 · exercise fails · M16's finish line.** "Done when your error curves visibly decay at rate γ per sweep." γ is the contraction *bound*. On a 4×12 cliff grid with stochastic wind and a terminal goal, the measured per-sweep error ratio after 20 sweeps is 0.18–0.20 (wind 0.1) and 0.49–0.54 (wind 0.3) for γ = 0.9, 0.99 and 0.999 alike, because episodes end. *Action:* ask the reader to show the curve stays under the γᵏ bound and explain the gap, or make the task continuing.

  → done 2026-12-28: the curve must stay under the bound, and the reader explains why it falls faster. The second half was also wrong: the discount changes the route only when the wind is about 0.1% a step, and the patient agent is the one that walks the edge.

- **CAI-16 · P2 · exercise fails · M05's Sudoku finish line.** "Solves every [hard 17-clue] puzzle with node counts in the tens." MRV + degree + AC-3 on the not-equal arcs took a median 1,640 nodes on the three 17-clue puzzles and 601 on the twenty hard puzzles in `plb2`'s benchmark set; none came in under 100. It is in the tens only on easier puzzles (median 11 on 3,000 from a public "diabolical" bank). *Action:* say "thousands, not hundreds of millions", or add the hidden-single / alldifferent propagator M05 already teaches and let the reader see that it is what buys the last factor.

  → done 2026-12-28: a third solver with hidden singles. Medians measured at about 800,000, 600 and 50 nodes.

- **CAI-17 · P2 · reading pointers · Five chapter references and one page count are wrong.** Checked against publishers' contents pages and, for the paper, its OpenAlex record.
  - AIMA 4e gives machine learning **four** chapters (19–22), not six: `#before-you-start` says "six", and R-01's note says "the six machine-learning chapters (19–22)", which contradicts itself.
  - M16: AIMA POMDPs are §17.4 (definition) and §17.5 (algorithms); §17.3 is bandits. The page sends the reader to 17.1–17.4 for MDPs and 17.5 for POMDPs.
  - M06: in the *Handbook of Satisfiability*, chapter 3 is Complete Algorithms, 4 CDCL, 5 Look-Ahead. The page says "Chapters 3 and 4 (CDCL, look-ahead)".
  - M10, M11 and R-14: in *Automated Planning and Acting*, chapter 2 is deterministic models and chapter 3 is refinement methods; chapters 4 and 5 are temporal and nondeterministic models. The page assigns "Chapters 2 and 3" as classical planning and "4 and 5 (deliberation with refinement methods, acting)".
  - M15 and R-15: chapter 7 of *Algorithms for Decision Making* is exact MDP solutions, not utility (chapter 6 is).
  - M06 and R-34: the 1962 DLL paper is called "two pages"; it runs CACM 5(7), 394–397.

  → done 2026-12-28: all six.

- **CAI-18 · P2 · resource · R-14's link now lands on a different book.** `projects.laas.fr/planning/` is the home page of *Acting, Planning, and Learning* (Ghallab, Nau and Traverso, Cambridge, 2025), the successor. The 2016 book moved to `/planning/apa/`, with a free manuscript PDF, so its `Paid` tag needs a note. The successor also has a free preprint and is the better assignment for M11. This is the exact case the brief describes: "follow the redirect and read the title".

  → done 2026-12-28: R-14 points at the 2016 book's own page, now free, and the 2025 book is added and assigned in M11 and M22.

- **CAI-19 · P2 · accuracy · M13 calls loopy belief propagation "the direct ancestor of the decoding algorithms in modern error correction".** Gallager's iterative LDPC decoder (1962–63) predates Pearl's algorithm by two decades; turbo decoding was *recognised* as loopy BP afterwards. Say "the same algorithm as". `#next` already says it correctly.

  → done 2026-12-28.

- **CAI-20 · P2 · accuracy · M14 uses the kidnapped-robot problem to show that a particle filter handles multi-modal beliefs.** That is global localisation. A kidnapped robot is a recovery test which a plain particle filter also fails, as this module's own practice demonstrates ("teleport the robot … fixed the third with particle injection").

  → done 2026-12-28.

- **CAI-21 · P2 · internal promises · M07 sends the reader to things M22 no longer contains.** The why-paragraph says the search-and-learning result is one "which M22 returns to", and the trap says "precisely the failure mode M22 examines in language-model agents". The December rewrite of M22 covers neither. The AlphaZero argument now lives in M20.

  → done 2026-12-28: both pointers go to M20 or are gone.

- **CAI-22 · P2 · staleness · M19's "honest current picture" has no date and its newest source is from 2011.** "Perception is now entirely learned, planning and control mostly are not" is a claim about the present that AI-06's own robotics modules (vision-language-action models) complicate. Date it, source it, and link AI-06.

  → done 2026-12-28: dated, sourced to the ROS 2 maintainers' survey, and linked to AI-06 M19 for manipulation.

- **CAI-23 · P2 · routes · Two routes skip modules their modules say they need.** The solver route omits M08–M09, which M10's why-paragraph names as half of what planning joins. The uncertainty route omits M02–M04 (named by M19) and M08–M11 (named by M12). Add a line saying what to take from each.

  → done 2026-12-28.

- **CAI-24 · P3 · small corrections.** The Bitter Lesson says "70 years", not "sixty" (M20, R-102). Libratus beat the professionals in January 2017; 2018 is the paper (M07). M07's practice fixes one second per move, then asks "at which time budget MCTS overtakes alpha-beta", which one budget cannot show. "VCG is rarely deployed" (M18, checkpoint, mastery) should name the exception people know, Meta's ad auction (lead). R-129 calls the planning competition "biennial since 1998"; it has been irregular since 2011 (lead). M18 teaches voting and auctions but assigns neither of Shoham and Leyton-Brown's chapters on them (9 and 11 — lead). M03's "consistency implies admissibility" needs h(goal) = 0.

  → done 2026-12-28: every correction, including the leads. The VCG exception is dated to 2014, since no newer source for Meta was found.

### AI-02 · `classical-machine-learning` — Classical Machine Learning

- **CML-10 · P1 · staleness · M22's first disagreement is a generation behind, twelve days after the page was "Reviewed 2026-12-16".** It argues from TabPFN v2 (January 2025) and the first TabICL. Missing, all found by title on arXiv today: *TabPFN-2.5* ([2511.08667](https://arxiv.org/abs/2511.08667), November 2025; up to 50,000 rows; reports leading TabArena and "substantially outperforming tuned tree-based models"), *TabICLv2* ([2602.11139](https://arxiv.org/abs/2602.11139), February 2026; claims million-row scale), and *TabPFN-3* ([2605.13986](https://arxiv.org/abs/2605.13986), May 2026; claims to beat 8-hour-tuned boosted trees up to 1 million training rows). All three are the models' own authors, which is the caveat to print, not a reason to omit them. They contradict the page's standing summary that foundation models win "on small tables" and "tuned boosting remains the model to beat on larger ones" (`#about`, M11's title and closing block, M22, the decision-rule checkpoint).
  *Action:* rebuild that block; find an evaluation by someone other than the authors before settling the wording; reconcile `#about`, M11 and M22; change the practice's "TabPFN v2 or TabICL".

  → done 2026-12-28: M22 argues from TabPFN-2.5, TabICLv2 and TabPFN-3 and from two evaluations by groups with no model in the race, which agree on accuracy and disagree about reliability. `#about`, M11 and its title, the practice and the checkpoint follow. TabICL v1 was replaced by v2.

- **CML-11 · P1 · accuracy · M04's trap has the unit argument backwards.** "A variable measured in millimetres gets a coefficient a thousand times larger than the same variable in metres and is penalised a thousand times harder." The millimetre column is 1,000 times larger, so its coefficient is 1,000 times *smaller* and it is penalised *less*. The advice (standardise) is right; the reason given for it is the opposite of the truth.

  → done 2026-12-28.

- **CML-12 · P1 · exercise fails · M13's practice, one capstone item and an outcome rest on a picture that does not appear.** "1,000 points from a single isotropic Gaussian in 50 dimensions … Several will show convincing separated clusters." All six settings named were run (t-SNE perplexity 5, 30, 100; UMAP 5, 15, 50 neighbours): all six are one round cloud, and HDBSCAN finds no cluster in five and two weak cores (79% noise) at perplexity 100. The Distill article the module assigns shows apparent clusters at perplexity 2, not 30. Affected: M13's concept bullet and practice, Project 2(b) "a t-SNE figure showing clean clusters in pure noise", and the outcome "produce convincing-looking clusters from pure noise to prove it".
  *Action:* add perplexity 2, which does break the same cloud into many small clumps (run here, and it is the Distill article's own example), and say that the higher settings correctly show one blob. The contrast teaches more than six misleading pictures would. Reword the capstone item and the outcome to name the setting.

  → done 2026-12-28: perplexity 2 is the setting that shatters the cloud; the outcome and the capstone name it.

- **CML-13 · P1 · exercise fails · M20's duplicate-feature demonstration depends on the library.** "Add an exact duplicate … The attribution splits across the copies while the predictions are unchanged." With XGBoost or LightGBM defaults the first column wins every tie and the copy's SHAP value is exactly 0. scikit-learn's `GradientBoostingRegressor` does split it (1.50 → 1.01 + 0.49). XGBoost with `colsample_bytree=0.5` splits it about evenly, but the predictions change. Tell the reader which setup to use and that "0 for the copy" is the default outcome. The checkpoint and mastery claim repeat the unqualified version.

  → done 2026-12-28: both behaviours are shown and the reader explains the difference.

- **CML-14 · P2 · exercise fails · M07's first leak does not leak.** Scaling plus a variance threshold on the full data, then cross-validating, moved accuracy by −0.0004, −0.002 and −0.016 on three datasets: there is no inflated score to record, because neither step sees the label. The 5,000-noise-feature half works as described (0.98 leaked, 0.48 in a pipeline). "Rebuild both … and watch the scores collapse to chance" is also wrong for the first half, which has signal. *Action:* replace the first half with target encoding or supervised selection, and say plainly that unsupervised preprocessing leaks are usually tiny. That corrects the concept bullet's emphasis on scalers too.

  → done 2026-12-28: three leaks, ordered by whether the step sees the label.

- **CML-15 · P2 · exercise fails · M08's coverage check sits on the boundary.** With n = 999 and α = 0.1 the expected coverage for continuous scores is exactly 900/1000 = 0.900, so an average over 1,000 splits falls just below 0.900 about half the time (it landed in the stated 0.90–0.901 window in 45% of 40 repeats). Say "0.900 to within about 0.001".

  → done 2026-12-28.

- **CML-16 · P2 · reading pointers · Two Murphy citations name the wrong volume, one Hastie section is wrong.** M19 assigns chapter 36 of *Probabilistic Machine Learning: An Introduction* for causality; that book has 23 chapters, and chapter 36 (Causality) is in *Advanced Topics*, R-04. M21 assigns its chapter 19 "for distribution shift"; there it is "Learning with Fewer Labeled Examples"; distribution shift is chapter 19 of R-04 ("Beyond the iid assumption"). R-03's note repeats both. In M12, ESL §14.5 is principal components; clustering is §14.3 and EM is §8.5.

  → done 2026-12-28.

- **CML-17 · P2 · repetition · M21 states the impossibility theorem in two consecutive bullets.** The December pass added the sourced version ("The impossibility results: Kleinberg …") without removing the unsourced one above it ("The impossibility theorem: except in degenerate cases …").

  → done 2026-12-28.

- **CML-18 · P2 · the earlier review's outcome is not true · CML-05 says "the scikit-learn … filler citations are gone".** M21 still assigns "the model-persistence and inspection sections, which cover the mechanics of the monitoring you will need to build". Those sections do not cover monitoring.

  → done 2026-12-28.

- **CML-19 · P2 · repetition · M09 assigns the Cornell CS4780 SVM lectures twice**, once as "derive the dual at the board" and once as "the support-vector-machine and kernel lectures and their notes". Nothing checks for this; see X-29.

  → done 2026-12-28.

- **CML-20 · P2 · sourcing · Named results with no resource.** Ng and Jordan on generative versus discriminative classifiers (M05), Domingos's unified decomposition (M02), Bergstra and Bengio on random search (M07), the k-means++ guarantee (M12). The depth bar asks for the paper when a result is asserted by name.

  → done 2026-12-28: all four papers added and assigned.

- **CML-21 · P2 · staleness · R-21 has a successor.** Géron's *Hands-On Machine Learning with Scikit-Learn and PyTorch* came out in [October 2025](https://www.oreilly.com/library/view/hands-on-machine-learning/9798341607972/). The page recommends the 2022 Keras/TensorFlow edition to buyers with no mention of it.

  → done 2026-12-28: the 2025 PyTorch edition replaces the 2022 one, with a line for readers who own the older book.

- **CML-22 · P3 · small corrections.** "A single uniform Gaussian" (M12 trap) is a contradiction; say "a single Gaussian". A theorem did not "win a Turing Award"; Valiant did (M16, R-57). M03 credits Silverman with the 1.06 constant; that is the normal-reference rule, his recommended constant is 0.9 (lead).

  → done 2026-12-28.

### AI-03 · `deep-learning` — Deep Learning

- **DL-11 · P1 · accuracy · M23 closes its theory disagreement with a false statement.** "The bound that would end the argument — non-vacuous for a deployed model — does not exist as of 2026." It has existed since July 2024: Lotfi et al., *Unlocking Tokens as Data Points for Generalization Bounds on Larger Language Models* ([2407.18158](https://arxiv.org/abs/2407.18158)), "the first non-vacuous bounds for models that are deployed in practice", up to LLaMA2-70B. AI-02 already cites this group's 2022 paper and stops there. *Action:* add the paper here and on AI-02 M16; restate what is still missing (a bound tight enough to choose between models); re-check `#about`'s "the bounds it produces are numerically vacuous" and M19's PAC-Bayes bullet.

  → done 2026-12-28 on both pages: the bound exists, and what is missing is one tight enough to choose between models.

- **DL-12 · P1 · staleness · Two of M23's four disagreements stop before the evidence that moved them.**
  - *An optimiser after AdamW (2025):* the "yes" side ends with a 16B model. Since then *Kimi K2* ([2507.20534](https://arxiv.org/abs/2507.20534), 1 trillion parameters, 15.5T tokens, MuonClip) and *DeepSeek-V4* ([2606.19348](https://arxiv.org/abs/2606.19348), April 2026, 1.6T parameters) were trained with Muon. The "settling experiment … two orders of magnitude larger" has been run in production, though neither abstract describes an equal-tuning AdamW control. M04's "AdamW was still the default as of 2026" needs the same correction.
  - *Attention or a fixed-size state (2024–):* the newest evidence is June 2024. Missing: *Nemotron-H* ([2504.03624](https://arxiv.org/abs/2504.03624), hybrids to 56B) and *Kimi Linear* ([2510.26692](https://arxiv.org/abs/2510.26692)), a 48B hybrid that claims to beat full attention "for the first time … under fair comparisons", which is close to the matched-data comparison the module says would settle it. M10 has the same gap.

  → done 2026-12-28: both rewritten. The search also found evidence this review did not have: MiniMax abandoning hybrids, a proof separating hybrids from full attention, NVIDIA's matched optimiser study, a result where AdamW wins after fine-tuning, and 800 models trained on web text containing AI writing, which is close to the settling experiment for the model-collapse debate.

- **DL-13 · P1 · exercise fails · M02's region-counting practice shows the opposite of what it promises.** "Done when the region counts match the depth-versus-width prediction." Trained on a damped sine with three seeds each: one layer of 256 units has 117–130 linear pieces on the interval, two of 32 have 31–40, four of 16 have 44–68. The *shallow* net has the most. Exponential growth in depth is a maximum over weight settings; Hanin and Rolnick ([1901.09021](https://arxiv.org/abs/1901.09021), 2019) prove that at initialisation the average number of regions along a line grows only linearly in the number of neurons. *Action:* cite that paper, rewrite the finish line around it, and qualify the concept bullet ("can grow", not "grows"). As a teaching point it is better than the original. The three shapes are also not matched in parameters (769, 1,153, 865).

  → done 2026-12-28: matched parameter counts, Hanin and Rolnick assigned, and the reader predicts first.

- **DL-14 · P2 · accuracy · M21 teaches the 2017 calibration result as if it still described current networks.** "Modern networks are systematically over-confident, and … over-confidence increases with model capacity." Minderer et al. 2021 ([2106.07998](https://arxiv.org/abs/2106.07998)) found the most recent models, "notably those not using convolutions, are among the best calibrated" and the size trend much weaker. Assign both; the disagreement is the lesson. R-61's note needs the same date.

  → done 2026-12-28.

- **DL-15 · P2 · contradiction between pages · M22 against AI-02 M22.** "Tabular data of modest size, where the classical page's boosted trees remain the better default" is the regime in which AI-02 now says foundation models win. Fix it when CML-10 is done.

  → done 2026-12-28.

- **DL-16 · P2 · accuracy · M09's √d claim is too strong.** "At d = 128 the softmax is effectively an argmax from initialisation … the model trains extremely poorly or not at all." That assumes unit-variance queries and keys. A 3-layer character model with 128-dimensional heads and PyTorch's default initialisation reached 1.81 without the scaling and 1.71 with it after 750 steps: worse, not broken. The practice asks the reader to confirm that "each ablation's failure mode matches what the mechanism predicts", so say how large the effect is and when it becomes severe.

  → done 2026-12-28: the loss penalty was measured at three head sizes (0.03, 0.14 and 0.46) and is printed.

- **DL-17 · P2 · accuracy · Three historical or numerical slips.**
  - M08: the LSTM cell state arrives "nine years earlier" than the residual connection. It is eighteen (1997 and 2015), as the page's own note on R-25 says.
  - M21 and R-63: "seven of eight defences at one conference broken". The paper's current abstract: 7 of 9 relied on obfuscated gradients; 6 were circumvented completely and 1 partially.
  - M07's trap: applying modern recipes to a plain ResNet "closes most of the gap that was attributed to attention". In the ConvNeXt paper the recipe alone takes ResNet-50 from 76.1% to 78.8% against Swin-T's 81.3%: about half. The rest came from the design changes.

  → done 2026-12-28.

- **DL-18 · P2 · exercise fails · M07's receptive-field check.** "Done when the receptive-field calculation and the occlusion experiment agree." They usually will not: the *effective* receptive field is much smaller than the theoretical one (Luo et al., 2016 — lead), and a deep residual network's theoretical field exceeds a 32-pixel CIFAR image. The concept is missing from the module and should be what the exercise teaches.

  → done 2026-12-28: the effective receptive field is taught and is what the exercise maps. Luo et al. was read.

- **DL-19 · P2 · wording against the brief · RoPE "extrapolates better than learned absolute embeddings".** True only in that learned embeddings cannot extrapolate at all. Plain RoPE degrades beyond its training length, which is why position interpolation exists. M09's checkpoint and the mastery list both ask the reader to explain the claim as stated. Align it with AI-04's context-length material.

  → done 2026-12-28: M09, its checkpoint and the mastery line, with a link to AI-04 M12.

- **DL-20 · P2 · resources · Venue feeds are still assigned as reading.** M12's work-through has "[arXiv cs.LG] — follow the scaling-law authors rather than the topic", which is the pattern the brief bans and X-06 set out to remove.

  → done 2026-12-28: gone from M12. It stays in M23, where it comes with search terms.

- **DL-21 · P3 · small corrections.** Rumelhart, Hinton and Williams is four pages (533–536), not "two pages" (M03, R-15). M12's work-through still says Chinchilla's three approaches "agree", one bullet after saying a replication found the third did not until refitted. Unsourced named results: linear scaling of the learning rate, mode connectivity, saddle points (M04).

  → done 2026-12-28.

### AI-04 · `large-language-models` — Generative AI: Large Language Models

- **LLM-14 · P1 · staleness · All four M22 disagreements stop in 2025, and three of them have since moved.** Nothing in the frontier module is newer than December 2025, on a page marked "Reviewed 2026-12-16".
  - *Agents.* Both halves are superseded by the same organisation. The horizon trend is quoted as "roughly every seven months"; METR's [20 November 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) puts it at 3.61 months (95% CI 2.08–4.94), with public frontier models at up to 27 hours on verifiable tasks. The "not yet" side rests on the July 2025 trial (19% slower); METR's [24 February 2026 post](https://metr.org/blog/2026-02-24-uplift-update/) re-ran it from August 2025 and estimates task time 18% *lower* for returning developers (CI −38% to +9%) and 4% lower for new ones (−15% to +9%), calls the signal unreliable because developers now decline to work without AI, and is changing the design. The page names "a repeated trial with later tools" as the settling experiment. It has happened, and why it failed is the most instructive thing in the story. M15 repeats the old doubling time.
  - *Diffusion for text.* Missing: DiffusionGemma ([2608.00146](https://arxiv.org/abs/2608.00146), 31 July 2026, open weights) and Mercury 2 (February 2026), both reasoning-capable. "Gemini Diffusion, an experimental demo as of 2026-12" is no longer the state of Google's work. AI-05 M22 carries the same text and has to move with it.
  - *Readable reasoning.* Missing: *Monitoring Monitorability* ([2512.18311](https://arxiv.org/abs/2512.18311), December 2025), which measures what the page says somebody should measure, and the 2026 papers training for it or against it (lead: [2610.29734](https://arxiv.org/abs/2610.29734), [2610.28303](https://arxiv.org/abs/2610.28303)).
  - *RL adds or elicits.* Leads to read: [2606.15455](https://arxiv.org/abs/2606.15455) (diversity collapse as overtraining) and [2606.22317](https://arxiv.org/abs/2606.22317) (curriculum RL past the base model's boundary).

  → done 2026-12-28: all four rebuilt on 2026 evidence; the leads were read and used. AI-05 M22 moved with it, and Gemini Diffusion was replaced by DiffusionGemma on both pages.

- **LLM-15 · P1 · coverage · M03, "the architecture decisions in a modern LLM", ends in 2024.** Its newest decision is multi-head latent attention (DeepSeek-V2). It says a reader who finishes can open "a new model's technical report"; opening DeepSeek-V3.2 ([2512.02556](https://arxiv.org/abs/2512.02556), sparse attention), Kimi Linear (linear–full hybrid) or DeepSeek-V4 (compressed sparse attention, hyper-connections, Muon) shows three decisions the module never mentions. M12's "making it affordable" has the same gap: it covers cache eviction but not the learned sparse attention that long-context models now ship with. *Action:* add a section on sparse, compressed and hybrid attention, with ownership agreed against AI-03 M10 first.

  → done 2026-12-28: M03 has sections on sparse and compressed attention and on constrained residual connections. Ownership is recorded in `ARCHITECTURE.md`.

- **LLM-16 · P2 · contradiction between pages · Chinchilla.** M05 teaches "three independent estimation methods that agree", says "their agreement is the argument", and R-25 repeats it. AI-03 M12 tells the same reader that a 2024 replication found the third method inconsistent with the other two until refitted. Bring M05 into line and cite the replication.

  → done 2026-12-28.

- **LLM-17 · P2 · accuracy · Speculative decoding is not "free latency … the acceptance rate is the only variable" (M11).** The output distribution is unchanged, which is the true half. The speed-up shrinks or reverses once the server is compute-bound: vLLM's own documentation recommends it for "medium-to-low QPS … memory-bound workloads". That follows from the module's central fact, so it belongs in the module. R-46's "free speedup" needs the same condition.

  → done 2026-12-28: M11, the practice, the checkpoint and the resource note.

- **LLM-18 · P2 · exercise fails · M12's needle test contradicts M12.** "Build a needle-in-a-haystack test … you should reproduce the middle degradation." Six bullets earlier the module says models reach "near-perfect retrieval of a single planted fact", so on a current model the first heatmap will be flat. The point (the two heatmaps disagree) survives. Fix the promise, and date "a robust finding that persists in models with very large advertised windows", whose source is from 2023.

  → done 2026-12-28.

- **LLM-19 · P2 · sourcing · M13 gives one side of a contested result and tests it in the mastery list.** Random labels cost little (Min et al., 2022), therefore "task location rather than task learning". Wei et al. 2023 ([2303.03846](https://arxiv.org/abs/2303.03846)) find that larger models *do* follow flipped labels against their priors. The brief: "if the result is contested, assign both sides".

  → done 2026-12-28: both papers assigned, and the mastery line asks for both.

- **LLM-20 · P2 · sourcing · M08's LoRA claims have no source and the evidence exists.** "When LoRA underperforms full fine-tuning" and forgetting are what *LoRA Learns Less and Forgets Less* ([2405.09673](https://arxiv.org/abs/2405.09673)) measures. The practice needs its numbers to compare against.

  → done 2026-12-28.

- **LLM-21 · P2 · staleness · M09's GRPO variants stop at DAPO (March 2025).** GSPO ([2507.18071](https://arxiv.org/abs/2507.18071), used for Qwen3) changes the unit of the importance ratio, which is the kind of "one component removed" step the module is organised around. M20 describes on-policy distillation with no source.

  → done 2026-12-28: GSPO in M09, and on-policy distillation sourced in M20.

- **LLM-22 · P2 · coverage · M20, on small models, discusses no small model newer than phi-1 (2023).** Its three newest sources are R1, AWQ and llama.cpp. AWQ is also called "the quantisation method most used for on-device"; llama.cpp, which the module assigns for on-device use, uses its own GGUF formats (lead).

  → done 2026-12-28: Qwen3's small models, with the price of distillation against reinforcement learning, and LFM2.

- **LLM-23 · P3 · small corrections.** *GLU Variants Improve Transformer* is five pages, not "two pages" (M03, R-19). "The systems route" includes M20 and M21, whose modules say they need M05, M08, M10, M13 and M14, and only M05 is explained. M06 does not date "documented lore rather than theory".

  → done 2026-12-28.

### AI-06 · `world-models` — World Models

Read in full. The best page in the library: sequencing, sourcing and claims hold up, and nothing at P1 was found.

- **WM-09 · P2 · contract · M22 is still mostly a list of topics.** The brief asks for named disagreements, each with dated positions on both sides, what would count against each, and a settling experiment. "Pixels or latents" has the first three, without dates. Hierarchy, memory, learning from experience, compute and access, and safety each state one position or none. Six other pages were rewritten in December; this one and MA-01 M21 were not, and the December review records only MA-01 as open.

  → done 2026-12-28: five disagreements, both sides dated. The search showed that the hierarchical JEPA, called a proposal on two modules, was trained and published in October 2026.

- **WM-10 · P2 · effort · The hours leave out the compute.** M06 (two tasks plus Crafter, an ablation, three seeds per condition), M07 (four variants × two tasks × three seeds = 24 runs) and M10 (three tasks × two agents × five seeds = 30 runs, plus a train-ratio sweep) are each marked 6–7 hours. A reader finds out only after starting that these are days to weeks of GPU time. M19 asks for a fine-tuned video model in 6 hours. *Action:* print a compute line beside each of these practices ("about N GPU-hours on one card") and a one-seed version that still shows the effect. See X-28.

  → done 2026-12-28.

- **WM-11 · P2 · routes · The claim-auditor route skips what its last four modules say they need.** M17 names M13 and M14; M18 names M16 "and the systems of M13 to M15"; M22 names M13. None of M13–M15 is on the route and nothing says what to take from them. The simulator route omits M06, which M08, M14 and M21 name.

  → done 2026-12-28.

- **WM-12 · P3 · repetition · Two sets of three rows carry identical text**: "the VLA side of the comparison" (M19) and "the reactive closed-loop rung of the evaluation ladder" (M20). A work-through line should say what to take from *this* paper. WM-08's short notes are also still open.

  → done 2026-12-28: six rows rewritten. Of WM-08's 43 short notes, eighteen now say what to read; the rest are short but specific.

### CS-01 · `blockchain-systems` — Blockchain Systems

- **BS-13 · P1 · broken pointers · The page sends readers to the wrong modules of its sibling.** M16's why-paragraph says the MEV market "is M12 of the sibling page, and the two are meant to be read together". EF-01 M12 is perpetual futures; the MEV module is M13. M21's trap cites "M18–M19 of the sibling page" for token governance; those are NFT markets and governance as designed. It should be M19–M20. December's prediction-markets module shifted EF-01's numbers and these were not updated. The page's own `#next` has the right number. The mirror error is DEFI-10; the missing check is X-27.

  → done 2026-12-28.

- **BS-14 · P1 · already out of date · M23's elliptic-curve disagreement moved within days of being written.** The page says nothing about the attack's cost had been published "as of 2026-12-16". Press reports since then: Justin Drake said on 16 December that the Ethereum Foundation has [an unpublished attack](https://cryptobriefing.com/ethereum-foundation-drake-elliptic-curve-attack/), and a Tsinghua preprint of 15–16 December describes [a subexponential algorithm that its author estimates at about 2^151 operations on a 256-bit curve](https://cryptobriefing.com/kaiyi-zhang-ai-elliptic-curve-algorithm/), slower than the 2^128 of Pollard's rho. Both are second-hand here; find the primary statements before editing. M02, M14 and M15 teach secp256k1, BLS and KZG with no pointer to M23, and each needs one sentence.

  → done 2026-12-28: from the Ethereum Foundation's own posts, the preprint, a costed estimate for the pairing curves and the core developers' call of 17 December. M23 separates what is public from what is claimed and withheld; M02, M14 and M15 point to it. The Foundation has also told users to treat BN254 as insecure, which M15 now says.

- **BS-15 · P2 · accuracy · The availability-accountability dilemma is misstated in M06 and M07.** M06: "a protocol cannot be both live under asynchrony and accountably safe". The result (Neu, Tas and Tse, [2105.06075](https://arxiv.org/abs/2105.06075)) is about *dynamic participation*: "in an environment with dynamic participation, no protocol can simultaneously be accountably-safe and live". M07 repeats it with LMD-GHOST giving "liveness under asynchrony"; its guarantee is availability when many validators are offline. The checkpoint asks the reader to argue in these terms. The paper is named but is not a resource.

  → done 2026-12-28.

- **BS-16 · P2 · contradiction · R-33 against M06.** The note says "Diem, Aptos and Sui all descend from" HotStuff. M06 says "Sui never did", and M17 agrees.

  → done 2026-12-28.

- **BS-17 · P2 · staleness · The page tells readers to use a 2018 book whose second edition exists.** R-03 is the first edition of *Mastering Ethereum*, "Pre-Merge … historical". A [second edition](https://www.oreilly.com/library/view/mastering-ethereum-2nd/9781098168414/) (Parisi, Mazza and Pozzolini, O'Reilly, late 2025) covers consensus, rollups and zero-knowledge proofs. M09 and M10 assign chapter numbers from the old one.

  → done 2026-12-28: the authors' free online second edition replaces the first, with chapters reassigned.

- **BS-18 · P2 · reading pointer · M05 assigns *Mastering Bitcoin* "chapter 8 on the network".** In the third edition, which the page insists on, chapter 8 is signatures and chapter 10 is the network.

  → done 2026-12-28.

- **BS-19 · P2 · sourcing · M12's trap states a statistic with no source.** "Most large losses since 2021 have been in audited code, and a substantial share were not contract bugs at all." EF-01 already carries the crime report that could support or correct it.

  → done 2026-12-28: replaced by CoinGecko's 2026 figures.

- **BS-20 · P3 · routes.** The working-knowledge route says which modules to skip but omits M08, M11, M14, M16 and M21–M23 from both lists, and M12 needs M11.

  → done 2026-12-28.

### EF-01 · `defi-and-onchain-economics` — DeFi, NFTs and On-Chain Economics

- **DEFI-10 · P1 · broken pointers · M13 and `#next` send the reader to "M17 of Blockchain Systems" for the MEV plumbing.** CS-01 M17 is alternative L1 architectures; the plumbing is M16. Together with BS-13, each page now points at the wrong half of the pair both call "written to be read together".

  → done 2026-12-28.

- **DEFI-11 · P1 · exercise cannot work · Capstone Project 1 asks for an attack its own M10 rules out.** "Manipulate the TWAP with a flash loan to borrow more than your collateral supports … Done when: the exploit works." A flash loan is repaid in the transaction that took it, so the moved price is in force for zero seconds and contributes nothing to a time-weighted average. Worked example: a 100× price set and undone inside one block leaves a 30-minute average at 1.00; held for one 12-second block it is 1.66. M10 says exactly this ("you must hold the price away from equilibrium for the window"). *Action:* have version one read the spot price and version two the time-weighted average. That keeps the lesson and makes both runs demonstrable.

  → done 2026-12-28: version one reads the spot price, and the reader shows why the same loan leaves the average alone.

- **DEFI-12 · P1 · accuracy · M09 says USDC's reserves "were never at risk of loss" in March 2023.** The $3.3bn was almost entirely an uninsured deposit at a failed bank. It became safe only when regulators used the systemic-risk exception on 12 March to make all depositors whole ([joint statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312b.htm)). M09 calls it "the mechanism to understand", then states it wrongly in the concept bullet ("the reserves were fine") and the trap; the checkpoint and the mastery line build on both. The real lesson, that redemption stopped *and* the reserve's value was uncertain for a weekend, is better.

  → done 2026-12-28: the concept, the trap, the checkpoint and the mastery line, with the joint statement assigned.

- **DEFI-13 · P2 · accuracy · M07's evidence line mixes two benchmarks.** "A majority of concentrated-liquidity positions studied underperform simply holding, once LVR is accounted for." The two assigned studies measure impermanent loss against holding, not LVR. One reports an aggregate ($199.3m in fees against $260.1m of loss over 17 pools); the other's abstract says performance "can vary wildly". Quote the figures and drop "once LVR is accounted for", which contradicts the module's own argument that the two benchmarks differ.

  → done 2026-12-28.

- **DEFI-14 · P2 · sourcing · M07's block-time claim comes from a paper that is not on the page.** That losses grow with block time, and that shorter blocks help, is from Milionis, Moallemi and Roughgarden 2023 ([2305.14604](https://arxiv.org/abs/2305.14604)), which adds fees and discrete blocks to the model. The assigned 2022 paper is continuous-time.

  → done 2026-12-28.

- **DEFI-15 · P2 · resource · R-03 opens a different book.** The *Number Go Up* link (`penguinrandomhouse.com/books/704726/…`) shows *Devin's Gift*, a children's book. See X-31.

  → done 2026-12-28.

- **DEFI-16 · P2 · dates · Several sentences expire within a month.** See X-26. Also "which was not true two years ago" (M09) has no date to count from.

  → done 2026-12-28.

- **DEFI-17 · P3 · small points.** The working-knowledge route includes M14, which says it needs M12, and omits M12. `increaseAllowance` (M02) was removed from OpenZeppelin's ERC-20 in version 5 (lead).

  → done 2026-12-28: the lead was right, and the removal is dated.

### MA-01 · `information-theory` — Information Theory

The most finished prose on the site. The arithmetic checked here is right, including M10's finite-blocklength figures, M15's leakage toy, M11's 15 deletion patterns and M05's typical-set fractions. The errors are in what practices promise and in one codec.

- **IT-10 · P1 · accuracy · M06 teaches that zstd "replaced Huffman with tANS". It uses both.** zstd entropy-codes literals with Huffman and the match sequences with tANS (FSE); section 3.1.1.3.1 of the RFC the module assigns is about Huffman-compressed literals. The checkpoint is built on the mistake: "explain … why zstd replaced Huffman with tANS … and say what would have to be true for Huffman to still be the right choice". The right answer to the second half is "zstd's own literals". That is a better checkpoint than the current one.

  → done 2026-12-28: M06, its checkpoint and the resource note.

- **IT-11 · P1 · exercise fails · M13's finish line is backwards.** "Done when your empirical curve sits above the Gaussian R(D) bound computed from the coefficient variances." A Gaussian is the *hardest* source of a given variance, so its R(D) is an upper bound for other sources, and image coefficients are far from Gaussian. On scikit-learn's two sample photographs (8×8 DCT, six step sizes, ideal per-frequency entropy coding) the measured rate was *below* the Gaussian curve at every point: 1.34 against 1.73 bits per pixel at step 32 on one, 0.39 against 0.87 on the other. M09's trap makes the same point for noise. *Action:* ask the reader to explain why the curve falls below, and use a synthetic Gaussian source for the "above" case.

  → done 2026-12-28: a Gaussian source above its curve and a photograph below its own.

- **IT-12 · P2 · accuracy · M01's trap contradicts itself in one sentence.** A page of Shakespeare and a page of random letters "carry the same number of bits, and the random page carries more". It means that they cost the same under a letter-frequency model, and the random page costs more under a model that knows English. Say that.

  → done 2026-12-28.

- **IT-13 · P2 · accuracy · M19 misstates Kelly's result, and its practice inherits the error.** "The doubling rate of an optimal gambler equals the mutual information between the side information and the outcome." It is the *increase* in doubling rate due to side information that equals I(X;Y) (Cover and Thomas, chapter 6, which the module assigns). The two agree only when the odds give no edge without the side information. "Done when your measured growth rate matches the mutual information" fails for most "known odds" a reader might pick.

  → done 2026-12-28: the reader measures the difference at two sets of odds.

- **IT-14 · P2 · staleness · R-96 cites an obsolete RFC.** RFC 8478 has been [obsoleted](https://www.rfc-editor.org/info/rfc8478) by RFC 8878.

  → done 2026-12-28.

- **IT-15 · P2 · contract · M21 is still a map of topics.** The remaining half of X-23. Communication over semantic channels, the constant-gap programme and the compression view of scaling laws each have two sides that can be named and dated.

  → done 2026-12-28: three disagreements (meaning in communication theory, answers to within a constant, compression and ability), then the open problems. The feed and venue rows were left as they were.

- **IT-16 · P3 · small points.** M02's practice depends on an unstated convention: with "third-order" meaning three preceding characters, *Pride and Prejudice* gives 1.95 bits per character and beats xz (2.32), against the stated result; with Shannon's trigram meaning it gives 2.63 and the exercise works. Say which. M04 says binned mutual information "climbs without bound"; M18 says it saturates at log n. M12 has one identical row text used twice and M20 three times.

  → done 2026-12-28.

## Links and identities

- Resolved by title: all 412 arXiv entries and all 141 DOI entries on the eight pages.
  Every one is the work its page says it is.
- Fetched with redirects followed and titles compared: 514 other addresses. Two open the
  wrong book (X-31) and one now opens a successor (CAI-18). A few failures (`docs.circom.io`,
  `image-net.org`, `nlp.stanford.edu`, `icaps-conference.org`, `aamas-conference.org`,
  Springer and Nature 503s) look like refusals to this environment, not dead pages.
- Not re-checked: YouTube and GitHub addresses, which December covered.

## What was checked and held up

Recorded so that nobody re-derives it: M10's finite-blocklength figures, M05's typical-set
probabilities and M15's leakage toy on MA-01; the logarithmic-scoring-rule costs in EF-01
M11; the o1 planning figures in AI-01 M22 (the 83-second time is for Mystery Blocksworld
only; plain Blocksworld is 40); the 2025 competition counts in AI-02 M11; the speech
leaderboard's 86 systems in AI-03 M16; the prompt-caching multipliers in AI-04 M21; and the
memory arithmetic in AI-03 M11.

## Method

- All prose above `#resources` was read in full on the eight pages. Resource notes were read
  in full on AI-01 and AI-03, for the most part on AI-02 and AI-04, partly on CS-01, and only
  where a finding pointed there on EF-01, MA-01 and AI-06.
- Exercises were run on a four-core machine: a C++ iterative-deepening solver with pattern
  databases; a Sudoku solver on public puzzle sets; value iteration on a cliff grid;
  scikit-learn, UMAP, XGBoost, LightGBM and SHAP; small PyTorch networks; and DCT coding of
  two photographs. The scripts were throwaway, which X-24 recommends changing.
- Recent claims were checked against arXiv abstracts, METR's own posts, the Federal Reserve,
  the RFC Editor and publishers' pages. The abstract, not the whole paper, was read unless a
  figure from inside it is quoted.
- Not done: a browser render. No page changed since the last one.

## What is still open

Updated at the end of the third session on 2026-12-28.

- ~~AI-01's refresh~~ → done 2026-12-28: every module searched for work since mid-2025, every
  link checked for status, address and title, and `syllabus:reviewed` moved. Seven modules
  changed (M05, M06, M07, M16, M19, M21, M22); World Models M21 and M22 followed, because
  they still said frontier systems scored below 1% on ARC-AGI-3.
- ~~Two ownership questions from December~~ → decided and done 2026-12-28: EF-01 M22 owns
  *Van Loon*, now with the opinion itself assigned and what it left open; CS-01 M12 owns
  read-only re-entrancy, now with the Curve case and its source. Each page names the other's
  subject in one sentence and links it.
- **AI-05** has had its mechanical checks and not a full review. Done: every link outside M17
  confirmed, chapter references read off the contents pages (four were wrong), ten exercises
  run (seven corrected), compute lines on M07, M13, M14 and M21, and M22 brought up to
  October 2026. Not done: M17 was not reviewed at all, including its set of five identical
  rows, and the prose of the other modules was not read as a sceptic would. Its
  `syllabus:reviewed` date has not moved.
- **Exercises**: 66 of the 201 have been run (`tools/practice-checks/`). Of the rest, some
  need a GPU, a pretrained model or the reader's own data and cannot be run here; others
  are derivations or essays; and some could be run and have not been.
- **After 26 January 2027**: Glamsterdam and the elliptic-curve disclosures on CS-01 (X-26).
- **Refreshes**: MA-01 was last re-researched on 2026-08-07 and is the next one due. AI-03
  M14 and M17 rest on sources over two years old.
