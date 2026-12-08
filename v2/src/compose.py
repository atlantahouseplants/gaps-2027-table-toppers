"""Stage the real product cutouts on a quiet tabletop, at true relative size.

Each cutout carries its measured pot width in pixels (rim) and the pot's nominal diameter, so
an 8" dish always reads larger than a 6" dish, and a 4" pot reads small. Images are labelled
in the proposal as composites of real product photos.
"""
import numpy as np
from PIL import Image, ImageFilter, ImageOps

CUT = "v2/assets/cutouts/"
# name: (pot rim width in px as measured on the cutout, nominal inches)
POT = {
    "green-8": (571, 8), "green-6": (705, 6),
    "succulent-6a": (470, 6), "succulent-6b": (520, 6),
    "terracotta-a": (168, 4), "terracotta-b": (171, 4), "terracotta-c": (172, 4),
    "succulent-8": (771, 8), "basket-10": (622, 10),
}


def _rng(seed):
    return np.random.default_rng(seed)


def backdrop(W, H, horizon=0.44, seed=1):
    """Warm studio tabletop: soft wall, linen table, gentle light from upper left."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    wall_top = np.array([233, 226, 212], np.float32)
    wall_bot = np.array([241, 235, 224], np.float32)
    table_far = np.array([239, 233, 221], np.float32)
    table_near = np.array([249, 246, 239], np.float32)
    hy = H * horizon
    t_wall = np.clip(yy / hy, 0, 1)[..., None]
    wall = wall_top * (1 - t_wall) + wall_bot * t_wall
    t_tab = np.clip((yy - hy) / (H - hy), 0, 1)[..., None]
    table = table_far * (1 - t_tab) + table_near * t_tab
    img = np.where((yy < hy)[..., None], wall, table)
    # soft light pool and vignette
    d = np.sqrt(((xx - W * 0.42) / W) ** 2 + ((yy - H * 0.35) / H) ** 2)
    img *= (1.03 - 0.16 * np.clip(d, 0, 1))[..., None]
    # linen weave texture on the table only
    r = _rng(seed)
    n = r.normal(0, 1, (H, W)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) - 128
    weave = (np.sin(xx * 0.9) * 0.6 + np.sin(yy * 1.1) * 0.6)
    img += ((n * 0.10 + weave) * (yy > hy))[..., None]
    img += (n * 0.05 * (yy <= hy))[..., None]
    # soft horizon: table edge catches light
    edge = np.exp(-((yy - hy) ** 2) / (2 * (H * 0.004) ** 2))
    img += (edge * 6)[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def place(canvas, name, cx, base_y, ppi, flip=False, depth=1.0):
    im = Image.open(CUT + name + ".png").convert("RGBA")
    if flip:
        im = ImageOps.mirror(im)
    pot_px, inches = POT[name]
    scale = inches * ppi * depth / pot_px
    im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    a = np.array(im)[..., 3]
    rows = np.where(a.max(1) > 80)[0]
    base = rows.max()
    x = int(cx - im.width / 2)
    y = int(base_y - base)
    # contact shadow (multiply) + soft cast shadow to the lower right
    W, H = canvas.size
    sh = Image.new("L", (W, H), 0)
    pw = inches * ppi * depth
    from PIL import ImageDraw
    d = ImageDraw.Draw(sh)
    d.ellipse([cx - pw * 0.55, base_y - pw * 0.09, cx + pw * 0.55, base_y + pw * 0.09], fill=150)
    d.ellipse([cx - pw * 0.35 + pw * 0.18, base_y - pw * 0.05, cx + pw * 0.75 + pw * 0.18, base_y + pw * 0.16], fill=60)
    sh = sh.filter(ImageFilter.GaussianBlur(pw * 0.07))
    arr = np.array(canvas).astype(np.float32)
    s = np.array(sh).astype(np.float32)[..., None] / 255
    shadow_col = np.array([92, 78, 60, 255], np.float32)
    arr = arr * (1 - s * 0.55) + shadow_col * (s * 0.55)
    canvas = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    canvas.alpha_composite(im, (x, y))
    return canvas


def grade(img):
    """One shared grade so photos shot in different light sit together."""
    arr = np.array(img.convert("RGB")).astype(np.float32) / 255
    arr = arr ** 0.96
    lum = arr.mean(2, keepdims=True)
    arr = lum + (arr - lum) * 0.94          # a touch less saturated
    arr = arr * np.array([1.012, 1.0, 0.985])  # slightly warm
    return Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8))


# layouts: list of (name, x as fraction of width, depth 0..1 (1 = front), flip)
LOOKS = {
    "one":        [("green-8", 0.5, 1.0, False)],
    "terracotta": [("terracotta-b", 0.5, 0.82, False), ("terracotta-a", 0.33, 1.0, False), ("terracotta-c", 0.67, 1.0, False)],
    "little":     [("green-6", 0.5, 0.82, False), ("succulent-6b", 0.27, 1.0, False), ("succulent-6a", 0.73, 1.0, True)],
    "anchored":   [("green-8", 0.5, 0.84, False), ("succulent-6b", 0.235, 1.0, False), ("succulent-6a", 0.765, 1.0, True)],
}


def compose(look, W=1600, H=1100, inch_px=None, horizon=0.40, out=None, seed=3):
    canvas = backdrop(W, H, horizon, seed)
    # one shared scale across every look so sizes compare honestly between cards
    ppi = inch_px or W / 26.0
    hy = H * horizon
    front_y = H * 0.86
    for name, fx, depth, flip in sorted(LOOKS[look], key=lambda t: t[2]):
        base_y = hy + (front_y - hy) * (0.55 + 0.45 * depth)
        persp = 0.86 + 0.14 * depth
        canvas = place(canvas, name, W * fx, base_y, ppi, flip, persp)
    res = grade(canvas)
    if out:
        res.save(out, quality=90, optimize=True, progressive=True)
    return res


if __name__ == "__main__":
    import sys
    for k in LOOKS:
        compose(k, out=f"v2/assets/look-{k}.jpg")
        print(k)
    compose("anchored", W=2400, H=1500, inch_px=2400 / 24.0, horizon=0.38, out="v2/assets/hero-anchored.jpg")
