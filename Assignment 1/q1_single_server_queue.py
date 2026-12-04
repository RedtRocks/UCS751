"""
UCS751 Assignment 1 - Question 1
Discrete-event simulation of a single-server FIFO queue (bank teller).

(a) hand-simulation table
(b) average wait, P(wait), average time in system, utilisation
(c) why mean queue length must be time-weighted
"""

IAT = [0, 3, 2, 5, 1, 4, 6, 2]          # first customer arrives at t = 0
SERVICE = [4, 5, 3, 2, 6, 3, 4, 3]


def simulate(iat, service):
    rows = []
    arrival = 0
    prev_end = 0
    for i in range(len(iat)):
        arrival += iat[i]
        start = max(arrival, prev_end)
        end = start + service[i]
        rows.append({
            "cust": i + 1,
            "iat": iat[i] if i > 0 else "-",
            "arr": arrival,
            "serv": service[i],
            "start": start,
            "end": end,
            "wait": start - arrival,
            "sys": end - arrival,
            "idle": start - prev_end,
        })
        prev_end = end
    return rows


def time_weighted_queue(rows):
    """Area under Q(t): each waiting customer adds +1 at arrival, -1 at service start."""
    events = []
    for r in rows:
        if r["wait"] > 0:
            events.append((r["arr"], +1))
            events.append((r["start"], -1))
    events.sort()
    area, q, last = 0, 0, 0
    for t, d in events:
        area += q * (t - last)
        q += d
        last = t
    return area


def main():
    rows = simulate(IAT, SERVICE)

    print("(a) Simulation table")
    cols = ["cust", "iat", "arr", "serv", "start", "end", "wait", "sys", "idle"]
    head = ["Cust", "IAT", "Arrival", "Service", "Start", "End", "Wq", "InSys", "Idle"]
    print("".join(f"{h:>8}" for h in head))
    for r in rows:
        print("".join(f"{str(r[c]):>8}" for c in cols))

    n = len(rows)
    total_wait = sum(r["wait"] for r in rows)
    n_wait = sum(1 for r in rows if r["wait"] > 0)
    total_sys = sum(r["sys"] for r in rows)
    busy = sum(SERVICE)
    total_idle = sum(r["idle"] for r in rows)
    T = rows[-1]["end"]

    print(f"\nTotals: service = {busy}, wait = {total_wait}, "
          f"time in system = {total_sys}, idle = {total_idle}")

    print("\n(b) Performance measures")
    print(f"Average waiting time in queue = {total_wait}/{n} = {total_wait / n:.3f} min")
    print(f"P(customer has to wait)       = {n_wait}/{n} = {n_wait / n:.3f}")
    print(f"Average time in system        = {total_sys}/{n} = {total_sys / n:.3f} min")
    print(f"  check: avg wait + avg service = {total_wait / n:.3f} + {busy / n:.3f} "
          f"= {(total_wait + busy) / n:.3f}")
    print(f"Server utilisation rho        = {busy}/{T} = {busy / T:.3f}")
    print(f"Average wait of those who wait = {total_wait}/{n_wait} = {total_wait / n_wait:.3f} min")
    print("The server is never idle between t = 0 and t = 30, since every customer")
    print("arrives before the previous one leaves, so the queue keeps growing.")

    area = time_weighted_queue(rows)
    print("\n(c) Time-weighted queue length")
    print(f"Area under Q(t) = {area} customer-min, Lq = {area}/{T} = {area / T:.3f}")
    print(f"Little's law check: Lq = lambda * Wq = ({n}/{T}) * ({total_wait}/{n}) "
          f"= {(n / T) * (total_wait / n):.3f}")
    print("""
Q(t) is a continuous-time quantity: it keeps a value for some time and only
changes at events. Its true average is

    Lq = (1/T) * integral of Q(t) dt = (1/T) * sum of Q_i * (t_(i+1) - t_i)

Events in a discrete-event simulator are not equally spaced. If we just average
Q at the event times, a queue length that lasted 10 minutes counts the same as
one that lasted 0.1 minutes, so the answer depends on how many events happened
rather than how long the queue was there. Customer-based statistics (like
average wait) are fine as simple averages because each customer counts once,
but queue length is a time-based statistic, so every value has to be weighted
by how long it lasted. The simulator keeps an "area" accumulator, adding
Q * (time since last event) at every event, and divides by T at the end.""")


if __name__ == "__main__":
    main()
