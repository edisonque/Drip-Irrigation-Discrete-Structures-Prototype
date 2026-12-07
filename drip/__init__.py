"""Drip irrigation decision system: Discrete Structures 1 final project.

sets.py     -> where to irrigate   (T = D - (F U W))
logic.py    -> when to irrigate    (p AND NOT q AND r)
sorting.py  -> in what order       (insertion sort, driest first)
cycle.py    -> one full watering cycle
"""

from .cycle import run_cycle
from .logic import irrigate, truth_table
from .sets import build_sets, find_faulty
from .sorting import insertion_sort

__all__ = ["run_cycle", "irrigate", "truth_table", "build_sets", "find_faulty", "insertion_sort"]
