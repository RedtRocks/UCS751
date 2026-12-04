"""
UCS751 Assignment 2 - Question 4
(a) Moore machine for a Rs 20 parking ticket machine (Rs 5 and Rs 10 coins)
(b) Petri net behavioural properties
(c) one Nagel-Schreckenberg update step
"""

# ---------------------------------------------------------------- (a)
STATES = [0, 5, 10, 15, 20, 25]       # state q_k = Rs k inserted so far
COINS = [5, 10]
OUTPUT = {0: "none", 5: "none", 10: "none", 15: "none",
          20: "dispense pass", 25: "dispense pass + return Rs 5"}
ACCEPT = {20, 25}


def delta(q, coin):
    # after dispensing, the machine starts a new sale
    return (0 if q in ACCEPT else q) + coin


def run_machine(coins):
    q = 0
    trace = [q]
    for c in coins:
        q = delta(q, c)
        trace.append(q)
    return trace


# ---------------------------------------------------------------- (c)
L, VMAX = 12, 4


def nasch_step(pos, vel, dawdle):
    k = len(pos)
    gaps = [(pos[(i + 1) % k] - pos[i] - 1) % L for i in range(k)]
    v1 = [min(v + 1, VMAX) for v in vel]                       # acceleration
    v2 = [min(v, g) for v, g in zip(v1, gaps)]                 # braking
    v3 = [max(v - 1, 0) if d else v for v, d in zip(v2, dawdle)]  # randomisation
    new = [(x + v) % L for x, v in zip(pos, v3)]               # motion
    return gaps, v1, v2, v3, new


def road(pos, vel):
    cells = ["."] * L
    for x, v in zip(pos, vel):
        cells[x] = str(v)
    return "  ".join(cells)


def main():
    print("(a) Moore machine M = (Q, Sigma, delta, q0, F) with output (Gamma, lambda)")
    print("  Q = {q0, q5, q10, q15, q20, q25}   (q_k = Rs k inserted)")
    print("  Sigma = {5, 10}, q0 = start, F = {q20, q25}")
    print("  Gamma = {none, pass, pass + Rs 5 change}")
    print()
    print(f"  {'State':<8}{'on Rs5':<9}{'on Rs10':<10}output")
    for q in STATES:
        mark = ("->" if q == 0 else "") + ("*" if q in ACCEPT else "")
        print(f"  {mark + 'q' + str(q):<8}{'q' + str(delta(q, 5)):<9}"
              f"{'q' + str(delta(q, 10)):<10}{OUTPUT[q]}")
    print("  (-> start, * accepting.) Overpaying is only possible by inserting Rs 10")
    print("  at q15, which gives q25: pass plus Rs 5 change.")
    for coins in ([10, 10], [5, 5, 10], [5, 10, 10], [10, 5, 10, 5]):
        tr = run_machine(coins)
        print(f"  coins {coins}: " + " -> ".join(f"q{s}" for s in tr) + f"  => {OUTPUT[tr[-1]]}")

    print("""
(b) Behavioural properties
 (i) k-bounded: place p is k-bounded if M(p) <= k in every marking reachable
     from M0; the net is k-bounded if all places are. Safe = 1-bounded (no
     place ever holds more than one token).
 (ii) Liveness: transition t is live if from every reachable marking some
     firing sequence enables t again; the net is live if all transitions are
     live (no part of the system can become permanently dead).
 (iii) Deadlock: a marking in which no transition is enabled. A net is
     deadlock-free if no reachable marking is dead. A live net is always
     deadlock-free, but not the other way round.
 Concurrency: two enabled transitions do not share input tokens, so firing
     one does not disable the other; both can fire in any order.
 Conflict: two enabled transitions share an input place without enough
     tokens for both, so firing one disables the other (a choice, e.g. two
     processes competing for one mutex token).""")

    print("(c) Nagel-Schreckenberg, 12 cells, vmax = 4, p = 0.25")
    pos, vel = [1, 5, 9], [3, 2, 4]
    dawdle = [False, True, False]        # only the second vehicle dawdles
    gaps, v1, v2, v3, new = nasch_step(pos, vel, dawdle)
    print("  Car  x  v  gap  1.accel  2.brake  3.random  4.new x")
    for i in range(3):
        print(f"   {i + 1}   {pos[i]:>2} {vel[i]:>2}  {gaps[i]:>3}  {v1[i]:>7}  {v2[i]:>7}"
              f"  {v3[i]:>8}  {new[i]:>7}")
    print("  cell:     " + "  ".join(f"{i % 10}" for i in range(L)) + "   (cells 10, 11 shown as 0, 1)")
    print("  time t:   " + road(pos, vel))
    print("  time t+1: " + road(new, v3))
    print("""
Why randomisation is essential: without it the model is deterministic, cars
settle into a regular pattern and uniform flow never breaks down on its own.
Real drivers sometimes slow down for no reason (overreacting, distraction,
slow acceleration). The random dawdle with probability p models this. In
dense traffic, one car slowing forces the car behind to brake more, which
forces the next one to brake, and the slowdown grows as it travels backwards.
A jam forms without any accident or bottleneck - a phantom jam - and moves
backwards against the traffic, as seen on real highways. It also gives the
realistic flow-density (fundamental) diagram and stop-and-go waves.""")


if __name__ == "__main__":
    main()
