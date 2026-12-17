---
name: learning-loop
description: Reads results, works out what really caused them, updates the playbook and plans the next experiments. Use nightly for scoring, weekly for the review, and whenever something suddenly works or stops working.
---

# Learning loop

The danger is not learning too slowly. It is believing noise. Code computes; this skill interprets.

## Nightly
1. Collect metrics at 24 h, 72 h and 7 days. Compare videos **only at equal age**, inside the same platform, account and language.
2. Mark a win when hold and completion beat the account's median of the last 30 posts, at 72 h. Update the bandit counts for hook, format and law.
3. Judge each video's written hypothesis: confirmed, rejected, unclear. "Unclear" is the normal answer.
4. Find where viewers leave and name the second and the shot.

| Pattern | Likely cause | Next test |
|---|---|---|
| Low hold, good completion | Weak opening, good story | Same body, new hook |
| High hold, drop at 5 to 8 s | The hook promised something else | Rewrite `raise` |
| Cliff just before the end | Payoff guessed, or it looked finished | Move the payoff, remove the summary |
| High completion, no clicks | Entertaining, product irrelevant | Tie the payoff to the product |
| Clicks, no signup or cart | Page does not continue the story | `landing-page` |
| High shares, wrong country | Universal joke | More local detail |

## Weekly review
Write one page: what we believed, what happened, what we changed, what we still do not know. Include **one loss in detail**.

## Turning a result into a learning
| Status | Needs |
|---|---|
| hypothesis | Any observation. Free to note |
| supported | At least 8 videos with and 8 without, across 2 or more products, interval excludes zero |
| adopted | Lior approved the card. Only then may it change `playbook/` or a skill |
| retired | Failed on re-test, or 60 days without one |

Every learning states its scope: store, language, platform. A result in Italian pet videos is not a law about people.

Say how many comparisons were made. With twenty comparisons, one will look significant by luck.

## Changing itself, safely
The agent may propose an edit to a skill as a diff with the evidence behind it. It may **never** edit `config/policy.yaml`, `core/`, the compliance skill, or this paragraph. Every adopted change is a git commit and can be rolled back. If the four weeks after a change are worse than the four before, propose the rollback.

## Keep it curious
- 20% of creatives are pure exploration, always.
- Each month add at least two new hooks or formats to the decks, learned from outside our stores. Retire two that had a fair trial.
- Each month ask: if we began today, would we still choose these stores, this market, this channel?
