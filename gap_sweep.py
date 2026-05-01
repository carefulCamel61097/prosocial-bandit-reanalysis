"""How does the greedy-vs-Bayes-optimal gap depend on |p_A - p_B|?

Sweep the arm-probability gap from 0 (arms identical) to 0.9 (very different).
At each gap, simulate strategies for many blocks and plot mean expected
reward loss. Hypothesis: at small gap, exploration matters and Bayes wins
clearly; at large gap, both strategies converge to near-perfect play.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from simulator import (
    constant_epsilon, bayes_optimal, thompson_sampling, simulate_many,
)


def main():
    rng = np.random.default_rng(42)
    gaps = np.arange(0.0, 0.91, 0.05)  # 0.00, 0.05, ..., 0.90

    strategies = {
        "pure greedy": constant_epsilon(0.0),
        "Bayes-optimal": bayes_optimal(horizon=16),
        "Thompson": thompson_sampling(rng),
        "eps=0.1": constant_epsilon(0.1),
    }

    n_blocks = 1500
    results = {name: {"loss": [], "expl": []} for name in strategies}

    for g in gaps:
        p_A = 0.5 + g / 2
        p_B = 0.5 - g / 2
        for name, strat in strategies.items():
            df = simulate_many(strat, p_A=p_A, p_B=p_B, n_blocks=n_blocks, rng=rng)
            results[name]["loss"].append(df.groupby("block")["expected_reward_loss"].sum().mean())
            clear = df[df["apparent_best"].isin(["A", "B"])]
            results[name]["expl"].append((clear["chose_apparent_best"] == False).mean())

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    for name, data in results.items():
        axes[0].plot(gaps, data["loss"], label=name, marker="o", markersize=4)
        axes[1].plot(gaps, np.array(data["expl"]) * 100, label=name, marker="o", markersize=4)

    axes[0].set_xlabel("Gap |p_A - p_B|")
    axes[0].set_ylabel("Mean expected reward loss per block (lower = better)")
    axes[0].set_title("Performance vs arm-probability gap")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].set_xlabel("Gap |p_A - p_B|")
    axes[1].set_ylabel("Exploration rate on clear-state trials (%)")
    axes[1].set_title("Exploration rate vs gap")
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("gap_sweep.png", dpi=120)
    print("Saved gap_sweep.png")

    # Also a small table
    summary = pd.DataFrame({
        "gap": gaps,
        **{f"{name}_loss": np.round(d["loss"], 3) for name, d in results.items()},
    })
    print()
    print("Mean expected reward loss per block, by gap:")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
