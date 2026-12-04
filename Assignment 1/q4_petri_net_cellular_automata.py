"""
UCS751 Assignment 1 - Question 4
(a) Petri net for mutual exclusion: 5-tuple, incidence matrix, place invariant
(b) why Petri nets scale better than DFAs
(c) Rule 90 cellular automaton on 9 cells and double buffering
"""

PLACES = ["A_idle", "A_cs", "mutex", "B_idle", "B_cs"]
TRANS = ["A_enter", "A_exit", "B_enter", "B_exit"]

# input arcs (place -> transition) and output arcs (transition -> place), all weight 1
PRE = {
    "A_enter": ["A_idle", "mutex"],
    "A_exit": ["A_cs"],
    "B_enter": ["B_idle", "mutex"],
    "B_exit": ["B_cs"],
}
POST = {
    "A_enter": ["A_cs"],
    "A_exit": ["A_idle", "mutex"],
    "B_enter": ["B_cs"],
    "B_exit": ["B_idle", "mutex"],
}
M0 = (1, 0, 1, 1, 0)


def incidence_matrix():
    A = []
    for t in TRANS:
        row = []
        for p in PLACES:
            row.append(POST[t].count(p) - PRE[t].count(p))
        A.append(row)
    return A


def reachable(A):
    pre = [[PRE[t].count(p) for p in PLACES] for t in TRANS]
    seen, stack = {M0}, [M0]
    while stack:
        M = stack.pop()
        for ti in range(len(TRANS)):
            if all(M[j] >= pre[ti][j] for j in range(len(PLACES))):
                M2 = tuple(M[j] + A[ti][j] for j in range(len(PLACES)))
                if M2 not in seen:
                    seen.add(M2)
                    stack.append(M2)
    return seen


def rule90(state, steps):
    n = len(state)
    history = [state[:]]
    cur = state[:]
    for _ in range(steps):
        nxt = [0] * n                     # second buffer
        for i in range(n):
            nxt[i] = cur[(i - 1) % n] ^ cur[(i + 1) % n]
        cur = nxt                         # swap buffers
        history.append(cur[:])
    return history


def main():
    print("(a) Petri net PN = (P, T, F, W, M0)")
    print("  P  =", PLACES)
    print("  T  =", TRANS)
    F = [(p, t) for t in TRANS for p in PRE[t]] + [(t, p) for t in TRANS for p in POST[t]]
    print("  F  =", F)
    print("  W(f) = 1 for every arc f in F")
    print("  M0 =", dict(zip(PLACES, M0)), " (both idle, mutex free)")

    A = incidence_matrix()
    print("\n  Incidence matrix A[t][p] = W(t,p) - W(p,t)")
    print("           " + "".join(f"{p:>8}" for p in PLACES))
    for t, row in zip(TRANS, A):
        print(f"  {t:>8} " + "".join(f"{v:>8d}" for v in row))

    y = [0, 1, 1, 0, 1]
    Ay = [sum(a * b for a, b in zip(row, y)) for row in A]
    print(f"\n  P-invariant y = {y} (A_cs + mutex + B_cs):  A.y = {Ay}")
    print("  Since A.y = 0, for any reachable M: y.M = y.M0, so")
    print("      M(A_cs) + M(mutex) + M(B_cs) = 0 + 1 + 0 = 1")
    print("  If both processes were in their critical sections, M(A_cs) >= 1 and")
    print("  M(B_cs) >= 1, so the sum would be >= 2 (tokens are never negative).")
    print("  This contradicts the invariant, so A and B can never be in their")
    print("  critical sections at the same time.")
    for extra in ([1, 1, 0, 0, 0], [0, 0, 0, 1, 1]):
        print(f"  Also invariant: y = {extra} -> A.y = "
              f"{[sum(a * b for a, b in zip(row, extra)) for row in A]}")

    R = reachable(A)
    print("\n  Reachability set (A_idle, A_cs, mutex, B_idle, B_cs):")
    for M in sorted(R):
        print("   ", M, " A_cs + mutex + B_cs =", M[1] + M[2] + M[4])
    print("  Marking with A_cs and B_cs both marked exists:", any(M[1] and M[4] for M in R))

    print("""
(b) State-space explosion
With n processes and k possible states per process, a DFA can need up to k^n
states to list all the combinations. A Petri net describes each process with
its own places and transitions. The tokens show the current combination. For
mutual exclusion, the single mutex token is enough to prove that only one
process can enter its critical section at a time.""")

    print("(c) Rule 90, s(i,t+1) = s(i-1,t) XOR s(i+1,t), 9 cells, periodic")
    for t, row in enumerate(rule90([0, 0, 0, 0, 1, 0, 0, 0, 0], 3)):
        print(f"  t={t}: {' '.join(map(str, row))}")

    wrong = [0, 0, 0, 0, 1, 0, 0, 0, 0]
    for i in range(len(wrong)):
        wrong[i] = wrong[(i - 1) % 9] ^ wrong[(i + 1) % 9]
    print(f"  in-place update of t=0 (wrong): {' '.join(map(str, wrong))}")
    print("""
Each cell in the next row uses its neighbors from the current row. An
in-place update from left to right can read a left neighbor that has already
changed. Writing to a second list lets every cell use the same old row.""")


if __name__ == "__main__":
    main()
