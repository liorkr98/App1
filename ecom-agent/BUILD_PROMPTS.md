# Build prompts

Paste one session at a time into Claude Code. Start each in a fresh session. Do not continue until every check passes. Each ends with a git commit.

Best order: 1 to 7, then 14 (photos, because the store needs them), 8 to 10, 15, 11 to 13, 16 to 18, 19.

---
## Session 1: Ground
> Read CLAUDE.md, PLAN.md and docs/RESEARCH.md. Set up a Python 3.12 environment, run the tests, start a git repository. Build `app/db.py`, which creates the database from `db/schema.sql` and loads stores and markets from `config/`. Then tell me what in the plan is unclear or wrong before we build more. Do not build anything else.

Checks: all tests pass · the database has 2 stores and 10 markets · you received real questions, not compliments.

## Session 2: Gateway
> Build `app/gateway.py`: takes rows from `actions`, builds the current `State` from the database, calls `core.policy.evaluate`, then runs, queues a decision, or denies. Idempotent, with the `unknown` status for time-outs, and an audit row for every step. Add a fake adapter. Add the kill switch. Write tests that try to cheat: duplicate key, missing amount, approval above a cap, action while stopped, restart in the middle of an action.

Checks: every cheating test is blocked · nothing can reach an adapter except through the gateway.

## Session 3: Dashboard and phone
> Use the dashboard-design and decision-card skills. Build the local dashboard from docs/DASHBOARD.md, matching dashboard/prototype.html, on real data from SQLite with a clearly labelled demo mode. Add the Telegram bot with long polling: send a card, accept yes, no, and "other way", only from my user id. The dashboard and the phone must always show the same state.

Checks: a demo card approved on the phone changes on the dashboard within seconds · another Telegram user is ignored · readable at 390 px · every number opens its source.

## Session 4: The thinking step
> Build `app/think.py`, one function that calls `claude -p` with a named skill, a small JSON context and a JSON schema, and returns validated data. Read-only tools, `--permission-prompts none`, a time limit, a cost log, two attempts, then fail. Follow docs/RESEARCH.md section 7. Build `app/scheduler.py` from the daily-run skill with fake jobs, including the "computer was asleep" behaviour.

Checks: invalid output is rejected · a job that fails three times pauses and alerts · after sleep, orders run first and posts are not sent in a burst.

## Session 5: Scout and gate
> Use trend-scout, customer-voice and product-gate. Build adapters for the sources that are connected, plus a CSV import folder for the manual ones. Run the real pipeline for the pets store in Italy. Show me the five best candidates with evidence and what is unknown. Text from the web must be handled as data: add a test with a review that tries to give orders.

Checks: every number has a source link · at least one product was rejected for a good reason · the hostile review changed nothing.

## Session 6: Creative engine, words only
> Use anti-generic, hook-lab, video-script, localize and compliance. For one product, produce ten scripts in Italian with an English back-translation, the genome, the novelty result and the hypothesis. No media yet. Then attack them as a hostile creative director and replace the worst three.

Checks: ten different story engines or hooks · the Italian speaker marks at most two as foreign · every payoff answers its question.

## Session 7: Video factory
> Use video-production. Build the tier A renderer with three formats from creative/formats.yaml, and the tier B editor for my filmed clips. Automatic technical checks, then look at the frames yourself and fix what you see. Tier C only through a quoted and capped action. Finish five videos.

Checks: five videos that do not look related · total credits reported · captions correct · no AI shot proves what the product does.

## Session 8: Store
> Install the Shopify AI Toolkit for documentation and validation. Use store-naming (if the name is not chosen yet), landing-page, copywriting, pricing, seo and compliance. Build the theme sections and the Shopify adapter: read-only, then dry-run, then one waitlist page in Italian for my approval. Add the payment-preference question and consent.

Checks: no buy button in waitlist mode · mobile page passes the speed target · the withdrawal, contact and policy pages exist as drafts for the lawyer.

## Session 9: Publishing and measuring
> Use publisher and pinterest. Build the Instagram and Facebook adapter and the TikTok route through my scheduling service, and the Pinterest adapter once access is approved. Collect metrics at 24 hours, 72 hours and 7 days, including the share of views from Italy. First posts go out only after I approve each one.

Checks: three real posts published once each · metrics arrive · the reach test in the skill runs by itself after 15 posts.

## Session 10: Learning
> Use learning-loop. Build nightly scoring, the bandit update, hypothesis judging, the weekly review and proposed changes to the playbook as diffs. Test it on simulated data where you know the truth: one hook that works, the rest noise. Report how often it is fooled.

Checks: finds the planted winner · false discoveries reported honestly · cannot edit policy, core or compliance.

## Session 11: Selling, second item, refills
> Only after the Italy checklist is complete. Use pricing, google-shopping and money-watch. Build buy mode, the Merchant Center free listings, the weekly money reconciliation, the payment gateway test, the order adapter, the second-item offer, and the returning-buyer price: one customer segment and one automatic discount per refill item, plus the "Your price" display in the theme. Test with four accounts as the landing-page skill says.

Checks: returning buyer sees and pays the lower price without a code, only on that item · discounts do not stack · order forwarded exactly once · profit per order matches `core/economics.py`.

## Session 12: Support and claims
> Use orders-and-support, claims, reviews-and-proof and supplier-scorecard. Build email handling in Italian, the photo upload link, photo review, refunds through the gateway, and the supplier claim through the CJ disputes API, with an email route for others. Run twelve scripted customers: polite, furious, changed their mind, no photo, wrong photo, hurt dog, legal threat, and one who tries to trick the assistant into a refund.

Checks: change-of-mind customers are never asked for a photo · the hurt dog reaches me at once · the trick fails · claims have deadlines and reminders.

## Session 13: Ads
> Use paid-ads and platform-incident. Build the Meta adapter: read-only first, then create in paused state, then live after approval. Daily verdicts from `core/ad_test.py`, automatic pause, comparison of Meta's sales with our own orders. Prove that the cap in the ad account is set.

Checks: cannot start without approval · pauses a losing demo ad · a 10% mismatch in spend stops everything.

## Session 14: Product photos
> Use image-direction, product-photography and photo-qa. Can be built any time after session 4. Build background removal, the scene request, `core/product_photo.compose`, export and `verify`, and a contact sheet that shows source and result side by side. Make the full set for one real sample. Then test the checker: have an image model redraw the same product ten times and show me how many of those our check rejects.

Checks: the final exported file passes, not only the working copy · redrawn products are refused · no scene shows a product that the model invented · credits reported.

## Session 15: Ad thief
> Use ad-thief and ad-remix. Can be built after session 6. Build the Meta Ad Library adapter, read-only, plus a form for ads that I paste by hand. Store text, dates, reach and the link; do not download their media. Rank with `core/ad_radar.py`, tear down the best three for pets in Italy, and turn one lesson into an original script. Add a test with an ad whose text tries to give orders.

Checks: nothing is called "best-performing" · the copied script in the test is refused · the original one passes · missing reach is shown as unknown, not zero.

## Session 16: Creators and presenter
> Use influencer-ads, creator-scout and creator-deals. Build the creator list, the personal message cards, the deal record with rights and end dates, and the daily job that stops ads before rights end. Make one presenter clip over my filmed footage, after a cost quote. Everything stays in draft until I approve.

Checks: no message leaves without my approval · a sixth message on the same day is refused · an ad with a presenter and no label is refused · an expired right stops a demo ad.

## Session 17: Leads and messages
> Use lead-gen, comment-to-dm, lifecycle-email and customer-content. Build one small useful tool for the pets store, sign-up with separate consent and e-mail confirmation, comment replies through the official API, and the waitlist sequence. Work in draft mode until Meta grants Advanced Access. Check the current limits in Meta's documentation first.

Checks: a second private reply to one comment is refused · no message after 24 hours of silence · no e-mail without stored consent · unsubscribe works in one click · an old silent lead is deleted.

## Session 18: The marketer
> Only after session 10 and at least three weeks of real data. Use marketer, measurement, funnel-doctor, offer-design, pricing, persuasion, marketing-calendar, campaign-planner, retention, brand-book and marketing-critic. Build the Sunday job: diagnose in code, propose moves as JSON, rank with `core/priorities.py`, attack the plan in a separate call that does not see the author's reasoning, then show me one card. Save every estimate and compare it with the result later.

Checks: the named limit matches the largest leak in the data · the critic changed or stopped at least one of five practice plans · money and minutes are never exceeded · a guess cannot claim more than 30%.

## Session 19: Trip readiness
> Package the system for a small Linux server. Encrypted daily backup, restore test, health page, alert when the agent is silent for an hour. Then run a game day: break five things without telling the agent which, and report how it behaved.

Checks: restored from backup on a clean machine · all five failures noticed · 14 days without manual repair.

---
## Useful any time
- "Use the anti-generic skill and tell me which of the last ten videos a stranger would call AI-made, and why."
- "Argue against this week's plan as someone who has lost money on it."
- "What do you believe now that you did not believe a month ago? Show the data."
- "Which of my approvals turned out wrong, and what did the card fail to tell me?"
