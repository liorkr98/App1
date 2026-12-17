---
name: product-gate
description: Decides whether a candidate product may enter testing, using supplier facts, unit economics and category rules. Use before any page, image or video is made for a product.
---

# Product gate

Cheap to reject here, expensive to reject later. All arithmetic runs in `core/economics.py`. Never calculate money in prose.

## Gate 1: category
Check the store's `never` list. Any match rejects. Then:
- **Pet treats**: made in the EU, shipped from the EU, by a registered feed business, with the registration on file. Otherwise reject.
- **Anything that touches food, bowls included**: declaration of compliance on file. Nylon (polyamide) or melamine items from China need a declaration for every shipment, so reject them by default.
- **Anything sized, electrical, breakable or medical**: reject.

## Gate 2: supplier
| Fact | Needed |
|---|---|
| Ships from | Inside the EU for EU markets |
| Transit | 7 days or less quoted; later replaced by our own measurements |
| Rating and orders | 4.7 and 1,000 orders, or a sample that passed |
| Safety contact | Name and address of the EU responsible person |
| Media rights | Written permission to use their footage, or we film our own |
| Returns | An EU address |
| Invoice and VAT | Who sells to whom, from which country, in writing |

Unknown is not "yes". An unknown goes on the question list for the supplier.

## Gate 3: money
1. Build an `Offer` with the market's VAT, the location fee and the store's refund rate.
2. Expected CPA: our own measured number when there is one; otherwise `default_expected_cpa`.
3. `gate(offer, expected_cpa, min_profit)` must pass.
4. Run it again with CPA 40% worse. Report both. If the second is deeply negative, say so on the card.

## Gate 4: order value
One ad cost can pay for more than one item. For every product define:
- **Second item in the same order** at `second_item_discount`. Usually the largest lever we have.
- **Refill**, if one exists. Returning buyers who are logged in get `returning_buyer_discount` on the same item, automatically.
- Each discounted item must still contribute `min_contribution_of_discounted_item`. In practice a refill that costs 10 euro delivered needs a list price near 29, so sell refills as multi-packs.

A product with a natural refill beats an equal product without one.

## Output
`pass | reject | need_info`, the numbers from code, the weakest assumption, and the one question whose answer would change the result.
