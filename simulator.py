"""Two-armed bandit simulator.

Strategies are functions State -> P(choose arm A) in [0, 1].

Many strategies are most naturally expressed as "exploration fraction eps,
then exploit otherwise." For those, use the helper `_eps_to_p_A`. Other
strategies (Thompson sampling, Bayes-optimal) compute P(A) more directly.

The Bayes-optimal action for each (state, trials_remaining) is precomputed via
finite-horizon dynamic programming under a Beta(1,1) prior. Each simulated
trial is scored on whether the chosen arm matches the Bayes-optimal one
(treating ties — multiple equally-optimal actions — as matches for either).
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Callable

import numpy as np
import pandas as pd


# ---------- belief state ----------

@dataclass
class State:
    n_A: int = 0
    n_B: int = 0
    r_A: int = 0
    r_B: int = 0

    @property
    def mu_A(self) -> float:
        return (self.r_A + 1) / (self.n_A + 2)

    @property
    def mu_B(self) -> float:
        return (self.r_B + 1) / (self.n_B + 2)

    @property
    def t(self) -> int:
        return self.n_A + self.n_B

    @property
    def apparent_best(self) -> str:
        if self.mu_A > self.mu_B:
            return "A"
        if self.mu_B > self.mu_A:
            return "B"
        return "tie"

    def update(self, choice: str, reward: int) -> None:
        if choice == "A":
            self.n_A += 1
            self.r_A += reward
        else:
            self.n_B += 1
            self.r_B += reward


# ---------- strategy type ----------

# A strategy maps belief state -> P(choose A) in [0, 1].
Strategy = Callable[[State], float]


def _eps_to_p_A(state: State, eps: float) -> float:
    """Translate an exploration fraction into P(choose A): with prob eps choose
    uniformly at random between A and B; otherwise pick the apparent best
    (uniform if tied)."""
    ab = state.apparent_best
    if ab == "A":
        return (1 - eps) + eps * 0.5
    if ab == "B":
        return eps * 0.5
    return 0.5  # tie


# ---------- exploration-fraction strategies ----------

def constant_epsilon(eps: float) -> Strategy:
    return lambda state: _eps_to_p_A(state, eps)


def decaying_epsilon(c: float = 1.0) -> Strategy:
    """eps_t = c / (c + t)."""
    return lambda state: _eps_to_p_A(state, c / (c + state.t))


def confidence_epsilon(scale: float = 1.0) -> Strategy:
    """eps = scale / sqrt(min(n_A, n_B) + 1)."""
    def policy(state: State) -> float:
        eps = min(1.0, scale / np.sqrt(min(state.n_A, state.n_B) + 1))
        return _eps_to_p_A(state, eps)
    return policy


def gap_sensitive_epsilon(k: float = 5.0) -> Strategy:
    """eps = exp(-k * |mu_A - mu_B|). Explore more when arms look similar."""
    def policy(state: State) -> float:
        eps = float(np.exp(-k * abs(state.mu_A - state.mu_B)))
        return _eps_to_p_A(state, eps)
    return policy


# ---------- direct-probability strategies ----------

def thompson_sampling(rng: np.random.Generator | None = None, n_samples: int = 200) -> Strategy:
    """Thompson sampling: P(choose A) = P(Beta_A sample > Beta_B sample),
    estimated via Monte Carlo with `n_samples` draws."""
    if rng is None:
        rng = np.random.default_rng()

    def policy(state: State) -> float:
        a = rng.beta(state.r_A + 1, state.n_A - state.r_A + 1, n_samples)
        b = rng.beta(state.r_B + 1, state.n_B - state.r_B + 1, n_samples)
        return float(np.mean(a > b)) + 0.5 * float(np.mean(a == b))
    return policy


def bayes_optimal(horizon: int = 16) -> Strategy:
    """Finite-horizon Bayes-optimal action under Beta(1,1) prior. Returns
    P(A) ∈ {0, 0.5, 1} (0.5 only when both actions have exactly equal Q)."""
    def policy(state: State) -> float:
        t_rem = horizon - state.t
        if t_rem <= 0:
            return 0.5
        qa, qb = _bayes_qs(state.n_A, state.r_A, state.n_B, state.r_B, t_rem)
        if abs(qa - qb) < 1e-12:
            return 0.5
        return 1.0 if qa > qb else 0.0
    return policy


# ---------- Bayes-optimal benchmark (DP) ----------

@lru_cache(maxsize=None)
def _bayes_value(n_A: int, r_A: int, n_B: int, r_B: int, trials_remaining: int) -> float:
    """V(s, t): expected total reward of optimal play from s with t trials left."""
    if trials_remaining == 0:
        return 0.0
    qa, qb = _bayes_qs(n_A, r_A, n_B, r_B, trials_remaining)
    return max(qa, qb)


@lru_cache(maxsize=None)
def _bayes_qs(n_A: int, r_A: int, n_B: int, r_B: int, trials_remaining: int):
    """Q-values (Q_A, Q_B) at this state."""
    p_A = (r_A + 1) / (n_A + 2)
    p_B = (r_B + 1) / (n_B + 2)
    qa = (
        p_A * (1 + _bayes_value(n_A + 1, r_A + 1, n_B, r_B, trials_remaining - 1))
        + (1 - p_A) * _bayes_value(n_A + 1, r_A, n_B, r_B, trials_remaining - 1)
    )
    qb = (
        p_B * (1 + _bayes_value(n_A, r_A, n_B + 1, r_B + 1, trials_remaining - 1))
        + (1 - p_B) * _bayes_value(n_A, r_A, n_B + 1, r_B, trials_remaining - 1)
    )
    return qa, qb


def bayes_optimal_actions(n_A: int, r_A: int, n_B: int, r_B: int, trials_remaining: int) -> set:
    """Set of Bayes-optimal actions at this state. May contain both 'A' and 'B'
    if their Q-values are equal (e.g., the symmetric initial state)."""
    if trials_remaining <= 0:
        return {"A", "B"}
    qa, qb = _bayes_qs(n_A, r_A, n_B, r_B, trials_remaining)
    if abs(qa - qb) < 1e-12:
        return {"A", "B"}
    return {"A"} if qa > qb else {"B"}


def bayes_optimal_action(n_A: int, r_A: int, n_B: int, r_B: int, trials_remaining: int) -> str:
    """One Bayes-optimal action. Ties go to A."""
    return "A" if "A" in bayes_optimal_actions(n_A, r_A, n_B, r_B, trials_remaining) else "B"


# ---------- simulator ----------

def simulate_block(
    strategy: Strategy,
    p_A: float,
    p_B: float,
    n_trials: int = 16,
    rng: np.random.Generator | None = None,
) -> pd.DataFrame:
    if rng is None:
        rng = np.random.default_rng()

    state = State()
    truly_better = "A" if p_A > p_B else ("B" if p_B > p_A else "tie")
    rows = []

    for t in range(n_trials):
        n_A_b, r_A_b, n_B_b, r_B_b = state.n_A, state.r_A, state.n_B, state.r_B
        mu_A_b, mu_B_b = state.mu_A, state.mu_B
        ab = state.apparent_best

        p_choose_A = float(strategy(state))
        p_choose_A = max(0.0, min(1.0, p_choose_A))

        choice = "A" if rng.random() < p_choose_A else "B"
        reward = int(rng.random() < (p_A if choice == "A" else p_B))

        bayes_set = bayes_optimal_actions(n_A_b, r_A_b, n_B_b, r_B_b, n_trials - t)

        chosen_p = p_A if choice == "A" else p_B
        expected_reward_loss = max(p_A, p_B) - chosen_p

        rows.append({
            "t": t,
            "n_A_before": n_A_b, "r_A_before": r_A_b,
            "n_B_before": n_B_b, "r_B_before": r_B_b,
            "mu_A_before": mu_A_b, "mu_B_before": mu_B_b,
            "apparent_best": ab,
            "p_choose_A": p_choose_A,
            "choice": choice,
            "reward": reward,
            "truly_better": truly_better,
            "bayes_optimal": "|".join(sorted(bayes_set)),
            "chose_truly_better": choice == truly_better,
            "chose_apparent_best": (choice == ab) if ab != "tie" else None,
            "chose_bayes_optimal": choice in bayes_set,
            "expected_reward_loss": expected_reward_loss,
        })

        state.update(choice, reward)

    return pd.DataFrame(rows)


def simulate_many(strategy, p_A, p_B, n_blocks, n_trials=16, rng=None):
    if rng is None:
        rng = np.random.default_rng()
    out = []
    for b in range(n_blocks):
        df = simulate_block(strategy, p_A, p_B, n_trials, rng)
        df.insert(0, "block", b)
        out.append(df)
    return pd.concat(out, ignore_index=True)


def summarize(df: pd.DataFrame) -> dict:
    by_block = df.groupby("block") if "block" in df.columns else None
    if by_block is None:
        return {
            "total_reward": df["reward"].sum(),
            "total_expected_reward_loss": df["expected_reward_loss"].sum(),
            "frac_chose_bayes_optimal": df["chose_bayes_optimal"].mean(),
            "frac_chose_truly_better": df["chose_truly_better"].mean(),
            "frac_explored": (df["choice"] != df["apparent_best"]).mean(),
        }
    return {
        "n_blocks": by_block.ngroups,
        "mean_total_reward": by_block["reward"].sum().mean(),
        "mean_total_expected_reward_loss": by_block["expected_reward_loss"].sum().mean(),
        "frac_chose_bayes_optimal": df["chose_bayes_optimal"].mean(),
        "frac_chose_truly_better": df["chose_truly_better"].mean(),
        "frac_explored": (df["choice"] != df["apparent_best"]).mean(),
    }


# ---------- demo ----------

if __name__ == "__main__":
    rng = np.random.default_rng(seed=42)

    strategies = {
        "epsilon=0.0 (pure greedy)": constant_epsilon(0.0),
        "epsilon=0.1": constant_epsilon(0.1),
        "epsilon=0.3": constant_epsilon(0.3),
        "decaying (c=1)": decaying_epsilon(1.0),
        "decaying (c=4)": decaying_epsilon(4.0),
        "confidence (scale=1)": confidence_epsilon(1.0),
        "gap-sensitive (k=5)": gap_sensitive_epsilon(5.0),
        "Thompson sampling": thompson_sampling(rng),
        "Bayes-optimal": bayes_optimal(horizon=16),
    }

    print(f"{'strategy':<28} {'reward':>8} {'reg_loss':>9} {'%bayes':>8} {'%true':>7} {'%expl':>7}")
    print("-" * 72)
    for name, strat in strategies.items():
        df = simulate_many(strat, p_A=0.75, p_B=0.25, n_blocks=2000, rng=rng)
        s = summarize(df)
        print(
            f"{name:<28} "
            f"{s['mean_total_reward']:>8.2f} "
            f"{s['mean_total_expected_reward_loss']:>9.2f} "
            f"{s['frac_chose_bayes_optimal']*100:>7.1f}% "
            f"{s['frac_chose_truly_better']*100:>6.1f}% "
            f"{s['frac_explored']*100:>6.1f}%"
        )
