"""
UCS751 Assignment 2 - Question 1
(M, N) periodic review inventory system, M = 12, N = 4, lost sales.

(a) 12-day simulation table
(b) average ending inventory, service level, total cost
(c) disadvantages vs inherent limitations of simulation
"""

M, N = 12, 4
START_INV = 12
DEMAND = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
LEAD = {4: 1, 8: 2, 12: 0}          # lead times on review days
ORDER_COST, HOLD_COST, SHORT_COST = 120, 3, 25


def simulate():
    inv = START_INV
    pending = {}                    # arrival day -> quantity
    rows = []
    for day in range(1, len(DEMAND) + 1):
        received = pending.pop(day, 0)
        begin = inv + received
        d = DEMAND[day - 1]
        end = max(begin - d, 0)     # lost sales, cannot go below 0
        short = max(d - begin, 0)
        qty, lt, arrives = None, None, None
        if day % N == 0:            # review at end of day
            on_order = sum(pending.values())
            qty = M - end - on_order
            lt = LEAD[day]
            arrives = day + lt + 1  # placed end of day d, arrives start of d+L+1
            pending[arrives] = pending.get(arrives, 0) + qty
        rows.append((day, received, begin, d, end, short, qty, lt, arrives))
        inv = end
    return rows


def main():
    rows = simulate()
    print("(a) Simulation table")
    print(f"{'Cycle':>5}{'Day':>5}{'Recv':>6}{'BegInv':>8}{'Demand':>8}{'EndInv':>8}"
          f"{'Short':>7}{'OrderQ':>8}{'Lead':>6}{'Arrives':>9}")
    for day, rec, beg, d, end, sh, q, lt, arr in rows:
        cyc = (day - 1) // N + 1
        print(f"{cyc:>5}{day:>5}{rec if rec else '-':>6}{beg:>8}{d:>8}{end:>8}{sh:>7}"
              f"{q if q is not None else '-':>8}{lt if lt is not None else '-':>6}"
              f"{'day ' + str(arr) if arr else '-':>9}")

    total_end = sum(r[4] for r in rows)
    total_short = sum(r[5] for r in rows)
    total_dem = sum(DEMAND)
    orders = [r for r in rows if r[6]]
    print(f"\nOrders: " + ", ".join(f"day {r[0]}: 12 - {r[4]} = {r[6]}" for r in orders))

    print("\n(b) Performance measures")
    print(f"Average ending inventory = {total_end}/12 = {total_end / 12:.2f} units/day")
    print(f"Total demand = {total_dem}, lost sales = {total_short}, "
          f"satisfied = {total_dem - total_short}")
    print(f"Service level = {total_dem - total_short}/{total_dem} = "
          f"{(total_dem - total_short) / total_dem:.4f} = "
          f"{100 * (total_dem - total_short) / total_dem:.2f}%")
    oc = len(orders) * ORDER_COST
    hc = total_end * HOLD_COST
    sc = total_short * SHORT_COST
    print(f"Ordering cost = {len(orders)} x 120 = Rs {oc}")
    print(f"Holding cost  = {total_end} x 3   = Rs {hc}")
    print(f"Shortage cost = {total_short} x 25    = Rs {sc}")
    print(f"Total cost    = Rs {oc + hc + sc}")
    print("(Holding cost is charged on each day's ending inventory. The day 12 order")
    print(" is placed within the 12 days, so its ordering cost is included.)")
    print("Lost sales happen on days 5, 9 and 10, right after a review while the order")
    print("is still on the way, so M = 12 is not enough to cover lead-time demand.")

    print("""
(c) Disadvantages vs inherent limitations
Disadvantages are practical drawbacks that better tools, money or skill can
reduce:
 - building a good model needs special training; two people may build quite
   different models of the same system
 - building and running models can be expensive and slow
 - outputs are random, so it is hard to tell if a result comes from the
   system or from randomness; careful statistical analysis is needed
 - simulation is sometimes used where an exact analytical solution exists
Inherent limitations come from the nature of simulation itself:
 - simulation does not optimise; it only evaluates the scenarios we give it,
   and there is no guarantee of finding the best policy
 - results are estimates with sampling error that can only be reduced
   (error ~ 1/sqrt(n)), never removed
 - a model is only as good as its assumptions and input data and can never
   be fully validated
 - results apply to the specific scenario simulated and do not give a
   general closed-form input-output relationship""")


if __name__ == "__main__":
    main()
