---
name: landing-page
description: Builds and improves Shopify product pages, waitlist pages, second-item offers and returning-buyer prices. Use for any page a visitor can open.
---

# Landing page

## One product, inside a real store
Every video leads to a page about **one** product: no menu of other goods, no distraction, checkout on the spot. The page lives in the niche store, under its name and domain, because refills, returning prices, support and trust need a shop that still exists next month. The logo leads to the store; nothing else competes with the button. No throw-away domains.

## Two modes
**Waitlist** (market stage `test`): the product is honestly "not available here yet". The button says "Tell me when it arrives". Ask one extra question: how would you prefer to pay? Email consent is explicit and unticked. Never show a price with a buy button that cannot be used.

**Buy** (market stage `sell`): only after the full sell checklist.

## Continue the video
The visitor arrives with an open question. The first screen shows **the same object, the same room, the same words** as the video that sent them. One page can have several first screens, chosen by the link parameter. Everything below stays identical.

## Order of the page
1. The moment from the video, and the result in one plain sentence.
2. Proof: the uncut clip.
3. Price, delivery days, returns. Above the fold on a phone.
4. Second item offer (below).
5. The three real objections from `customer-voice`, answered with pictures.
6. What it does not do, and who should skip it.
7. Size next to a common object. What is in the box.
8. Who we are: the real company, address and contact.

Do not add sections because pages usually have them.

## Second item, same order
Default test: "One for you, one for ___" with the second at `second_item_discount`. Name a reason to own two: the car, the other bathroom, a friend with a cat. Test against 20% and against no offer. Judge by **contribution per visitor**, never by order size alone.

## Returning-buyer price, automatic, no code
For refill items and treats. A logged-in customer who bought the item before gets it cheaper.

Shopify set-up, native since August 2025, Admin API 2025-10 or later:
1. One customer segment per refill item: customers who purchased that product.
2. One **automatic** product discount on that same item, with its eligibility `context` limited to that segment. No code.
3. Combination rules off, so it never stacks with the second-item offer.
4. Use customer accounts with the one-time email code, so logging in takes seconds. The order-confirmation and refill emails link straight to the logged-in refill page.
5. The theme reads the customer's purchase list and shows "Your price" next to the normal price. The native discount only becomes visible in cart and checkout, so without this step buyers will not notice it.
6. Show everyone the line "Buy it again and it costs less". A benefit nobody knows about does not bring anyone back.

Test with four accounts: never bought, bought this item, bought another item, guest using a known email. Check Shopify's current limit on active automatic discounts before creating many.

Time the reminder from **measured** use-up time. Start with a guess, then replace it with real reorder gaps. Marketing email needs consent.

## Honest selling
No fake timers, stock counts, reviews or crossed-out prices. A crossed-out price must be the lowest price of the last 30 days. Show the EU withdrawal function where it is easy to find.

## Speed
Largest element visible in under 2.5 seconds on a mid-range phone with mobile data. No app that slows the page without a measured gain.

## Pictures
Only photos that passed `product-photography` and `photo-qa`. The scale and "in the box" shots are required.

## Tests
`funnel-doctor` names the leak, `offer-design` supplies the offer. One change at a time, one question per test, the stop rule written first. `core/funnel.visitors_needed` says how many visitors per version the test needs. Below that, and always below 300, the result is "unknown".
