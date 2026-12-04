"""
UCS751 Assignment 1 - Question 3
Non-uniform random variate generation with U = {0.20, 0.75, 0.40, 0.85, 0.15}

(a) inverse transform - exponential, mean 5
(b) composition - 65% U[2,6], 35% exponential mean 10
(c) acceptance-rejection for f(x) = 3x^2 on [0,1]
"""

import math
import random

U = [0.20, 0.75, 0.40, 0.85, 0.15]


def exponential(u, mean):
    # F(x) = 1 - exp(-x/mean)  ->  x = -mean * ln(1 - u)
    return -mean * math.log(1 - u)


def composition(u_pick, u_gen):
    # One draw picks the ticket type. The next draw gives its service time.
    if u_pick <= 0.65:
        return "standard", 2 + 4 * u_gen
    return "complex", exponential(u_gen, 10)


def accept_reject(rng):
    """Returns (x, uniforms used). Accept Y if U <= f(Y)/(c g(Y)) = Y^2."""
    used = 0
    while True:
        y, u = rng.random(), rng.random()
        used += 2
        if u <= y * y:
            return y, used


def main():
    print("(a) Inverse transform, exponential with lambda = 0.2 (mean 5)")
    print("  F(x) = 1 - e^(-0.2x). Set F(X) = U: e^(-0.2X) = 1 - U")
    print("  => X = -(1/0.2) ln(1 - U) = -5 ln(1 - U)")
    for i in range(3):
        print(f"  U({i + 1}) = {U[i]:.2f}: X = -5 ln({1 - U[i]:.2f}) = {exponential(U[i], 5):.4f} min")
    print("  (X = -5 ln U is also valid since 1 - U is also U(0,1).)")

    print("\n(b) Composition method")
    print("  f(x) = 0.65 f1(x) + 0.35 f2(x), f1 = U[2,6], f2 = Exp(mean 10)")
    print("  If U(4) <= 0.65 -> X = 2 + 4 U(5), else X = -10 ln(1 - U(5))")
    kind, x = composition(U[3], U[4])
    print(f"  U(4) = {U[3]} > 0.65 -> {kind} ticket")
    print(f"  X = -10 ln(1 - {U[4]}) = -10 ln(0.85) = {x:.4f} min")
    print(f"  (with the X = -10 ln U form: X = {-10 * math.log(U[4]):.2f} min)")

    print("\n(c) Acceptance-rejection, f(x) = 3x^2, g(x) = 1 on [0,1]")
    # The ratio f(x)/g(x) increases up to x = 1.
    c = 3.0
    print(f"  f(x)/g(x) = 3x^2 is increasing, max at x = 1 -> tightest c = {c:.0f}")
    print("  Algorithm:")
    print("   1. generate Y ~ U(0,1) and U ~ U(0,1)")
    print("   2. if U <= f(Y)/(c g(Y)) = Y^2, accept X = Y")
    print("   3. otherwise reject and go to step 1")
    print(f"  P(accept) = 1/c = {1 / c:.4f}")
    print(f"  Expected iterations per variate = c = {c:.0f}")
    print(f"  Each iteration uses 2 uniforms -> expected uniforms = 2c = {2 * c:.0f}")
    for k in (0, 2):
        y, u = U[k], U[k + 1]
        print(f"  Example (Y={y}, U={u}): Y^2 = {y * y:.2f} -> {'accept' if u <= y * y else 'reject'}")

    # check by simulation
    rng = random.Random(751)
    n = 100000
    xs, total = [], 0
    for _ in range(n):
        x, used = accept_reject(rng)
        xs.append(x)
        total += used
    print(f"  Simulation check ({n} variates): uniforms per variate = {total / n:.3f}, "
          f"mean = {sum(xs) / n:.4f} (theory 0.75)")


if __name__ == "__main__":
    main()
