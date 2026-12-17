"""Ranks competitor ads by public signals and stops a remix from being a copy.

Nobody outside Meta can see which ad earns money. An advertiser who keeps paying
for the same idea is the best public hint, so that is what the score measures.
"""
from core.novelty import GENES, text_overlap

MIN_DAYS = 14             # younger ads are still somebody else's experiment
MAX_SHARED_GENES = 2      # of six; the lesson may travel, the ad may not
MAX_TEXT_OVERLAP = 0.10


def score(ad: dict) -> float:
    """`days_active`, `eu_reach` (may be None) and `variants` of the same idea. 0 to 100."""
    days = ad["days_active"]
    if days < MIN_DAYS:
        return 0.0
    endurance = min(days / 90, 1.0)
    effort = min((ad.get("variants") or 1) / 6, 1.0)
    reach = ad.get("eu_reach")
    if reach is None:       # unknown is not zero: judge on the rest
        return round(100 * (0.65 * endurance + 0.35 * effort), 1)
    pace = min(reach / days / 5000, 1.0)
    return round(100 * (0.45 * endurance + 0.30 * pace + 0.25 * effort), 1)


def remix_allowed(ours: dict, theirs: dict) -> tuple[bool, list[str]]:
    """Both dicts carry the six genes and a `script` in the same language."""
    reasons = ["no media of our own listed"] if not ours.get("own_media") else []
    shared = [g for g in GENES if ours.get(g) and ours.get(g) == theirs.get(g)]
    if len(shared) > MAX_SHARED_GENES:
        reasons.append("too many shared genes: " + ", ".join(shared))
    overlap = text_overlap(ours.get("script", ""), theirs.get("script", ""))
    if overlap > MAX_TEXT_OVERLAP:
        reasons.append(f"words overlap {overlap:.0%}")
    return not reasons, reasons
