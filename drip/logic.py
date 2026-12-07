"""PROPOSITIONAL LOGIC: whether to irrigate at all (when to irrigate).

p : at least one zone needs water (T is not empty)
q : rain is forecast today
r : the tank has water for at least one zone

Irrigate == p AND NOT q AND r
         == p AND NOT (q OR NOT r)     (De Morgan's law)
"""


def irrigate(p, q, r):
    """The irrigation rule: p ∧ ¬q ∧ r."""
    return p and (not q) and r


def irrigate_de_morgan(p, q, r):
    """The same rule written with De Morgan's law: p ∧ ¬(q ∨ ¬r)."""
    return p and not (q or not r)


def propositions(T, rain_forecast, tank_capacity):
    """Work out p, q and r for one cycle."""
    p = len(T) > 0          # there's at least 1 zone that needs water
    q = rain_forecast
    r = tank_capacity > 0
    return p, q, r


def truth_table():
    """Print all 8 combinations so the rule can be checked by hand."""
    print("p q r | Irrigate")
    vals = [True, False]
    for p in vals:
        for q in vals:
            for r in vals:
                ans = irrigate(p, q, r)
                print(f"{'T' if p else 'F'} {'T' if q else 'F'} {'T' if r else 'F'} |    {'T' if ans else 'F'}")
