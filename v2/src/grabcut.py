"""Refine a rembg cutout with OpenCV GrabCut seeded by the rembg mask plus a plant/pot colour prior."""
import sys, numpy as np, cv2
from PIL import Image

def refine(src, iso_png, out_png, floor_from=None, pot_box=None, iters=6, green_prior=True):
    im = cv2.imread(src)
    iso = np.array(Image.open(iso_png))[..., 3]
    mask = np.full(im.shape[:2], cv2.GC_PR_BGD, np.uint8)
    mask[iso > 200] = cv2.GC_FGD
    mask[(iso > 40) & (iso <= 200)] = cv2.GC_PR_FGD
    if pot_box:
        x0, y0, x1, y1 = pot_box
        mask[y0:y1, x0:x1] = cv2.GC_FGD
    if floor_from:
        mask[floor_from:, :] = cv2.GC_BGD
    if green_prior:
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
        green = (hsv[..., 0] > 25) & (hsv[..., 0] < 95) & (hsv[..., 1] > 70) & (hsv[..., 2] > 50)
        sel = green & (mask == cv2.GC_PR_BGD)
        mask[sel] = cv2.GC_PR_FGD
    bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(im, mask, None, bgd, fgd, iters, cv2.GC_INIT_WITH_MASK)
    m = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
    rgba = cv2.cvtColor(im, cv2.COLOR_BGR2RGBA); rgba[..., 3] = m
    Image.fromarray(rgba).save(out_png)

if __name__ == "__main__":
    pass
