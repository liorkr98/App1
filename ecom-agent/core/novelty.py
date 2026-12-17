"""Anti-generic gate. A creative that resembles recent work is rejected by code,
whatever the model thinks of it.
"""
import re
from collections import Counter

# Weight of each creative gene. Visible genes weigh more than invisible ones.
GENES = {"hook": 0.25, "format": 0.25, "law": 0.20, "setting": 0.10,
         "emotion": 0.10, "proof": 0.10}
MIN_DISTANCE = 0.45      # against each of the last WINDOW creatives
MAX_TEXT_OVERLAP = 0.18  # Jaccard on 3-word shingles
MAX_SHARE = 0.25         # no hook or format above 25% of the window
WINDOW = 24


def distance(a: dict, b: dict) -> float:
    return sum(w for g, w in GENES.items() if a.get(g) != b.get(g))


def shingles(text: str, n: int = 3) -> set:
    words = re.findall(r"\w+", text.lower(), flags=re.UNICODE)
    if len(words) < n:
        return {tuple(words)} if words else set()
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def text_overlap(a: str, b: str) -> float:
    x, y = shingles(a), shingles(b)
    return len(x & y) / len(x | y) if x | y else 0.0


def check(candidate: dict, recent: list[dict]) -> tuple[bool, list[str]]:
    """Creatives are dicts with the GENES keys, `id` and `script`. Newest last.

    Compare scripts inside one language; compare genes across all languages.
    """
    reasons = []
    missing = [g for g in GENES if not candidate.get(g)]
    if missing:
        return False, [f"missing genes: {', '.join(missing)}"]
    window = recent[-WINDOW:]
    for old in window:
        d = distance(candidate, old)
        if d < MIN_DISTANCE:
            reasons.append(f"too close to {old.get('id')}: distance {d:.2f}")
        if candidate.get("language") == old.get("language"):
            t = text_overlap(candidate.get("script", ""), old.get("script", ""))
            if t > MAX_TEXT_OVERLAP:
                reasons.append(f"script repeats {old.get('id')}: overlap {t:.0%}")
    if len(window) >= 8:
        for gene in ("hook", "format"):
            share = (Counter(o.get(gene) for o in window)[candidate[gene]] + 1) / (len(window) + 1)
            if share > MAX_SHARE:
                reasons.append(f"{gene} '{candidate[gene]}' would be {share:.0%} of recent work")
    return not reasons, reasons
