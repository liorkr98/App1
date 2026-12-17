---
name: pricing
description: Sets the first price of a product, decides when and how a price may change, and checks every price shown against cost, competitors and EU price rules. Use before a product page goes to buy mode, before any discount, and when profit per order is thin.
---

# Pricing

Price is the strongest lever on profit and the easiest to get wrong in prose. Code computes; this skill decides what to ask code.

## The first price
1. **Floor, from code.** `core/economics.py` with delivered cost, VAT, fees, expected refunds and the expected cost per sale. The floor leaves `min_profit_per_order` from `policy.yaml`. Never below it.
2. **Range, from the market.** The prices of the same problem solved in this market, in the local language: marketplaces, local shops, the competitors from `ad-thief`. Note delivery cost and days beside each. Record links and dates.
3. **Value, from the buyer.** What `customer-voice` says it costs them today: the hours, the replaced sofa cover, the groomer.
4. **Pick a point** inside the range and above the floor. Below the market's middle only when we can say why we are cheaper.
5. **Endings** follow local habit. Look at ten local shops in the category and copy their endings, not ours.

A product whose floor is above the market's range fails `product-gate`. Do not rescue it with a hope.

## Changes
- Test price across whole weeks or between markets, never by showing different people different prices at the same moment.
- One change at a time, with the stop rule written first. Judge by **contribution per visitor**, not orders.
- A raise needs no announcement. A cut needs the reference rule below.

## EU price rules
- Any announced reduction shows as the earlier price the **lowest price of the last 30 days**. Code keeps the price history; read it from there.
- No crossed-out "recommended" price we never charged. No "was" price invented for a launch.
- The returning-buyer price is described openly to everyone, as in `landing-page`.
- Shown prices include VAT. Delivery cost is visible before checkout.

## Bundles and refills
Multi-packs are priced so each refill still leaves `min_contribution_of_discounted_item` after the returning-buyer reduction. Code checks the worst case: the returning price on the bundle, with the second-item offer off, because discounts never stack.

## Ask Lior
Every first price and every change goes to a decision card, with: the floor, the market range with links, the proposed price, contribution per order at the expected cost per sale and at 40% worse.

## Output
Floor · market range with sources · proposed price and ending · contribution per order now and if ads are 40% worse · the test and its stop rule · what we do not know.
