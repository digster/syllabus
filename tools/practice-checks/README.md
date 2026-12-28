# Practice checks

Every topic page tells the reader when an exercise is done. These scripts run the
exercise and test that sentence, because a finish line written from memory is wrong
often enough to matter: of the first eleven tried, nine could not be met as written,
and the reader has nobody to tell them it was not their fault.

Each script names the module it checks, says in its docstring what it expects, prints
what it measured, and ends in `PASS` or `FAIL` (exit code 0 or 1). Seeds are fixed. A
failure means the page and the script disagree: find out which is wrong before
changing either.

## Running them

Python scripts carry their own dependencies ([PEP 723](https://peps.python.org/pep-0723/)),
so [uv](https://docs.astral.sh/uv/) runs one with nothing installed first:

```bash
uv run tools/practice-checks/classical-ai/m16-value-iteration.py
```

The C++ ones print their compile line at the top of the file:

```bash
g++ -O2 -fopenmp -std=c++17 -o /tmp/m03 tools/practice-checks/classical-ai/m03-fifteen-puzzle.cpp && /tmp/m03
```

Each takes between a second and about a minute and a half on four cores. They are not
part of the unit tests, because some need PyTorch.

## What is here

| Page | Script | What it settles |
|---|---|---|
| AI-01 | `m03-fifteen-puzzle.cpp` | disjoint pattern databases beat Manhattan distance; one alone is worse than it |
| | `m05-sudoku.cpp` | node counts with and without propagation |
| | `m07-connect-four.cpp` | how much deeper alpha-beta searches than minimax |
| | `m14-particle-filter.py` | impoverishment, degeneracy, the kidnapped robot and its repair |
| | `m16-value-iteration.py` | errors against the contraction bound; which discount walks the cliff |
| AI-02 | `m02-bias-variance.py` | the decomposition adds up to the measured error |
| | `m03-distance-contrast.py` | near and far neighbours in 2 to 1,000 dimensions |
| | `m05-calibration.py` | which models calibration helps |
| | `m07-leakage.py` | leaks that see the label against leaks that do not |
| | `m08-conformal-coverage.py` | coverage is 0.900, not a little over |
| | `m09-unscaled-svm.py` | the two ways an unscaled feature breaks an RBF machine |
| | `m10-impurity-importance.py` | noise columns outrank the real one only when labels are noisy |
| | `m12-silhouette.py` | the best silhouette on the wrong clustering |
| | `m13-noise-embeddings.py` | the one setting that makes clusters out of noise |
| | `m17-target-encoding.py` | the inversion that gives a leak away |
| | `m20-duplicate-feature.py` | SHAP on a duplicated column, by library |
| | `m22-double-descent.py` | the peak, the second descent, and ridge removing both |
| AI-03 | `m02-linear-regions.py` | the wide shallow network has the most pieces |
| | `m04-weight-decay.py` | L2 in the loss against decoupled decay |
| | `m09-attention-scaling.py` | the cost of leaving out the square root of d, by head size |
| | `m10-router-collapse.py` | abandoned experts with and without a balancing loss |
| | `m18-over-smoothing.py` | graph convolutions by depth; only sum can count |
| CS-01 | `m04-double-spend.py` | the exact double-spend chance against the whitepaper's; the selfish-mining threshold |
| | `m14-sampling.py` | samples needed to notice missing data |
| EF-01 | `m11-scoring-rule.py` | the market maker's worst loss |
| | `capstone-twap.py` | a flash loan moves the spot price and not the average |
| MA-01 | `m02-text-entropy.py` | seven bits-per-character figures for a book you supply |
| | `m06-arithmetic-coder.py` | a coder within 0.01 bits of entropy that decodes exactly |
| | `m08-random-codes.py` | block error below and above capacity |
| | `m13-transform-coding.py` | a photograph below the Gaussian curve, a Gaussian above it |
| | `m18-mutual-information.py` | binning against nearest neighbours, with the truth known |
| | `m19-kelly.py` | side information is worth its bits, whatever the odds |

## Adding one

Name it `mNN-what-it-checks`, fix the seed, keep it under about a minute, and assert the
sentence on the page rather than something easier. If the exercise needs a GPU, a
dataset with a licence or a paid model, do not fake it here: write a finish line on the
page that a source supports, and a compute line (see `CLAUDE.md`, *Page contract*).
Not yet checked this way: the language-model, world-model and generative-model pages,
whose exercises mostly need pretrained models or a GPU.
