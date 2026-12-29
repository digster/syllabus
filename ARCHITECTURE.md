# Architecture

What this repo is structurally, and why. The editorial brief — what a topic page
must contain and to what depth — lives in `CLAUDE.md`; this file covers the
mechanics. `LEARNINGS.md` records things that bit us.

## The big picture

A hand-written static site, published by GitHub Pages from the `/docs` folder on
the default branch. There is no build step, no framework, no bundler, no
package.json and no CI. What is committed is what is served.

That is a deliberate constraint rather than an omission. The content is long-form
prose with a dense internal link graph and a life measured in years; a build step
would add a failure mode between writing and publishing without making any of the
actual work easier. The cost is that consistency across pages is a convention
enforced by review, not by a compiler — which is why the pre-flight checklist in
`CLAUDE.md` exists and why every page is verified with a script before shipping.

The scripts live in `tools/`: two standard-library Python files and their tests.
They are authoring aids, not a build step — they edit and check files that are
committed as written, nothing runs at deploy time, and the site does not depend on
them. They were rebuilt from scratch in four sessions before being committed on
2026-12-07; change them through their tests rather than rewriting them.

```
CLAUDE.md                       the editorial brief and the page contract
PROMPT.md                       log of what was asked for, one entry per session
ARCHITECTURE.md                 this file
LEARNINGS.md                    accumulated gotchas; read before starting a page
README.md                       orientation and publishing notes
memory/YYYY-MM-DD.md            per-session work log
templates/topic-template.html   copy this to start a page; never published
tools/wire.py                   generates a page's citation graph from resource titles
tools/audit.py                  checks pages against the contract in CLAUDE.md
tools/practice-checks/          runs the exercises and tests their finish lines
tools/tests/                    unittest suite for both, including the real pages
reviews/YYYY-MM-DD-*.md         editorial reviews: findings with ids, to be worked through
docs/                           the entire published site
  .nojekyll                     stops GitHub Pages running Jekyll over /docs
  index.html                    the catalog
  assets/style.css              the only stylesheet — the class contract
  assets/site.js                rail scroll-spy + catalog filter, both optional
  <topic-slug>/index.html       one self-contained page per topic
```

## Components and boundaries

**A topic page is self-contained.** All of its prose, its citation graph and its
resource list live in one HTML file. Pages never link to each other's fragments,
only to each other's root (`../other-slug/`). Adding, editing or deleting a topic
touches exactly two files: its own `index.html` and the catalog.

**The stylesheet is the contract between pages.** Every visual pattern a page may
use is a class in `docs/assets/style.css`, and the file's header says so. A page
that needs a pattern the stylesheet lacks adds the class *there*, with a comment
explaining why, rather than introducing a `<style>` block or an inline style. The
one permitted inline style in the whole repo is the rail's `margin-top` on the
"Also" `rail-label`, and it is in the template. A page organised in parts groups
its rail as one `rail-label` + `rail-list` pair per part, spaced by the
stylesheet's `.rail-list + .rail-label` rule (`world-models` and `robotics`, as of
2026-12-29). Work-through rows (`.assigned li`) are blocks with a hanging indent,
not flex lines, since 2026-12-16 — see `LEARNINGS.md`.

**JavaScript is decoration.** `site.js` adds rail scroll-spy on topic pages (across every rail list, so grouped rails work) and a
substring filter on the catalog. Both degrade to nothing: with JS off the rail is
a list of working anchors and the catalog shows every card. No page may depend on
it, and every page is verified with `javaScriptEnabled: false`.

## Who owns what

One page teaches a subject; the others name it in a sentence and link the owner.
`CLAUDE.md` (*More than one page*) makes this a rule, and this table is where the
decisions are kept — they used to live only in session logs. Add a row before
writing a page that touches a subject another page teaches. Codes are the
catalog's: AI-01 `classical-ai`, AI-02 `classical-machine-learning`, AI-03
`deep-learning`, AI-04 `large-language-models`, AI-05
`generative-models-beyond-language`, AI-06 `world-models`, CS-01
`blockchain-systems`, EF-01 `defi-and-onchain-economics`, EN-01 `robotics`, MA-01
`information-theory`.

Decided when the pages were planned (2026-08-09 and 2026-12-07):

| Subject | Owner | What the other pages do |
|---|---|---|
| Search, CSP, SAT/CDCL, classical planning | AI-01 | AI-04 contrasts language-model planning against it |
| MDPs, Bellman equations, tabular RL, POMDPs | AI-01 | AI-03 and AI-06 assume it and link back |
| Bayesian networks, d-separation, HMMs, Kalman and particle filters | AI-01 | AI-02 owns EM for mixtures only; AI-06 reads a latent posterior as a learned filter |
| Monte Carlo tree search, MuZero as search | AI-01 | AI-06 studies MuZero's learned *model* |
| Gaussian processes, MCMC, variational inference | AI-02 | AI-01 cites it for inference machinery |
| PAC learning, VC dimension, Rademacher complexity | AI-02 | AI-03's theory module starts where it ends |
| The transformer *architecture* | AI-03 | AI-04 assumes it and teaches the design *decisions* |
| CLIP, ViT, contrastive and masked self-supervised learning | AI-03 | AI-05 assumes CLIP at guidance; AI-06 assumes the SSL objectives |
| Deep RL — DQN, PPO, SAC (one module) | AI-03 | AI-01's RL module ends by pointing here; AI-06 assumes it |
| Tokenisation, scaling in practice, serving | AI-04 | AI-03 covers scaling laws as a research result |
| RLHF, DPO, GRPO, verifiable-reward training | AI-04 | AI-03's deep-RL module names the split |
| Language-model agents and interpretability of language models | AI-04 | AI-06 takes only the implicit-world-model question |
| VAEs, flows, GANs, score matching, diffusion, flow matching | AI-05 | AI-03's architecture modules point here |
| Video diffusion and 3D generation | AI-05 | AI-06 assumes them |
| Discrete diffusion for text | AI-05 | AI-04 names it as the live alternative to autoregression |
| Learned dynamics models, model-based RL beyond one bullet, Dreamer | AI-06 | AI-03 gives them a single bullet |
| Joint-embedding predictive architectures | AI-06 | AI-03 names them in its self-supervised module |
| Causal and real-time video generation; evaluating the world-model claim | AI-06 | AI-05 states the claim and its evidence in one module |

Added on 2026-12-16, while working through `reviews/2026-12-15-editorial-review.md`:

| Subject | Owner | What the other pages do |
|---|---|---|
| Nearest neighbours, kernel density estimation, the curse of dimensionality | AI-02 M03 | AI-05 assumes them; AI-04's retrieval module uses approximate search |
| Conformal prediction | AI-02 M08 | — |
| Anomaly and outlier detection | AI-02 M14 | — |
| Tabular foundation models and the boosting-versus-neural question | AI-02 M22 | AI-03 does not repeat it |
| Double descent | AI-02 M22 (linear, random-feature, the regularisation reply) | AI-03 M06 teaches the deep version and cites AI-02's sources |
| Pretrained forecasters (Chronos, TimesFM, Moirai) | AI-02 M18 | — |
| Dense prediction after 2020 (DETR, Mask2Former, SAM) | AI-03 M15 | AI-06 uses DINOv2 features as components |
| Speech recognition (CTC, transducers, wav2vec 2.0, Whisper) | AI-03 M16 | AI-05 M15 owns audio *generation*, codecs and TTS |
| Self-distillation backbones (DINO, DINOv2, DINOv3) | AI-03 M13 | AI-06 builds on them and owns JEPA |
| Linear attention, state-space layers and hybrids; how much attention a model needs | AI-03 M10 (mechanism) and M23 (the disagreement) | AI-04 M03 names the route in a sentence and links them |
| Learned sparse and compressed attention, constrained residual connections | AI-04 M03, as decisions read off released models | AI-03 M10 says why sparsity came back and links it |
| Mixture-of-experts routing | AI-03 M10 | AI-04 M03 cites multi-head latent attention and links AI-03 for MoE |
| Model collapse and synthetic data | AI-03 M23 (as a disagreement) | AI-04 M22 links it; AI-05 names it |
| Diffusion versus autoregression for text | AI-05 M22 (mechanism and the disagreement) | AI-04 M22 carries the same disagreement with the same conclusion, kept in step |
| Training-data copyright: text and the US rulings | AI-04 M04 | AI-05 M21 links it |
| Image provenance, watermarking, the UK image case, AI Act Article 50 | AI-05 M21 | AI-04 M04 links it; AI-04 M16 owns *text* watermarking |
| Prediction markets | EF-01 M11 | CS-01 does not teach them |
| Tornado Cash sanctions and *Van Loon* | EF-01 M22 (the ruling and its limits) | CS-01 M19 names it in a sentence; it owns the developer-liability cases (Pertsev, Storm, Samourai), which EF-01 links |
| Read-only re-entrancy | CS-01 M12 | EF-01 M14 names it in a sentence, as a reason to distrust a price read mid-transaction |
| Bitcoin after Taproot: inscriptions, relay policy, BitVM, covenants | CS-01 M22 | EF-01 M17 links it for inscriptions as NFTs |
| Post-quantum migration of blockchains, and the December 2026 elliptic-curve claims | CS-01 M23 (as a disagreement) | CS-01 M02, M14 and M15 point to it; MA-01 M20 owns quantum information itself |
| Quantum LDPC codes and below-threshold surface codes | MA-01 M20 | — |
| ARC as an instrument | AI-01 M21 (what it measures), AI-06 M21 (ARC-AGI-3 and agents) | AI-01 points to AI-06 for ARC-AGI-3 |
| Whether video generators learn physics | AI-06 | AI-05 M22 and AI-03 M23 state it as a disagreement and link AI-06 |
| List decoding of Reed–Solomon codes, and how far proximity gaps hold | MA-01 M11 (the codes) | CS-01 M15 teaches what it does to the security of deployed proof systems and links MA-01 |
| KelpDAO and rsETH, April 2026 | CS-01 M18 (the bridge's configuration), EF-01 M08 (the bad debt in the lending market) | each names the other's half in a sentence; both assign the incident report |
| Loss spikes caused by finite precision | AI-03 M22 (the arithmetic) | AI-04 M06 names it among the causes of spikes in pretraining |
| Attacks on language models, adaptive evaluation of defences | AI-04 M18 | AI-03 M21 keeps to image classifiers and links AI-04 |

Added on 2026-12-29, when `robotics` (EN-01) was built. No module was removed from another page:

| Subject | Owner | What the other pages do |
|---|---|---|
| Rotations and poses, kinematics, rigid-body dynamics, actuators | EN-01 M02–M06 | — |
| LQR, trajectory optimisation, MPC with a known model | EN-01 M09, M10 | AI-06 M02 keeps a compact version, because its later modules depend on it, and links EN-01 |
| Sampling-based MPC (CEM, MPPI) with learned models; PILCO | AI-06 M02 | EN-01 M10 names it and links |
| Kalman, extended Kalman and particle filters | AI-01 M14 | EN-01 M12 assumes them and teaches filtering with rotations, observability and preintegration |
| Configuration space, PRM, RRT, RRT* | AI-01 M19 | EN-01 M18 starts where it ends: collision checking, trajectory optimisation, convex sets, time scaling |
| SLAM as a factor graph, robust and certifiable back ends, map types | EN-01 M13 | AI-01 M19 introduces the problem and links |
| Contact mechanics, simulators' contact models, grasping, legged balance | EN-01 M15–M17 | AI-06 M02 names simulators in two bullets |
| Wheeled and aerial navigation systems | EN-01 M19 | AI-01 M19 names the planners inside Nav2; AI-01 M20 owns multi-agent path finding |
| Task and motion planning, behaviour trees | EN-01 M20 | AI-01 M10 owns symbolic planning itself |
| Sim-to-real transfer and domain randomisation | EN-01 M21 | AI-06 M02 keeps one bullet; AI-03 M17 owns PPO and SAC |
| Imitation learning, vision-language-action models, evaluating a robot policy | EN-01 M22–M24 | AI-06 M19 names VLAs as the comparison and links |
| World-action models, and WAMs against VLAs | AI-06 M19 | EN-01 M24 and M26 link it |
| General language models used directly as robot policies | EN-01 M24 and M26 (as a disagreement) | AI-06 does not mention it yet |

**Named, not built.** `robotics` left these out on purpose and names each in one line of its
`#next`, in plain text under exactly this name, so that the mention can be found and turned
into a link the day the page exists: *Control theory*, *Robot design*, *Multi-robot systems
and swarms*, *Surgical and medical robotics*, *Autonomous driving*, *Human–robot interaction*.
List every unbuilt topic that any page names in its `#next` with:

```bash
awk '/id="next"/{n=1} /id="resources"/{n=0} n && /<li><strong>[^<]/{print FILENAME": "$0}' docs/*/index.html | cut -c1-160
```

Observed on the pages on 2026-12-15 and still open — decision 9 in the review is the owner's:

| Subject | As the pages stand | Open question |
|---|---|---|
| Protocol layer versus economic layer | CS-01 teaches consensus, execution, scaling, bridges, privacy and protocol governance; EF-01 teaches markets, lending, stablecoins, oracles, NFTs, DAO governance and regulation | none — both pages say so |
| MEV | CS-01 M16 teaches the plumbing, EF-01 M13 the market; each says they are two halves | none |
| Erasure coding and data availability | MA-01 M11 owns the code, CS-01 M14 the sampling argument | none |
| Mechanistic interpretability | AI-03 M20 owns the methods, AI-04 M17 the results on language models; levelled on 2026-12-16 and cross-linked | keep the split, and keep them level |
| Whether language models plan or model the world | AI-01 M22 (planning), AI-04 M15 and M22 (agents), AI-06 M16 (implicit world models) | as of 2026-12-28 AI-01 M22 holds the planning evaluations and the other two link it; one owner, or a rule for keeping three in step, is still undecided |

## The citation graph — the one non-obvious invariant

This is the structural idea the whole page format hangs on, and the thing most
likely to be broken by a careless edit.

Outbound links to the open web appear **only** in the `#resources` section at the
bottom of a page. The syllabus body links to resources by in-page anchor:

```html
<a class="cite" href="#r-07" data-code="R-07">Designing Data-Intensive Applications</a>
```

`data-code` is what renders the little `R-07` marker, via `.cite::after`, and it
must match the target's visible code. Each resource carries the reverse edge:

```html
<span class="r-used">Used in <a href="#m3">M03</a> <a href="#m7">M07</a></span>
```

Both directions must be complete: no citation without a target, no resource
without at least one citation. Resource ids are zero-padded and run continuously
across all nine resource groups in page order, so **renumbering is all-or-nothing**
— either retire an id and leave the gap, or renumber the whole list and fix every
citation and every `data-code` in the same commit.

**Generate the graph, do not maintain it.** Write each citation with the
resource's title as its link text and placeholder numbers (`href="#r-00"
data-code="R-00"`, `<span class="r-used">USED</span>`), then run
`python3 tools/wire.py draft.html docs/<slug>/index.html`. It numbers resources
in document order, resolves citations by title (or through an alias file for short
labels), regenerates every back-reference, fills the `{{N_MODULES}}`,
`{{N_RESOURCES}}` and `{{N_HOURS}}` placeholders, and writes nothing if a title
is duplicated, a citation resolves to nothing, or a resource is cited by no
module. Because nothing points at a number until wiring, inserting a resource
mid-list costs nothing. It does not rewrite resource codes written in prose
("read R-19 first"); the audit warns about those.

Why anchors rather than direct links: it keeps the syllabus readable as prose,
forces every recommendation through one vetted, annotated list, makes the
"is this resource actually used" question mechanically checkable, and means a
dead URL is fixed in exactly one place.

## Catalog wiring

`docs/index.html` holds cards between `<!-- CATALOG:START -->` and
`<!-- CATALOG:END -->`. Cards are grouped by `<section class="cat-group">`, one
per category, in alphabetical order by heading. A card's code is a two-letter
category prefix plus a sequence number within that category (`CS-01`, `EF-01`,
`MA-01`), so codes are stable under the insertion of new categories.

The filter in `site.js` matches against each card's entire `textContent`, so the
`card-desc` is doing double duty as search text — write it with the words a
reader would actually type, not just the ones in the title.

## Verifying a page

Two halves. The contract is checked mechanically:

```bash
python3 tools/audit.py <slug>   # or no slug: every topic page
```

It fails on anything structural — module parts and their order, one citation per
work-through item, the rail, gapless resource ids, `data-code` agreement,
back-references equal to the set of citing modules, dangling anchors, counts in
meta tags, hero, footer and catalog card, hours (hero, "Full course" and every
partial route against the modules it lists), dates,
style rules, external links above `#resources`, leftover placeholders. Its
docstring lists exactly what it checks.

It warns about rules in `CLAUDE.md` that the published pages did not all meet
when the rule was written: resource codes in prose, a citation whose text is not
its resource's title (the page cannot be re-wired), a why-paragraph that names no
module, an inline element in a work-through row, cost tags that are not exactly
`Free` or `Paid`, a tag span with an unknown class, Core on more than 15% of
entries or on a Communities entry, an undated byline, a module whose newest dated
source is over two years older than the review date, a missing
`syllabus:reviewed`, a short `#about`, a `#mastery` list that is short, long or in
the wrong voice, a catalog card over seventy words, a plain-http resource link,
and a Talks & video entry whose address is a channel, handle or feed. Ten
http links remain on five pages (December 2026) because their hosts serve no
https; that warning will stay until they do. A warning is a to-do, not
a style opinion: a new page should ship with none it cannot explain, and each
check is meant to become a FAIL once all nine pages are clean of it. The numbers
are constants at the top of `audit.py` and mirror the brief — change the brief
first.

Before changing either script, run the suite:

```bash
python3 -m unittest discover -s tools/tests
# or: uv run --no-project python -m unittest discover -s tools/tests
```

`test_site.py` audits every published page and re-wires every page whose citations
use exact titles, byte for byte, both idempotently and from placeholders. As of
2026-12-15 that is three pages of nine: the other six cite some resources by a
short label whose alias table was never committed, so `wire.py` refuses them
until the labels are made to match the titles. A change
that breaks a known-good page fails there, which is what makes a green result mean
something (`LEARNINGS.md`, "Verify the page against a page that is known good").

Rendering is the other half, and no script in `tools/` covers it. Serve the site
and drive a browser:

```bash
python3 -m http.server -d docs 8765
```

Playwright's browsers are pre-installed but the npm package may not match; launch
with an explicit path if a plain `chromium.launch()` fails (it needed none in the
2026-12-07 environment; see `LEARNINGS.md`):

```js
chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' })
```

What to assert, at 380/768/1280 px and with JavaScript both on and off:

- `document.documentElement.scrollWidth <= clientWidth` — no horizontal scroll.
  380 px is the binding case and it has caught real bugs twice.
- every `a[href^="#"]` resolves to an element that exists.
- rail order matches module order (the audit checks this too, without a browser).
- on the catalog, the filter finds the new card by the words a reader would type.

Wait for `document.fonts.ready` before measuring, and record which font families
loaded. Until December 2026 the Google Fonts stylesheet was unreachable from the
sandbox (`ERR_CONNECTION_RESET`) and every check ran on fallback fonts, which are
narrower; on 2026-12-15 the fonts loaded and three pages that had always passed
scrolled sideways at 380 px. A pass on fallback fonts is not a pass. A favicon
404 in the console is harmless.

## Checking that exercises work

The audit can see that a practice exists, not that it can be finished.
`tools/practice-checks/<slug>/` holds one script per exercise a laptop can test, each
asserting the finish line printed on the page; its README has the index and the
commands. They are separate from `tools/tests/` because they check the *content* and
some need PyTorch. When you change an exercise's numbers, run its script; when a
script and a page disagree, work out which is wrong before editing either.

Two kinds of thing the audit prints and cannot judge: a WARN is a rule the page does
not meet, and a LOOK is a pointer into another page's modules, with the title of the
module it lands on. Read the LOOK lines after any renumbering.

## Conventions worth knowing before you edit

- **A published URL is a permalink.** Update a topic in place. A page carries two
  dates: `syllabus:updated` moves on any edit and appears in the hero, the footer
  and on the catalog card (the audit checks all three against the meta tag);
  `syllabus:reviewed` moves only when the content was re-researched and appears in
  the hero as "Reviewed YYYY-MM-DD". The template has both; as of 2026-12-15 no
  published page carries the second yet. The audit warns while it is missing and,
  once it is there, fails a page whose hero does not show it or whose reviewed
  date is later than its updated date. A
  genuinely different treatment of the same subject gets a new slug and the two
  pages link each other from `#next`.
- **Slugs are the URL**: `docs/<slug>/index.html` serves at `/<slug>/`. Lowercase,
  hyphenated, no stop-words.
- **Relative links only**, so the site works at `user.github.io/repo/` and on a
  custom domain without changes.
- **`PROMPT.md` is a prompt log**, not a brief. Append one entry per session —
  what was asked, verbatim, and a line on what it produced. It must not restate
  anything from `CLAUDE.md`; a second copy of the instructions is a second thing
  to keep in sync, which is exactly how the file went wrong the first time.
