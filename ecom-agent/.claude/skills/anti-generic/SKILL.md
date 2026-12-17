---
name: anti-generic
description: Gate and method that keeps videos, images, pages and text from looking machine-made or repeating earlier work. Use at the start of every creative task and again before anything is marked ready.
---

# Anti-generic

Generic work comes from taking the most likely choice at every step. This skill removes the likely choice and then checks the result with code.

## Every creative has a genome
`hook` + `format` + `law` + `setting` + `emotion` + `proof`

- `hook`, `format`, `law` come from `creative/*.yaml`, picked by `core/bandit.py`.
- `setting`: a specific real place. "Third-floor kitchen, window on the courtyard, 7 in the morning". Never "modern kitchen".
- `emotion`: the feeling at the payoff. One of: relief, delight, pride, mischief, tenderness, disgust-then-calm, recognition, awe at a tiny thing.
- `proof`: what makes it believable. One of: uncut shot, side by side, repeated test, measurement, real comment, visible wear, honest limit.

Run `core.novelty.check(candidate, last_24)`. **A failed check cannot be argued with.** Change at least two genes and try again.

## The method
1. **Write the cliché first.** One paragraph: the video any brand would make for this product. This is now the forbidden zone.
2. **List its eight defaults**: light, room, person, first line, music, camera, colour, ending. Break at least five on purpose.
3. **Apply the law literally.** If the law is `no_cuts`, there are no cuts. A law that can be ignored did nothing.
4. **Add two true details** that only someone who owns this problem would know. Take them from evidence rows, not imagination.
5. **Swap test.** Put a competitor's product in. If it still works, start again.
6. **Mute and blur.** Sound off and the frame blurred to shapes: would you still tell it apart from the last five posts?

## Tells to remove
**Text:** "Say goodbye to", "Introducing", "elevate", "effortless", "seamless", "must-have", "revolutionary", "designed with X in mind", "not just X, it's Y", three adjectives in a row, an emoji as a bullet, an exclamation mark doing the work of a fact.

**Picture:** beige kitchen, marble island, perfect hands, golden-hour glow on everything, shallow focus everywhere, a smile at the product, floating particles, product centred on a gradient, dogs that look airbrushed.

**Video:** slow push-in on every shot, equal-length cuts, whoosh on every caption, word-by-word yellow captions, the same voice twice in a row.

**Pages:** three icon cards under a hero, "Why choose us", "Trusted by thousands", a countdown timer, stock review stars.

## Deliberate waste
One creative in five ignores all learnings and only follows its law (`explore` in the bandit). Never cut this to save money. It is where the next winner comes from.

## Output
`genome, cliche_avoided, defaults_broken[5+], true_details[2], novelty_result, swap_test: pass|fail`.
