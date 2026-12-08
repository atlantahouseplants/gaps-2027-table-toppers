"""Product lineups for the table ideas: the real cutouts side by side on one baseline,
at true relative size within each idea, soft ground shadows, on the page's linen tone."""
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageDraw
CUT = "v2/assets/cutouts/"
POT = {"green-8": (571, 8), "green-6": (720, 6), "succulent-6a": (470, 6), "succulent-6b": (520, 6),
       "terracotta-a": (168, 4), "terracotta-b": (171, 4), "terracotta-c": (172, 4)}
LINEN = (238, 231, 218, 255)

LINEUPS = {
    "one": ["green-8"],
    "terracotta": ["terracotta-a", "terracotta-b", "terracotta-c"],
    "little": ["green-6", "green-6", "green-6"],
    "anchored": ["succulent-6b", "green-8", "succulent-6a"],
}
FLIP = {}
Z = {"anchored": [0, 2, 1]}   # draw the side bowls first so their cropped inner edges tuck behind the center dish


def load(name):
    im = Image.open(CUT + name + ".png").convert("RGBA")
    return im


def lineup(key, W=1200, H=760, pad=0.07, gap_in=1.2, out=None):
    gap_in = {"little": 0.4, "terracotta": 1.0, "anchored": -2.7}.get(key, gap_in)
    names = LINEUPS[key]
    ims = []
    for i, n in enumerate(names):
        im = load(n)
        if FLIP.get((key, i)):
            im = ImageOps.mirror(im)
        px, inch = POT[n]
        ims.append((im, inch / px))  # inches per source px
    # common scale: fit total width and the tallest piece into the stage
    widths_in = [im.width * s for im, s in ims]
    heights_in = [im.height * s for im, s in ims]
    gap = gap_in
    total_w = sum(widths_in) + gap * (len(ims) - 1)
    ppi = min(W * (1 - 2 * pad) / total_w, H * 0.86 / max(heights_in))
    canvas = Image.new("RGBA", (W, H), LINEN)
    base = int(H * 0.93)
    x = (W - total_w * ppi) / 2
    shadow = Image.new("L", (W, H), 0); d = ImageDraw.Draw(shadow)
    placed = []
    for (im, s), wi in zip(ims, widths_in):
        w = int(im.width * s * ppi); h = int(im.height * s * ppi)
        r = im.resize((max(1, w), max(1, h)), Image.LANCZOS)
        a = np.array(r)[..., 3]; rows = np.where(a.max(1) > 80)[0]; b = rows.max()
        lowrow = np.where(a[max(0, b - 6)] > 80)[0]
        cx = x + (lowrow.mean() if len(lowrow) else w / 2)
        pw = (lowrow.max() - lowrow.min()) if len(lowrow) else w * 0.5
        d.ellipse([cx - pw * 0.62, base - pw * 0.07, cx + pw * 0.62, base + pw * 0.08], fill=135)
        placed.append((r, int(x), base - b))
        x += w + gap * ppi
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    arr = np.array(canvas).astype(np.float32)
    sh = np.array(shadow).astype(np.float32)[..., None] / 255
    arr[..., :3] = arr[..., :3] * (1 - sh * 0.42) + np.array([96, 82, 64]) * sh * 0.42
    canvas = Image.fromarray(arr.astype(np.uint8))
    for i in Z.get(key, range(len(placed))):
        r, px_, py = placed[i]
        canvas.alpha_composite(r, (px_, py))
    out_img = canvas.convert("RGB")
    if out:
        out_img.save(out, quality=88, optimize=True, progressive=True)
    return out_img


if __name__ == "__main__":
    import sys
    sys.path.insert(0, "v2/src")
    from compose import grade
    for k in LINEUPS:
        grade(lineup(k)).save(f"v2/assets/tiles/lineup-{k}.jpg", quality=88, optimize=True, progressive=True)
        print(k)


def tile_row(tile, n, W=1200, H=760, out=None):
    """For a piece whose photo can't be cut out cleanly: n rounded photo tiles on the same linen stage."""
    canvas = Image.new("RGBA", (W, H), LINEN)
    t = Image.open(f"v2/assets/tiles/{tile}.jpg").convert("RGBA")
    gap = 26
    side = int(min((W * 0.9 - gap * (n - 1)) / n, H * 0.78))
    t = t.resize((side, side), Image.LANCZOS)
    mask = Image.new("L", (side, side), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, side - 1, side - 1], radius=int(side * 0.06), fill=255)
    t.putalpha(mask)
    total = n * side + (n - 1) * gap
    x0 = (W - total) // 2; y0 = (H - side) // 2 + 24
    sh = Image.new("L", (W, H), 0); d = ImageDraw.Draw(sh)
    for i in range(n):
        x = x0 + i * (side + gap)
        d.rounded_rectangle([x + 6, y0 + 14, x + side - 6, y0 + side + 10], radius=int(side * 0.06), fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    arr = np.array(canvas).astype(np.float32); s = np.array(sh).astype(np.float32)[..., None] / 255
    arr[..., :3] = arr[..., :3] * (1 - s * 0.45) + np.array([96, 82, 64]) * s * 0.45
    canvas = Image.fromarray(arr.astype(np.uint8))
    for i in range(n):
        canvas.alpha_composite(t, (x0 + i * (side + gap), y0))
    return canvas.convert("RGB")
