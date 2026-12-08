"""Tidy a background-removed cutout: keep the main object, fill pinholes, soften the edge."""
import numpy as np, cv2
from PIL import Image

def tidy(img: Image.Image, keep=1, min_frac=0.02, feather=1.2, kill_top=None) -> Image.Image:
    rgba = np.array(img.convert("RGBA"))
    a = rgba[..., 3]
    m = (a > 40).astype(np.uint8)
    if kill_top:  # erase stray background specks in the top band, e.g. brick fragments
        x0, y0, x1, y1 = kill_top
        m[y0:y1, x0:x1] = 0
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        areas = stats[1:, cv2.CC_STAT_AREA]
        order = np.argsort(areas)[::-1]
        biggest = areas[order[0]]
        keepers = [i + 1 for i in order[:keep]] + [i + 1 for i in order[keep:] if areas[i] > biggest * min_frac]
        m = np.isin(lab, keepers).astype(np.uint8)
    # fill small holes
    inv = (1 - m).astype(np.uint8)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(inv, 4)
    for i in range(1, n2):
        x, y, w, h, area = st2[i]
        touches = x == 0 or y == 0 or x + w >= m.shape[1] or y + h >= m.shape[0]
        if not touches and area < m.size * 0.002:
            m[lab2 == i] = 1
    alpha = np.where(m > 0, np.maximum(a, 200), 0).astype(np.float32)
    alpha = np.where(m > 0, a.astype(np.float32), 0)
    alpha[(m > 0) & (a > 120)] = 255
    if feather:
        alpha = cv2.GaussianBlur(alpha, (0, 0), feather)
    rgba[..., 3] = np.clip(alpha, 0, 255).astype(np.uint8)
    out = Image.fromarray(rgba)
    return out.crop(out.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox())
