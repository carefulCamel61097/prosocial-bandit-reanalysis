# Raw results — Kutlikova et al. (2023), *Neuropsychopharmacology*

**Paper:** Testosterone eliminates strategic prosocial behavior through impacting choice consistency in healthy males. DOI: 10.1038/s41386-023-01570-y

All numbers below are pulled directly from the article and its Supplementary Materials. Where a result is described qualitatively in the paper but not with a number, that's noted.

---

## 1. Design recap

- 2 (drug: **placebo / testosterone 150 mg gel**) × 2 (visibility: **private / observed**) **between**-subject
- Recipient (**self / NGO**) is **within**-subject
- Task: 6 blocks × 16 trials = 96 trials per participant. 3 self-blocks, 3 other-blocks. Each block = a fresh pair of abstract symbols, one with **75%** reward probability, one with **25%**. Probabilities were not instructed.
- Reward = points → money at the end. The "correct choice" = the 75% symbol.

## 2. Group sizes & baseline characteristics (Table S1)

| Variable | Placebo Private | Placebo Observed | Testo Private | Testo Observed | F | p |
|---|---|---|---|---|---|---|
| **N** | **47** | **45** | **53** | **45** | — | — |
| Age | 25.4 (24.5, 26.3) | 24.5 (23.3, 25.7) | 24.0 (23.1, 24.9) | 25.1 (24.0, 26.2) | 1.140 | .239 |
| Baseline T (pg/mL) | 143 (76.7, 209) | 142 (74.9, 209) | 225 (153.5, 296) | 268 (180.9, 354) | 0.024* | .877 |
| Baseline cortisol (nmol/L) | 2.84 (1.81, 3.87) | 3.67 (2.64, 4.71) | 3.89 (2.93, 4.86) | 3.56 (2.52, 4.61) | 0.930* | .336 |
| Baseline estradiol (pg/mL) | 3.68 (3.12, 4.23) | 3.76 (3.20, 4.31) | 3.71 (3.19, 4.22) | 3.75 (3.19, 4.31) | 0.194* | .660 |
| CAG-repeat | 19.7 (18.7, 20.7) | 19.8 (18.8, 20.8) | 19.3 (18.4, 20.3) | 19.3 (18.4, 20.5) | 0.001 | .999 |
| Trait dominance | 3.90 (3.63, 4.17) | 4.02 (3.74, 4.30) | 4.04 (3.78, 4.30) | 3.82 (3.55, 4.10) | 1.526 | .218 |

*F-tests on log-transformed values for hormones.*

> **Note (supplement):** 34 of the 192 baseline saliva samples had abnormally high T (>2000 pg/mL); they all came from the testosterone group and were attributed to *contamination* of saliva tubes by gel residue, not physiology. Those participants were retained for behavioral analyses but excluded from the analysis using baseline T as a predictor.

## 3. Manipulation check

### Salivary testosterone (Sample 2 = 1h 50min after gel)
- Testosterone group: **M = 5014.10 pg/mL**, 95% CI [3866.10, 6502.88]
- Placebo group: **M = 134.30 pg/mL**, 95% CI [103.54, 175.92]
- Drug × time interaction: F(3, 554.82) = 48.00, p < .001, R²_conditional = .737

### Cortisol — descriptives by cell (Table S2, nmol/L)
| Time | Plac-Priv | Plac-Obs | Testo-Priv | Testo-Obs |
|---|---|---|---|---|
| T1 (baseline) | 2.84 (1.81, 3.87) | 3.67 (2.64, 4.71) | 3.89 (2.93, 4.86) | 3.56 (2.52, 4.61) |
| T2 (pre-task) | 1.39 (1.13, 1.66) | 1.22 (0.96, 1.49) | 1.19 (0.95, 1.45) | 1.63 (1.33, 1.93) |
| T3 (+20 min post-task) | 1.54 (1.11, 1.98) | 2.05 (1.62, 2.50) | 1.67 (1.27, 2.08) | 2.29 (1.85, 2.74) |
| T4 (+60 min post-task) | 1.09 (0.78, 1.42) | 1.36 (1.05, 1.67) | 1.31 (1.06, 1.64) | 1.35 (0.99, 1.63) |

- Drug × time on cortisol: F(3, 520.6) = 1.246, p = .292 → testosterone gel did **not** affect cortisol
- Visibility × time on cortisol: F(3, 520.6) = 0.900, p = .441 → audience also did **not** significantly raise cortisol overall
- Subjective "did you feel watched?" × cortisol reactivity correlation: r(185) = 0.177, p = .016

### Subjective audience effect
- Observed condition felt more watched than private: χ²(2, N=190) = 114.49, p < .001
- T vs. P on feeling watched: χ²(2, N=190) = 0.006, p = .997 (no drug effect)

## 4. Main behavioral results — number of correct choices

> *Each participant has up to 48 correct/incorrect trials per recipient (3 blocks × 16 trials).*

### Group means (read from Fig. 2; not stated as exact numbers in the text)
- Correct for self: ≈ **36** across all four cells (no difference; lines overlap in Fig. 2B)
- Correct for other (NGO):
  - Plac-Priv ≈ 36, Testo-Priv ≈ 36 — flat
  - Plac-Obs ≈ **38** (highest), Testo-Obs ≈ **35** (lowest)

### Statistical results
- **3-way interaction** drug × visibility × recipient: OR = 0.94, CI [0.89, 1.00], **p = .043**
- Placebo group, recipient × visibility: OR = 1.43, CI [1.01, 2.02], **p = .042** → audience effect present
- Testosterone group, recipient × visibility: OR = 0.87, CI [0.62, 1.22], p = .418 → audience effect absent

Decomposing the 3-way:
- When **observed**, T vs. P on choices for **other**: OR = 0.69, CI [0.50, 0.94], **p = .019** (T reduces prosocial)
- Choices for **self** alone:
  - Drug effect: OR = 0.98, CI [0.75, 1.28], p = .875
  - Visibility effect: OR = 1.00, CI [0.78, 1.30], p = .982
  - Drug × visibility: OR = 0.88, CI [0.61, 1.28], p = .509

So on self-trials: nothing budges. The whole story is on the other (NGO) trials.

## 5. Computational modeling

### Model space (Table S3) — winner is **DLR + RLDDM-nonlinear**
LOOIC (lower = better); BMA weight in parentheses.

| Model | Plac-Obs | Plac-Priv | Testo-Obs | Testo-Priv |
|---|---|---|---|---|
| RW + DDM | 9688 (0) | 10939 (0) | 10202 (0) | 12716 (0) |
| RW + RLDDM | 8365 (0) | 9747 (0) | 9135 (0) | 11450 (0) |
| RW + RLDDM-nonlin | 8235 (0) | 9611 (0) | 8984 (0) | 11184 (0) |
| DLR + DDM | 9538 (0) | 10709 (0) | 10018 (0) | 12487 (0) |
| DLR + RLDDM | 7877 (.004) | 9081 (.30) | 8643 (.002) | 10688 (0) |
| **DLR + RLDDM-nonlin** | **7832 (.996)** | **9040 (.97)** | **8352 (.998)** | **10516 (1.00)** |

### Three-way interactions on each parameter
| Parameter | 3-way (drug × visibility × recipient) | Notes |
|---|---|---|
| α_posPE (positive learning rate) | B = 1.03, CI [1.00, 1.06], p = .063 | n.s. |
| α_negPE (negative learning rate) | B = 0.94, CI [0.90, 0.98], **p = .003** | Plac: B = 0.68 [0.40, 0.96], p = .023; Testo: B = 1.21 [1.00, 1.40], p = .048 |
| τ (choice consistency / inverse temperature) | B = 0.98, CI [0.97, 0.98], **p < .001** | Plac: B = 1.09 [1.05, 1.14], p < .001; Testo: B = 0.90 [0.84, 0.98], p < .001 |
| Decision threshold (a) | B = 1.01, CI [1.00, 1.02], **p < .001** | Plac: B = 1.03 [1.01, 1.05]; Testo: B = 0.95 [0.93, 0.97] |
| Drift-scaling (v_scaling) | B = 1.01, CI [1.00, 1.02], **p < .001** | Plac: B = 0.93 [0.91, 0.95]; Testo: B = 0.73 [0.51, 0.95] |

### Which parameters predict the prosociality index (correct_other − correct_self)?
- α_negPE: not reported as a survivor
- **Choice consistency τ**: B = 3.82, CI [2.64, 5.01], **p < .001** ← survives Bonferroni (p < .01)
- Threshold a: B = 10.67, CI [1.57, 19.76], p = .022 (does not survive Bonferroni)
- Drift-scaling: not reported as a survivor

> **Authors' headline:** only choice consistency both shows the 3-way interaction *and* predicts behavioral prosociality after correction. Hence the title.

### Posterior vs. optimal learning rates (read from Fig. 4)
| Cell | Optimal Pos | Optimal Neg | Posterior Pos | Posterior Neg | τ |
|---|---|---|---|---|---|
| Plac-Priv-Other | 0.99 | 0.41 | 0.50 | 0.28 | 7.10 |
| Plac-Priv-Self | 0.99 | 0.41 | 0.48 | 0.23 | 7.26 |
| Testo-Priv-Other | 0.83 | 0.39 | 0.57 | 0.31 | 7.75 |
| Testo-Priv-Self | 0.83 | 0.39 | 0.56 | 0.33 | 7.22 |
| Plac-Obs-Other | 0.82 | 0.33 | 0.51 | 0.25 | 7.69 |
| Plac-Obs-Self | 0.83 | 0.39 | 0.47 | 0.24 | 7.27 |
| Testo-Obs-Other | 0.94 | 0.37 | 0.41 | 0.21 | 7.74 |
| Testo-Obs-Self | 0.82 | 0.33 | 0.46 | 0.19 | 7.95 |

> All posterior learning rates are **below** optimal in all cells.

### Response times
- Drug: B = 1.01, CI [0.97, 1.05], p = .737
- Visibility: B = 0.98, CI [0.94, 1.02], p = .265
- Recipient: B = 0.99, CI [0.99, 1.00], p = .106
- 3-way: B = 1.00, CI [0.99, 1.01], p = .806

> **No RT differences across conditions** — the choice effects are not just a speed/accuracy trade-off.

## 6. Trait dominance × testosterone

- 4-way recipient × drug × visibility × dominance on correct choice: OR = 1.04, CI [1.01, 1.09], **p = .026**
- Median split (Med = 3.949):
  - **High dominance**, T vs. P observed-other: OR = 0.60, CI [0.42, 0.87], **p = .008**
  - Low dominance: OR = 0.77, CI [0.55, 1.04], p = .132
- Trait dominance × any RLDDM parameter (4-way): all p > .331 (n.s.)

## 7. Genetics, cortisol, values

### CAG repeat (androgen receptor) × testosterone effects
- All 4-way interactions: p > .103 (n.s.)

### DAT1 polymorphism (dopamine transporter)
- All 4-way interactions: p > .091 (n.s.)
- Genotype counts: 9/10R N = 68 (36%), 10/10R N = 105 (56%)

### Baseline cortisol & cortisol reactivity × testosterone
- Cortisol-baseline 4-way on correct choice: OR = 1.02, p = .385 (and on RLDDM params: all p > .052)
- Cortisol-reactivity 4-way on correct choice: OR = 1.04, p = .133 (RLDDM params: all p > .078)

### Personal value orientations (post-hoc/exploratory)
- Self-enhancement × T × visibility × recipient on correct choice: OR = 0.65, CI [0.48, 0.88], **p = .006**
  - In T group when observed: high self-enhancement → fewer prosocial correct choices, OR = 1.29 [0.21, 2.36], p = .008
  - In Placebo: OR = 1.11 [0.89, 1.38], p = .349
  - T vs. P difference: OR = 0.72 [0.55, 0.94], p = .018
- Conservation × T × visibility × recipient on **choice consistency**: B = 0.60, CI [0.17, 1.02], **p = .006**
  - Placebo observed: positive link conservation ↔ prosocial consistency, B = 1.29 [0.22, 2.35], p = .019
  - Testosterone: link abolished, B = −0.02 [−0.94, 0.90], p = .969
  - T vs. P difference: OR = 1.30 [−0.10, 2.71], p = .069 (n.s.)
- Self-transcendence: all n.s. (p > .319)
- Openness: all n.s. (p > .328)

## 8. What participants were and were not told (instruction transparency)

The paper describes the task instructions only as: *"On each trial, participants were presented with two abstract symbols, one associated with a high (75%) and the other with a low (25%) reward probability. These contingencies were not instructed but had to be learned through trial and error."*

The supplementary materials add no further instruction details. So:

- They were told **what the reward meant** (points → money for self or NGO).
- They were told **who the recipient was** on each trial (the "YOU" / "NGO" header).
- They were told **whether they were being watched** (red frame + observers visibly in the room).
- It is **not stated** whether they were told the probabilities are static within a block, nor whether they were told the probabilities reset between blocks.

This matters for interpreting the choice-consistency effect: low τ ("inconsistent" choices) is mathematically the same as exploratory choices, and exploration is rational if you don't know the probabilities are stable. The authors flag this in the Discussion: *"In environments with static reward probabilities, participants can maximize their reward by initially exploring … Once learners discover the better option, exploration yields no benefit."* — but they apply that frame from the outside; whether the participants applied it is uncertain.

## 9. Things to keep in mind when reading these numbers

- The headline "T eliminates the audience effect" is a 3-way interaction at **p = .043** — borderline by conventional standards. The follow-up of T vs. P in the observed condition is at p = .019.
- The cell sizes (45–53) give modest power for the 4-way interactions; the dominance interaction is at p = .026.
- The value-orientation analyses are explicitly labeled by the authors as **exploratory and post-hoc**.
- Computational modeling: the RLDDM produces *many* parameters per cell. The authors selected one (τ) by requiring both the 3-way interaction and a Bonferroni-surviving prediction of behavior. Threshold (a) also showed a 3-way interaction and predicted prosociality at p = .022, just not after correction.
- Group cells are unbalanced (47 / 45 / 53 / 45) but baseline characteristics did not differ.
- 34 saliva samples (all in the eventual T group) had unphysiologically high baseline T values that the authors attribute to lab-surface contamination by the testosterone gel.
