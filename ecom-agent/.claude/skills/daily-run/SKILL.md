---
name: daily-run
description: Describes the agent's repeating working day, the order of jobs, what each may touch and how failures are handled. Use when building, changing or debugging the scheduler, or when asked what the agent is doing.
---

# Daily run

The loop is ordinary code (`app/scheduler.py`). The model is called inside single steps, with a JSON schema, and returns proposals. It never holds the loop, the keys or the money.

## Jobs, Israel time
| When | Job | Skills | Side effects |
|---|---|---|---|
| Every 15 min | Orders, messages, comments, claims and their deadlines, failed actions, kill switch | orders-and-support, claims, comment-to-dm | Through gateway |
| On any platform warning | Pause the cause and anything similar, card to Lior | platform-incident | May pause or unpublish |
| 05:30 | Pull metrics and spend | none, code only | None |
| 06:00 | Ad verdicts | paid-ads | May pause ads |
| 06:15 | Score videos, update bandit | learning-loop | None |
| 06:30 | Scan ten markets, two stores | trend-scout | None |
| 07:00 | Gate new candidates | product-gate, customer-voice | None |
| 07:30 | Write the day's cards and summary | decision-card | Sends to phone |
| 08:00 | Listen for questions; draft answers; creator rights and lead deletion dates | lead-gen, creator-deals | Drafts only |
| 09:00 | Make tomorrow's creatives | anti-generic, hook-lab, video-script, video-production, compliance | Media cost, capped |
| Local peak times | Publish | publisher | Through gateway |
| 22:00 | Backup, health report | none | None |
| Monday 08:30 | Reconcile money, cash, VAT set-aside, loss limit | money-watch | Cards only |
| Tuesday 10:00 | Supplier scorecard, review themes | supplier-scorecard, reviews-and-proof | May pause a product's ads |
| Wednesday 10:00 | Competitor ads, three teardowns | ad-thief, ad-remix | None |
| Sunday 09:00 | Diagnose, rank moves, attack the plan, one card | marketer, funnel-doctor, marketing-critic | Cards only |
| Sunday 10:00 | Weekly review, experiments for the week | learning-loop, seo | Cards only |
| First of month | Strategy question, calendar, refills, deck refresh, search review | marketer, marketing-calendar, retention, learning-loop, seo | Cards only |

## Creative pipeline, with stop points
`evidence → customer-voice → gene pick (code) → cliché avoidance → hook → script → novelty (code) → compliance → cost quote → media → technical checks (code) → frame review → compliance → queue`

A failure returns to the step that caused it, at most twice. The third failure drops the idea and records why. An idea that needs rescuing is usually a weak idea.

## Rules for every model call
- The smallest context that can do the job. Pass rows, not the database.
- A schema on every answer. Invalid twice: mark failed, do not improvise.
- Steps that read the open web have no write tools and no secrets.
- Log model, cost, inputs' ids and the decision.

## When something breaks
| Failure | Behaviour |
|---|---|
| A data source fails | Continue, mark it "not connected", use no stale number silently |
| Action result unknown (time-out) | Status `unknown`; look at the platform before any retry. Never send twice |
| Three failures of the same job | Pause that job, alert |
| Spend differs from our ledger by over 10% | Pause all ads, alert |
| Computer was asleep | On wake: orders and ads first, skip missed posts, never publish a backlog at once |
