---
name: offer-design
description: Builds and tests the offer itself, such as bundles, quantities, guarantees, prices, delivery and the reason to buy now, with profit checked in code. Use when clicks do not become orders or profit per order is thin.
---

# Offer design

People compare the offer with doing nothing. Make the decision easy; do not simply make it cheaper.

## Build it in this order
1. **The result** the buyer wants, in their words.
2. **The unit**: what is a complete solution? Often a tool plus refills for three months, not one piece.
3. **Remove a fear.** Size, "does it work on my sofa", delivery, returns. One fear, one answer.
4. **A reason to own two**: the car, the second bathroom, a neighbour with a cat.
5. **A true reason to act now**: season, the next dispatch day, a refill running out. No invented deadline.
6. **Price last.**

## Forms worth testing
| Form | Good when | Danger |
|---|---|---|
| Starter set | The product needs consumables | Looks expensive without a cost per month |
| Second item at 30% off | It has a second place or person | Margin |
| Choose one, two or three | Use differs by home size | Too much choice. Three at most |
| Keep-it guarantee | Cheap item, costly return | Abuse. Watch repeat claims |
| Free delivery above a sum | Orders sit just under it | Must be just above the common order |
| Gift with refill | Return rate is low | Adds handling |

## Check in code
Run `core/economics.py` for every version, with delivery, fees, VAT and expected returns. Show **contribution per visitor** = conversion × contribution per order. A 30% reduction needs far more orders, and code says how many more.

## Price tests
Test price across time or between markets, never by showing different people different prices at the same moment. No personalised prices except the refill price, which is open to everyone who buys again.
Before any discount, check the lowest price of the last 30 days; that is the reference price allowed in the EU.

## Output
Three offers: safe, bold, strange. For each: what the customer gets, the fear it removes, contribution per order, conversion needed to beat today, how to test it, what would make us stop.
