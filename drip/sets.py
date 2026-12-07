"""SETS: which zones need water (where to irrigate).

U = {Z1, Z2, Z3, Z4}
D = { x in U | moisture(x) < 35 }                 dry zones
F = { x in U | moisture(x) < 0 or > 100 }         faulty sensors
W = { x in U | watered in the last 6 hours }      watered recently
T = D - (F U W)                                   zones to water
"""

from .config import DRY_LEVEL, MAX_READING, MIN_READING, ZONES


def find_faulty(readings):
    """Linear scan: check every zone once, O(n).

    Any reading outside 0-100 is impossible, so that sensor is faulty.
    An unplugged sensor sends -1, so it lands here.
    """
    bad = set()
    for z in readings:
        if readings[z] < MIN_READING or readings[z] > MAX_READING:
            bad.add(z)
    return bad


def build_sets(readings, watered_recently):
    """Build U, D, F, W and T for one watering cycle."""
    U = set(ZONES)
    F = find_faulty(readings)

    D = set()
    for z in U:
        if readings[z] < DRY_LEVEL:
            D.add(z)  # a broken sensor (-1) ends up here too, which is why we subtract F

    W = set(watered_recently)
    T = D - (F | W)
    return {"U": U, "D": D, "F": F, "W": W, "T": T}
