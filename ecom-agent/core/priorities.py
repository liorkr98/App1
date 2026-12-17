"""Ranks the marketer's possible moves in euro, so that the loudest idea does not win.

Every estimate comes with a low and a high case. The plan is ranked on a cautious
value, and each channel's share is limited so that one channel cannot eat the week.
"""


def cautious_gain(move: dict) -> float:
    """Expected monthly profit change after cost, leaning to the low case (70/30)."""
    if not 0 <= move["chance"] <= 1 or move["low"] > move["high"]:
        raise ValueError(f"bad estimate in '{move.get('name')}'")
    if move.get("basis") == "guess" and move["chance"] > 0.3:
        raise ValueError(f"a guess may not claim more than 30%: '{move.get('name')}'")
    return move["chance"] * (0.7 * move["low"] + 0.3 * move["high"]) - move["cost"]


def plan(moves: list[dict], minutes: int, budget: float, per_channel: int = 2) -> dict:
    """Pick this week's moves inside Lior's minutes and the money.

    A move has name, channel, chance, low, high, cost and lior_minutes. One slot is
    kept for the best `learning` move even when its expected gain is negative.
    Anything else with a negative cautious gain is dropped.
    """
    def fits(m, left_min, left_money):
        return m["lior_minutes"] <= left_min and m["cost"] <= left_money

    chosen, dropped, used = [], [], {}
    lessons = [m for m in moves if m.get("learning") and fits(m, minutes, budget)]
    if lessons:
        first = max(lessons, key=cautious_gain)
        chosen.append(first)
        used[first["channel"]] = 1
        minutes, budget = minutes - first["lior_minutes"], budget - first["cost"]

    def worth(m):
        return cautious_gain(m) / max(m["lior_minutes"], 5)

    for m in sorted((m for m in moves if m not in chosen), key=worth, reverse=True):
        if cautious_gain(m) <= 0:
            dropped.append((m["name"], "expected to lose money"))
        elif used.get(m["channel"], 0) >= per_channel:
            dropped.append((m["name"], "channel already has enough this week"))
        elif not fits(m, minutes, budget):
            dropped.append((m["name"], "does not fit the time or the budget"))
        else:
            chosen.append(m)
            used[m["channel"]] = used.get(m["channel"], 0) + 1
            minutes, budget = minutes - m["lior_minutes"], budget - m["cost"]
    return {"chosen": chosen, "dropped": dropped, "minutes_left": minutes, "budget_left": budget}
