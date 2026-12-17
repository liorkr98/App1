# Plan: two stores, one agent

Owner: Lior Krisi · Written 17 December 2026 · Facts and sources: `docs/RESEARCH.md`

## 1. The idea

Products that already sell in English often reach smaller language markets late. The agent finds them inside two subjects, makes content and a page in the local language, lets free reach show which ones people want, and asks Lior for money only for those.

**Wide in search and content, narrow in money.**

| | Width |
|---|---|
| Scanning | 2 stores × 10 markets, every day |
| Content and pages | 2 stores × 1 language to begin, then 2, then 3 |
| Paid tests | At most 2 at a time, across everything |

## 2. What we decided

| Topic | Decision | Reason |
|---|---|---|
| Stores | Pets, cleaning and organisation. Kitchen dropped as too crowded | Lior's choice; few sizes and few returns |
| Launch order | Pets, then cleaning | Pets convert better (1.60% against 1.22%) and were returned least in the one retailer dataset we found |
| Pages | One focused page per product, inside the niche store | Feels like a one-off page, yet refills, trust and support have a home |
| First market | Italy, then Greece, then Spain | Below |
| Model | Dropshipping. The supplier ships, we hold no stock | Lior's choice |
| Suppliers | CJ, or AliExpress through DSers. Must ship from inside the EU | Speed, and no import duty per parcel |
| First traffic | Organic short video | Shows interest before money is spent |
| Second item | 30% off in the same order, tested | One ad cost, two products |
| Refills and treats | Returning buyer, logged in, pays 15% less for the same item, automatically | Lior's idea; no ad cost on the second sale |
| Returns | The agent talks to the customer, asks for photos, settles, and claims from the supplier | Lior's request; section 9 |
| Approvals | Dashboard on the computer, Telegram on the phone | Works without a public server |
| Company | Through Lior's existing limited company | Fits his employment terms; confirm that using Shopify is fine |

### Why Italy first
Estimated with the category medians, the market CPMs from the old plan, a 49 euro product that costs 14 delivered, and all fees included:

| Market | Pets: cost per sale | Profit per order | Cleaning: cost per sale | Profit per order |
|---|---|---|---|---|
| Greece | 12.5 | 8.4 | 14.2 | 5.9 |
| **Italy** | **15.9** | **5.2** | **18.2** | **2.0** |
| Spain | 17.2 | 4.2 | 19.6 | 0.8 |
| Austria | 21.9 | −0.8 | 25.0 | −4.9 |

Greece is cheaper, but most shops there offer cash on delivery and the supplier route does not. Italy is larger, pays mostly by card and wallet, uses the euro, and Italian videos are watched in Italy. Austria, first in the old plan, loses money at median performance.

**These medians come from established brands. If our cost per sale is 40% worse, pets in Italy loses 1.4 euro per order.** That is the main risk of the whole plan.

## 3. What can be automatic

| Job | Automatic | Lior |
|---|---|---|
| Finding and checking products | Yes | |
| Scripts, images, video | Yes | Films the sample, about an hour per product |
| Pages and translations | Yes | Native speaker approves the template |
| Instagram, Facebook | Yes | |
| TikTok | Through an audited scheduling service | Or one tap. TikTok does not approve private upload tools |
| Product photos | Yes | Photographs the sample once |
| Competitor research | Yes, inside the EU | Identity check with Meta |
| Answering comments privately | After Meta's approval | Until then sends the drafts |
| Creators | Finding, drafting, tracking | Approves, talks, signs, pays |
| Weekly marketing plan | Yes | Picks from three moves |
| YouTube, Pinterest | After their approval | Submits the request once |
| Ads | Building, measuring, stopping | Approves every start and increase |
| Orders, customers, claims | Yes, within limits | Large or unusual cases |
| Opening accounts, identity checks, signatures | No | Always Lior |

## 4. The flow

```
 scan ──► gate ──► customer voice ──► page (waitlist) ──► videos ──► free reach
                                                                       │
      ┌───────────────────────── learning loop ◄───────────────────────┤
      ▼                                                                 ▼
 next ideas                                              signal? ──no──► stop, keep the lesson
                                                               │yes
                                                               ▼
                                              CARD: open for sale / paid test
                                                               │approved
                                                               ▼
                                       orders ──► support ──► claims ──► refills
```

**Waitlist first.** Until a market is legally ready, pages say honestly that the product is not available yet and collect interest. This measures demand in several products before paying for tax and legal set-up.

## 5. Architecture

```
                    ┌──────────── Lior ────────────┐
              Dashboard (local)              Telegram (phone)
                    └───────────┬──────────────────┘
                                ▼
   Scheduler (plain code) ──► decisions ──► ACTION GATEWAY ──► outside world
        │         ▲                         limits, stages,     Shopify, Meta,
        ▼         │                         approvals, log      scheduler, supplier
   Claude + skills│                                ▲
   returns JSON   │                                │
        └─────────┴────────► SQLite ◄──────────────┘
                               ▲
              core/: economics · ad verdicts · novelty · bandit
```

Five rules hold it together:
1. **Code runs the loop. Claude thinks inside single steps** and returns JSON that code validates.
2. **One door to the outside.** Every post, page, refund, claim and ad is a row in `actions`, checked by `core/policy.py`.
3. **An approval never beats a limit.** Limits change only when Lior edits `policy.yaml`.
4. **Steps that read the web cannot act.** A hostile review or page has nothing to steer.
5. **Everything is logged** in a table that cannot be edited.

This is separation of duties: the part that proposes is not the part that approves, and neither can change the rules.

### Where it runs
Locally, on Lior's **personal** computer, not a work device. It must be awake; when it sleeps, the agent sleeps. Before a trip, move the same folder to a small server. Nothing else changes.

Claude usage: unattended runs currently count against the Claude plan. If the limits get in the way, or the rules change, switch to an API key with a daily budget.

## 6. Creative engine

Each video is built from six genes: hook, format, law, setting, emotion, proof. The decks hold 25 hooks, 20 formats and 38 laws, so there are 19,000 combinations before setting, emotion and proof.

1. `customer-voice` collects real phrases. Nothing starts without 30 quotes.
2. **Code** picks the genes: mostly what works, one in five pure exploration.
3. `anti-generic` writes the cliché down, then forbids it.
4. `hook-lab` writes twelve openings, deletes the first four, scores the rest.
5. `video-script` maps every second to the question in the viewer's head.
6. **Code** rejects anything too close to the last 24 videos.
7. `compliance`, cost quote, production, frame review, queue.

The loop that holds a viewer:

```
0 s  a concrete object in trouble ── question opens
5 s  why it matters ─────────────── stakes rise
mid  it looks solved, but is not ── second question
80%  full, honest answer on screen ─ payoff
end  a detail that changes second 0 ─ rewatch
```

A video that opens a question and does not answer it is rejected, however good the opening.

**Product claims use real footage only.** AI makes worlds and jokes, not evidence.

## 7. Learning

| Rhythm | What happens |
|---|---|
| Nightly | Videos scored at equal age against the account's own median; bandit updated; each hypothesis judged |
| Weekly | One-page review with one loss explained in detail; next week's experiments |
| Monthly | New hooks and formats added, two retired; search review; "would we still choose this?" |

A lesson becomes a rule only with at least 8 videos on each side, across 2 products, an interval that excludes zero, and Lior's approval. Rules expire after 60 days unless re-tested. The agent can propose changes to its own skills; it can never change its limits.

## 8. Money

### What a month could look like
One product, pets, Italy, 1,500 euro of ads a month (50 a day, after the starting monthly cap of 600 is raised), about 330 euro of assumed fixed costs. Before tax, and before legal, VAT and packaging services.

| Cost per sale | Orders | Profit, single item | Profit if 1 in 4 adds a second item | Cash to suppliers |
|---|---|---|---|---|
| 12 | 125 | 816 € | 1,312 € | 1,750 € |
| 16 | 94 | 143 € | 515 € | 1,312 € |
| 20 | 75 | −260 € | 37 € | 1,050 € |
| 25 | 60 | −583 € | −345 € | 840 € |

"One in four" is an assumption to test, not a forecast. The message is the size of the lever.

### Rules that protect the money
- Break-even for the example: 20.9 euro per sale, or a return of 2.3 on ad spend. The old rule accepted 1.5, which loses money.
- No sales after **twice** the break-even cost (about 42 euro): stop. The old limit would have stopped 39% of products that were exactly on target.
- Scale is only proposed after 8 sales with at least a 75% chance of being profitable, by at most 20%.
- A refill that costs 10 euro delivered must list near 29 euro to leave 8 euro after the 15% reduction. Sell multi-packs.

### Media cost
Video is not free. Quoted today: 0.75 credits for an image, 20 to 56 for an eight-second clip. The plan makes half the videos from stills and code, 40% from filmed samples, and uses AI video for one short shot at most. Daily cap: 120 credits. Lior's balance is 1.76 credits, so either top up or start with tiers A and B.

## 9. Customer claims

```
customer writes ─► case? ─► changed mind ─► return steps ─► refund, no questions
                      │
                      └─► damaged / wrong / missing ─► photo link ─► check
                                                                    │
                              ┌─────────────────────────────────────┤
                              ▼                                     ▼
                  settle with the customer              claim from the supplier
                  up to 50 € alone, above: card         same day, followed to the end
```

The two sides never wait for each other. By law the seller owes the refund, whether or not the supplier pays. Photos are for damaged or wrong items; a customer who simply changed their mind owes no reason and no photo. CJ Dropshipping offers an official disputes API; suppliers without one get a prepared email and reminders. The dashboard shows how much money came back.

## 10. The marketing team

One marketer, who thinks like an owner, and specialists he calls. Every step is a separate skill, so each can be judged and improved alone.

```
                         MARKETER  (Sunday)
        one limit → 10 to 15 moves → ranked in code → 3 chosen
                              │
                              ├──► MARKETING CRITIC (separate call, sees no reasoning)
                              ▼
                        one card for Lior
                              │
   ┌──────────────┬───────────┼─────────────┬───────────────┐
 pictures     competitors   people        leads          strategy
 photography  ad-thief      influencer    lead-gen       brand, offer, campaign,
 photo-qa     ad-remix      scout, deals  comment-to-dm  calendar, funnel,
                                          e-mail         retention, measurement
```

### Where the four agents come from, and what we changed
The ideas match a public set of four n8n agents: product photos, ad thief, influencer ads, social leads. Three of the originals would put the accounts at risk, so the idea stays and the method changes.

| Agent | Usual method | Problem | Ours |
|---|---|---|---|
| Product photos | A model redraws the product in a scene | In one 2026 test the best model kept the product right in 29% of tries | The model makes an empty scene. Code places the real product and checks the pixels |
| Ad thief | Downloads competitors' ads and swaps in your product | Copying; rejected ads | Official libraries, ranking by endurance, a teardown, then an original ad that must pass a similarity check |
| Influencer ads | An AI person speaks as a happy user | Deceptive; trade press reports account penalties | An openly artificial presenter explains; real creators give the proof, labelled |
| Social leads | Finds posts by keyword and answers automatically | X forbids it by name | We listen, make content from the questions, and write privately only to people who asked |

### How the marketer stays honest
- Moves are estimated in euro as a range and ranked by `core/priorities.py`, which leans to the low case. A guess may not claim more than a 30% chance.
- At most three moves a week, inside Lior's minutes and the budget. One slot is reserved for learning.
- Every estimate is compared with the result. The dashboard shows how often he was right.
- He cannot spend, change a price, open a market or approve himself.

He needs data. In the first weeks he works on position, offer and content; the weekly ranking starts to mean something after about three weeks of real numbers.

## 11. Stages and gates

| Stage | Length | Work | Gate to pass |
|---|---|---|---|
| 0. Foundation | Week 1 | Accounts, gateway, dashboard, phone approvals | A fake action is blocked, approved and logged correctly |
| 1. First voice | Week 2 | Pets store, waitlist page, first 5 videos, native check | Native speaker: "I would not notice it is foreign" |
| 2. Reach test | Weeks 3 to 4 | One post a day, pets and cleaning | After 15 posts, half the views come from Italy; if not, change channel |
| 3. Demand lab | Weeks 4 to 7 | Both stores, about 6 products | At least one product passes every signal in `policy.yaml` |
| 4. Open one door | When 3 passes | Italy legal checklist for **one** store, real test orders | All checklist items true; one order, refill, refund and claim completed end to end |
| 5. Paid tests | Then | Up to 2 at once, inside 600 euro a month | One product reaches "propose scale" |
| 6. Widen | Then | Greece, second paid product, fewer approvals | 30 days of profit after all costs |

Legal set-up can take longer than the software. Start the questions to the accountant in week 1.

### Autonomy grows with proof
| Level | The agent does alone | Earned by |
|---|---|---|
| 1 | Research, drafts, measurements | Start |
| 2 | Posts and waitlist pages | 10 approved in a row per store |
| 3 | Orders, small refunds, small claims | 20 handled without correction |
| 4 | Pausing ads | From the first paid day |
| Never | Starting or raising spend, opening a market, changing limits | |

The shipped `policy.yaml` asks before every post and page. After 10 approvals in a row, Lior changes those two lines from `ask` to `auto`. One card can approve a whole day of posts, so this stays inside five cards a day.

## 12. When to stop

Decided now, while nobody is attached to it:
- 90 posts in two stores and no product passes the signals: stop the stores, keep the content engine.
- 8 paid tests and none reaches "propose scale": stop paid ads.
- Reach in Italy stays under 20% on every channel: the organic route does not work from here. Decide between local creators and stopping.
- The total spent reaches the maximum Lior wrote in `MY_STEPS.md`: full stop and a review.

## 13. Main risks

| Risk | Early sign | Answer |
|---|---|---|
| Cost per sale above break-even | First two paid tests | Second item, refills, higher price; otherwise stop |
| Content reaches the wrong country | After 15 posts | Publisher skill, step by step |
| Content looks machine-made | Hold falls, comments say "AI" | More filmed footage, fewer AI shots |
| Payment or ad account frozen | Disputes near 0.7%, late parcels | Pause product, second gateway ready, honest delivery times |
| VAT or product rules missed | Open checklist items | Selling is technically impossible until closed |
| The agent drifts | Confidence does not match outcomes | Calibration on the dashboard, rollback, kill switch |
| Photo differs from the real product | Returns "not as described" | Pixel check, real photos for use and scale |
| A message or an ad breaks a platform rule | Warnings, blocks, rejected ads | Limits in code, approval first, stop at the first warning |
| Lior has no time | Cards expire | Five a day at most; silence never spends money |
