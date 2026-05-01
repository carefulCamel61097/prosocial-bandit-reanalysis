# A re-analysis of Kutlikova et al. (2023): optimal play vs. strategic prosociality

A re-analysis of the trial-level data from Kutlikova et al. (2023), *Neuropsychopharmacology*, asking a different question than the original paper.

> **Status:** Personal exploratory re-analysis. Findings are descriptive comparisons across cells; no formal significance testing has been run. Not a refutation of the original paper — a different framing on the same data.

---

## 1. What the original paper found

Kutlikova et al. recruited 190 healthy men and randomized them across two between-subject factors:

- **Drug:** 150 mg testosterone gel vs. placebo
- **Audience:** task performed in private vs. while watched by two NGO representatives

Each participant played a 6-block, 16-trial probabilistic two-armed bandit. Each block presented two abstract symbols — one with a 75% reward probability, the other with 25%. Three blocks rewarded the participant ("self"); three rewarded a charity of their choice ("other"). The probabilities were not instructed; participants had to learn through outcomes.

The headline result: **placebo participants picked the 75% symbol more often when watched than when private — but only on charity trials.** Testosterone eliminated this audience effect. The paper labels the effect "strategic prosociality" or "feigned prosociality" and interprets testosterone's action as reducing submission to audience expectations.

Paper: <https://doi.org/10.1038/s41386-023-01570-y>

## 2. What I think was missing

The paper's primary outcome is **the number of "correct" choices**, where "correct" = picking the 75% symbol. Two issues with this:

1. **Picking the higher-probability symbol is not always rational in a bandit task.** Participants don't know the probabilities; they have to estimate them from outcomes. Some exploration of the apparently-worse arm is part of optimal play, especially early in a 16-trial block. Counting all "correct" choices treats exploration as a mistake.
2. **"More correct on charity trials" doesn't directly measure prosociality.** Participants don't know which symbol is correct, so they can't deliberately give the right answer to the NGO. What they can do is concentrate harder, hesitate less, or commit faster. Whether that counts as "prosocial" depends on the underlying motive — which the choice data alone can't reveal.

So the question I wanted to answer was different: instead of *"who picked the 75% symbol more often?"*, ask *"who played most efficiently — i.e., closest to what an optimal Bayesian agent would have done?"* Two readings of the same headline finding fit the data:

- **Optimistic reading:** the placebo-observed group played *closest to optimal*. Audience pressure made them concentrate, learn faster, and exploit sooner. The other three groups left reward on the table.
- **Pessimistic reading:** the placebo-observed group *over-exploited*. They stopped exploring too early on charity trials in order to look competent.

These readings have opposite implications for what testosterone is doing. The original paper does not distinguish them.

## 3. Approach

Score every real trial against a Bayes-optimal benchmark: given the participant's belief state from prior trials in this block, what action would a Bayesian-optimal agent take? Did the participant match it?

This requires three things:
- A correctly-specified Bayes-optimal policy (finite-horizon DP under a uniform prior)
- Sanity checks comparing it against simpler heuristics
- Trial-level reconstruction of each participant's belief state from the data

The repository builds these in order: data prep, simulator, scoring, then per-cell aggregation.

## 4. Data preparation

Source: Dryad dataset accompanying the paper (<https://doi.org/10.5061/dryad.866t1g1t1>).

Three things had to be cleaned up:

- **Three participants are missing** from the public dataset (187 instead of 190). Reason undocumented. Cell sizes shift slightly: Plac-Priv 47→46, Testo-Priv 53→52, Testo-Obs 45→44.
- **The `block_trial_n` column is buggy:** misnamed (it's a cumulative trial counter, not within-block) and has an off-by-one at the block 1→2 boundary that duplicates trial 16. Replaced with cleanly-derived `block_index` (1–6) and `trial_in_block` (1–16) from row order.
- **The README lists a `prestige` column that doesn't exist in the data.** Minor doc inconsistency.

The raw single-table file is also denormalized — every participant attribute is repeated 96 times. [`split_data.py`](split_data.py) splits it into:
- [`trials.csv`](trials.csv) — one row per trial (17,952 rows, 9 columns)
- [`participants.csv`](participants.csv) — one row per participant (187 rows, 18 columns)

Column meanings: [`column_dictionary.md`](column_dictionary.md).

## 5. Building the benchmark — what does "optimal" mean here?

The optimal action in a bandit task depends on what you assume about the arms. Under a Beta(1,1) prior (all probabilities in [0,1] equally plausible a priori), the Bayes-optimal action at each state is the one that maximizes expected total reward over all remaining trials, accounting for what you'll learn from this trial's outcome. This is a finite-horizon dynamic-programming problem; for 16-trial bandits, the state space is small enough to solve by backward induction with caching.

[`simulator.py`](simulator.py) implements this, plus several heuristic strategies for comparison. The interesting tutorial result on the way:

| Strategy | Mean reward (75/25, 16 trials) | % blocks reward ≤ 4 | Compute |
|---|---|---|---|
| Naive R/N greedy (no smoothing) | 10.50 | 6.3% | O(1) |
| Laplace greedy: (R+1)/(N+2) | 10.92 | 1.5% | O(1) |
| Bayes-optimal DP (Beta(1,1) prior) | 10.97 | 1.0% | O(T⁴) precompute |

Naive greedy — the textbook "pick the arm with the higher running average" — is genuinely broken: if the first pull of A loses and the first pull of B wins, A's mean is locked at 0 forever, and the agent never reconsiders. Laplace's smoothing (which is not arbitrary — it's the posterior mean under a uniform prior, derived by Laplace himself in 1774) closes about 90% of the gap to Bayes-optimal at trivial computational cost. Most of the value of Bayesian methods in this kind of task comes from **belief updating**, not from **multi-step planning**.

I caught a bug in my initial Bayes-optimal implementation (off-by-one in the failure-state recursion) by checking that the DP value matched the empirical mean reward of the policy under random arms. The fix is in the current code; [`verify_bayes.py`](verify_bayes.py) demonstrates the consistency check.

For random-arm environments (each arm's probability drawn from Uniform(0,1)), Bayes-optimal narrowly beats greedy across all gap sizes — the difference is small because the 75/25 fixed-probability case used by the experiment is "easy" enough that even greedy is near-optimal. See [`gap_sweep.py`](gap_sweep.py) and [`gap_sweep.png`](gap_sweep.png).

## 6. Main result — scoring real participants

[`score_real_data.py`](score_real_data.py) walks through each participant's six blocks, reconstructs their belief state trial by trial, and asks: would a Bayes-optimal agent have chosen the same arm? Aggregating by experimental cell (charity-trial blocks only):

| Metric | Plac-Obs | Plac-Priv | Testo-Obs | Testo-Priv |
|---|---|---|---|---|
| Mean reward (out of 16; oracle ≈ 12) | **10.244** | 9.971 | **9.500** | 9.654 |
| Mean expected reward loss (lower = better) | **1.659** | 2.018 | **2.239** | 2.080 |
| Fraction matching Bayes-optimal | **0.836** | 0.812 | 0.793 | 0.800 |
| Exploration rate on clear-state trials | **14.1%** | 16.9% | **19.6%** | 18.5% |

Bold = best/worst per row.

**The placebo-observed group on charity trials wins on all four metrics simultaneously.** The audience-effect index (Other minus Self) is also the only one positive on every measure for placebo-observed:

| Cell | Δ reward | Δ loss | Δ bayes-match |
|---|---|---|---|
| Placebo Observed | **+0.207** | **−0.278** | **+0.011** |
| Placebo Private | −0.065 | +0.192 | −0.015 |
| Testosterone Observed | −0.417 | +0.223 | −0.019 |
| Testosterone Private | −0.378 | +0.093 | −0.025 |

The optimistic reading wins: the placebo-observed group was playing more efficiently on charity trials, not just picking the better arm more often by happenstance.

**An important context:** all four cells over-explore relative to Bayes-optimal under this prior (1.7% in 75/25 environments). Real participants are at 14–20%. Nobody is over-exploiting; placebo-observed-other is just over-exploring less than the other three cells.

## 7. Phase analysis — the cleanest finding

Aggregate exploration rate doesn't capture the texture of how participants behave within a block. Splitting the 15 trials after the forced first pick into three phases (early 2–6, middle 7–11, late 12–16) reveals a sharper pattern:

| Cell | Early (2–6) | Mid (7–11) | Late (12–16) |
|---|---|---|---|
| Placebo Observed | 18.6% | 13.8% | **10.7%** |
| Placebo Private | 20.7% | 15.8% | 14.9% |
| Testosterone Observed | 22.4% | 18.9% | **18.0%** |
| Testosterone Private | 21.8% | 16.4% | 17.7% |
| **Bayes-optimal** | 2.3% | 2.3% | 0.4% |

See [`phase_exploration.png`](phase_exploration.png) for the visualization.

The placebo-observed-other curve **tapers cleanly** from early to late — exactly the shape an efficient agent would produce. The testosterone-observed-other curve is **almost flat**: 22% early, 18% late. They keep exploring at near-early-block rates even when the better arm should be obvious.

This is the most striking single finding of this re-analysis, and it's not a comparison the original paper drew. It also gives a more cognitively interpretable description of what testosterone is doing on this task than the paper's "reduced choice consistency" framing.

## 8. Re-interpreting what testosterone is doing

Under the optimal-play lens, the most accurate single-sentence description of the result is:

> Audience pressure normally helps participants wind down their exploration as evidence accumulates within a block; testosterone disrupts that wind-down, leaving them in early-phase exploration mode all the way through.

This is a different framing from the paper's "testosterone eliminates strategic prosocial behavior." It's compatible with the same data but makes a different claim about mechanism. Some specific implications:

- **The "prosocial" group isn't being prosocial — they're being efficient.** The same effort that earns more for the NGO would earn more for themselves; we just measure it on the charity blocks because those are where the audience is paying attention.
- **Testosterone isn't pushing participants past optimal toward over-exploitation.** Even the most "exploitative" cell (placebo-observed-other) is still exploring well above optimal levels. Testosterone is keeping them stuck in over-exploration; observation alone (without testosterone) helps them move toward optimal.
- **Calling the audience effect "prosociality" is a values-laden interpretation.** What's mechanically happening is "more efficient play under social attention." Whether to call that prosocial is a downstream framing choice, not a property of the data.

### Possible mechanisms (subjective)

The data are consistent with several mechanistic readings of testosterone's effect. None are tested formally here; they're plausible interpretations that survive the data:

- **Reduced attention to feedback.** Testosterone-treated participants don't update their behavior in response to accumulating evidence. Could be inattention, disengagement, or a tendency to act on internal cues over external information.
- **Boredom.** A 96-trial task is repetitive; testosterone might exacerbate disengagement, looking like persistent randomness.
- **Pattern-finding overconfidence.** "I can guess the right answer better than the data tells me I can." This would manifest as departing from the apparent best out of an intuition that the rules might shift, even when they don't.
- **Reduced self-monitoring.** Audience effects on placebo participants might come partly from increased self-monitoring ("am I doing this right?"); testosterone is associated with reduced subordination signals and might blunt that monitoring.

The first three are functionally equivalent in this dataset — they all produce the signature of "evidence isn't moving behavior." Differentiating them would require additional experiments (e.g., explicit attention measures, motivation assays, or post-task probes of beliefs about the arms).

The audience effect on the placebo group also has more than one possible reading. "Risk-averse defendable choices under observation" fits — picking the apparent-best arm is the choice you can justify if questioned, and observation might pull people toward more-justifiable behavior. This isn't separable from "audience-induced focus" with this data.

## 9. Discussion — what this does and doesn't tell us

### "Optimal" here is a lower bound, not a target

Bayes-optimal under this task is exploring ~1.7% of the time. That's *very* low. It's low because the task is unusually friendly to exploitation: only two arms, fixed probabilities, large gap (0.75 vs 0.25), short horizon (16 trials), and no information besides trial outcomes. In any of the following extensions, the optimal exploration rate goes up — often dramatically:

- **More arms** (5+, 100+) — exploration must be selective; optimal rates 20–50%.
- **Smaller gaps** — distinguishing arms requires many samples; optimal can exceed 30%.
- **Non-stationary rewards** — exploration becomes ongoing, not just initial.
- **Unknown unknowns** — actively probing for new options matters in real life and doesn't exist in a 2-arm bandit at all.
- **Long horizons** — relative cost of exploration drops, but the absolute number of exploration trials grows.

So *the participants' 14–20% exploration rates would look completely reasonable, even efficient, in slightly richer environments.* What this experiment measures is participants' default exploration behavior in a setting that happens to penalize exploration. Calling that behavior "sub-optimal" is true *for this task* and probably misleading for any natural setting.

The takeaway I'd draw is that **the Bayes-optimal rate from this kind of simplified bandit is a useful minimum** — anything below it is almost certainly under-exploring in any real setting. Anything in the 5–20% range is plausible behavior calibrated to richer environments.

### Why greedy works as well as it does

The more general observation is that greedy strategies (and their close relatives) survive surprisingly well in many real environments. Plausible reasons:

- **Natural environments mostly give clear, immediate feedback.** Foraging, predator detection, mate selection: signals are bounded and roughly aligned with what's actually good for you. Greedy works.
- **The cost of being wrong is bounded.** A wrong guess usually doesn't kill you, and you get another shot.
- **Greedy is computationally cheap.** Whatever evolved cognitive system runs decision-making, it doesn't need multi-step DP if simpler rules generally work.

Where greedy fails is also predictable from bandit theory: novel environments (climate change), sparse rewards (long-term scientific research), adversarial settings (markets, propaganda, social manipulation), and abstract delayed payoffs (saving for retirement). Civilization is full of these — and they're the contexts where greedy heuristics misfire most often.

### Prior choice often matters more than planning depth

A side finding worth noting: in this task, fixing the prior (going from naive R/N to Laplace's (R+1)/(N+2)) contributes about 8× more to performance than adding multi-step planning on top of the right prior (going from Laplace to full Bayes-optimal DP). The Bayesian update — "use evidence in a calibrated way" — does most of the work; the planning layer is icing.

That asymmetry generalizes loosely: in many decision contexts, the framing/assumption you bring to a problem matters more than how hard you think within it. Maps to Kuhn's distinction between paradigm shifts (changing priors) and normal science (planning within fixed priors), where the historical record suggests big jumps mostly come from prior changes, not accumulated normal science. The original paper's framing decision — "more correct on charity = more prosocial" — is itself a prior choice that did more work in shaping the conclusion than any analytical step could.

### Asymptotic strategy convergence

Thompson sampling and Bayes-optimal both achieve logarithmic regret as the horizon grows, and converge to similar behavior at long horizons. They diverge at *short* horizons because Bayes-optimal "knows" T and gives up exploring near the end; Thompson keeps exploring at the same rate regardless. Thompson is essentially "what Bayes-optimal looks like if you don't know the deadline" — closer to a real-world stance.

## 10. Limitations

- **No formal significance testing.** The cell-level differences in Section 6 are descriptive comparisons. The original paper's three-way interaction was at p = 0.043 — borderline — and our cell sizes (44–53) give modest power. Mixed-effects regression clustering by participant would be the right next step if anyone wanted to push this further.
- **One prior.** Beta(1,1) is the natural agnostic choice but may not match the prior participants actually had. Robustness checks under tighter or looser priors weren't run.
- **Mechanism is undetermined.** Section 8 lists several mechanistic readings consistent with the data. Distinguishing them requires experimental designs we don't have.
- **The 75/25 task is unusually easy.** Most of the strategy quality range is compressed near the trivial boundary. A re-run with closer arms or more arms would amplify the signal.
- **187 ≠ 190.** Three participants are missing from the public dataset; we don't know who or why.
- **This is a re-analysis, not a refutation.** The original paper makes a defensible argument within its framing.

## 11. Repository contents

```
README.md                          ← this file
column_dictionary.md               ← what every column means
results.md                         ← raw stats from the original paper, for reference
.gitignore

# Source paper and dataset
41386_2023_Article_1570.pdf        ← original paper
README_dryad_revised.txt           ← original Dryad dataset README
prosocial_learning_dryad_data.txt  ← raw data, tab-separated

# Data preparation
split_data.py                      ← splits raw file into normalized tables
trials.csv                         ← derived: one row per trial (17,952 rows)
participants.csv                   ← derived: one row per participant (187 rows)

# Strategy / benchmark code
simulator.py                       ← belief state, strategies, simulator, Bayes-optimal DP
verify_bayes.py                    ← sanity check that Bayes-optimal DP matches simulation
inspect_bayes.py                   ← shows where Bayes-optimal disagrees with greedy

# Demos and analyses
demo_random_arms.py                ← strategy comparison under random arm probabilities
gap_sweep.py                       ← performance vs |p_A − p_B| sweep
score_real_data.py                 ← Bayes-optimal scoring of every participant trial
phase_analysis.py                  ← exploration rate by trial phase per cell
trials_scored.csv                  ← derived: trial data plus Bayes-optimal scoring columns

# Figures
gap_sweep.png
phase_exploration.png
```

## 12. How to reproduce

```bash
pip install pandas numpy matplotlib

# Build the cleaned tables from the raw Dryad file
python split_data.py

# Verify the Bayes-optimal benchmark
python verify_bayes.py

# Score real participant trials and print cell-level summaries
python score_real_data.py

# Phase-by-phase exploration analysis
python phase_analysis.py

# Strategy comparisons (the demos)
python demo_random_arms.py
python gap_sweep.py
```

## 13. Citing the source

> Kutlikova, H. H., Zhang, L., Eisenegger, C., van Honk, J., & Lamm, C. (2023). Testosterone eliminates strategic prosocial behavior through impacting choice consistency in healthy males. *Neuropsychopharmacology*, 48, 1541–1550. <https://doi.org/10.1038/s41386-023-01570-y>

> Kutlikova, H. H. (2022). Data from: Testosterone eliminates strategic prosocial behavior in healthy males [Dataset]. Dryad. <https://doi.org/10.5061/dryad.866t1g1t1>

The original authors share their data openly under a permissive license, which is what makes this re-analysis possible.

## 14. Licensing and attribution

The original code in this repository — the simulator, scoring scripts, demos, and analysis code — is released under the MIT License. See [LICENSE](LICENSE).

Several files redistributed here are not original to this repository:

- **`prosocial_learning_dryad_data.txt`** and **`README_dryad_revised.txt`** are from the Dryad dataset cited above. Dryad submissions are by default released under CC0 (public domain dedication); see the dataset page for any specifics.
- **`41386_2023_Article_1570.pdf`** is the published paper, distributed by Springer Nature under a Creative Commons Attribution 4.0 International (CC BY 4.0) license, which permits redistribution with attribution.
- **`trials.csv`**, **`participants.csv`**, and **`trials_scored.csv`** are derived from the Dryad data via the scripts in this repository. They inherit the same CC0 status as the source.

Numerical results and tables reported in [`results.md`](results.md) and in this README are summaries of facts published in the paper; facts are not copyrightable, and we attribute clearly.
