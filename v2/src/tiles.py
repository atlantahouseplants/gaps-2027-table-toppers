"""Menu tiles: the real product photo, subject kept sharp, the greenhouse behind it softened
and washed toward ivory. Masks come from rembg (isnet) or GrabCut; where a mask is weak a
centre-weighted falloff keeps the subject crisp. Nothing is painted in or replaced."""
import numpy as np, cv2
from PIL import Image

IVORY = np.array([246, 242, 233], np.float32)

def tile(src, mask_png=None, box=None, out=None, size=900, wash=0.78, blur=22, radial=0.0, center=(0.5, 0.55), mask_dilate=9):
    im = Image.open(src).convert("RGB")
    am = Image.open(mask_png).getchannel("A") if mask_png else Image.new("L", im.size, 0)
    if box:
        im = im.crop(box)
        am = am.crop(box)
    a = np.array(am).astype(np.float32) / 255
    rgb = np.array(im).astype(np.float32)
    h, w = a.shape
    if mask_dilate:
        a = cv2.dilate(a, np.ones((mask_dilate, mask_dilate), np.uint8))
    if radial:
        yy, xx = np.mgrid[0:h, 0:w]
        d = np.sqrt(((xx / w - center[0]) / 0.42) ** 2 + ((yy / h - center[1]) / 0.5) ** 2)
        a = np.maximum(a, np.clip(1.25 - d, 0, 1) * radial)
    a = cv2.GaussianBlur(a, (0, 0), 6)
    bg = cv2.GaussianBlur(rgb, (0, 0), blur)
    bg = bg * (1 - wash) + IVORY * wash
    outimg = rgb * a[..., None] + bg * (1 - a[..., None])
    res = Image.fromarray(np.clip(outimg, 0, 255).astype(np.uint8))
    # square, subject-centred
    s = min(res.size)
    l = (res.width - s) // 2; t = (res.height - s) // 2
    res = res.crop((l, t, l + s, t + s)).resize((size, size), Image.LANCZOS)
    if out:
        res.save(out, quality=90, optimize=True, progressive=True)
    return res
