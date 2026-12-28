# Syllabus Library

Give it a topic, get a study plan: a sequenced syllabus with concepts, exercises
and checkpoints, plus a categorised reading list that every module links into.
Static HTML, no build step, hosted straight from `/docs`.

## Layout

```
CLAUDE.md                     instructions Claude reads before writing a page
ARCHITECTURE.md               how the site is wired, and how to verify a page
PROMPT.md                     log of what was asked for, one entry per session
LEARNINGS.md                  gotchas found the hard way
templates/topic-template.html the page skeleton (not published)
tools/wire.py                 builds a page's citation graph from resource titles
tools/audit.py                checks pages against the contract in CLAUDE.md
tools/tests/                  tests for both tools
tools/practice-checks/        scripts that run the exercises and test their finish lines
reviews/                      dated editorial reviews of the pages (not published)
docs/                         the published site
  .nojekyll
  index.html                  catalog
  assets/style.css            the class contract
  assets/site.js              rail scroll-spy, catalog filter
  <topic-slug>/index.html     one folder per topic
```

## Publishing

1. Push to GitHub.
2. **Settings → Pages → Build and deployment → Deploy from a branch**, branch
   `main`, folder **`/docs`**.
3. The site appears at `https://<user>.github.io/<repo>/`.

`.nojekyll` stops Pages from running the content through Jekyll, so nothing gets
mangled and folders beginning with `_` would still be served. Keep it.

## Adding a topic

In a Claude session with this repo open:

```
Add a syllabus for: kalman filters
```

Claude reads `CLAUDE.md`, researches, writes `docs/kalman-filters/index.html`,
and adds the card to `docs/index.html`. Append what you asked to `PROMPT.md`, and
write the session up in `memory/YYYY-MM-DD.md`.

## Checking a page before you commit

```bash
python3 tools/audit.py <slug>                              # one page; 0 fail required
python3 tools/audit.py                                     # every page
python3 tools/wire.py draft.html docs/<slug>/index.html    # wire citations from titles
python3 -m unittest discover -s tools/tests                # tests for both tools
uv run tools/practice-checks/<slug>/<script>.py            # does an exercise finish as promised?
python3 -m http.server -d docs 8000                        # then open http://localhost:8000
```

Both tools use only the Python standard library; `uv run --no-project python …`
works as well as `python3`. The audit covers the citation graph, module structure,
counts, hours, dates and style rules, and prints a WARN for each rule in
`CLAUDE.md` a page does not meet yet (tags, bylines, why-paragraphs, citation
labels, plain-http links, talks that are really channels and the rest — a to-do
list, not a failure). It also prints a LOOK line, with the title it lands on, for every
module of another page that is cited by number. Rendering at 380 px and with JavaScript
disabled is the part it cannot see — `ARCHITECTURE.md`, *Verifying a page*, says
how to check that in a browser.

## Design notes

One stylesheet, one class contract, documented in `CLAUDE.md`. Pages don't carry
their own CSS — that's what keeps forty hand-written pages looking like one site.
The left rail is the module spine; the numbered resource cards at the bottom are
the other half of the same idea, and the `R-07` codes are what let a syllabus
point at a reading without dragging the reader off the page.

The header's "Source" link in `docs/index.html` points at `github.com/digster/syllabus`; change it if the repository moves.
