"""The three test scenarios from the paper (Table 2).

Sample values chosen to test each feature, not real field readings.
"""

SCENARIOS = [
    {   # A tests set W: Z3 is dry but was watered recently
        "name": "A. Normal dry day",
        "readings": {"Z1": 28, "Z2": 41, "Z3": 33, "Z4": 52},
        "watered_recently": ["Z3"],
        "rain_forecast": False,
        "tank_capacity": 4,
    },
    {   # B tests the logic: rain is coming, so q is true and nothing is watered
        "name": "B. Rain is forecast",
        "readings": {"Z1": 28, "Z2": 41, "Z3": 33, "Z4": 52},
        "watered_recently": [],
        "rain_forecast": True,
        "tank_capacity": 4,
    },
    {   # C tests set F and the sort: Z3 unplugged (-1), tank only covers 2 zones
        "name": "C. El Nino water shortage with one broken sensor",
        "readings": {"Z1": 22, "Z2": 30, "Z3": -1, "Z4": 18},
        "watered_recently": [],
        "rain_forecast": False,
        "tank_capacity": 2,
    },
]
