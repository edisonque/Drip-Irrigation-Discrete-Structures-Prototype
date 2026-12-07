"""ALGORITHMS: which zone goes first (in what order to irrigate).

During El Nino the tank may only cover k zones, fewer than the zones in T.
Insertion sort ranks T from lowest to highest moisture; the first k get water.

Worst case: n(n - 1) / 2 comparisons, O(n^2). Best case: n - 1, O(n).
"""


def insertion_sort(zones, readings):
    """Return the zones ordered driest first (lowest moisture first)."""
    arr = list(zones)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # shift the wetter zones one place to the right
        while j >= 0 and readings[arr[j]] > readings[key]:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = key
    return arr
