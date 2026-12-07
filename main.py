"""Run the full simulation: truth table, then Scenarios A, B and C.

    python main.py
"""

from drip import run_cycle, truth_table
from scenarios import SCENARIOS


def main():
    print("FEATURE 1 - TRUTH TABLE")
    truth_table()
    for s in SCENARIOS:
        run_cycle(s["name"], s["readings"], s["watered_recently"], s["rain_forecast"], s["tank_capacity"])


if __name__ == "__main__":
    main()
