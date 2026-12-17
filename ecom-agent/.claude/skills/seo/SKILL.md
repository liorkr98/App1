---
name: seo
description: Plans, builds, checks and prunes pages for Google and AI search in each language without breaking spam rules. Use for keyword research, page creation, technical checks and the monthly search review.
---

# SEO

Search is the slow, compounding channel. Expect months, not weeks. Do not let it delay video tests.

## The rule that shapes everything
Google treats **many pages made mainly to rank, with little value for the reader, as spam**, no matter who or what wrote them. Doorway pages are spam too. So we make few pages and make them deserve to exist. `pages_per_week` is a hard cap.

## A page may be indexable only if it has three of these
- Our own photos or test footage
- A measurement we made, with the method
- Answers to questions taken from real local customers
- A comparison that names who should buy the other thing
- Local facts that the English page lacks
- A useful tool, size guide or checklist

Fewer than three: keep it live for ads and social, set `noindex`.

## Keyword research, from scratch per language
1. Begin with the problem words from `customer-voice`. Translated keywords are usually wrong.
2. Collect suggestions, related questions and, once live, Search Console queries.
3. Look at the first results page yourself. What type of page wins? Shops, guides, videos, marketplaces? If marketplaces own it, pick a narrower problem.
4. Sort by intent:

| Intent | Page |
|---|---|
| Has the problem, no idea of a solution | Guide |
| Comparing ways to solve it | Comparison |
| Wants this kind of product | Category |
| Wants this product | Product |

One intent, one page. Two pages competing for the same search get merged.

## Structure per store
Five to eight guides around the store's subject, each linking to the category and product it really supports, and back. A visitor should reach any product in three clicks.

## Technical checklist
- One domain per store with a folder per language through Shopify Markets. `hreflang` pairs point both ways and include `x-default`. Each language page is canonical to itself.
- Page text really is in the local language: titles, buttons, alt text, policies.
- Structured data: `Product` and `Offer` with price, currency and availability, shipping details, return policy. `Organization` with the real company. **Review markup only for real reviews shown on the page.**
- Merchant Center: price, stock, shipping and returns match the page exactly. Business identity is consistent everywhere. Mismatches are a common cause of suspension.
- AI images carry IPTC metadata.
- Product videos sit on the page with `VideoObject` data and a transcript.
- Unavailable or waitlist items are marked truthfully.
- No filter or tag pages in the index. Clean sitemap. No redirect chains.

## AI answers
The same basics help here: complete product data, plain factual sentences, a clear answer near the top, original numbers, a named company. Do not buy "AI optimisation" tricks.

## Monthly review
| Finding | Action |
|---|---|
| Impressions, few clicks | Rewrite title and description with the buyer's words |
| Position 8 to 20 | Add the missing proof or answer, add internal links |
| Clicks, no signups | The intent is wrong; change the page, not the button |
| No impressions after 90 days | Improve, merge or remove |

Report what changed, what we did last month and whether it worked.
