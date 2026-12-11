from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    if low > high:
        return 0
    first = ((low + k - 1) // k) * k
    last = (high // k) * k
    if first > last:
        return 0
    count = (last - first) // k + 1
    return count * (first + last) // 2


def find_balance_point(weights: list[int]) -> int:
    total = sum(weights)
    left = 0
    for i, w in enumerate(weights):
        if left == total - left - w:
            return i
        left += w
    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    ordered = sorted(slots)
    latest_end = None
    for start, end in ordered:
        if latest_end is not None and start < latest_end:
            return True
        latest_end = end if latest_end is None else max(latest_end, end)
    return False