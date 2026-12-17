# Research notes

Checked on 17 December 2026. **Re-check anything marked "drifts" before building on it.**
Confidence: **A** official source or peer-reviewed study · **B** large industry dataset or good trade press · **C** vendor blog, community or our own estimate.

## 1. What platforms allow an agent to do

| Fact | Effect on the design | Conf. |
|---|---|---|
| TikTok: posts from an app that has not passed its audit stay private. The audit refuses tools made for uploading to accounts you or your team manage [1] | Our own TikTok uploader is not possible. Use an audited scheduling service, or one tap by Lior | A, drifts |
| TikTok: about 15 API posts per account per day, shared by all tools [1] | Far above our cadence | A |
| Instagram: 100 API posts per account in 24 h; Standard Access is enough for accounts you own or manage [2][3] | Fully automatic publishing is realistic | A, drifts |
| Facebook Page Reels: 30 API posts in 24 h [4] | Same app | A |
| YouTube: uploads from an unaudited API project are locked private, with no appeal [5][6] | Request the audit early, upload by hand until then | A |
| Pinterest: pins made with Trial access are visible only to their creator. Standard access needs a demo video [7][8] | Apply in week 1 | A |
| TikTok's feed favours creators from the viewer's region [9]. How strongly an Israeli account is limited is not documented | Measure after 15 posts; do not fake location | A for the rule, C for the size |
| Instagram stops recommending accounts that mostly post unoriginal content, judged over 30 days [10] | Original work only | A |
| TikTok requires labels on realistic AI content and lets viewers see less of it [11] | Label it; keep AI shots few | A |
| Meta Ad Library API returns commercial ads that reached the EU [52] | Competition check works for EU markets only | A |
| Google Trends API is an application-only alpha [12] | Apply; manual export until accepted | A, drifts |

## 2. What holds attention

| Finding | How we use it | Conf. |
|---|---|---|
| 8,977 headline tests: medium concreteness wins. Too vague and too specific both lose [13] | Name the object, hide the outcome | A, but headlines from one US site, 2013 to 2015 |
| Video ads: surprise concentrates attention, growth in joy keeps viewers [14] | Surprise first, small rewards after | A, lab study |
| Long brand display makes people leave; short pulses do not [15] | Brand once, briefly | A, TV ads |
| More than 30,000 tests: simpler wording gets more engagement [16] | Short common words | A |
| TikTok: about 90% of ad recall is captured in six seconds [17] | Fight for the first seconds | B, platform's own data |
| TikTok: ads of 21 to 34 seconds converted far better in its analysis [18] | Starting length, then our data | B, correlation, older |
| Meta groups near-identical ads together, so variations add little [19] | Different concepts, not new backgrounds | B; the exact mechanism is disputed |
| Instagram's head names watch time, sends per reach and likes per reach as leading signals [20] | Measure shares, not only likes | B |

There is no reliable public study that proves a hook formula. The decks are hypotheses. Our own numbers decide.

## 3. Advertising cost and which store goes first

Medians across brands using Triple Whale, 1 December 2025 to 30 November 2026 [21]. These are established brands.

| Category | CPM | CTR | Conversion | Order value | ROAS |
|---|---|---|---|---|---|
| Pets and animals | $17.24 | 2.45% | 1.60% | $61.57 | 1.57 |
| Home and garden | $15.20 | 2.48% | 1.22% | $116.16 | 2.30 |
| All industries | $15.72 | 2.48% | 1.51% | $74.62 | 1.88 |

Home and Garden stands in for the cleaning and organisation store.

- Pet supplies were among the least returned categories at a large Swiss shop: 1.2%. Dog clothing 11%, cat flaps 5% [22]. Conf. B, one retailer.
- Italy: cash on delivery about 4% of online payments, cards and wallets about a third each [23]. Conf. B.
- Greece: 85.6% of online shops offer cash on delivery [24]. That is shops offering it, not orders paid with it. Conf. B.
- Meta adds 5% to spend in Austria and 3% in Italy, Spain and France since 1 July 2026 [25]. Conf. A.
- Meta's learning phase ends near 50 conversions per ad set in 7 days [26]. Conf. B.
- Success rates for dropshipping are quoted from 1 to 5% up to 10 to 20% [27][28]. Both come from sellers of tools. Conf. C.

## 4. Shop, refills and claims

- Shopify: with an outside payment gateway, orders are charged in the store's base currency [29], and the Basic plan adds 2% [30]. Conf. A.
- Automatic discounts can be limited to customer segments, without a code, since August 2025; API version 2025-10 or later [31][32]. Conf. A.
- Shopify AI Toolkit gives Claude Code current API documentation and validation [33]. Use it for reading and validation; keep live changes in our gateway.
- CJ Dropshipping has a disputes API for creating and following claims [34]. Its time limits could not be read on the day of research, so record them per supplier before the first order. Conf. A for the API.
- Importing processed pet food needs registration as a feed business operator, and animal products may only come from approved countries [35]. So treats come from EU makers only.
- Nylon and melamine items that touch food, such as bowls, from China needs a declaration with every shipment [36].

## 5. Law that changes the plan

| Rule | Source | Conf. |
|---|---|---|
| Online withdrawal function, since 19 June 2026, also for sellers outside the EU | [37] | A/B |
| EU responsible person for consumer products | [38] | B |
| Packaging regulation since 12 August 2026; small-seller relief still debated | [39] | B, drifts |
| A seller not established in the dispatch country needs a VAT registration there | [40] | B, confirm with an accountant |
| Goods already in an EU warehouse are outside the import scheme | [41] | A |
| Refund within 14 days of withdrawal, no reason needed; two-year guarantee from the seller | [42] | A |
| Transparency duties for AI content since 2 August 2026 | [43] | A/B |
| Fake reviews are banned outright; fake countdowns are named as a deceptive pattern | [44][45] | A |

## 6. Search

- Google calls mass-made pages of little value "scaled content abuse", and treats doorway pages as spam [46].
- AI images for Merchant Center need IPTC `TrainedAlgorithmicMedia` metadata [47].

## 7. Running Claude Code unattended

- `claude -p` runs without a person, can return JSON against a schema, and can deny anything that would need a prompt [48].
- `--bare` ignores a Claude plan login and needs an API key [48]. Do not use it if the agent should run on the plan.
- Today `claude -p` still counts against the plan's normal limits; a separate credit was announced and paused [49]. Anthropic recommends an API key for production automation. Drifts.
- Skills live in `.claude/skills/<name>/SKILL.md`; keep each under 500 lines [50].

## 8. Generation cost

Quoted from Lior's Higgsfield workspace on 17 December 2026: image 0.75 credits; Marketing Studio product shot 1.6; eight-second vertical clip 20 credits (`magi_2`) or 56 (default model). Balance that day: 1.76 credits.

## 9. Photos, competitors, creators and messages

| Fact | Effect on the design | Conf. |
|---|---|---|
| Photoroom tested 850 fashion and accessory items in July 2026. The best image models kept the product fully correct in 25 to 29% of tries. Logos and text, missing parts and patterns failed most [51] | The model never draws our product | C, vendor study, fashion only |
| Meta Ad Library API: commercial ads are available when they reached the EU, with start date and EU reach, for one year. No spend and no impressions for them [52][53][54] | Rank by endurance, reach and variants; say "longest-running" | A, fields drift |
| The public "ad thief" workflow downloads the competitor's creative and rebuilds it [55] | We take the lesson only | B |
| Instagram private replies: one per comment, within 7 days; afterwards only within 24 hours of the person's answer [56] | Limits in `policy.yaml` | A, drifts |
| Serving the general public needs Advanced Access for comment and messaging permissions [56] | Ask early; drafts until then | A |
| X: automated replies from keyword searches alone are not permitted; automated messages need prior consent [57] | No reply bot | A |
| Trade press reports that Meta treats creator-style ads without its partnership label as deceptive [58] | Label always | C, confirm with Meta |
| Partnership ads need the creator's permission or code, which can be withdrawn. Meta reports 19% lower cost per action on average [59][60] | Contract and permission tracked separately | A for the rule, C for the result |
| Italy: paid content carries words such as "Pubblicità" or "ADV" with the brand; gifts are disclosed too; the platform's tag alone is not enough [61][62] | Label text in every deal | A/B, have it confirmed |

Detecting a change of one percentage point takes thousands of visitors. From 1.6% to 2.0% conversion: about 17,500 per version at 80% power, computed in `core/funnel.py`. A small shop should make large changes and compare whole weeks.

## Sources
1. https://developers.tiktok.com/doc/content-sharing-guidelines
2. https://developers.facebook.com/documentation/instagram-platform/content-publishing.md
3. https://developers.facebook.com/documentation/instagram-platform/overview
4. https://developers.facebook.com/documentation/video-api/guides/reels-publishing
5. https://developers.google.com/youtube/v3/docs/videos/insert
6. https://support.google.com/youtube/answer/7300965
7. https://developers.pinterest.com/docs/key-concepts/access-tiers/
8. https://www.upload-post.com/pinterest-api/
9. https://www.tiktok.com/transparency/recommendation-system/
10. https://creators.instagram.com/blog/rewarding-original-creators-on-instagram
11. https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content
12. https://developers.google.com/search/apis/trends
13. https://pmc.ncbi.nlm.nih.gov/articles/PMC11704130/
14. https://research.tilburguniversity.edu/en/publications/emotion-induced-engagement-in-internet-video-ads/
15. https://www.library.hbs.edu/working-knowledge/improving-brand-recognition-in-tv-ads
16. https://www.hks.harvard.edu/faculty-research/policy-topics/media/readers-prefer-simpler-headlines-unless-they-are-journalists
17. https://ads.tiktok.com/business/en-US/blog/creative-best-practices-top-performing-ads
18. https://ads.tiktok.com/business/en-US/blog/creative-that-drives-conversions
19. https://searchengineland.com/meta-ads-creative-diversity-485751
20. https://creatorflow.so/blog/instagram-algorithm/
21. https://www.triplewhale.com/blog/facebook-ads-benchmarks
22. https://globalpetindustry.com/news/pet-supplies-among-least-returned-e-commerce-categories-in-switzerland/
23. https://cross-border-magazine.com/e%e2%80%91commerce-payment-italy-2025/
24. https://paymentsindustryintelligence.com/cash-on-delivery-a-continent-divided-by-payment-preferences/
25. https://www.socialmediatoday.com/news/meta-hikes-ad-prices-in-6-countries/814391/
26. https://lebesgue.io/blog/facebook-ads-learning-phase/
27. https://trueprofit.io/blog/dropshipping-success-rate
28. https://startups.co.uk/websites/dropshipping-success-rates
29. https://help.shopify.com/en/manual/markets/pricing/limitations
30. https://help.shopify.com/en/manual/markets/pricing/fees
31. https://changelog.shopify.com/posts/customer-eligibility-for-automatic-discounts
32. https://shopify.dev/changelog/posts/discount-eligibility-management
33. https://shopify.dev/docs/apps/build/ai-toolkit
34. https://developers.cjdropshipping.com/en/api/api2/api/dispute.html
35. https://jordbruksverket.se/languages/english/swedish-board-of-agriculture/animals/feed-and-animal-products/trade-with-products-from-animals-with-countries-outside-and-inside-the-eu
36. https://food.ec.europa.eu/system/files/2022-12/cs_fcm_legis_china_guidelines_kitchenware-tableware.pdf
37. https://www.crowell.com/en/insights/client-alerts/from-checkout-to-opt-out-the-eu-withdrawal-button-is-here-what-e-commerce-businesses-need-to-know
38. https://euverify.com/?p=10207
39. https://www.packaging-gateway.com/features/eu-packaging-rules-increase-compliance-burden-for-cross-border-sellers/
40. https://marosavat.com/vat-news/vat-rules-for-dropshipping-and-e-commerce-in-eu
41. https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en
42. https://op.europa.eu/webpub/grow/factsheets/shopping-online/en
43. https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force
44. https://eur-lex.europa.eu/summary/EN/legissum:l32011
45. https://europa.eu/youreurope/citizens/consumers/unfair-treatment/unfair-commercial-practices/index_ga.htm
46. https://developers.google.com/search/docs/essentials/spam-policies
47. https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
48. https://code.claude.com/docs/en/headless.md
49. https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
50. https://code.claude.com/docs/en/skills
51. https://www.photoroom.com/blog/fidelity-gap-ai-product-photography
52. https://www.shortsintel.com/guides/meta-ad-library-api.md
53. https://transparency.meta.com/researchtools/ad-library-tools
54. https://developers.facebook.com/docs/graph-api/reference/archived-ad/
55. https://aitools.inc/learn/the-facebook-ad-thief-clone-competitor-ads-with-ai-n8n-nano-banana
56. https://developers.facebook.com/docs/messenger-platform/instagram/features/private-replies/
57. https://help.x.com/en/rules-and-policies/x-automation
58. https://www.contentgrip.com/meta-branded-content-rules-update/
59. https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/partnership-ads/ads-creation
60. https://www.socialync.io/blog/meta-partnership-ads-guide-for-brands-2026
61. https://www.agcom.it/sites/default/files/media/allegato/2026/Allegato_B_operativo_influencer.pdf
62. https://merlin.obs.coe.int/article/10529
