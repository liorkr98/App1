"""Stop / keep / scale verdicts for a paid test.

Why not "stop after 3 days without a sale": with a target cost of 15 per sale,
a product that hits the target exactly still shows zero sales after 14 of spend
about 39% of the time. Verdicts here depend on spend relative to break-even.
"""
from math import exp, factorial

MIN_SPEND_MULT_ZERO = 2.0   # judge "zero sales" only after 2x break-even CPA
MIN_SPEND_MULT = 3.0        # judge weak sellers only after 3x break-even CPA
PRIOR_MULT = 1.3            # sceptical prior: CPA is 30% worse than break-even
STOP_BELOW = 0.15
SCALE_ABOVE = 0.75
SCALE_MIN_PURCHASES = 8


def chance_profitable(spend: float, purchases: int, breakeven_cpa: float) -> float:
    """P(true CPA < break-even), Gamma-Poisson model with a weak sceptical prior."""
    if breakeven_cpa <= 0:
        return 0.0
    k = 1 + purchases
    rate = (PRIOR_MULT * breakeven_cpa + spend) / breakeven_cpa
    return sum(exp(-rate) * rate**i / factorial(i) for i in range(k))


def verdict(spend: float, purchases: int, breakeven_cpa: float) -> tuple[str, str]:
    """Returns ('stop' | 'keep' | 'propose_scale', reason). Scaling is only proposed."""
    if breakeven_cpa <= 0:
        return "stop", "the offer loses money before any advertising"
    p = chance_profitable(spend, purchases, breakeven_cpa)
    mult = spend / breakeven_cpa
    if purchases == 0:
        if mult >= MIN_SPEND_MULT_ZERO:
            return "stop", f"no purchases after {mult:.1f}x break-even spend"
        return "keep", f"too early: {mult:.1f}x break-even spend"
    if mult >= MIN_SPEND_MULT and p < STOP_BELOW:
        return "stop", f"{p:.0%} chance of being profitable"
    if purchases >= SCALE_MIN_PURCHASES and p >= SCALE_ABOVE:
        return "propose_scale", f"{p:.0%} chance of being profitable on {purchases} purchases"
    return "keep", f"{p:.0%} chance of being profitable so far"
