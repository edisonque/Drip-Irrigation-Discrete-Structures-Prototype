"""Checks that the program matches the paper's Tables 1-3.

    python -m unittest discover tests
"""

import contextlib
import io
import itertools
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from drip import build_sets, find_faulty, insertion_sort, irrigate, run_cycle  # noqa: E402
from drip.logic import irrigate_de_morgan  # noqa: E402
from scenarios import SCENARIOS  # noqa: E402


def quiet(fn, *args):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*args)


class TestSets(unittest.TestCase):
    def test_faulty_scan(self):
        self.assertEqual(find_faulty({"Z1": 22, "Z2": 30, "Z3": -1, "Z4": 18}), {"Z3"})
        self.assertEqual(find_faulty({"Z1": 0, "Z2": 100, "Z3": 101, "Z4": 50}), {"Z3"})

    def test_35_is_not_dry(self):
        s = build_sets({"Z1": 35, "Z2": 34, "Z3": 50, "Z4": 50}, [])
        self.assertEqual(s["D"], {"Z2"})


class TestLogic(unittest.TestCase):
    def test_true_in_one_case(self):  # Table 1
        rows = [irrigate(p, q, r) for p, q, r in itertools.product([True, False], repeat=3)]
        self.assertEqual(rows.count(True), 1)
        self.assertTrue(irrigate(True, False, True))

    def test_de_morgan_matches(self):  # Table 1, both columns
        for p, q, r in itertools.product([True, False], repeat=3):
            self.assertEqual(irrigate(p, q, r), irrigate_de_morgan(p, q, r))


class TestSort(unittest.TestCase):
    def test_scenario_c_trace(self):  # Table 3
        readings = {"Z1": 22, "Z2": 30, "Z4": 18}
        self.assertEqual(insertion_sort(["Z1", "Z2", "Z4"], readings), ["Z4", "Z1", "Z2"])


class TestScenarios(unittest.TestCase):  # Table 2
    def run_s(self, i):
        s = SCENARIOS[i]
        return quiet(run_cycle, s["name"], s["readings"], s["watered_recently"], s["rain_forecast"], s["tank_capacity"])

    def test_a(self):
        out = self.run_s(0)
        self.assertEqual(out["sets"]["T"], {"Z1"})
        self.assertEqual(out["open"], ["Z1"])

    def test_b(self):
        out = self.run_s(1)
        self.assertEqual(out["sets"]["T"], {"Z1", "Z3"})
        self.assertFalse(out["irrigate"])

    def test_c(self):
        out = self.run_s(2)
        self.assertEqual(out["sets"]["F"], {"Z3"})
        self.assertEqual(out["sets"]["T"], {"Z1", "Z2", "Z4"})
        self.assertEqual(out["open"], ["Z4", "Z1"])
        self.assertEqual(out["wait"], ["Z2"])


if __name__ == "__main__":
    unittest.main()
