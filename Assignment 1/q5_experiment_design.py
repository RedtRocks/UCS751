"""
UCS751 Assignment 1 - Question 5
(a) number of runs for a given precision and the square-root law
(b) terminating vs steady-state, replication-deletion vs batch means
(c) PERT merge-event bias, Monte Carlo, common random numbers
"""

import math
import random

Z = 1.96
S = 620
E = 80
N_PILOT = 40


def merge_bias_demo(rng, reps=50000):
    """Two parallel paths, each ~ N(10, 2^2), merging at the end node."""
    total = 0.0
    for _ in range(reps):
        total += max(rng.gauss(10, 2), rng.gauss(10, 2))
    return total / reps


def main():
    print("(a) Required number of runs")
    n = (Z * S / E) ** 2
    print(f"  n = (z s / E)^2 = (1.96 x 620 / 80)^2 = ({Z * S / E:.4f})^2 = {n:.2f}")
    n_req = math.ceil(n)
    print(f"  -> {n_req} runs in total, i.e. {n_req - N_PILOT} more than the 40 pilot runs")
    print(f"  half-width with 40 runs  = 1.96 x 620 / sqrt(40)  = {Z * S / math.sqrt(N_PILOT):.2f}")
    print(f"  half-width with {n_req} runs = 1.96 x 620 / sqrt({n_req}) = {Z * S / math.sqrt(n_req):.2f}")
    print("  Square-root law: half-width = z s / sqrt(n), so the error falls as 1/sqrt(n).")
    print("  Halving the error needs 4x the runs, one more decimal place needs 100x.")
    print(f"  e.g. +/-40 would need {math.ceil((Z * S / 40) ** 2)} runs. This is why variance")
    print("  reduction is more useful than just adding runs.")

    print("""
(b) Terminating and steady-state simulations
A bank-day simulation ends at closing time. Run it several times with
independent random draws to see how the results vary from day to day.
For a factory that runs continuously, the goal is to estimate long-run
behavior. If the model starts empty, the first few observations can be
unusually low. Drop a warm-up period before taking averages.
Replication-deletion means running the model several times, dropping the
warm-up from each run, and using one mean per run for the t-interval. Batch
means uses one long run, drops the warm-up once, and splits the rest into
batches. Use batches long enough that their means are roughly independent.
Short batches can give a confidence interval that is too narrow.""")

    print("(c) Merge-event bias in PERT")
    print("""A merge node has to wait for every incoming path. If two paths take X and Y
days, the wait is max(X, Y). Using only the path averages gives
max(E[X], E[Y]), which can be smaller than E[max(X, Y)]. Either path can take
longer on a particular run.
To estimate the project duration, sample the activity times, find the latest
arrival at each merge, and record the finishing time. The mean of those
finishing times estimates the expected duration.""")
    est = merge_bias_demo(random.Random(751))
    print(f"  Demo: two parallel paths ~ N(10, 2^2). PERT says 10.00, "
          f"simulation gives E[max] = {est:.2f}")

    print("""
Common random numbers for two (s, S) policies
Var(C1 - C2) = Var(C1) + Var(C2) - 2 Cov(C1, C2)
Give both policies the same demand on each day and match lead-time draws
where the models allow it. If costs tend to rise and fall together, the
positive covariance makes their difference less noisy.
Use separate random streams for demand and lead time. With a shared stream,
an extra order under one policy could use the draw that the other policy
would use for the next day's demand.""")


if __name__ == "__main__":
    main()
