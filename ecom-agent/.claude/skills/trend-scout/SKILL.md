---
name: trend-scout
description: Finds products that are rising in English-speaking markets inside the two store subjects and measures whether a target market is still missing them in its own language. Use in the daily scan and when Lior asks what to sell next.
---

# Trend scout

Only look inside the subjects in `config/stores.yaml`. Respect each store's `never` list before anything else.

## Sources, and what each one really allows
| Source | Use | Access |
|---|---|---|
| Meta Ad Library API | Live commercial ads in EU countries | Official, needs identity confirmation. Commercial ads are returned for the EU only. `ad-thief` reads them in depth |
| Google Trends API | Rising searches by region | Alpha, by application. Until accepted, Lior exports CSV weekly |
| TikTok Creative Center | Top products and top ads | A website, no confirmed public API. Weekly manual export, or a licensed data provider |
| Supplier APIs (CJ, AliExpress) | Order counts, stock, warehouse, price | Official, after application |
| Google Search Console | What our own pages are starting to be found for | Official |
| Amazon bestseller pages | Demand signal | No scraping. Licensed provider or a manual look |

A source without an adapter is reported as "not connected". **Never fill a gap with a remembered or guessed number.**

## Measure four things
1. **Rise**: change over 4 and 12 weeks. Ignore single-day spikes and gift-season peaks unless the plan is seasonal.
2. **Problem strength**: do people search for the problem, or only for the gadget? Problem searches last longer.
3. **Local gap**: active advertisers, local-language shops and native videos in the target market.
4. **Can it be shown?** Is there a visible change in under ten seconds? If not, short video is the wrong channel.

## Reading the gap
Zero competitors is **not** automatically good news.

| Advertisers in market | Meaning | Action |
|---|---|---|
| 0, and no local problem searches | No demand, or we searched the wrong words | Retry with terms from `customer-voice`, then reject |
| 0, with problem searches | Real gap, unproven | Candidate, flag "unproven" |
| 1 to 5, running over 30 days | Somebody is probably making money | Best zone |
| More than 5 | Crowded | Only with a clearly different angle |

`gap_score = rise x problem_strength x showability x local_gap / (1 + advertisers)`. Each factor runs from 0 to 1. Store every factor, not only the result.

## Output
At most five candidates per store per day, each with: the four measures, evidence links, what is unknown, the nearest competitor, and one line on **why this might be a mirage**. Three good candidates beat five. An empty day is a valid result.
