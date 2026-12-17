"""Finds the most expensive leak in the funnel and says how much traffic a test needs."""
from math import ceil, sqrt
from statistics import NormalDist


def leaks(counts: list[tuple[str, int]], usual: dict[str, float], profit_per_order: float) -> list[dict]:
    """Rank the steps that run below their usual rate by the profit they cost.

    `counts` goes from first step to paid order, e.g. [("page", 900), ("cart", 40), ("paid", 12)].
    `usual[step]` is our own normal rate of arriving at that step from the one before it.
    A lost person is worth what people at that step usually bring.
    """
    found = []
    for i in range(1, len(counts)):
        step, reached = counts[i]
        expected = counts[i - 1][1] * usual[step]
        if reached >= expected:
            continue
        value = profit_per_order
        for later, _ in counts[i + 1:]:
            value *= usual[later]
        found.append({"step": step, "people": expected - reached, "cost": (expected - reached) * value})
    return sorted(found, key=lambda leak: leak["cost"], reverse=True)


def visitors_needed(base_rate: float, better_rate: float, power: float = 0.8, alpha: float = 0.05) -> int:
    """Visitors per version for a fair two-sided A/B test."""
    if not 0 < base_rate < better_rate < 1:
        raise ValueError("need 0 < base_rate < better_rate < 1")
    z_a, z_b = NormalDist().inv_cdf(1 - alpha / 2), NormalDist().inv_cdf(power)
    mean = (base_rate + better_rate) / 2
    spread = z_a * sqrt(2 * mean * (1 - mean)) + z_b * sqrt(
        base_rate * (1 - base_rate) + better_rate * (1 - better_rate))
    return ceil((spread / (better_rate - base_rate)) ** 2)
