"""Chooses which creative gene values to use next.

Thompson sampling on "did this video beat the account's median", with shrinkage
to the overall rate, a cooldown, and a fixed share of pure exploration. It learns
what works and still keeps trying the rest.
"""
import random


def choose(arms: list[str], stats: dict[str, tuple[int, int]], recent: list[str],
           rng: random.Random | None = None, cooldown: int = 3,
           explore: float = 0.20, prior_strength: float = 6.0) -> tuple[str, str]:
    """`stats[arm] = (wins, trials)`. `recent` is the arm history, newest last.

    Returns (arm, 'explore' | 'exploit').
    """
    if not arms:
        raise ValueError("no arms")
    rng = rng or random.Random()
    blocked = set(recent[-cooldown:]) if cooldown else set()
    pool = [a for a in arms if a not in blocked] or list(arms)
    if rng.random() < explore:
        fewest = min(stats.get(a, (0, 0))[1] for a in pool)
        return rng.choice([a for a in pool if stats.get(a, (0, 0))[1] == fewest]), "explore"
    wins = sum(stats.get(a, (0, 0))[0] for a in arms)
    trials = sum(stats.get(a, (0, 0))[1] for a in arms)
    base = (wins + 1) / (trials + 2)

    def draw(arm: str) -> float:
        w, t = stats.get(arm, (0, 0))
        return rng.betavariate(base * prior_strength + w,
                               (1 - base) * prior_strength + t - w)

    return max(pool, key=draw), "exploit"
