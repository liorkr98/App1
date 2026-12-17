---
name: product-photography
description: Produces studio, lifestyle, scale and detail photos of a product in which the product itself stays exactly real. Use whenever a page, ad, pin, carousel or marketplace feed needs a picture that shows the product.
---

# Product photography

**The scene may be invented. The product may not.**

In a July 2026 test of 850 fashion items, the best image models kept the product fully correct in 29% of attempts. The usual damage was to logos and text, missing parts, patterns and colour. A wrong picture means returns and a misleading listing. So we do not ask a model to draw the product at all.

## The method
1. **Source photo.** Lior's camera photo of the sample, or a supplier photo with written rights. At least 2,000 px on the long side, even light, the whole product visible. Shoot every camera row of the table below in one session.
2. **Cut-out.** Remove the background. Inspect the edge at 200%: fur, bristles, mesh and transparent parts need a manual mask.
3. **Scene.** Generate an **empty** scene with space for the product. The prompt names the surface, the light direction, the lens height and the angle of the source photo. Never mention the product in this prompt.
4. **Compose.** `core/product_photo.compose(cutout, scene, box)` places the real pixels and a contact shadow.
5. **Prove.** `core/product_photo.verify(export, reference)` on the **final exported file**. No pass, no use. The gateway refuses a product photo without `fidelity_passed`.
6. **Look.** Hand it to `photo-qa`. Code proves the product is real; it cannot see that the picture is bad.

If light or angle do not match, change the scene, not the product. For anything that a composite cannot do (a hand gripping it, fur around it, water on it), **take a real photo**. Ask Lior for the exact shot.

## The set for every product
| Shot | Method | Job |
|---|---|---|
| Packshot on a plain ground | Camera cut-out | Feeds, first image |
| In its real place | Composite | "This is my home" |
| Beside a common object | Camera | Size; prevents returns |
| The detail that matters | Camera, macro | Quality |
| In use, with a hand or an animal | Camera only | Proof |
| What is in the box | Camera, from above | No surprises |
| Mood image without the product | Generated | Story, guide pages |

## Scene prompt, in this order
Place and country · time of day · one light source and its side · surface and wear · camera height, lens, distance · empty area "lower third, centre, clear" · dominant colour · one imperfection · "no products, no text, no people". Take the idea from `image-direction`.

Make four scenes that differ in place, not four versions of one.

## Tools
Any image model works, because the scene is all it makes. Higgsfield is already connected: 0.75 credits for a standard image on 17 December 2026, 1.6 for its Marketing Studio product shot. Its ready-made product-shot workflow **redraws** the product, so use it for ideas and for images without our product. Background removal runs there or locally. Ask for a quote before every batch.

## Export
sRGB · 4:5 and 9:16 for social, 1:1 for feeds · JPEG quality 90 or more · file name in words · alt text in the local language that says what is visible · IPTC `TrainedAlgorithmicMedia` or the composite value when part of the image is generated.

## Output
Rows in `photos`: kind, method, source, path, changed share, passed, alt text, credits.
