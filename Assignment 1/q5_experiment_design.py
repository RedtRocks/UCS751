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
(b) Terminating vs steady-state simulation
Terminating: a natural event ends each run and the starting conditions are
part of the system (a bank open 9 am to 4 pm, a project that ends when the
last activity finishes). Analysed with independent replications.
Steady-state: we want long-run behaviour of a system that runs continuously
(24x7 call centre, factory line). The initial state (e.g. empty and idle) is
not typical, so early output is biased (initialisation bias).

Replication-Deletion: make R independent replications of length m, delete the
first d observations (warm-up, e.g. by Welch's method) in each, average the
rest to get one mean per replication, and build a t-interval from the R
i.i.d. means.
Batch Means: one long run, delete the warm-up once, split the rest into k
contiguous batches, treat the batch averages as roughly independent and build
a t-interval from them.
Trade-off: replication-deletion gives truly independent observations but pays
the warm-up cost R times. Batch means wastes the warm-up only once, but batch
means are autocorrelated; if batches are too small the variance is
underestimated and the confidence interval is too narrow.""")

    print("(c) Merge-event bias in PERT")
    print("""At a merge node the event time is the MAX of the incoming path times. PERT
uses only the critical path computed from expected times, i.e. it uses
max(E[X], E[Y]). Since max is convex, E[max(X, Y)] >= max(E[X], E[Y]), so PERT
underestimates the expected completion time (and overestimates the chance of
meeting a deadline). The more parallel paths of similar length, the worse it is.
Monte Carlo samples every activity time, does a full forward pass taking the
actual max at each merge node, and records the completion time. Averaging over
many runs gives an unbiased estimate of E[T], the distribution of T, and a
criticality index for each activity.""")
    est = merge_bias_demo(random.Random(751))
    print(f"  Demo: two parallel paths ~ N(10, 2^2). PERT says 10.00, "
          f"simulation gives E[max] = {est:.2f}")

    print("""
Common Random Numbers for two (s, S) policies
Var(C1 - C2) = Var(C1) + Var(C2) - 2 Cov(C1, C2)
If both policies face the same demands and lead times, C1 and C2 are
positively correlated, so the covariance term reduces the variance of the
difference and a real difference is found with fewer runs.
This only works if the random numbers are synchronised. With one shared
stream, the two policies order at different times and use different amounts
of random numbers for lead times, so the demand on day 10 comes from a
different random number in each model, the runs drift apart and the
correlation is lost (it can even become negative). Giving each source of
randomness its own dedicated stream (one for demand, one for lead time) keeps
the demand on day t identical in both systems whatever the policies do.""")


if __name__ == "__main__":
    main()
