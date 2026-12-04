"""
UCS751 Assignment 1 - Question 2
Mixed LCG  X(n+1) = (9 X(n) + 5) mod 16,  X(0) = 3

(a) Hull-Dobell full period check
(b) first 8 random numbers
(c) KS uniformity test on R(1)..R(5)
(d) why 1-D tests are not enough (RANDU)
"""

import math

A, C, M, SEED = 9, 5, 16, 3
D_CRIT = 0.565


def prime_factors(n):
    out, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            out.add(d)
            n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out


def lcg(a, c, m, x0, count):
    xs, x = [], x0
    for _ in range(count):
        x = (a * x + c) % m
        xs.append(x)
    return xs


def ks_statistic(sample):
    r = sorted(sample)
    n = len(r)
    rows = []
    for i, ri in enumerate(r, 1):
        rows.append((i, ri, i / n, i / n - ri, ri - (i - 1) / n))
    d_plus = max(x[3] for x in rows)
    d_minus = max(x[4] for x in rows)
    return rows, d_plus, d_minus


def main():
    print("(a) Hull-Dobell theorem, a = 9, c = 5, m = 16")
    g = math.gcd(C, M)
    print(f"  1. gcd(c, m) = gcd({C}, {M}) = {g}  -> {'OK' if g == 1 else 'fails'}")
    pf = sorted(prime_factors(M))
    ok2 = all((A - 1) % p == 0 for p in pf)
    print(f"  2. prime factors of m = {pf}, each divides a-1 = {A - 1}  -> {'OK' if ok2 else 'fails'}")
    ok3 = M % 4 != 0 or (A - 1) % 4 == 0
    print(f"  3. 4 | m and 4 | (a-1) = {A - 1}  -> {'OK' if ok3 else 'fails'}")
    full = lcg(A, C, M, SEED, M)
    print(f"  All three hold, so the period is m = 16. Check: one full cycle = {full}")
    print(f"  distinct values = {len(set(full))}, returns to seed {SEED} after {full.index(SEED) + 1} steps")

    print("\n(b) First 8 numbers, R(n) = X(n)/16")
    xs = lcg(A, C, M, SEED, 8)
    prev = SEED
    R = []
    for i, x in enumerate(xs, 1):
        r = x / M
        R.append(r)
        print(f"  n={i}: 9*{prev}+5 = {A * prev + C:>3} mod 16 = {x:>2}   R = {r:.4f}")
        prev = x

    print("\n(c) KS test on R(1)..R(5)")
    print("  H0: numbers are U(0,1)    H1: numbers are not U(0,1)")
    rows, dp, dm = ks_statistic(R[:5])
    print("   i   R(i)   i/N   i/N-R(i)   R(i)-(i-1)/N")
    for i, ri, f, a, b in rows:
        print(f"   {i}  {ri:.4f}  {f:.1f}   {a:+.4f}     {b:+.4f}")
    D = max(dp, dm)
    print(f"  D+ = {dp:.4f}, D- = {dm:.4f}, D = {D:.4f}, D(0.05,5) = {D_CRIT}")
    if D < D_CRIT:
        print("  D < critical value -> fail to reject H0 (no evidence of non-uniformity).")
    else:
        print("  D >= critical value -> reject H0.")
    print("  Note: D is only just below 0.565 (p-value about 0.05). All five numbers")
    print("  are below 0.44, and with N = 5 the KS test has very little power.")

    print("""
(d) Why passing a 1-D test is not enough
Chi-square and KS only check that single numbers are spread evenly on [0,1].
They say nothing about how consecutive numbers relate. Simulations use numbers
together (e.g. (R1, R2, R3) as a point in a cube, or arrival and service times
from consecutive numbers). If consecutive values are dependent, these points
fall on a few planes and large regions of the space are never sampled.

IBM's RANDU, X(n+1) = 65539 X(n) mod 2^31, looks uniform in 1-D. But since
65539 = 2^16 + 3, X(n+2) = 6 X(n+1) - 9 X(n) (mod 2^31), so every consecutive
triple lies on one of only 15 parallel planes in the unit cube. 3-D Monte Carlo
results using RANDU were biased, and many published results had to be checked
again. So generators must also pass multi-dimensional tests (spectral test,
serial test, runs tests), not only uniformity tests.""")

    # verify the RANDU claim above
    m = 2 ** 31
    x, seq = 1, []
    for _ in range(100000):
        x = (65539 * x) % m
        seq.append(x)
    rec = all((seq[i + 2] - 6 * seq[i + 1] + 9 * seq[i]) % m == 0 for i in range(len(seq) - 2))
    planes = {round((9 * seq[i] - 6 * seq[i + 1] + seq[i + 2]) / m) for i in range(len(seq) - 2)}
    print(f"\n  RANDU check: recurrence holds = {rec}, number of planes = {len(planes)}")


if __name__ == "__main__":
    main()
