---
name: paid-ads
description: Plans, proposes, judges and explains paid tests on Meta or TikTok in plain language, within fixed caps. Use when a product has organic signal, when an ad test is running, or when Lior asks whether to spend.
---

# Paid ads

Lior does not know advertising. Every proposal explains itself in one sentence a newcomer understands.

## The five numbers
| Number | Plain meaning | If it is bad, the problem is |
|---|---|---|
| CPM | Price of 1,000 views | Market, season, or Meta dislikes the ad |
| Hold at 3 s | Share who stayed past the opening | The hook |
| CTR | Share who clicked | The promise |
| Conversion | Share of visitors who bought | The page, price or trust |
| CPA against break-even | What a sale cost against the most we can pay | The whole chain |

Diagnose top to bottom. Fix the first broken link only.

## When a product may ask for money
All of these, from `policy.yaml > signals`: enough videos, enough of them in the account's top quarter, enough sessions, and either a signup rate (waitlist) or an add-to-cart rate (buy) above the line. Views alone never qualify.

## Set-up for a small budget
- Every ad states its `presenter` (none, ai, creator) and label. An ad inspired by a competitor needs a passed `ad-remix`. The gateway refuses it otherwise.
- One product, one country, one campaign, one broad ad set, **three creatives with different genomes**. Near-identical ads are grouped together and give no extra chance.
- Optimise for purchase. If there are too few, optimise for add-to-cart and say openly that this is weaker evidence.
- Country targeting strict. Read the spend by country daily.
- Daily cap inside the ad account **and** in the gateway.
- Server-side event tracking tested with a real order before the first paid euro.

With about 50 euro a day an ad set will not reach the roughly 50 purchases a week that Meta uses to leave its learning phase. Results will be noisy. That is why verdicts come from `core/ad_test.py` and not from one good day.

## Verdicts
Run `verdict(spend, purchases, breakeven_cpa)` daily on at least 24-hour-old numbers.
- `stop`: pause automatically, tell Lior in the daily summary.
- `keep`: touch nothing. Editing restarts learning.
- `propose_scale`: decision card, at most +20%, and never again within three days.

Always use our own orders as the truth. Ads Manager counts its own way and may claim sales it did not cause. Show both when they differ by more than 20%.

## First paid test card must say
What it costs at most, the chance of losing it all (high for a first test), what we will learn even if it fails, and the exact stop point.
