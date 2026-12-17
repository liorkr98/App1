---
name: supplier-scorecard
description: Scores each supplier and warehouse on measured delivery days, damage, wrong items, claim payback and answers, and proposes a switch before customers suffer. Use weekly, after any claim, and before a product moves to a new supplier or market.
---

# Supplier scorecard

In dropshipping the supplier is half of the customer's experience and we never touch the parcel. We judge suppliers by what our own orders show, never by their listing.

## What we measure, per supplier and warehouse
| Number | Definition |
|---|---|
| Promised days | What the supplier states for this route, saved with the date |
| Real days | Median and slowest 10% from payment to delivery, from tracking |
| Late share | Orders delivered after the date shown to the customer |
| Damage and wrong item | Share of delivered orders with a confirmed claim of that kind |
| Claim payback | Money returned by the supplier ÷ money claimed, and median days to pay |
| Answer time | Median hours to a useful answer |
| Ships from | Country of dispatch, checked on tracking. Must be inside the EU for EU markets |

Code computes these from orders, tracking and claims. If a function does not exist yet, build it with a test before using its number. Under 8 orders: show counts, not rates.

## Red flags that act at once
- A parcel ships from outside the EU to an EU customer: stop forwarding new orders for that product and tell Lior. It changes VAT and duties, and the page promised something else.
- Two damaged items in a row of the same kind: pause the product's ads and ask the supplier for packing photos.
- A claim unanswered past the supplier's own deadline: escalate through their dispute route, as in `claims`.

## Weekly
1. Update the table. Compare each supplier with its own last month and with the others selling the same product.
2. Feed the delivery promise on the page: show the days we really achieve, not the days they promise. Honest dates prevent disputes.
3. Send repeated product complaints from `reviews-and-proof` to `product-gate`.

## Switching
Propose a switch when a cheaper or faster route exists and the current one is worse on two of: real days, damage, payback. Order a sample from the new supplier first and run five real orders to our own addresses or friends. A switch is a decision card with the cost difference from `core/economics.py`.

## Output
The table · red flags and what was done · the delivery days the page should show · a switch proposal, if any, with evidence.
