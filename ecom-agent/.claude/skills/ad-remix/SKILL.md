---
name: ad-remix
description: Turns the lesson of a competitor's ad into an original ad for our product, with our own footage, words and setting. Use after ad-thief has produced a teardown.
---

# Ad remix

## What may travel and what may not
| Travels | Stays with them |
|---|---|
| The mechanism: "a test settles an argument" | Footage, stills, voice, music |
| The order: problem, failed fix, reveal | Script lines and captions, also in translation |
| The objection it answers | Characters, sets, distinctive design |
| The length and the pace | Brand, name, look and feel |

Feeding their image or video into a generator and swapping the product is copying, even when every pixel is new. Do not do it.

## Steps
1. Write the lesson in one sentence **without** naming their product, people or setting. "Viewers stay when the pet, not the owner, gives the verdict." If that is impossible, there is no lesson, only an ad.
2. Close the teardown. Work from the sentence alone.
3. Bring our own truth: a phrase from our customers, footage of our sample, a local place.
4. Change at least four of the six genes. Genes come from `core/bandit.py`, and a competitor's gene counts as one that was already used.
5. Do one thing better: more honest proof, the complaint their buyers repeat, the group they ignore.
6. Run `hook-lab`, `video-script` and `novelty` as for any creative.
7. Run `core/ad_radar.remix_allowed(ours, theirs)`. At most two shared genes, less than 10% word overlap in the same language, our own media listed. The gateway refuses an ad with a `source_ad_id` and no `remix_passed`.

## Test it fairly
Publish the remix beside an idea that came only from our customers. If borrowed lessons do not beat our own over 8 and 8 videos, spend less time on competitors. `learning-loop` keeps the score.

## Output
Lesson, our concept, genes kept and changed, what we do better, remix result, hypothesis.
