"""
UCS751 Assignment 2 - Question 2
Statistical tests on N = 20 pseudo-random numbers.

(a) chi-square uniformity test with 4 classes
(b) runs up and down test for independence
(c) why passing does not prove randomness, Mersenne Twister vs LCG
"""

import math

NUMS = [0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
        0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28]
CHI_CRIT = 7.815
Z_CRIT = 1.96


def chi_square(nums, classes):
    n = len(nums)
    expected = n / classes
    groups = [[] for _ in range(classes)]
    for r in nums:
        k = min(int(r * classes), classes - 1)   # 1.0 goes in the last class
        groups[k].append(r)
    terms = [(len(g) - expected) ** 2 / expected for g in groups]
    return groups, expected, terms, sum(terms)


def runs_up_down(nums):
    signs = ["+" if b > a else "-" for a, b in zip(nums, nums[1:])]
    runs = []
    for s in signs:
        if runs and runs[-1][0] == s:
            runs[-1] += s
        else:
            runs.append(s)
    return signs, runs


def main():
    print("(a) Chi-square test")
    print("  H0: numbers are U(0,1)    H1: numbers are not U(0,1)")
    groups, E, terms, chi = chi_square(NUMS, 4)
    labels = ["[0.00, 0.25)", "[0.25, 0.50)", "[0.50, 0.75)", "[0.75, 1.00]"]
    print(f"  {'Interval':<14}{'O':>3}{'E':>4}{'(O-E)^2/E':>11}   numbers")
    for lab, g, t in zip(labels, groups, terms):
        print(f"  {lab:<14}{len(g):>3}{E:>4.0f}{t:>11.2f}   {g}")
    print(f"  chi0^2 = {chi:.2f}, critical value = {CHI_CRIT}")
    print("  chi0^2 < 7.815 -> fail to reject H0, the numbers are consistent with uniform."
          if chi < CHI_CRIT else "  reject H0")

    print("\n(b) Runs up and down")
    print("  H0: numbers are independent")
    signs, runs = runs_up_down(NUMS)
    print("  signs:", " ".join(signs))
    print("  runs :", " ".join(f"({r})" for r in runs))
    N = len(NUMS)
    a = len(runs)
    mu = (2 * N - 1) / 3
    var = (16 * N - 29) / 90
    z = (a - mu) / math.sqrt(var)
    print(f"  a = {a}")
    print(f"  mu_a = (2N-1)/3 = {2 * N - 1}/3 = {mu:.4f}")
    print(f"  var_a = (16N-29)/90 = {16 * N - 29}/90 = {var:.4f}, sigma_a = {math.sqrt(var):.4f}")
    print(f"  Z0 = (a - mu_a)/sigma_a = ({a} - {mu:.0f})/{math.sqrt(var):.4f} = {z:.4f}")
    if abs(z) < Z_CRIT:
        print(f"  |Z0| = {abs(z):.3f} < 1.96 -> fail to reject H0 (independence not rejected).")
        print("  There are slightly fewer runs than expected, but it is not significant.")
    else:
        print("  |Z0| >= 1.96 -> reject H0")

    print("""
(c) What the tests tell us
The chi-square test checks how evenly the values fill the four intervals. The
runs test checks how often the direction changes. With only 20 values, both
tests can miss problems such as dependence between values several steps
apart.
An LCG with modulus m can repeat after at most m steps. MT19937 has a period
of 2^19937 - 1 and is equidistributed in up to 623 dimensions at 32-bit
precision. Both are deterministic, so the seed fixes the sequence.""")


if __name__ == "__main__":
    main()
