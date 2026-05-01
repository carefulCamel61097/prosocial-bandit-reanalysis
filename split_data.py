import pandas as pd

SRC = "prosocial_learning_dryad_data.txt"
df = pd.read_csv(SRC, sep="\t")

trial_level_cols = [
    "ID", "self_other", "choice", "outcome", "rt", "self_gains", "other_gains",
]
participant_level_cols = [
    "ID", "admin", "visibility", "age",
    "CAG", "DAT1", "CAG_meancen",
    "dominance", "dominance_meancen", "felt_observed_numeric",
    "conservation_meancen", "openness_meancen", "enhancement_meancen", "transedence_meancen",
    "cortisol1_nmolL", "cortisol1_nmolL_meancen",
    "cortisol_nmolL_diff32", "cortisol_nmolL_diff32_meancen",
]

# Verify "participant-level" columns are actually constant within each participant.
varying = []
for col in participant_level_cols[1:]:
    if df.groupby("ID")[col].nunique(dropna=False).max() > 1:
        varying.append(col)
if varying:
    raise SystemExit(f"Columns are NOT constant within participant: {varying}")

# Derive a clean block_index (1-6) and trial_in_block (1-16) from row order within each participant.
df = df.reset_index(drop=True).copy()
df["_within_id"] = df.groupby("ID").cumcount()
df["block_index"] = df["_within_id"] // 16 + 1
df["trial_in_block"] = df["_within_id"] % 16 + 1

# Sanity checks
assert (df.groupby("ID").size() == 96).all(), "Not every participant has exactly 96 trials"
assert df["block_index"].between(1, 6).all()
assert df["trial_in_block"].between(1, 16).all()

# Confirm self_other is constant within (ID, block_index) — i.e., a block is for one recipient
const_check = df.groupby(["ID", "block_index"])["self_other"].nunique()
assert (const_check == 1).all(), "self_other varies within a block!"

trials = df[["ID", "block_index", "trial_in_block"] + trial_level_cols[1:]].copy()
participants = (
    df.groupby("ID", as_index=False)[participant_level_cols[1:]].first()
)

trials.to_csv("trials.csv", index=False)
participants.to_csv("participants.csv", index=False)

print(f"trials.csv:       {len(trials)} rows, {len(trials.columns)} cols")
print(f"participants.csv: {len(participants)} rows, {len(participants.columns)} cols")
print()
print("Cell sizes (admin x visibility):")
print(participants.groupby(["admin", "visibility"]).size().to_string())
