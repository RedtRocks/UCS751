"""
UCS751 Assignment 2 - Question 5
(a) batch means 95% confidence interval
(b) antithetic variates variance formula
(c) verification vs validation
"""

import math
import random

BATCHES = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
T_CRIT = 2.365


def batch_ci(b, t):
    k = len(b)
    mean = sum(b) / k
    ss = sum((x - mean) ** 2 for x in b)
    s = math.sqrt(ss / (k - 1))
    hw = t * s / math.sqrt(k)
    return mean, ss, s, hw


def antithetic_demo(rng, pairs=50000):
    """Estimate E[e^U] (= e - 1) with independent pairs and with antithetic pairs."""
    indep, anti = [], []
    for _ in range(pairs):
        u1, u2 = rng.random(), rng.random()
        indep.append((math.exp(u1) + math.exp(u2)) / 2)
        anti.append((math.exp(u1) + math.exp(1 - u1)) / 2)

    def var(xs):
        m = sum(xs) / len(xs)
        return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)

    return var(indep), var(anti)


def main():
    print("(a) Batch means CI, k = 8")
    mean, ss, s, hw = batch_ci(BATCHES, T_CRIT)
    print(f"  grand mean = {sum(BATCHES):.1f}/8 = {mean:.2f}")
    print("  deviations: " + ", ".join(f"{x - mean:+.1f}" for x in BATCHES))
    print(f"  sum of squares = {ss:.2f},  S^2 = {ss:.2f}/7 = {ss / 7:.5f},  S = {s:.4f}")
    print(f"  S/sqrt(8) = {s / math.sqrt(8):.4f}")
    print(f"  half-width = 2.365 x {s / math.sqrt(8):.4f} = {hw:.4f}")
    print(f"  95% CI = {mean:.2f} +/- {hw:.3f} = [{mean - hw:.3f}, {mean + hw:.3f}] minutes")

    print("""
(b) Antithetic variates
  Var(X1) = Var(X2) = sigma^2, Cov(X1, X2) = rho sigma^2
  Var[(X1 + X2)/2] = (1/4) Var(X1 + X2)
                   = (1/4) [Var(X1) + Var(X2) + 2 Cov(X1, X2)]
                   = (1/4) [sigma^2 + sigma^2 + 2 rho sigma^2]
                   = (1/4) 2 sigma^2 (1 + rho)
                   = (sigma^2 / 2)(1 + rho)
  Independent runs (rho = 0) give sigma^2/2, so AV helps exactly when rho < 0.
  The second run uses 1 - U_i wherever the first used U_i.
  Condition: AV is guaranteed to reduce variance when the response is a
  monotone function (all non-decreasing or all non-increasing) of each input
  random number, used in a synchronised way. Then U and 1 - U push the output
  in opposite directions, so Cov <= 0. If the response is not monotone, rho
  can be positive and AV can increase the variance.""")
    vi, va = antithetic_demo(random.Random(751))
    print(f"  check with X = e^U (monotone): Var of pair average, independent = {vi:.5f},"
          f" antithetic = {va:.5f}")

    print("""
(c) Verification vs Validation
Verification: "are we building the model right?" - checks that the program
correctly implements the conceptual model (no bugs, does what was intended).
Validation: "are we building the right model?" - checks that the model
represents the real system accurately enough for the study's purpose.

Verification techniques:
 1. code walkthroughs and trace runs: compare the event list, clock and
    state variables step by step with a hand simulation
 2. test against known analytical results and extreme conditions, e.g. set
    the model up as M/M/1 and compare with L = rho/(1 - rho), check Little's
    law L = lambda W, check utilisation -> 1 as arrival rate -> service rate
Validation techniques:
 1. compare model output with real system data using statistical tests
    (t-test / CI on the difference in average waiting time) with historical
    input data
 2. face validity / Turing test: experts compare model output reports with
    real reports, plus sensitivity analysis to check the model reacts to
    input changes the way experts expect""")


if __name__ == "__main__":
    main()
