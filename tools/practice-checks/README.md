# Practice checks

Every topic page tells the reader when an exercise is done. These scripts run the
exercise and test that sentence, because a finish line written from memory is wrong
often enough to matter: of the first eleven tried, nine could not be met as written, about a third of those
tried since needed a correction, and the reader has nobody to tell them it was not
their fault.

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
| AI-01 | `m02-expansion-order.py` | nodes expanded by four blind searches |
| | `m03-fifteen-puzzle.cpp` | disjoint pattern databases beat Manhattan distance; one alone is worse than it |
| | `m05-sudoku.cpp` | node counts with and without propagation |
| | `m07-connect-four.cpp` | how much deeper alpha-beta searches than minimax |
| | `m13-inference.py` | elimination orders; how many samples three decimals cost |
| | `m14-particle-filter.py` | impoverishment, degeneracy, the kidnapped robot and its repair |
| | `m16-value-iteration.py` | errors against the contraction bound; which discount walks the cliff |
| | `m17-deadly-triad.py` | divergence with all three ingredients, none without any one of them |
| | `m19-rrt-star.py` | what more samples buy RRT* and not RRT; a passage too narrow for both |
| AI-02 | `m01-polynomials.py` | 200 points against 20, degree 1 to 25 |
| | `m02-bias-variance.py` | the decomposition adds up to the measured error |
| | `m03-distance-contrast.py` | near and far neighbours in 2 to 1,000 dimensions |
| | `m04-paths.py` | paths that match the library; how correlated before the lasso drops one |
| | `m05-calibration.py` | which models calibration helps |
| | `m06-conditioning.py` | gradient descent and Newton as the condition number grows |
| | `m07-leakage.py` | leaks that see the label against leaks that do not |
| | `m08-conformal-coverage.py` | coverage is 0.900, not a little over |
| | `m09-unscaled-svm.py` | the two ways an unscaled feature breaks an RBF machine |
| | `m10-impurity-importance.py` | noise columns outrank the real one only when labels are noisy |
| | `m11-boosting-budget.py` | how much of the lead over a forest is tuning |
| | `m12-silhouette.py` | the best silhouette on the wrong clustering |
| | `m13-noise-embeddings.py` | the one setting that makes clusters out of noise |
| | `m14-anomaly-labels.py` | ten labels against the best detector, won once by each |
| | `m15-gaussian-process.py` | the band inside and outside the data |
| | `m16-vc-bound.py` | shattering by enumeration; a bound over one |
| | `m17-target-encoding.py` | the inversion that gives a leak away |
| | `m18-kfold-illusion.py` | the same model under two validation schemes |
| | `m19-causal.py` | a collider improves the prediction and ruins the effect |
| | `m20-duplicate-feature.py` | SHAP on a duplicated column, by library |
| | `m21-three-shifts.py` | which shift weighting repairs and which the detector misses |
| | `m22-double-descent.py` | the peak, the second descent, and ridge removing both |
| AI-03 | `m02-linear-regions.py` | the wide shallow network has the most pieces |
| | `m03-autodiff.py` | gradients checked; forward mode costs one pass per parameter |
| | `m04-weight-decay.py` | L2 in the loss against decoupled decay |
| | `m05-depth.py` | fifty layers: residual connections rescue them, normalisation alone does not |
| | `m06-random-labels.py` | how long memorising noise takes, with and without regularisation |
| | `m07-receptive-field.py` | three convolutions that agree; the field a unit really uses |
| | `m08-alignment.py` | accuracy against length with and without attention |
| | `m09-attention-scaling.py` | the cost of leaving out the square root of d, by head size |
| | `m10-router-collapse.py` | abandoned experts with and without a balancing loss |
| | `m18-over-smoothing.py` | graph convolutions by depth; only sum can count |
| | `m19-implicit-bias.py` | how slowly gradient descent finds the maximum margin, and which one |
| | `m21-attacks-and-calibration.py` | FGSM, PGD, transfer, and a temperature that stops being right |
| | `m22-six-bugs.py` | which planted bugs the training loss gives away |
| AI-04 | `m01-prediction-is-compression.py` | file size follows loss for three models |
| | `m02-bpe.py` | tokens per character by script; how four-digit numbers split |
| | `m05-overtraining-crossover.py` | when the smaller, longer-trained model is cheaper |
| | `m06-exact-restart.py` | what has to be saved for a bit-identical restart |
| | `m11-speculative.py` | exact whatever the draft; how fast the gain disappears |
| | `m15-compounding.py` | when the product of step rates is the wrong forecast |
| | `m16-constraint.py` | masking changes the answer, rejection sampling keeps it |
| | `m20-distillation.py` | text, probabilities or on-policy, judged in two places |
| AI-05 | `m01-four-families.py` | which of four model families blurs, bridges or drops modes |
| | `m02-codebook.py` | when a codebook collapses; what moving averages repair and what restarts do |
| | `m03-posterior-collapse.py` | annealing against free bits, and which model has the better bound |
| | `m04-coupling-flow.py` | exact inversion does not prove the determinant is right |
| | `m05-mode-collapse.py` | modes covered over training, plain GAN against WGAN-GP |
| | `m06-annealed-langevin.py` | one noise level against five, from a bad start |
| | `m07-forward-process.py` | the chain against the closed form; when the final mode is settled |
| | `m08-solvers.py` | how many network calls Heun needs before it beats Euler |
| | `m09-guidance.py` | spread shrinks with guidance, then grows off the data |
| | `m10-straightness.py` | flow matching, two diffusion schedules and one reflow |
| | `m19-reward-overfitting.py` | reward up, variety gone, in a handful of rounds |
| | `m20-fid.py` | FID of nothing against nothing; two failures with one score |
| AI-06 | `m02-mpc-wrong-model.py` | how much model error re-planning absorbs |
| | `m03-dyna.py` | planning with a clean and with a corrupted model |
| | `m04-two-errors.py` | model error on old data against error where the planner goes |
| | `m05-two-paths.py` | what the deterministic and the stochastic path are each for |
| | `m09-pessimism.py` | an offline planner with no penalty, some, and a lot |
| | `m11-collapse.py` | collapse seen in the spread, missed by the rank |
| | `m12-latent-distance.py` | a planner caught against a wall it cannot see in the latent |
| | `m14-latent-actions.py` | codes that follow the agent, the distractor, or neither |
| | `m16-probes-and-coherence.py` | a world small enough to be learned outright |
| | `m18-confounded-ice.py` | interventions alone against interventions pooled with recordings |
| CS-01 | `m01-hashcash.py` | average work per bit, and how far single runs scatter |
| | `m02-nonce-reuse.py` | ECDSA by hand; the key falls out of a repeated nonce |
| | `m04-double-spend.py` | the exact double-spend chance against the whitepaper's; the selfish-mining threshold |
| | `m06-lock-rule.py` | no forks with the precommit lock, thousands without |
| | `m07-slashing.py` | every planted offence found, no honest validator flagged |
| | `m09-small-evm.py` | a small interpreter, out-of-gas, and a storage slot by hand |
| | `m14-sampling.py` | samples needed to notice missing data |
| EF-01 | `m02-vault-inflation.py` | who pays for the donation attack at each decimal offset |
| | `m04-adverse-selection.py` | what informed traders take from a fixed spread |
| | `m06-curves.py` | StableSwap against constant product; idle time of a range position |
| | `m07-lvr.py` | the formula, and which part of the loss faster blocks change |
| | `m09-terra.py` | the collapse, and what a redemption cap does instead |
| | `m10-twap.py` | moving a price for an instant against holding it for thirty minutes |
| | `m11-scoring-rule.py` | the market maker's worst loss |
| | `m13-sandwich.py` | which trades a slippage limit protects |
| | `m21-quadratic-funding.py` | pairwise bounding stops two colluders and not fifty |
| | `capstone-twap.py` | a flash loan moves the spot price and not the average |
| MA-01 | `m01-repetition.py` | error against rate; why 51 repetitions cannot be simulated |
| | `m02-text-entropy.py` | seven bits-per-character figures for a book you supply |
| | `m03-data-processing.py` | the inequality on random chains; conditioning that raises information |
| | `m04-quantised-gaussian.py` | where the quantised entropy settles, and where to start the plot |
| | `m05-typical-set.py` | the size and the probability of the typical set at three lengths |
| | `m06-arithmetic-coder.py` | a coder within 0.01 bits of entropy that decodes exactly |
| | `m07-language-model-coder.py` | GPT-2 as a compressor, with and without its weights (downloads 550 MB) |
| | `m08-random-codes.py` | block error below and above capacity |
| | `m09-waterfilling.py` | the budget at which the worst sub-channel switches on |
| | `m10-dispersion.py` | the normal approximation against exact bounds at n = 128 |
| | `m11-reed-solomon.py` | all double losses repaired; three losses leave nothing known |
| | `m12-ldpc.py` | the waterfall, and an error floor made on purpose |
| | `m13-transform-coding.py` | a photograph below the Gaussian curve, a Gaussian above it |
| | `m14-slepian-wolf.py` | why a code above the Slepian-Wolf limit can still fail |
| | `m15-leakage.py` | two leaks ranked oppositely by information and by guessing |
| | `m17-information-plane.py` | a compression phase that a million bins remove |
| | `m18-mutual-information.py` | binning against nearest neighbours, with the truth known |
| | `m19-kelly.py` | side information is worth its bits, whatever the odds |
| | `m20-shor-code.py` | 27 errors, 21 syndromes |
| EN-01 | `m01-plan-or-react.py` | a trap that holds a reactive robot; how stale plans fail among moving things |
| | `m02-rotations.py` | where the textbook logarithm breaks; averaging angles against averaging rotations |
| | `m03-jacobian.py` | a Jacobian against finite differences; joint speed and torque near a straight arm |
| | `m04-inverse-kinematics.py` | success per start with and without damping; how many solutions exist |
| | `m05-newton-euler.py` | thirty lines against Pinocchio; which integrators keep energy |
| | `m06-delay-and-gears.py` | the delay that destabilises a joint; the best gear ratio |
| | `m07-arm-control.py` | four controllers with the right model and with an unknown kilogram |
| | `m08-stiff-contact.py` | the stiffest wall a sampled controller can render, with and without delay |
| | `m09-cart-pole-lqr.py` | how a force limit shrinks LQR's basin; swing-up into it |
| | `m10-collocation.py` | replay error by grid size; blind replay against re-planning |
| | `m11-hand-eye.py` | varied, small and single-axis rotations as calibration data |
| | `m12-inertial-drift.py` | drift against its formula; which bias a filter can see at rest |
| | `m13-pose-graph.py` | one false loop closure under least squares, a robust cost and GNC |
| | `m14-icp-basin.py` | how wrong ICP may start, and wrong poses that fit well |
| | `m15-creeping-block.py` | how far a slab creeps that should not move, by solver setting |
| | `m16-force-closure.py` | a linear program against the two-cone test; what friction error costs |
| | `m17-capture-point.py` | the hardest push without a step; a step 2 cm short |
| | `m18-trajectory-seeds.py` | one start against twelve; converged paths that collide |
| | `m19-pure-pursuit.py` | the best lookahead with and without delay |
| | `m20-shelf.py` | symbolic plans geometry refuses; blind against checked execution |
| | `m21-randomisation.py` | which randomisation closes a gap that is mostly delay |
| | `m22-behaviour-cloning.py` | averaging two ways round a pole; what DAgger repairs |
| | `m23-how-many-trials.py` | intervals, power, and the cost of peeking |
| | `m24-action-tokens.py` | per-step bins against a cosine transform, by control rate |
| | `m25-safety-filter.py` | a filter that ignores the brakes, one that does not, and delay |

## Adding one

Name it `mNN-what-it-checks`, fix the seed, keep it under about a minute, and assert the
sentence on the page rather than something easier. If the exercise needs a GPU, a
dataset with a licence or a paid model, do not fake it here: write a finish line on the
page that a source supports, and a compute line (see `CLAUDE.md`, *Page contract*).
Not checked this way: exercises that need a GPU, a paid model, a simulator or the reader's
own data; exercises whose finish line is a write-up; and some that could be run and have
not been yet.
