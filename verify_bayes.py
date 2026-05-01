"""Sanity-check the Bayes-optimal implementation.

If the implementation is correct and the simulator matches the prior, then:
  V(initial, 16) computed by the DP
should equal
  empirical mean reward of Bayes-optimal under random arms.
And that value should be at least as large as any other strategy's mean.
"""

import numpy as np

from simulator import (
    State, _bayes_value, _bayes_qs, bayes_optimal_actions,
    simulate_block, bayes_optimal, constant_epsilon,
)


def main():
    v_init = _bayes_value(0, 0, 0, 0, 16)
    print(f"DP value V(initial, 16) = {v_init:.4f}")
    print("This is the expected total reward of optimal play under Beta(1,1) prior over 16 trials.")
    print()

    # Verify simulation gives the same thing
    rng = np.random.default_rng(0)
    bayes_strat = bayes_optimal(horizon=16)
    greedy_strat = constant_epsilon(0.0)

    n = 30000
    bayes_rewards = []
    greedy_rewards = []
    for _ in range(n):
        p_A = rng.random()
        p_B = rng.random()
        df_b = simulate_block(bayes_strat, p_A, p_B, 16, rng)
        df_g = simulate_block(greedy_strat, p_A, p_B, 16, rng)
        bayes_rewards.append(df_b["reward"].sum())
        greedy_rewards.append(df_g["reward"].sum())

    bm = np.mean(bayes_rewards)
    bse = np.std(bayes_rewards) / np.sqrt(n)
    gm = np.mean(greedy_rewards)
    gse = np.std(greedy_rewards) / np.sqrt(n)
    print(f"Empirical Bayes-optimal: {bm:.4f} +/- {bse:.4f} (over {n} blocks)")
    print(f"Empirical greedy:        {gm:.4f} +/- {gse:.4f}")
    print(f"DP - empirical Bayes diff: {v_init - bm:+.4f}")
    print(f"Bayes - greedy diff:       {bm - gm:+.4f}")
    print()
    if abs(v_init - bm) > 0.05:
        print("MISMATCH: DP value disagrees with empirical Bayes-optimal.")
        print("This points to a bug in either the DP or the simulator.")
    else:
        print("DP value matches empirical Bayes-optimal (good).")
    if bm < gm:
        print("PROBLEM: greedy beats Bayes-optimal in expectation.")
        print("  Either the implementation is wrong, or my reasoning is.")
    else:
        print("Bayes-optimal beats greedy as expected.")


if __name__ == "__main__":
    main()
