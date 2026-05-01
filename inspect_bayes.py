"""Find states where Bayes-optimal and greedy disagree, to show the difference."""
from simulator import bayes_optimal_action, State

cases = [
    # (n_A, r_A, n_B, r_B, trials_remaining, label)
    (1, 1, 0, 0, 15, "After 1 win on A, B untouched, 15 trials left"),
    (3, 3, 0, 0, 13, "After 3 wins on A, B untouched, 13 trials left"),
    (5, 5, 0, 0, 11, "After 5 wins on A, B untouched, 11 trials left"),
    (3, 3, 0, 0, 1,  "Same but ONLY 1 trial left"),
    (2, 0, 0, 0, 14, "After 2 losses on A, B untouched, 14 trials left"),
    (5, 4, 1, 0, 10, "A: 4/5, B: 0/1, 10 trials left"),
    (5, 4, 1, 0, 1,  "A: 4/5, B: 0/1, only 1 trial left"),
    (8, 6, 0, 0, 8,  "A: 6/8 (very confident), B untouched, 8 trials left"),
    (8, 8, 0, 0, 8,  "A: 8/8 (perfect), B untouched, 8 trials left"),
]

print(f"{'state':<48} {'mu_A':>6} {'mu_B':>6} {'greedy':>8} {'bayes':>8}")
print("-" * 80)
for n_A, r_A, n_B, r_B, t_rem, label in cases:
    s = State(n_A=n_A, n_B=n_B, r_A=r_A, r_B=r_B)
    greedy = s.apparent_best
    bayes = bayes_optimal_action(n_A, r_A, n_B, r_B, t_rem)
    flag = "  <- DISAGREE" if (greedy != bayes and greedy != "tie") else ""
    print(f"{label:<48} {s.mu_A:>6.3f} {s.mu_B:>6.3f} {greedy:>8} {bayes:>8}{flag}")
