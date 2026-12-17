---
name: influencer-ads
description: Makes person-led product ads, either with an openly artificial AI presenter or with real creators' footage. Use when a product needs a face, a voice or a demonstration by a person.
---

# Influencer ads

Two separate routes. Choose on purpose.

| | AI presenter | Real creator |
|---|---|---|
| Good for | Explaining, jokes, a recurring brand character, many languages | Trust, real use, animals, comments |
| May say | What the product is and what our footage shows | What they truly experienced |
| May never say | "I use it", "my dog loves it", "it changed my life" | Anything we wrote as if it were their own experience |
| Cost | Generation credits | Sample plus a fee, in `creator_deals` |
| Label | AI label, always | Advertising label, always |

**Default: real creators for proof, the AI presenter for explanation.**

## Route A: the AI presenter
1. One invented adult character per store, made once, reused. Clearly a character: a name, a job in the brand, a running joke. Not modelled on a real person, not a customer, not an expert.
2. It introduces itself as artificial in the profile, and the platform's AI label is on.
3. Script through `hook-lab` and `video-script`. Two to six seconds of presenter, then **real footage of the product**. The presenter never holds or uses a generated version of our product.
4. Voices and lips: the local language, checked by the native speaker. Wrong rhythm is the first thing people notice.
5. Cost quote first. A few seconds of presenter over filmed footage is far cheaper than a whole generated ad.

Ideas that suit a character better than a person: the disappointed vacuum cleaner, a deadpan inspector of sofa gaps, a weather presenter for cat hair.

## Route B: real creators
`creator-scout` finds them, `creator-deals` handles brief, rights and label. Then:
1. Take their best organic clip, uncut, as version one.
2. Make two more from the same material: another opening, another length. Their words stay in their order and meaning.
3. Run it as a partnership ad from the creator's account, with their permission code. Creator-style ads without that label are treated as deceptive by Meta, according to trade press; check the current policy before the first one.

## What goes into the gateway
`presenter: none | ai | creator`, `presenter_label_set`, and for creators `rights_valid` (contract and platform permission both cover today). Missing means denied.

## Judge
Compare with a hands-only ad of the same product on **contribution per 1,000 views**. A face can raise views and lower sales. Keep the face only where it earns its cost.
