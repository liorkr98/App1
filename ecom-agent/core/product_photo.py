"""Keeps the product in an AI product photo identical to the real one.

Image models redraw products: in one 2026 benchmark the best passed a fidelity
check in 29% of attempts. So the model only makes the empty scene. This module
puts the real cut-out on top and then proves that its pixels survived.
"""
from PIL import Image, ImageChops, ImageFilter

MAX_CHANNEL_DRIFT = 12      # allowed change per channel, enough for JPEG and WebP
MAX_CHANGED_SHARE = 0.005   # of the solid product area


def compose(cutout: Image.Image, scene: Image.Image, box: tuple[int, int, int, int],
            shadow: float = 0.35) -> tuple[Image.Image, Image.Image]:
    """Place an RGBA cut-out of the real product inside `box` of an AI scene.

    Returns (photo, reference). `reference` is the product alone on a transparent
    canvas; pass it to `verify` after every export or edit. Proportions are kept,
    the product stands on the bottom edge of the box, and is never enlarged.
    """
    cutout = cutout.convert("RGBA")
    left, top, right, bottom = box
    if not (0 <= left < right <= scene.width and 0 <= top < bottom <= scene.height):
        raise ValueError("box is outside the scene")
    scale = min((right - left) / cutout.width, (bottom - top) / cutout.height)
    if scale > 1:
        raise ValueError("the source photo is too small for this box; shoot it larger")
    size = max(1, round(cutout.width * scale)), max(1, round(cutout.height * scale))
    item = cutout.resize(size, Image.LANCZOS)
    at = left + (right - left - size[0]) // 2, bottom - size[1]

    reference = Image.new("RGBA", scene.size, (0, 0, 0, 0))
    reference.paste(item, at)
    photo = scene.convert("RGBA")
    if shadow:
        flat = item.getchannel("A").resize((size[0], max(1, size[1] // 10)))
        mask = Image.new("L", scene.size, 0)
        mask.paste(flat, (at[0], min(scene.height - 1, bottom - flat.height // 2)))
        mask = mask.filter(ImageFilter.GaussianBlur(max(2, size[0] // 25)))
        dark = Image.new("RGBA", scene.size, (0, 0, 0, 255))
        dark.putalpha(mask.point(lambda v: int(v * shadow)))
        photo = Image.alpha_composite(photo, dark)
    return Image.alpha_composite(photo, reference).convert("RGB"), reference


def verify(photo: Image.Image, reference: Image.Image) -> tuple[bool, float]:
    """Returns (passed, share of solid product pixels that changed)."""
    if photo.size != reference.size:
        return False, 1.0
    solid = reference.getchannel("A").point(lambda a: 255 if a == 255 else 0)
    area = solid.histogram()[255]
    if not area:
        return False, 1.0
    r, g, b = ImageChops.difference(photo.convert("RGB"), reference.convert("RGB")).split()
    worst = ImageChops.lighter(ImageChops.lighter(r, g), b)
    changed = ImageChops.multiply(worst.point(lambda v: 255 if v > MAX_CHANNEL_DRIFT else 0), solid)
    share = changed.histogram()[255] / area
    return share <= MAX_CHANGED_SHARE, share
