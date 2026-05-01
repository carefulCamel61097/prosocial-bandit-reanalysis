"""Sanity check: when arm probabilities are drawn from a uniform [0, 1]
distribution (i.e., Beta(1, 1)) — matching the prior our Bayes-optimal
agent assumes — does Bayes-optimal actually win?

We expect: yes. Pure greedy should drop to the bottom because its
"lock in fast" strategy fails when the arms are nearly tied (which
happens often under a uniform prior).
"""

import numpy as np
import pandas as pd

from simulator import (
    State, simulate_block, summarize,
    constant_epsilon, decaying_epsilon, confidence_epsilon, gap_sensitive_epsilon,
    thompson_sampling, bayes_optimal,
)


def evaluate(strategy, n_blocks, rng):
    """Each block draws fresh p_A, p_B ~ Uniform(0,1) independently."""
    rows = []
    for b in range(n_blocks):
        p_A = float(rng.random())
        p_B = float(rng.random())
        df = simulate_block(strategy, p_A, p_B, n_trials=16, rng=rng)
        oracle_reward = 16 * max(p_A, p_B)
        rows.append({
            "block": b,
            "p_A": p_A,
            "p_B": p_B,
            "reward": df["reward"].sum(),
            "expected_reward_loss": df["expected_reward_loss"].sum(),
            "oracle_expected": oracle_reward,
            "frac_explored": (df["choice"] != df["apparent_best"]).mean(),
        })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    rng = np.random.default_rng(seed=42)
    N_BLOCKS = 5000

    strategies = {
        "epsilon=0.0 (pure greedy)": constant_epsilon(0.0),
        "epsilon=0.1": constant_epsilon(0.1),
        "epsilon=0.3": constant_epsilon(0.3),
        "decaying (c=4)": decaying_epsilon(4.0),
        "confidence (scale=1)": confidence_epsilon(1.0),
        "gap-sensitive (k=5)": gap_sensitive_epsilon(5.0),
        "Thompson sampling": thompson_sampling(rng),
        "Bayes-optimal": bayes_optimal(horizon=16),
    }

    print(f"Each block: p_A, p_B ~ Uniform(0,1) independently. {N_BLOCKS} blocks per strategy.\n")
    print(f"{'strategy':<28} {'reward':>8} {'reg_loss':>9} {'%expl':>7}")
    print("-" * 56)
    rows = []
    for name, strat in strategies.items():
        df = evaluate(strat, N_BLOCKS, rng)
        rows.append({
            "strategy": name,
            "mean_reward": df["reward"].mean(),
            "mean_loss": df["expected_reward_loss"].mean(),
            "mean_explored": df["frac_explored"].mean(),
        })
        print(
            f"{name:<28} "
            f"{df['reward'].mean():>8.3f} "
            f"{df['expected_reward_loss'].mean():>9.3f} "
            f"{df['frac_explored'].mean()*100:>6.1f}%"
        )

    summary = pd.DataFrame(rows).sort_values("mean_loss")
    print()
    print("Strategies sorted by mean expected reward loss (lower = better):")
    print(summary.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
