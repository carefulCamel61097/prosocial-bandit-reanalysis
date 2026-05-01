"""Exploration rate by phase: split the 16 trials of each block into
early / middle / late, then compute exploration rate per phase per
experimental cell.

Trial 1 is excluded (it's a forced random pick when both arms are tied).
Phases on remaining 15 trials: 2-6 (early), 7-11 (middle), 12-16 (late).

Hypothesis: a healthy strategy explores more early, less late. We compare
real cells against pure greedy and Bayes-optimal references run on the
same 75/25 environment.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from simulator import constant_epsilon, bayes_optimal, simulate_many


PHASE_BOUNDS = [(2, 6, "2-6 (early)"), (7, 11, "7-11 (mid)"), (12, 16, "12-16 (late)")]


def assign_phase_1based(t: int) -> str:
    for lo, hi, label in PHASE_BOUNDS:
        if lo <= t <= hi:
            return label
    return None


def assign_phase_0based(t: int) -> str:
    return assign_phase_1based(t + 1)


def real_data_phases() -> pd.DataFrame:
    scored = pd.read_csv("trials_scored.csv")
    clear = scored[scored["apparent_best"].isin(["A", "B"])].copy()
    clear["explored"] = (clear["chose_apparent_best"] == False)
    clear = clear[clear["trial_in_block"] >= 2]
    clear["phase"] = clear["trial_in_block"].apply(assign_phase_1based)
    return (
        clear.groupby(["admin", "visibility", "self_other", "phase"])["explored"]
        .mean()
        .reset_index()
    )


def benchmark_phases(strategy, p_A=0.75, p_B=0.25, n_blocks=4000, rng=None) -> pd.DataFrame:
    if rng is None:
        rng = np.random.default_rng(42)
    df = simulate_many(strategy, p_A, p_B, n_blocks=n_blocks, rng=rng)
    df = df[df["apparent_best"].isin(["A", "B"])].copy()
    df["explored"] = (df["chose_apparent_best"] == False)
    df = df[df["t"] >= 1]  # exclude trial 0 (1-indexed: trial 1)
    df["phase"] = df["t"].apply(assign_phase_0based)
    return df.groupby("phase")["explored"].mean().reset_index()


def main():
    real = real_data_phases()
    print("Real-data exploration rates by cell and phase:")
    print(
        real.pivot_table(
            values="explored",
            index=["admin", "visibility", "self_other"],
            columns="phase",
        ).round(3)
    )

    rng = np.random.default_rng(42)
    greedy_ph = benchmark_phases(constant_epsilon(0.0), rng=rng)
    bayes_ph = benchmark_phases(bayes_optimal(horizon=16), rng=rng)
    print("\nBenchmark exploration rates by phase (75/25 arms):")
    print("  Pure greedy:", dict(zip(greedy_ph["phase"], greedy_ph["explored"].round(3))))
    print("  Bayes-optimal:", dict(zip(bayes_ph["phase"], bayes_ph["explored"].round(3))))

    # Plot Other (charity) trials only — the cell where the audience effect lives
    plot_df = real[real["self_other"] == "Other"].copy()
    plot_df["cell"] = plot_df["admin"] + " " + plot_df["visibility"]

    phase_order = [p[2] for p in PHASE_BOUNDS]
    fig, ax = plt.subplots(figsize=(9, 5.5))

    cell_colors = {
        "Placebo Observed": "#1f77b4",
        "Placebo Private": "#aec7e8",
        "Testosterone Observed": "#d62728",
        "Testosterone Private": "#ff9896",
    }
    for cell in ["Placebo Observed", "Placebo Private", "Testosterone Observed", "Testosterone Private"]:
        sub = (
            plot_df[plot_df["cell"] == cell]
            .set_index("phase")
            .reindex(phase_order)
            .reset_index()
        )
        ax.plot(
            sub["phase"], sub["explored"] * 100,
            marker="o", linewidth=2, markersize=8,
            label=cell, color=cell_colors[cell],
        )

    # Reference lines
    ax.plot(
        phase_order,
        [greedy_ph.set_index("phase").loc[p, "explored"] * 100 for p in phase_order],
        linestyle="--", color="black", alpha=0.5, label="Pure greedy (benchmark)",
    )
    ax.plot(
        phase_order,
        [bayes_ph.set_index("phase").loc[p, "explored"] * 100 for p in phase_order],
        linestyle=":", color="black", alpha=0.7, label="Bayes-optimal (benchmark)",
    )

    ax.set_ylabel("Exploration rate (%)")
    ax.set_xlabel("Trial phase within block")
    ax.set_title("Exploration rate by phase — charity (Other) trials only")
    ax.legend(loc="upper right", fontsize=9)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("phase_exploration.png", dpi=120)
    print("\nSaved phase_exploration.png")


if __name__ == "__main__":
    main()
