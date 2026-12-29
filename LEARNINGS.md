# Learnings

Things discovered while building pages in this repo. Read before starting a new
topic page; add to it when something bites.

## The `.cite` nowrap trap (fixed 2026-08-03)

`docs/assets/style.css` originally set `white-space: nowrap` on `.cite`. Because
citation labels are resource titles, and real academic titles run to 70+
characters, any such citation forced the whole page to scroll horizontally at
380 px — measured `scrollWidth` 849 px against `clientWidth` 380 px on the
information-theory page before the fix.

The rule existed to stop the `R-NN` code (rendered by `.cite::after`) from
wrapping onto its own line, orphaned from its title. Both goals are satisfiable
at once:

```css
.cite { overflow-wrap: break-word; }
.cite::after { content: "\00a0" attr(data-code); white-space: nowrap; }
```

The non-breaking space binds the code to the last word of the title. **Do not
reintroduce `white-space: nowrap` on `.cite`.** If you need a short citation
label for prose reasons, shorten it — but the layout no longer requires it.

## The README's rail-item check over-counts

`grep -c 'rail-item'` returns module count **+ 3**, because the template's second
rail list ("Also") holds capstone, mastery and resources. Use
`grep -c 'class="rail-item"><a href="#m[0-9]'` to count module entries only —
note the `[0-9]`, without it the pattern also matches `#mastery` and you are
back to an off-by-one. Fixed in `README.md`.

## A blocked URL is not a reason to cut a resource

**This is now the rule in `CLAUDE.md`, learned the hard way.** On the first pass
I cut *A Mind at Play* (Soni & Goodman) from the information-theory page purely
because Simon & Schuster answers 403 to every automated checker. The book is
real, well identified and the best history of Shannon in print — cutting it threw
away a good resource over a property of someone else's web server.

Separate the two failures and treat them differently:

- **Cannot confirm it exists** → cut. This is the case the old "cut is usually
  right" advice was written for.
- **Confirmed it exists, URL won't answer a script** → keep it, link the
  canonical home anyway, and put the reason in brackets at the end of the note:
  `(Publisher page returns 403 to automated link checks — it opens normally in a
  browser.)`

`tag--unverified` means *I could not establish this is what I claim*. It does
not mean *the server refused me*. Do not use it for the second case.

## Verifying resource URLs when publishers block you

A plain status check is not enough. From this environment these consistently
return bot-challenge codes rather than real 404s:

| Host | Behaviour | How to confirm identity anyway |
|---|---|---|
| Wiley, Cambridge, APS, MIT Press | 403 | Crossref: `https://api.crossref.org/works/<DOI>` returns title, year, publisher |
| IEEE Xplore | 202 | same — Crossref by DOI |
| Simon & Schuster (and trade publishers generally) | 403 on every path | no DOI; use OpenLibrary `https://openlibrary.org/search.json?q=isbn:<ISBN>` for title/authors/year/pages, and Wikipedia's REST summary for the subtitle |
| GitHub (curl) | 403 | `raw.githubusercontent.com/<owner>/<repo>/HEAD/README.md` answers curl and is the quickest identity check; WebFetch also works; the REST API does not |
| YouTube | 429 to WebFetch; 429 to curl on `/watch?v=` after a burst of requests | curl with a browser UA returns 200 until about twenty search-page hits in one session, then `/watch` stays 429 for hours. `/oembed?format=json&url=…` keeps answering with title and channel — see the 2026-12-07 note |
| itsoc.org, encode.su | 403 (Cloudflare) | search results only |

Crossref confirms *the work is what you think it is* — title, year, container —
which is the part that actually matters. For DOI-bearing works, link
`https://doi.org/…` as the canonical home rather than a scraped mirror. For trade
books there is no DOI, so link the publisher's own page even though it 403s, and
bracket the caveat.

`inference.org.uk` and other academic hosts 403 the default WebFetch user agent
but return 200 to curl with a normal browser UA. A 403 from WebFetch alone is not
evidence a link is dead.

## Playwright browser version mismatch

`npm install playwright` pulls a version expecting a browser build that is not in
`/opt/pw-browsers` (installed: 1194). `npx playwright install` is disallowed in
this environment. Launch with an explicit path instead:

```js
chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' })
```

Expect two harmless console errors on every local page load: a favicon 404, and
`ERR_CONNECTION_RESET` for the Google Fonts stylesheet, which is unreachable from
the sandbox. Neither indicates a page defect — but it does mean local screenshots
show fallback fonts, not the real ones.

## Page size has floors and no ceilings — resolved 2026-08-06

`CLAUDE.md` used to give 2,500–5,000 words for 8–14 modules, and 25–50 resources.
Every page written to the depth bar broke the word ceiling — information-theory at
~9,160 before it was removed, blockchain-systems at 8,510,
defi-and-onchain-economics at 9,188 — and the
two crypto pages landed on exactly 50 resources each, which is what a binding cap
looks like rather than a coincidence. Two sessions logged the tension and neither
resolved it.

Resolved by removing the ceilings. The floors (8 modules, ~2,500 words, 25
resources) stay, because thinness is a real failure; the maximum is now whatever
the topic needs. Bloat is caught by four quality tests in `CLAUDE.md` — every
module passes the dependency test, no two modules overlap, nothing is inflated to
look thorough, the rail stays navigable — not by a number. If you find yourself
deciding what to leave out of a page because of its length, that is the bug the
old band caused; leave it in and report the size.

## `overflow-wrap: break-word` does not fix flex-line overflow

Added on 2026-08-05, while the first `<code>` elements in the repo pushed
`blockchain-systems` to a 431 px `scrollWidth` at a 380 px viewport. The culprit
was one token — `process_attestation` — inside an `.assigned li`, which is
`display: flex`.

`overflow-wrap: break-word` **permits** a break inside a long word but leaves the
element's intrinsic **min-content width** at the width of that whole word. A flex
item is sized from min-content, so the line stayed too wide and the page still
scrolled (431 → 404 px, not fixed). `overflow-wrap: anywhere` is the one that
also shrinks min-content:

```css
code { font-family: var(--font-mono); font-size: 0.86em; overflow-wrap: anywhere; }
```

`.cite` gets away with `break-word` because resource titles contain spaces, so
their min-content is one word wide and that is narrow enough. Anything that can
contain a long unbroken identifier — inline code, URLs shown as text, hashes —
needs `anywhere`.

Diagnostic that actually located it, after `getBoundingClientRect().right` on
leaf nodes returned nothing useful (the overflowing text node is not an element):

```js
[...document.querySelectorAll('*')]
  .filter(e => e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0)
```

The last entry in that list is the real source; everything above it is an
ancestor inheriting the overflow.

## Check every remembered arXiv id against the API

An id recalled as a DeFi paper (`2306.01111`) is in fact a medical-imaging paper
on CLIP and interstitial lung disease. A 200 from `arxiv.org/abs/<id>` proves the
id exists, not that it is the paper you mean. One call per id settles it:

```bash
curl -sS "https://export.arxiv.org/api/query?id_list=<ID>&max_results=1"
```

Parse `<title>`, `<published>` and the `<name>` elements. Same discipline as the
Crossref check for DOIs — the failure mode here is a *plausible wrong* citation,
which is worse than a dead link because nothing downstream flags it.

Note that `http://export.arxiv.org/...` returns an empty body from this
environment; use `https://`.

**Stop recalling ids at all — search by title (2026-08-06).** The check above
caught two more on the blockchain pages: `2005.11421`, recalled as a proof-of-
stake attack paper, is about truncated trans-series in string theory, and
`2102.13597`, recalled as DAO governance, is about fairness in complex networks.
Recalling an id and then verifying it is a hit rate of roughly two-thirds, and
every miss costs a round trip. Go the other way instead — name the paper you
want and let the API give you the id:

```bash
curl -sS --data-urlencode 'search_query=ti:"Bullshark DAG BFT Protocols Made Practical"' \
     --data-urlencode 'max_results=3' -G "https://export.arxiv.org/api/query"
```

This also fails usefully: an empty result means the paper is not on arXiv, which
sends you to IACR eprint, a DOI or the publisher rather than to a guessed id.
IACR ids resolve the same way — scrape `citation_title` from
`https://eprint.iacr.org/<year>/<num>` and read the title back.

## A dead author site does not mean the book is uncitable

`blocksizewar.com` no longer resolves, which nearly cost the page Jonathan Bier's
*The Blocksize War*. The author serialised the entire book, chapter by chapter,
free on the BitMEX Research blog, and those URLs are live. Before falling back to
a catalog record — or cutting — search for a serialisation, an author's employer's
blog, or a publisher in another territory. `harpercollins.com` 403s while
`harpercollins.ca` returns 200 for the same title, which is the same lesson in
smaller form.

## Verify the page against a page that is known good

The audit script written for this batch was run against `information-theory`
before being trusted on the new pages. It caught two real problems in the new
pages and passed cleanly on the old one — which is what makes a green result
meaningful. A checker that has never been shown to pass on known-good input is
just an assertion.

## Removing a topic breaks pages that are not the topic

The citation contract is intra-page, so nothing on a topic page can dangle when a
*different* topic goes away. The `next` section is the exception — it is the one
place pages link to each other, and those links are invisible to the per-page
audit greps. (Correction, 2026-12-15: it is not the only place. Seven
pages link siblings from `before-you-start`, two from `about`, and the two
blockchain pages from inside modules and a route. The grep below finds all of
them, which is why it is the right check.) Removing `information-theory` left a live `../information-theory/`
link in `blockchain-systems`. Before deleting a slug:

```bash
grep -rn "<slug>/" docs/ --include=index.html
```

Anything outside `docs/<slug>/` and the catalog card is an inbound link that has
to be demoted to plain text or repointed. An emptied `.cat-group` should go too —
a category heading with no cards under it reads as a rendering bug.

Leave the history alone. `PROMPT.md`, `memory/` and this file record what was
done and why; editing a removed topic out of them turns a log into fiction.

## `.assigned li` is a flex row, so one work-through item takes one citation

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

`.assigned li { display: flex }` makes every inline child a flex item, and
contiguous text runs become anonymous flex items between them. Items on a flex
line do not wrap, and each shrinks only to its own min-content, so the line's
minimum width is the *sum* of those min-contents. One citation plus its
description is three items and fits at 380 px. Two citations in one `<li>` is
five, and it pushed `information-theory` into 14 px of horizontal scroll:

```html
<!-- overflows at 380 px -->
<li><a class="cite" …>Paper A</a> and <a class="cite" …>Paper B</a> — read as a pair.</li>
<!-- fits -->
<li><a class="cite" …>Paper A</a> — the claim.</li>
<li><a class="cite" …>Paper B</a> — the rebuttal, immediately afterwards.</li>
```

This is not a stylesheet bug and the fix is not a stylesheet change: every
`.assigned li` on the existing pages already carries exactly one citation, so
splitting the item restores the house pattern. **Reversed 2026-12-16** — see
"Work-through rows are no longer flex lines" below. When you want to tell the reader
to read two things together, say so in the second item's note.

The detector is the same one from the earlier overflow bugs — the last element in
the `scrollWidth > clientWidth` list is the real source. Here it reported an
unclassed `LI` at 374 > 340, which reads as a mystery until you notice its parent
is `ul.assigned`.

## The audit script, reimplemented

`memory/2026-08-05.md` recorded an `audit.py` kept only in a session scratchpad
and flagged it as worth reimplementing. It was, and the same note applies again:
it lives in the scratchpad, not the repo. It checks module ids and the six
required parts, rail-to-module correspondence, gapless resource ids, `data-code`
against the visible `R-NN`, the citation graph in both directions, that every
`#…` anchor on the page resolves, all seven count sites plus the catalog card,
and the no-`<style>`/no-inline-style/no-absolute-link rules.

Two checks earned their place beyond the obvious ones. First, comparing the count
of `<a class="cite"` occurrences against the count matching the full
`href="#r-NN" data-code="R-NN"` pattern — a malformed citation otherwise passes
by simply not being seen. Second, requiring `r-used` to match the set of citing
modules *exactly* in both directions, not merely to be non-empty; on a 21-module
page the back-references drift as modules get edited, and "cited by M06 but
`r-used` omits it" is invisible to any grep.

**Update, 2026-12-07: committed.** After a fourth from-scratch rebuild, `audit.py`
and `wire.py` now live in `tools/`, with a unittest suite in `tools/tests/` whose
`test_site.py` audits every published page and re-wires every exact-title page
byte for byte. Stop rebuilding them in the scratchpad; change them through the
tests.

## Generate the citation graph; do not maintain it by hand

Written on the 2026-08-06 blockchain rebuild, and it should be the default from
now on. The citation contract — every `href="#r-NN"` resolving, every `data-code`
matching, every `r-used` naming exactly the citing modules — is the hardest thing
in `CLAUDE.md` to satisfy by hand and the easiest to generate.

Write the page with the resource **title** as the citation's link text and any
placeholder id:

```html
<li><a class="cite" href="#r-01" data-code="R-01">Bitcoin Backbone Protocol</a> — sections 1–5.</li>
```

and give every resource a placeholder back-reference:

```html
<span class="r-used">USED</span>
```

Then run a script that builds `title → id` from the resource list, resolves each
citation's link text against it, rewrites `href` and `data-code`, and emits every
`r-used` span from the graph it just computed. Have it exit **without writing**
if any citation is unresolvable or any resource is uncited. Keep a small alias
table for the short forms the syllabus legitimately uses ("Ethereum Yellow Paper"
for a resource titled *Ethereum: A Secure Decentralised Generalised Transaction
Ledger*).

Three things fall out of this that are not obvious in advance:

- **Renumbering becomes free.** Ids can be reassigned in document order by a
  second three-line script, because nothing points at a number any more — the
  citations point at titles until the wiring step. Inserting a forgotten resource
  into the middle of a 111-entry list stopped being a reason not to.
- **Orphan detection is an editorial signal, not just a lint.** Ten uncited
  resources surfaced on each page. Nine per page were genuinely missing citations
  worth adding; one was a resource that restated another and was cut. A resource
  nothing cites is either an omission or padding, and the script makes you decide
  which.
- **The remaining failures are real.** A citation whose link text matches nothing
  means the resource was never written, which is exactly the error that otherwise
  ships as a dangling anchor.

The auditor still runs afterwards. The generator makes the graph correct; the
auditor proves it, and is the thing validated against a known-good page.

## Citations from outside a module have no back-reference

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

A corollary of the above, found the same day. `r-used` links modules, so a
resource cited only from `#before-you-start`, `#paths` or `#next` has an empty
back-reference and fails the contract — the generator reports it as uncited even
though the anchor is right there in the markup.

`CLAUDE.md` permits citing from those sections, so this is not a rule violation;
it is a consequence of `r-used` being module-shaped. The fix is to cite the
resource from a module as well, which is usually the right call anyway: a
resource that no module assigns is one the syllabus never actually asks anyone to
read. On the blockchain rebuild this turned an apparent lint failure into a real
improvement — the MIT *Blockchain and Money* course had been relegated to a
prerequisite bullet and belonged in M01's work-through.

## A hard-to-verify group is not a licence to under-fill it

**This is now the rule in `CLAUDE.md`, learned the hard way** — the Resource
rules gained a "a thin group is a research result, not a curation decision"
bullet and the pre-flight checklist gained a line requiring every group to have
actually been searched. What stays here is the environment fact underneath it.

Written 2026-08-06 after shipping the blockchain pages with four and three
entries in Talks &amp; video, reporting the thinness as an editorial decision, and
being called on it.

Nothing had been cut — which was exactly what made it slippery. I had stopped
searching that group early because verification felt awkward, then described the
result as restraint. **Under-supplying a group and calling it curation is the
same failure as cutting a confirmed resource, and it is harder to catch, because
there is no dropped entry to point at.** If a group is thin, say whether you
looked and could not find, or did not look.

The excuse also did not survive checking. The table above used to say YouTube
was unreachable to "neither curl nor WebFetch". That is wrong: WebFetch gets 429,
but **curl with a normal browser user agent returns 200** for `/watch?v=…`,
`/@channel` and `/playlist?list=…`. One command would have shown it:

```bash
curl -sS -o /dev/null -w '%{http_code}' -L -A 'Mozilla/5.0 … Chrome/126 …' "<url>"
```

Two rules that follow:

- **Prefer the canonical non-video home even when the video resolves.** An
  author's own video index (`timroughgarden.org/videos.html`), a conference
  archive entry (`archive.devcon.org/archive/watch/…`), a university event page —
  these are the right link under the existing resource rules *and* they make the
  reachability question moot. Link the platform only when there is no other home.
- **Talks are a real group with real entries.** Conference keynotes, lecture
  video series, and long-form technical podcasts are where protocol design
  reasoning appears a year before anyone writes it down. Treating the group as
  optional filler is how a page ends up all books and papers, which the brief
  names as an anti-pattern.
## A promoted rule has to be applied backwards, not just forwards

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

Written 2026-08-07. On 2026-08-06 the thin-group rule went into `CLAUDE.md` —
under-filling a resource group and reporting it as curation is the same failure
as cutting a confirmed resource. It was written after the two blockchain pages
were caught doing it. `information-theory` had shipped **hours earlier that same
day** with a three-entry Talks group and this sentence on the page:

> A short group, because this field's best teaching is written.

That is verbatim the excuse the new rule forbids, and `memory/2026-08-06.md`
even flagged it under a heading called "Thin spot". The rule was written, the
offending page was known, and the two never met — because nothing in the
workflow re-checks existing pages when a rule changes. Ten minutes of searching
produced eleven more entries, all with canonical homes, all module-cited.

**When you promote a learning into `CLAUDE.md`, grep the existing pages for the
thing it forbids before closing the session.** For a resource-group rule that is
one command:

```bash
for f in docs/*/index.html; do
  echo "$f"; awk '/resource-group/,/<\/ol>/' "$f" | grep -c 'class="resource"'
done
```

The generalisation: a new rule is evidence that the pages written before it are
wrong in the same way. Treat the rule's own commit as a to-do list.

## Renumbering must rewrite prose references, not just anchors

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

The generate-the-citation-graph entry above covers `href`, `data-code` and
`r-used`. It misses a fourth place resource codes appear: **ordinary prose**.
`information-theory` names resources inline about forty times — "R-19 is the
option if you learn by watching", "Read the FSE code against R-70 and R-76",
"Worth reading immediately after R-32" — in `r-note` bodies and in every
`.resource-group` intro paragraph.

Inserting fourteen resources mid-list shifted 78 ids. An id-only renumber would
have left every one of those sentences pointing at a different resource, and
**nothing would have caught it**: the anchors all still resolve, the audit
passes, the citation graph is intact. The page just quietly starts telling the
reader to read the wrong thing.

So renumber by mapping every `r-NN` and `R-NN` token in the file, not by
rewriting attributes:

```python
order   = re.findall(r'id="(r-\d+)"', s)
mapping = {old: f"r-{i:02d}" for i, old in enumerate(order, 1)}
s = re.sub(r'r-\d+', lambda m: "\x00%s\x00"  % mapping[m.group(0)], s)
s = re.sub(r'R-\d+', lambda m: "\x01%s\x01"  % mapping[m.group(0).lower()].upper(), s)
s = s.replace("\x00", "").replace("\x01", "")
```

The sentinel characters matter: without them a rewrite can land on an id that
has not been rewritten yet (r-30 → r-44 when r-44 is still pending) and the
second pass mangles it. Two passes with a placeholder are the cheap fix.

This is safe on these pages because every `R-\d+` token in them is a resource
reference. Check that assumption before reusing the snippet on a page that might
contain, say, a part number.

## Two ITSoc hosts, two different failures

`itsoc.org` returns 403 to automated checks behind Cloudflare — already recorded
above, still true, and it applies to `/video`, `/outreach` and
`/conferences/schools/...` as well as the Shannon Award page.

`media.itsoc.org`, which several search results still point at for the School of
Information Theory lecture recordings, **no longer resolves** — `curl` fails at
DNS, not at HTTP. That is the one case where the "keep it and bracket the
caveat" rule does not apply: a host with no DNS record is not a server refusing
a script. Find the resource's current home or cut it.

Worth separating the three states before deciding: DNS failure (dead — cut or
relocate), HTTP 403/202/challenge (alive, refusing robots — keep and bracket),
and HTTP 200 with a challenge body (Khan Academy does this — also alive, also
keep and bracket, but a status-code-only check will call it healthy and tell you
nothing).

## Duplicate resource titles break the wiring script

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

`wire.py` resolves a citation by matching its link text against resource titles,
so two resources sharing a title make every citation to either one ambiguous.
This is not hypothetical — it happened three times in one session:

- Goodfellow, Bengio &amp; Courville's *Deep Learning* against LeCun, Bengio &amp;
  Hinton's *Nature* review, also called *Deep Learning*.
- Lilian Weng's post *What are Diffusion Models?* against Ari Seff's video of
  exactly the same name.
- Yang Song's blog post *Generative Modeling by Estimating Gradients of the Data
  Distribution* against the NCSN paper it summarises, same title.

The fix is to disambiguate in the **resource title**, not in an alias table:
*Deep Learning (Nature review)*, *What are Diffusion Models? (video explainer)*,
*…(blog)*. The title is the wiring key and it is also what the reader sees, so a
title that cannot be told apart from another one is a reader-facing problem too,
not only a script-facing one. Then fix any module citation that used the old
label — the script will name it.

Related: the script exits without writing on a duplicate, which is correct. Two
resources with one name is a page defect, and a wiring pass that silently picked
one of them would bury it.

## Scan tag spans for non-ASCII before wiring

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

Several `<span class="tag">` page counts came out of a long generation pass as
garbage tokens — `~perm 8 pp`, `~ylon 12 pp`, `~ањ 27 pp`, `~server 7 pp`,
`~ionis 44 pp`. They render, they validate, they pass every structural check, and
they are visibly wrong to a reader.

Nothing in the citation contract or the audit catches this, because the tag text
is free-form. One grep does:

```bash
grep -o '<span class="tag">[^<]*</span>' docs/<slug>/index.html | grep -P '[^\x00-\x7F]'
```

Run it on every page before wiring. Legitimate non-ASCII in a tag is rare enough
that a hit is nearly always corruption; the odd real one (`~5 h`, `≈`) is obvious
on sight. The same scan over `r-byline` catches mangled author names, which fail
the same way and are worse.

## Insert generated markup with the surrounding indentation, not without it

The script that adds module citations for the orphans `wire.py` reports appended
its `<li>` elements at the insertion offset without accounting for the whitespace
already sitting before the closing `</ul>`. The result was structurally perfect
and visibly ragged — new lines indented 22 spaces among lines indented 12.

Nothing checks this and the browser does not care, but the file is hand-edited
afterwards and the diff is read by a person. When a script writes into hand-
written HTML, normalise leading whitespace on the lines it produced:

```bash
python3 - <<'PY'
import re
s = open(path, encoding="utf-8").read()
s = re.sub(r'(?m)^ {13,}(<li><a class="cite")', r'            \1', s)
open(path, "w", encoding="utf-8").write(s)
PY
```

The general form of the lesson: a generator that emits into an existing file owns
the file's formatting conventions, not just its syntax.

## GitHub answers WebFetch and refuses curl

Every `github.com` URL returns 403 to `curl` from this environment, with or
without a browser user agent, and `api.github.com` is unreachable through the
proxy. That is two dead ends for what looks like a reachability problem — and it
is not one. `WebFetch` retrieves GitHub repository pages normally, returning the
README, the description and the owner, which is enough to confirm identity
properly rather than guessing.

So for a repository: confirm with `WebFetch`, link `github.com/<owner>/<repo>`,
and add the bracketed refusal note for the automated check. Do **not** reach for
`tag--unverified` — the identity is established, only the checker is blocked, and
the tag would tell the reader something false. Watch for redirects while you are
there: `comfyanonymous/ComfyUI` now resolves to `Comfy-Org/ComfyUI`, which the
fetch reveals and a status check never would.

## YouTube throttles after a burst; oEmbed does not (2026-12-07)

The table above used to say curl with a browser user agent always gets 200 from
YouTube. It does, until a session has sent enough requests: after roughly twenty
searches through `youtube.com/results` while hunting for talks, every `/watch?v=`
request returned 429 and was still 429 hours later. Playlist pages kept
answering, and so did the oEmbed endpoint:

```bash
curl -sS "https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=<ID>"
```

It returns the exact title and the channel name, which is what identity needs.
Use it as the identity check from the start rather than fetching watch pages, and
run search queries in one batch rather than a dozen small ones. Publish dates are
not in oEmbed; the search page's relative dates ("8y ago") plus the paper's date
were enough for a byline year. A video whose embedding is disabled answers oEmbed
with `Unauthorized` — confirm it another way (the CS25 course page did here).

## raw.githubusercontent.com is the curl route into GitHub

`github.com` still 403s curl, but `raw.githubusercontent.com/<owner>/<repo>/HEAD/README.md`
does not, and reading the README's first lines confirms a repository's identity
without WebFetch. It also catches a failure a project page cannot: the Oasis
project page links `etched-ai/open-oasis`, and the README 404s on every branch —
the link outlived the repository. A project page linking to a repo is not proof
the repo is still there.

## Open-access status: ask OpenAlex, not Unpaywall

To tag `tag--free` / `tag--paid` honestly for DOI-bearing papers, Unpaywall needs
a real email address in the query and rejects placeholders — and the user's
address must not be sent. OpenAlex needs none:

```bash
curl -sS "https://api.openalex.org/works/doi:<DOI>?select=doi,open_access,publication_year"
```

`open_access.is_oa` and `oa_status` settled seven paywall tags on the world-models
page; a Nature paper from 2025 came back open, a 1993 MIT Press paper closed.

## arXiv title search: prefixes and renamed papers

Two new ways for the title-search method above to go wrong, both from one session:

- **A short title is a prefix of a follow-up's.** `ti:"LeWorldModel"` returned
  *Fast LeWorldModel*, a different paper by different authors. Search on the full
  title including the subtitle, and read the authors back, not just the title.
- **Titles change between versions.** *Critique of World Model* became *Critiques
  of World Models*; Richens et al.'s *General agents need world models* (ICML) is
  *General agents contain world models* on arXiv; Physics-IQ's arXiv title does not
  contain "Physics-IQ". Title search misses all three. Resolve by id from a
  trustworthy listing, publish the title the API returns, and name the other title
  in the note so a reader searching for it finds the entry.

## Read the abstract before writing the sentence about a recent paper

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

For 2024–2026 papers, memory and search summaries were wrong in ways that would
have shipped: a robustness study summarised as "world-action models beat VLAs"
says VLAs match on some tasks at higher training cost; a model-free method
summarised as having "matched" DreamerV3 says "competitive". One batched call
returns forty abstracts:

```bash
curl -sS "https://export.arxiv.org/api/query?max_results=40&id_list=<id>,<id>,..."
```

Reading them before writing the module text cost minutes and changed a dozen
sentences. For older classics this matters less; for anything from the last two
years, do it every time.

## Hero hours drift from the module sum

The hero's "≈N hours" is hand-written on most pages, and three have drifted from
the sum of their module efforts: `blockchain-systems` 205 vs 217,
`defi-and-onchain-economics` 185 vs 181, `information-theory` 160 vs 156. Nothing
checked it. The 2026-12-07 `audit.py` warns on it, and that session's `wire.py`
fills `{{N_HOURS}}` from the module efforts so the two cannot disagree on a new
page. The three existing mismatches were reported, not fixed.

**Update, same day: fixed.** The three hero totals and their "Full course" lines
now equal the module sums, and `tools/audit.py` fails — not warns — on either
drifting again.

**Then the routes, also the same day.** The partial routes in `#paths`
("Working knowledge (≈40 h): M01–M07…") had the same disease on every page
written before `world-models`: 22 routes across eight pages, all but one
understated, by up to 38 h (`blockchain-systems`' working-knowledge route said
≈70 h for 108 h of modules). The likely cause is that route hours were estimated
before the module efforts were written, and never reconciled. They now equal
their modules' sums, and the audit fails on any route that states hours without
opening with its module list or whose hours drift from it. The format that makes
this checkable is the one every page already used — a leading list such as
"M01–M05, M07, then M13", or "the above plus M10, M11" — and the template's
comment now asks for it.

## Short hyphenated titles break at the hyphen in `.assigned` rows

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

A corollary of the flex-row entry above. A one-word citation such as `jepa-wms`
is shrunk to its min-content in the flex row, and the hyphen is a break
opportunity, so it rendered as "jepa-" over "wms". Give code and dataset
resources a descriptive title ("jepa-wms (code and checkpoints)") — it reads
better in the resource list too.

## Web fonts load now, and any inline element in an `.assigned li` is a flex item (2026-12-15)

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

Two facts that together hid a bug. The entries above say Google Fonts is
unreachable from the sandbox, so local renders use fallback fonts. On 2026-12-15
the fonts loaded (`document.fonts` reported Fraunces, IBM Plex Mono and Source
Serif 4, with no failed requests), and with the real metrics three pages scrolled
horizontally at 380 px that every earlier check had passed.

The cause is the flex-row rule again, in its general form. The earlier entries
say "one work-through item takes one citation" and "short hyphenated titles
break". The actual rule is wider: **every inline element inside the row — an
`<em>`, a `<code>`, a second link — is its own flex item**, and splits the
description into further anonymous items that cannot wrap. Eleven rows on five
pages have one; four overflow. Detect them without a browser:

```python
rest = re.sub(r'<a class="cite"[^>]*>.*?</a>', '', li, count=1, flags=re.S)
if re.search(r'<(em|code|strong|a|i|b|span)\b', rest): ...   # an extra flex item
```

and in a browser, wait for `document.fonts.ready` before measuring, and report
which families loaded — a pass on fallback fonts is not a pass. Nothing was
fixed in that session; `reviews/2026-12-15-editorial-review.md`, item X-01, has
the list and the two ways to fix it.

## A link that answers 200 can still be wrong: follow the redirect and read the title (2026-12-15)

**This is now a rule in `CLAUDE.md`** (promoted 2026-12-15); what stays here is the reason.

A status-code check passed these, and all are defects: a book chapter that now
redirects to the publisher's blog index, a course page that redirects to a
company homepage, a book page that redirects to its author's staff profile, and
six sites that had been renamed outright (L2Beat → ETHBEAT, LMArena → Arena,
a16z crypto → a16z Frontier among them). What caught them:

```bash
curl -sS -L -A '<browser UA>' -o body.html -w '%{http_code} %{url_effective}' "<url>"
```

then compare the final host and path with the original and read `<title>`. A
cross-host redirect, or a path much shorter than the one requested, is a finding
even at 200. For identity, batch arXiv ids through `export.arxiv.org/api/query`
(forty per call, three seconds apart) and compare returned titles with the page's;
Crossref rate-limits concurrent lookups and returns an empty body, so query DOIs
one at a time before concluding one is wrong.

## Six pages cannot be re-wired: their alias tables were never committed (2026-12-15)

`wire.py` matches a citation to its resource by title. The brief has always said
to write citations that way, and three pages do. The other six cite some
resources by a short label — "Bitcoin and Cryptocurrency Technologies" for a
resource titled with its subtitle, "AFF3CT" for "AFF3CT: A Fast Forward Error
Correction Toolbox" — and were wired with alias tables that lived in a session
scratchpad: `blockchain-systems` 29 citations under 20 labels,
`information-theory` 23 under 21, `defi-and-onchain-economics` 13 under 9,
`generative-models-beyond-language` 7 under 3, `classical-ai` 4 under 2,
`classical-machine-learning` 4 under 3. On those pages `wire.py` stops with
"unresolvable citations" and writes nothing, so adding or removing one resource
means renumbering by hand — the thing the tool exists to prevent.

Nothing flagged this for four months: the audit checked that every citation
points at an id that exists, not that its text is a title, and `test_site.py`
deliberately skips pages that do not use exact titles. The audit now warns with
the count and the labels; the check is:

```python
titles = set(re.findall(r'<span class="r-title"><a href="[^"]+">(.*?)</a>', s, re.S))
labels = re.findall(r'<a class="cite" href="#r-\d+" data-code="R-\d+">(.*?)</a>', s, re.S)
bad = [c for c in labels if c not in titles]
```

Fix the labels (or shorten the titles) before the first edit that touches a
page's resources. An alias table that is not in the repository does not exist.

## A rule the audit cannot see is a rule that drifts (2026-12-15)

When the brief gained thirty rules in one session, each was measured against the
nine published pages before anything else was done with it. Most of the rules a
script could check were already broken somewhere: 549 cost tags in the wrong vocabulary,
86 bylines with neither a year nor "ongoing", 73 why-paragraphs that name no
module, 80 citations whose text is not a title, seven pages with Core on more
than 15% of entries. One was a plain markup bug nobody had seen — fourteen tags
on `information-theory` carry `class="tagtag--free"`, a missing space, so they
render as bare text and match no rule in the stylesheet. It passed the audit and
three browser checks, because the audit looked for the parts of a resource and
not at the classes inside them.

Two things follow. A rule added to `CLAUDE.md` gets a check in `tools/audit.py`
in the same session if a script can see it at all — as a WARN while the old
pages still break it, so the audit keeps passing and the warning list is the
work order. And a measurement made once in a scratchpad is gone by the next
session; the count that matters is the one the committed tool prints.

## Work-through rows are no longer flex lines (2026-12-16)

The conclusion above — "the fix is not a stylesheet change" — did not survive a
third recurrence. Once Google Fonts loaded in the sandbox, four rows on three
pages overflowed at 380 px because of an `<em>` or `<code>` in the description,
and seven more were within a few pixels. Each recurrence was a different inline
element, which is what a layout bug looks like rather than an authoring one.

`.assigned li` is now a block with a hanging indent: `padding-left` and a
matching negative `text-indent`, with the arrow as an `inline-block` of the same
width. Text-indent keeps the arrow on the first line's baseline without any
positioning. The row wraps like prose, so a second link or an inline element can
no longer push the page sideways. The look changed slightly: the description used
to sit in a column beside the citation and now flows after it, which reads better
at 380 px, where the old column was a few words wide (an inline `<code>` in it
broke "Pipeline" over four lines).

The brief keeps the one-citation, plain-text rule anyway, as a reading rule rather
than a layout workaround, and the audit still enforces it.

Two things went with it. The rail could be grouped into parts once
`.rail-list + .rail-label` had a margin; and `site.js` had to stop using
`querySelector(".rail-list")`, which finds only the first list — on a grouped
rail the scroll-spy would have lit up Part I and nothing after it. When testing
the scroll-spy, scroll with `{behavior: "instant"}`: the page sets smooth
scrolling, and a check that reads the active item 300 ms after a smooth scroll
reads the previous module.

## Working through a review at library scale (2026-12-16)

- **Find the source of a number before writing the sentence.** Three claims
  carried in from memory this session were wrong or unprovable once the source
  was open: ProRL's affiliation, which arXiv does not record; an 8B model's token
  count, which the Llama 3 paper does not state; and a page count. The
  abstract or the PDF is two commands away. Reading it first is cheaper than
  correcting the sentence afterwards.
- **arXiv titles change between versions.** METR's paper is now *Measuring AI
  Ability to Complete Long Software Tasks*; the page title has to be the current
  one or `wire.py` and the link report disagree.
- **YouTube watch pages are blocked from the sandbox; oEmbed is not.** oEmbed
  confirms title and channel but gives no date. A playlist page still serves its
  video ids and titles, which is how the CS336 Spring 2026 lectures were
  confirmed. For a date, use the page that hosts the talk (the Simons Institute,
  the course site, the author's write-up), not memory.
- **Court documents are reachable through RECAP.** CourtListener's API wants a
  token, but its docket pages and the `storage.courtlistener.com` PDFs do not;
  the Third Circuit publishes opinions at `www2.ca3.uscourts.gov/opinarch/`. Read
  the conclusion before summarising a ruling — *Kadrey v. Meta* says in terms
  what it does not decide.
- **Inserting modules: map, then insert, then grep the library.** Renumber
  every `id`, `#mN` and `Mnn` on the page through an old→new map in one pass,
  insert the new articles afterwards, rebuild the rail in module order, and grep
  every other page for the page's link followed by a module number. Ranges like
  "M01–M04" silently change meaning when a module is inserted inside them;
  check each one.
- **A page can be renumbered twice in one session.** EF-01 and the ownership
  table referred to the same modules by different numbers within hours.
  Recompute the numbers in `ARCHITECTURE.md` from the pages, never from notes.
- **Rate limits look like data.** arXiv's API returns an empty feed and
  Crossref an empty body when throttled, and the link report then lists dozens
  of "missing" papers. Treat a burst of misses as a rate limit; pause and
  re-query only those ids.

---

## Run the exercise before writing its finish line (2026-12-28)

Thirty-two exercises now have a script in `tools/practice-checks/`. Fourteen of the
finish lines had been wrong, all written by someone who understood the theory. The
patterns are worth knowing, because each looks right on paper:

- **A bound is not a rate.** Value iteration contracts by *at least* γ a sweep; on a task
  that ends it is several times faster, and no curve "decays at rate γ".
- **A maximum over weights is not what training finds.** The exponential count of linear
  regions is a ceiling. The wide, shallow network had the most.
- **An inequality has a direction that depends on the source.** The Gaussian R(D) is an
  upper bound for other sources, so a photograph lands below it.
- **A default hides in the claim.** Whether SHAP splits credit between duplicate columns,
  or whether a missing √d breaks training, depends on the library's tie-breaking and
  initialisation. Name the setup.
- **An expected value sits on the boundary.** "Between 0.900 and 0.901" fails half the
  time when the truth is exactly 0.900.
- **The famous formula is itself approximate.** A correct double-spend simulation does not
  reproduce the whitepaper's number, because the whitepaper replaced a random wait by
  its mean. A reader who gets it right would conclude they got it wrong.
- **Effects need their ingredient.** Impurity importance favours noise columns only when
  the labels are noisy.

When the measured result contradicts the page, keep the contradiction: "predict first,
then explain why it came out the other way" is a better exercise than the original.

## A title is verified only by reading it off the page (2026-12-28)

While adding sources in this session one resource was given a title that sounded right
for the post (*Securing Ethereum: the shift to PQAI*); the post is called *PQAI #2:
Cryptographic War Mode*. The link, date and summary were all correct, so nothing but a
comparison with the live `<title>` would have caught it. Two older links opened
children's books for the same reason: the shop keys on the number in the address and
ignores the words. After adding resources, fetch every new address and compare titles;
arXiv's API does it for papers in batches of about a dozen before it throttles.

## Frontier searches: look for the settling experiment (2026-12-28)

Six of the experiments the pages said would settle a debate had been run, in whole or in
part, by the time someone searched for them by description: obfuscated planning tasks, a
repeated developer trial, a matched hybrid-attention run, training on real web text
containing AI writing, a hierarchical JEPA, and a broad measurement of chain-of-thought
monitorability. Searching the topic had not turned them up. Then look for the reply: the
most useful paper was often the second one, published within weeks by people checking
the first.

## Dated sentences should survive their date (2026-12-28)

"Takes effect on 18 January 2027" is true before and after. "As of December it is
stalled, and must be reintroduced in January" is wrong within a month. For a scheduled
event, name the day and tell the reader what to check once it has passed.

## An exercise that shows a failure must name what causes it (2026-12-28)

"Train a VQ-VAE and watch the codebook collapse" fails on a small codebook, "make the decoder
more powerful" does nothing if the decoder stays linear, and a GAN with balanced learning
rates covers every mode. Demonstrations of a failure mode need the condition that produces
it, with a number, and so does the repair: moving-average updates are widely listed as a
fix for codebook collapse and brought back only a tenth of the entries.

## Search per module, not per topic (2026-12-28)

A review that searched `classical-ai` as a subject found its frontier module out of date. One
query per module found six more changed modules, including two (constraint solvers and SAT)
that looked like settled history. Query arXiv one request at a time: parallel queries come
back empty with status 200, which reads as "nothing new".

## Contents pages move under living documents (2026-12-28)

Lecture notes on arXiv are revised. Four rows cited chapters of one set of notes that had
been renumbered or never matched. Re-read the contents page of anything with a version
number at every refresh, and cite sections by number and subject, so a mismatch shows.

## Read the arXiv listing, not only the title (2026-12-28)

A paper titled "The Capacity of the Relay Channel" would have settled a problem open since
1971. Its listing carried the author's comment that the claim no longer stands, and a
counterexample had its own paper. Before citing a big claim, read the comments field, the
version history and whatever cites it. Take the title from the current version too: one
had gained the word that qualified its claim.

## Developers' call notes are primary sources (2026-12-28)

News searches for the blockchain page found nothing new after 17 December. The notes of the
calls on 22 and 28 December held two decisions that changed what a module teaches, one of
them the suspension of slashing. For any protocol that is governed in the open, read the
last two or three meeting notes at every refresh.

## "Every module" has to be checked against the query list (2026-12-28)

Eight commits said every module had been searched. Comparing the modules with the queries
showed about sixty with none of their own; searching most of those changed nine more
modules, including two blockchain ones with new attacks. Keep the list of modules and the
list of queries side by side and tick them off before writing the claim.

## Second-hand counts drift upwards (2026-12-28)

"Gold in all four categories" had come from a search summary; the results page lists five.
Reread every number and every "all", "first" and "only" against the page it came from before
committing, as a separate pass after writing.

## A check that is too kind proves nothing (2026-12-28)

Several first versions of the exercise checks passed or failed for reasons of their own: a
planner that never left its training data, twins that were not alike enough for the lasso to
choose, a bound compared with the wrong baseline. Vary the condition that is supposed to
matter before believing either answer, and print the measurement, not only PASS.

## One arXiv query can hold eight titles (2026-12-29)

Title searches one at a time took ten seconds each. Joined with `OR`, eight titles went through
in under a second and none came back empty:
`search_query=ti:"First title" OR ti:"Second title" OR …&max_results=32`, three seconds apart, then
match the results to the titles locally. A short title still returns a longer paper that contains
it (*VINS*, *ORB-SLAM3*), so search on the full title and compare. OpenAlex answers the same need for
DOIs: authors, year, pages and open-access status in one call. Filling bylines and page counts from
those two sources by script, and dropping any count neither could confirm, removed a whole class of
remembered numbers.

## What running the robotics exercises changed (2026-12-29)

Twenty-five finish lines were measured before they were written. These had been believed:

- **Damping does not raise the success rate** of iterative inverse kinematics. It bounds the steps.
- **Semi-implicit Euler does not conserve an arm's energy**, because the mass matrix depends on the pose.
- **A robust cost does not simply ignore outliers.** From a drifted start it rejected the ten true loop
  closures as well.
- **Averaging two demonstrated modes hits the obstacle one time in five, not always**, because the state
  gives the mode away.
- **Randomising the wrong parameters does not help transfer.** Everything but the delay did worse than nothing.
- **A delay needs about twice its length in margin**: distance covered, and speed still being gained.

## "Not fine-tuned for the task" is not "never trained on it" (2026-12-29)

Three papers report a general model controlling robots without task-specific fine-tuning. The
first draft said "never trained on robots", in five places. No source says that, and it is the
more exciting sentence, which is why it was written. When a claim has a boring version and an
exciting one, look up which of them the abstract supports.
