# Drip Irrigation Decision System

**A Discrete Structures Approach to an Automated Drip Irrigation Decision System for Small Rice Farms in Cagayan Valley during El Niño**

Final project in Discrete Structures 1 (S-CSPC212) · De La Salle University – Dasmariñas
Que, Sean Edison · BCS21 · Igor’s Team · Teacher: Marnelli Erquita · November 25, 2026

Live demo (farmer view): https://farm0irrigation.netlify.app

---

## What it does

A small rice farm (about 1 hectare) is split into four zones, Z1–Z4, each with one soil moisture sensor and one valve. Every watering cycle, the controller has to decide three things. Each one uses a different Discrete Structures 1 topic:

| Question | Topic | File | Rule |
|---|---|---|---|
| **Where** to irrigate | Sets | [`drip/sets.py`](drip/sets.py) | `T = D − (F ∪ W)` |
| **When** to irrigate | Propositional logic | [`drip/logic.py`](drip/logic.py) | `Irrigate ≡ p ∧ ¬q ∧ r` |
| **In what order** | Algorithms | [`drip/sorting.py`](drip/sorting.py) | Insertion sort, driest first |

[`drip/cycle.py`](drip/cycle.py) puts them together into one cycle.

This project covers the decision rules only, tested as a Python simulation. It does not include hardware code.

## Project structure

```
drip-irrigation-decision/
├── drip/
│   ├── config.py     # DRY_LEVEL = 35, the four zones, the valid 0-100 range
│   ├── sets.py       # find_faulty() linear scan, build_sets() -> U, D, F, W, T
│   ├── logic.py      # p, q, r, the rule, its De Morgan form, truth_table()
│   ├── sorting.py    # insertion_sort(), driest first
│   └── cycle.py      # run_cycle(): sets -> logic -> sort -> valves
├── scenarios.py      # Scenarios A, B, C from the paper (Table 2)
├── main.py           # runs the truth table and all three scenarios
├── tests/
│   └── test_decision.py   # checks the results against Tables 1-3
└── web/
    └── index.html    # the phone demo deployed on Netlify
```

## How to run

Needs Python 3.8 or newer. No extra packages.

```bash
python main.py                          # truth table + Scenarios A, B, C
python -m unittest discover tests      # tests against the paper's tables
```

## The rules

### 1. Sets: which zones need water

```
U = {Z1, Z2, Z3, Z4}
D = { x ∈ U | moisture(x) < 35 }               dry zones
F = { x ∈ U | moisture(x) < 0 or > 100 }       faulty sensors
W = { x ∈ U | watered in the last 6 hours }    watered recently
T = D − (F ∪ W)                                zones to water
```

An unplugged sensor sends −1. Since −1 < 35 it would look like the driest zone, so subtracting F stops the system from wasting water on it. F is found with a linear scan, O(n).

### 2. Logic: whether to water at all

- **p**: at least one zone needs water (T ≠ ∅)
- **q**: rain is forecast today
- **r**: the tank has water for at least one zone

`Irrigate ≡ p ∧ ¬q ∧ r ≡ p ∧ ¬(q ∨ ¬r)`. It is true in only 1 of 8 cases: water when needed, unless rain is on its way or the tank is empty.

### 3. Algorithm: who goes first

When the tank can only cover k zones, insertion sort ranks T from driest to wettest and the first k get water. Worst case n(n − 1)/2 comparisons, O(n²): 3 for 3 zones, 4,950 for 100 zones.

## Test scenarios

| | A · Normal dry day | B · Rain forecast | C · El Niño shortage |
|---|---|---|---|
| Readings Z1–Z4 | 28, 41, 33, 52 | 28, 41, 33, 52 | 22, 30, −1, 18 |
| Watered recently | {Z3} | { } | { } |
| Tank covers | 4 zones | 4 zones | 2 zones |
| T | {Z1} | {Z1, Z3} | {Z1, Z2, Z4} |
| Irrigate | True | False | True |
| Valves opened | Z1 | None | Z4, Z1 (Z2 waits) |

Sample values chosen to test each feature, not real field readings.

## Limitations

- Simulation only; the 35% threshold has not been tested on rice soil.
- The rain forecast is only true or false.
- A sensor stuck at 0 stays inside 0–100, so it escapes F and looks like the driest zone.

## Reference

Rosen, K. H. (2019). *Discrete mathematics and its applications* (8th ed.). McGraw-Hill Education.
