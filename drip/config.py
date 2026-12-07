"""Settings shared by every part of the decision system."""

# A zone is dry when its soil moisture is below this percentage.
# Carried over from the earlier app design; not yet tested on rice soil.
DRY_LEVEL = 35

# The universal set U: the four irrigation zones of the ~1 hectare farm.
ZONES = ["Z1", "Z2", "Z3", "Z4"]

# A working sensor reads 0-100 (%). An unplugged sensor sends -1.
MIN_READING = 0
MAX_READING = 100
