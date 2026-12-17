---
name: google-shopping
description: Gets products into Google's free shopping listings through Merchant Center, keeps the feed accurate, and later prepares Shopping ads within the caps. Use when a market moves to buy mode, when Merchant Center reports a problem, and monthly for the feed review.
---

# Google shopping

People who search for a product are further along than people who scroll. Free listings cost nothing but care, so they come before paid search.

## Order
1. **Free listings** in the market's Merchant Center, through the official Shopify Google channel. Only for products in buy mode.
2. **Shopping ads**, later, only through `paid-ads`, inside the same caps and with Lior's approval for every start.

Never list a waitlist product as available.

## The feed is the ad
| Field | Rule |
|---|---|
| Title | What it is, for whom, the key fact, in the local language. Search words first. No promotional text |
| Description | Plain facts, the same claims `compliance` allowed on the page |
| Image | A product photo that passed `photo-qa`, plain background for the main image. No text on it |
| Price and delivery | Exactly what the page and checkout show, VAT included |
| Returns | Our real policy |
| Identifiers | Real identifiers if the supplier provides them. Never invented |

AI images carry the metadata that Merchant Center requires, as in `seo`.

## What suspends accounts
Mismatched price or stock, missing contact details or returns policy on the site, claims the site cannot back, and a business identity that differs between the site, the feed and the payment account. Check all of these before the first submission.

## When Merchant Center reports a problem
1. Read the exact message. Fix the data, not the wording around it.
2. Fix it once, everywhere: the page, the feed and the checkout.
3. Request review only after the fix is live. Do not resubmit unchanged.
4. A warning about the account itself goes to `platform-incident` and a card to Lior.

## Measure
Impressions, clicks and orders per product from free listings, using the link code from `measurement`. Searches that bring clicks but no orders point to a title promising the wrong thing.

## Output
Products listed and their status · problems with the fix · the top search terms · titles to rewrite.
