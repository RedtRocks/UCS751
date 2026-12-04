"""
UCS751 Assignment 2 - Question 3
Special and transformation methods with U = {0.25, 0.60, 0.45, 0.72, 0.90, 0.55}

(a) Box-Muller normal variates scaled to N(50, 64)
(b) Poisson variate with alpha = 1.5
(c) Weibull inverse transform and Erlang-k by convolution
"""

import math
import random

U = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]


def box_muller(u1, u2):
    r = math.sqrt(-2 * math.log(u1))
    theta = 2 * math.pi * u2
    return r * math.cos(theta), r * math.sin(theta)


def poisson(alpha, uniforms):
    """Accept N = n when U1*U2*...*U(n+1) < e^-alpha."""
    thr = math.exp(-alpha)
    p, steps = 1.0, []
    for n, u in enumerate(uniforms):
        p *= u
        steps.append((n, u, p, p < thr))
        if p < thr:
            return n, steps
    raise ValueError("ran out of uniform numbers")


def weibull(u, alpha, beta):
    return alpha * (-math.log(1 - u)) ** (1 / beta)


def erlang(lam, uniforms):
    prod = 1.0
    for u in uniforms:
        prod *= u
    return -math.log(prod) / lam


def main():
    print("(a) Box-Muller")
    print("  Z1 = sqrt(-2 ln U1) cos(2 pi U2),  Z2 = sqrt(-2 ln U1) sin(2 pi U2)")
    u1, u2 = U[0], U[1]
    print(f"  sqrt(-2 ln {u1}) = {math.sqrt(-2 * math.log(u1)):.4f}")
    print(f"  2 pi x {u2} = {2 * math.pi * u2:.4f} rad (216 deg), "
          f"cos = {math.cos(2 * math.pi * u2):.4f}, sin = {math.sin(2 * math.pi * u2):.4f}")
    z1, z2 = box_muller(u1, u2)
    print(f"  Z1 = {z1:.4f},  Z2 = {z2:.4f}")
    mu, sigma = 50, math.sqrt(64)
    print(f"  N(50, 64): sigma = {sigma:.0f}, X = 50 + 8 Z")
    print(f"  X1 = 50 + 8({z1:.4f}) = {mu + sigma * z1:.2f}")
    print(f"  X2 = 50 + 8({z2:.4f}) = {mu + sigma * z2:.2f}")

    print("\n(b) Poisson, alpha = 1.5, e^-1.5 = %.4f" % math.exp(-1.5))
    n, steps = poisson(1.5, U[2:])
    for k, u, p, acc in steps:
        print(f"  n = {k}: U({k + 3}) = {u:.2f}, P = {p:.4f} -> "
              f"{'P < 0.2231, accept' if acc else 'P >= 0.2231, reject'}")
    print(f"  N = {n} arrivals in the hour")

    print("\n(c) Weibull inverse transform")
    print("  F(x) = 1 - exp[-(x/alpha)^beta]. Set F(X) = U:")
    print("    exp[-(X/alpha)^beta] = 1 - U")
    print("    (X/alpha)^beta = -ln(1 - U)")
    print("    X = alpha [-ln(1 - U)]^(1/beta)   (or alpha (-ln U)^(1/beta))")
    print("  With beta = 1 this is the exponential with mean alpha.")
    for u in (0.1, 0.5, 0.9):
        x = weibull(u, 2.0, 1.5)
        print(f"  check alpha=2, beta=1.5: U={u} -> X={x:.4f} -> F(X)="
              f"{1 - math.exp(-(x / 2.0) ** 1.5):.4f}")

    print("""
  Erlang-k by convolution
  An Erlang-k variable is the sum of k independent Exp(lambda) variables.
  Each is X_i = -(1/lambda) ln U_i, so
    X = sum -(1/lambda) ln U_i = -(1/lambda) ln(U1 U2 ... Uk)
  since ln a + ln b = ln(ab). Multiply the k uniforms first and take only one
  logarithm instead of k (logs are expensive), with exactly the same result.
  (If the Erlang has overall mean 1/lambda, each phase has rate k*lambda.)""")

    rng = random.Random(751)
    k, lam, reps = 3, 2.0, 100000
    xs = [erlang(lam, [rng.random() for _ in range(k)]) for _ in range(reps)]
    m = sum(xs) / reps
    v = sum((x - m) ** 2 for x in xs) / (reps - 1)
    print(f"  check k=3, lambda=2: mean = {m:.4f} (theory {k / lam}), "
          f"variance = {v:.4f} (theory {k / lam ** 2})")


if __name__ == "__main__":
    main()
