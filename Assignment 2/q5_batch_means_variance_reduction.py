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
  For independent runs, rho = 0 and the variance is sigma^2/2. A negative rho
  lowers it. To get a negative correlation, try pairing U with 1 - U. For
  X = e^U, a large U raises the first output and lowers the second. This
  works when the response is monotone in the paired inputs and the draws
  line up between the two runs.""")
    vi, va = antithetic_demo(random.Random(751))
    print(f"  check with X = e^U (monotone): Var of pair average, independent = {vi:.5f},"
          f" antithetic = {va:.5f}")

    print("""
(c) Verification and validation
Verification checks that the code implements the model as intended. For a
queue, trace a few arrivals and departures and compare them with a hand
calculation. An M/M/1 test case can also be checked against its known mean
number in the system, L = rho/(1 - rho).
Validation checks whether the model is accurate enough for its intended use.
Compare simulated waiting times with real observations and ask someone
familiar with the system whether the model responds realistically when the
inputs change.""")


if __name__ == "__main__":
    main()
