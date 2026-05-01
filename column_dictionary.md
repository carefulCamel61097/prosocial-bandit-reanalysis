# Column dictionary

## `trials.csv` — one row per trial (17,952 rows = 187 × 96)

| Column | Type | Description |
|---|---|---|
| `ID` | int | participant ID, joins to `participants.csv` |
| `block_index` | int 1–6 | block number within the session (derived from row order; the 6 blocks alternate between Self and Other in pseudo-random order) |
| `trial_in_block` | int 1–16 | trial number within the block (derived) |
| `self_other` | "Self" / "Other" | recipient of the reward on this trial; constant within a block |
| `choice` | 0/1 | **1 = chose the high-probability (75%) symbol, 0 = chose the low-probability (25%) symbol.** The "correct" arm is already coded for you — actual symbols are remapped per block, but `choice = 1` is always the better arm. |
| `outcome` | 0/1 | 1 = rewarded (got points), 0 = not rewarded |
| `rt` | float | response time in seconds |
| `self_gains` | int | running total earned for the participant (eurocents) |
| `other_gains` | int | running total earned for the NGO (eurocents) |

## `participants.csv` — one row per participant (187 rows)

| Column | Type | Description |
|---|---|---|
| `ID` | int | participant ID |
| `admin` | "Placebo" / "Testosterone" | drug treatment (between-subjects) |
| `visibility` | "Private" / "Observed" | audience condition (between-subjects) |
| `age` | int | age in years |
| `CAG` | int | length of CAG repeat in androgen receptor gene; more repeats = lower AR sensitivity |
| `DAT1` | str | DAT1 genotype (e.g., "9 _ 10", "10 _ 10"); regulates striatal dopamine |
| `CAG_meancen` | float | mean-centered `CAG` |
| `dominance` | float | self-reported dominance score (Cheng et al. 2010 Dominance/Prestige Scale) |
| `dominance_meancen` | float | mean-centered `dominance` |
| `felt_observed_numeric` | "1" / "2" / "3" | post-task self-report: did you feel watched? 1 = not at all, 2 = moderately, 3 = strongly |
| `conservation_meancen` | float | Portrait Values Questionnaire — Conservation, mean-centered |
| `openness_meancen` | float | PVQ — Openness to change, mean-centered |
| `enhancement_meancen` | float | PVQ — Self-enhancement, mean-centered |
| `transedence_meancen` | float | PVQ — Self-transcendence, mean-centered (note: typo in original column name) |
| `cortisol1_nmolL` | float | salivary cortisol at baseline (T1) |
| `cortisol1_nmolL_meancen` | float | mean-centered baseline cortisol |
| `cortisol_nmolL_diff32` | float | cortisol reactivity = post-task − pre-task (T3 − T2) |
| `cortisol_nmolL_diff32_meancen` | float | mean-centered cortisol reactivity |

## Notes on the source data

- Original file: `prosocial_learning_dryad_data.txt` (tab-separated).
- The original `block_trial_n` column was buggy: misnamed (it's a cumulative counter, not within-block) and had an off-by-one at the block 1→2 boundary that duplicated trial 16. Replaced here by clean `block_index` and `trial_in_block` derived from row order.
- The original `block_n` column went 1,2,3,1,2,3 per participant — block index *within recipient*, not within session. Replaced by `block_index` (1–6).
- The README mentioned a `prestige` column; it does not exist in the source file.
- The Dryad dataset has 187 participants; the paper reports 190. Three participants are missing from the public data; reason undocumented.
