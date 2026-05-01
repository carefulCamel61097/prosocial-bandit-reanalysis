"""Score each real participant trial against the Bayes-optimal benchmark.

For each (participant, block) we walk through the 16 trials in order,
maintaining a belief state from the participant's actual choices and outcomes.
At each trial we ask: what action would Bayes-optimal take from this state?
Did the participant's action match?

Convention: in the data, `choice = 1` means the participant picked the
truly-better (75%) arm. We label that arm "A" in our state tracking; the
worse (25%) arm is "B". Bayes-optimal doesn't know which is which — it just
sees the (n_A, r_A, n_B, r_B) state — so the labeling is arbitrary, but
consistent.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from simulator import State, bayes_optimal_actions

P_BETTER = 0.75
P_WORSE = 0.25
HORIZON = 16


def score_block(group: pd.DataFrame) -> pd.DataFrame:
    """Add Bayes-optimal scoring columns to one (participant, block) group."""
    group = group.sort_values("trial_in_block")
    state = State()
    rows = []
    for _, row in group.iterrows():
        n_A_b, r_A_b = state.n_A, state.r_A
        n_B_b, r_B_b = state.n_B, state.r_B
        ab = state.apparent_best

        action = "A" if row["choice"] == 1 else "B"
        bayes_set = bayes_optimal_actions(n_A_b, r_A_b, n_B_b, r_B_b, HORIZON - state.t)

        chosen_p = P_BETTER if action == "A" else P_WORSE
        expected_reward_loss = P_BETTER - chosen_p

        rows.append({
            "n_A_before": n_A_b, "r_A_before": r_A_b,
            "n_B_before": n_B_b, "r_B_before": r_B_b,
            "apparent_best": ab,
            "bayes_optimal": "|".join(sorted(bayes_set)),
            "chose_bayes_optimal": action in bayes_set,
            "chose_apparent_best": (action == ab) if ab != "tie" else None,
            "expected_reward_loss": expected_reward_loss,
        })
        state.update(action, int(row["outcome"]))

    new_cols = pd.DataFrame(rows, index=group.index)
    return pd.concat([group, new_cols], axis=1)


def main():
    trials = pd.read_csv("trials.csv")
    participants = pd.read_csv("participants.csv")

    trials = trials.merge(
        participants[["ID", "admin", "visibility"]], on="ID", how="left"
    )
    trials = trials.sort_values(["ID", "block_index", "trial_in_block"]).reset_index(drop=True)

    print(f"Scoring {len(trials):,} trials across {trials['ID'].nunique()} participants...")
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        warnings.simplefilter("ignore", DeprecationWarning)
        scored = trials.groupby(["ID", "block_index"], group_keys=False).apply(score_block)

    scored.to_csv("trials_scored.csv", index=False)
    print("Saved trials_scored.csv")

    # Per-block summaries
    block = scored.groupby(["ID", "block_index"]).agg(
        reward=("outcome", "sum"),
        expected_reward_loss=("expected_reward_loss", "sum"),
        bayes_match=("chose_bayes_optimal", "mean"),
        admin=("admin", "first"),
        visibility=("visibility", "first"),
        self_other=("self_other", "first"),
    ).reset_index()

    cells = ["admin", "visibility", "self_other"]
    print("\n" + "=" * 76)
    print("Mean total reward per block (out of 16, max possible ~12 in expectation)")
    print("=" * 76)
    print(block.groupby(cells)["reward"].mean().unstack().round(3))

    print("\n" + "=" * 76)
    print("Mean total expected reward loss per block (lower = closer to oracle)")
    print("=" * 76)
    print(block.groupby(cells)["expected_reward_loss"].mean().unstack().round(3))

    print("\n" + "=" * 76)
    print("Fraction of trials matching Bayes-optimal (under Beta(1,1) prior)")
    print("=" * 76)
    print(block.groupby(cells)["bayes_match"].mean().unstack().round(3))

    # Differences (other - self) for each cell — directly comparable to the paper's headline
    print("\n" + "=" * 76)
    print("Audience-effect-style index: (other - self) per outcome metric")
    print("Positive = better behavior on charity trials than self trials")
    print("=" * 76)

    for metric in ["reward", "expected_reward_loss", "bayes_match"]:
        pivot = block.groupby(cells)[metric].mean().unstack()
        diff = pivot["Other"] - pivot["Self"]
        print(f"\n  {metric} (Other - Self):")
        for (admin, vis), val in diff.items():
            print(f"    {admin:<13} {vis:<10}  {val:+.3f}")


if __name__ == "__main__":
    main()
