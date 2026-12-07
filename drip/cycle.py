"""One watering cycle: sets -> logic -> sort -> valves (Figure 1 in the paper)."""

from .logic import irrigate, propositions
from .sets import build_sets
from .sorting import insertion_sort


def run_cycle(name, readings, watered_recently, rain_forecast, tank_capacity):
    print("\n" + "=" * 50)
    print("SCENARIO:", name)
    print("Readings:", readings)

    # 1. Sets: which zones need water
    s = build_sets(readings, watered_recently)
    print("U =", sorted(s["U"]))
    print("D (dry) =", sorted(s["D"]))
    print("F (faulty sensor) =", sorted(s["F"]))
    print("W (watered recently) =", sorted(s["W"]))
    print("T = D - (F U W) =", sorted(s["T"]))

    # 2. Logic: whether to water at all (needs T first, because p means T is not empty)
    p, q, r = propositions(s["T"], rain_forecast, tank_capacity)
    decision = irrigate(p, q, r)
    print(f"p = {p}, q = {q}, r = {r}  ->  Irrigate = p AND NOT q AND r = {decision}")

    if len(s["F"]) > 0:
        print("ALERT: check sensors in", sorted(s["F"]))

    if not decision:
        print("Decision: do not irrigate this cycle.")
        return {"sets": s, "irrigate": False, "open": [], "wait": []}

    # 3. Algorithm: who goes first when the tank is short
    order = insertion_sort(sorted(s["T"]), readings)  # sorted() first so it always starts Z1, Z2, ...
    served = order[:tank_capacity]
    waiting = order[tank_capacity:]
    print("Priority order (driest first):", order)
    print("Open valves:", served)
    if waiting:
        print("Wait for next cycle:", waiting)
    return {"sets": s, "irrigate": True, "open": served, "wait": waiting}
