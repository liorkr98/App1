---
name: photo-qa
description: Inspects finished product photos as a strict outsider and returns pass, fix or reject with the exact fault. Use after product-photography and before any image is published or placed on a page.
---

# Photo QA

Run this in a separate call from the one that made the image. Input: the final file, the source photo, the product facts. No prompt, no story about the intention.

## Reject at once
- `fidelity_passed` is missing or false.
- Colour, number of parts, text or proportions differ from the source photo.
- The scene suggests something the product does not do, include or fit.
- A person or animal has wrong anatomy, or the animal looks stressed.
- A brand, logo or artwork of somebody else is visible.

## Then look, in this order
1. **Two-second test.** What is it, and how big? If unclear: fix.
2. **Shadow and light.** Same side on product and scene? Does it stand, or float?
3. **Edge.** Halo, hard cut, missing bristles.
4. **Perspective.** Does the horizon agree with the product's angle?
5. **Country.** Would a local believe this room? Sockets, taps, windows, packaging.
6. **Sameness.** Put it beside the last twelve. Same light, angle and crop as three others: fix.
7. **Phone.** View at 390 px. Is the product still the first thing seen?

## Output
`pass | fix | reject`, the fault, where in the frame, and the one change that repairs it. Two failed repairs: ask for a real photo instead.
